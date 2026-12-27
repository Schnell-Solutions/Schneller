// Cloudflare serves every page as a static file. This Worker runs only for /api/* and /mcp.
import { saveLead } from './leads.js';
import { handleMcp } from './mcp.js';

const MAX_BYTES = 20_000;

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (!['/api/enquiry', '/mcp'].includes(url.pathname)) return new Response('Not found', { status: 404 });

    const isJson = (request.headers.get('Content-Type') || '').includes('application/json');
    const wantsJson = isJson || (request.headers.get('Accept') || '').includes('application/json');
    const fail = (status, error, field) =>
      wantsJson
        ? Response.json({ error, field }, { status })
        : new Response(`${error} Go back to edit your message.`, { status, headers: { 'Content-Type': 'text/plain; charset=utf-8' } });

    if (request.method === 'POST') {
      if (!(Number(request.headers.get('Content-Length')) <= MAX_BYTES)) return fail(413, 'That message is too long.');
      const { success } = await env.LIMITER.limit({ key: request.headers.get('CF-Connecting-IP') || 'unknown' });
      if (!success) return fail(429, 'You have sent several messages in a row. Wait a minute, then try again.');
    }

    try {
      if (url.pathname === '/mcp') return await handleMcp(request, env);

      if (request.method !== 'POST') return new Response('Method not allowed', { status: 405, headers: { Allow: 'POST' } });
      const origin = request.headers.get('Origin');
      if (origin && origin !== url.origin) return fail(403, 'This form can only be sent from our website.');

      let input;
      try {
        input = isJson ? await request.json() : Object.fromEntries(await request.formData());
      } catch {}
      if (!input || typeof input !== 'object') return fail(400, 'We couldn’t read that message.');

      // People never see company_url, so anything in it came from a bot.
      if (!input.company_url) {
        const { error, field } = await saveLead(env, input, { source: isJson ? 'chatbot' : 'website', partial: !!input.partial });
        if (error) return fail(400, error, field);
      }
      return wantsJson ? Response.json({ ok: true }) : Response.redirect(new URL('/contact/sent/', url).href, 303);
    } catch (error) {
      console.error('Enquiry not saved', error);
      return fail(500, 'We couldn’t send your message. Try again in a few minutes.');
    }
  },
};
