// Cloudflare serves every page as a static file. This Worker runs only for /api/*.
const MAX_BYTES = 20_000;
const clean = (value, max) => (typeof value === 'string' ? value.trim().slice(0, max) : '');

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname !== '/api/enquiry') return new Response('Not found', { status: 404 });
    if (request.method !== 'POST') return new Response('Method not allowed', { status: 405, headers: { Allow: 'POST' } });

    const wantsJson = (request.headers.get('Accept') || '').includes('application/json');
    const fail = (status, error) =>
      wantsJson
        ? Response.json({ error }, { status })
        : new Response(`${error} Go back to edit your message.`, { status, headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
    const sent = () =>
      wantsJson ? Response.json({ ok: true }) : Response.redirect(new URL('/contact/sent/', url).href, 303);

    const origin = request.headers.get('Origin');
    if (origin && origin !== url.origin) return fail(403, 'This form can only be sent from our website.');
    if (!(Number(request.headers.get('Content-Length')) <= MAX_BYTES)) return fail(413, 'That message is too long.');

    const { success } = await env.LIMITER.limit({ key: request.headers.get('CF-Connecting-IP') || 'unknown' });
    if (!success) return fail(429, 'You have sent several messages in a row. Wait a minute, then try again.');

    let form;
    try {
      form = await request.formData();
    } catch {
      return fail(400, 'We couldn’t read that message.');
    }
    // People never see this field, so anything in it came from a bot.
    if (form.get('company_url')) return sent();

    const name = clean(form.get('name'), 100);
    const email = clean(form.get('email'), 200);
    const message = clean(form.get('message'), 5000);
    if (!name) return fail(400, 'Add your name.');
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return fail(400, 'Enter an email address like name@example.com.');
    if (!message) return fail(400, 'Add a short message.');

    try {
      await env.DB.prepare('INSERT INTO enquiries (name, email, service, budget, message) VALUES (?, ?, ?, ?, ?)')
        .bind(name, email, clean(form.get('service'), 60), clean(form.get('budget'), 60), message)
        .run();
    } catch (error) {
      console.error('Enquiry not saved', error);
      return fail(500, 'We couldn’t send your message. Try again in a few minutes.');
    }
    return sent();
  },
};
