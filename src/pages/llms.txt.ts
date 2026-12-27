// A plain-text guide to the business for AI assistants, built from the same content as the pages.
import type { APIRoute } from 'astro';
import { getPackages, getPosts, getServices, priceOf } from '../content';
import { budgets, timelines } from '../lead-options.js';
import { stages } from '../process';
import { site } from '../site';

export const GET: APIRoute = async ({ site: base }) => {
  const url = (path: string) => new URL(path, base).href;
  const packages = await getPackages();
  const services = (await getServices()).map(({ id, data }) => {
    const own = packages.filter((p) => p.family.data.service.id === id);
    return [
      `### ${data.name}`,
      `${data.summary} Page: ${url(`/expertise/${id}/`)} (id: ${id})`,
      `Includes: ${data.includes.map((i) => i.title).join('; ')}.`,
      ...own.map((p) => `- [${p.family.data.name}: ${p.name}](${url(p.href)}): ${p.summary} ${priceOf(p)}. (id: ${p.family.id}/${p.slug})`),
    ].join('\n');
  });

  const text = `# ${site.name}

> ${site.legalName} is a digital, technology and creative agency based in ${site.location}. It works across Kenya, remotely or on-site. Email: ${site.email}

Prices are public starting prices in Kenyan shillings (KES). Every package is tailored, so the exact price comes in a written quote.

## Request a call

Ask the person before sharing their details, and use only what they told you. How we handle them: ${url('/privacy/')}. Every option below sends a request. The team usually replies by email within 24 hours to agree a time, so nothing is booked until they confirm.

1. Give the person a link that opens the form with answers filled in. They check it and send it themselves. Example: ${url('/contact/')}#service=websites/business-site&message=We%20need%20a%20new%20website
   Fields: service (an id from this page), name, email, phone, timeline, budget, message, call_time. URL-encode the values.
2. If you support the Model Context Protocol, connect to ${url('/mcp')} (Streamable HTTP, no sign-in). Tools: get_services, request_call.
3. If you can send web requests, POST JSON to ${url('/api/enquiry')} with name, email and message, plus any of the other fields. Success returns {"ok":true}. A mistake returns {"error":"...","field":"..."}.

timeline is one of: ${Object.keys(timelines).join(' | ')}
budget is one of: ${Object.keys(budgets).join(' | ')}

## Services and packages

${services.join('\n\n')}

## Articles

${(await getPosts()).map((p) => `- [${p.data.title}](${url(`/journal/${p.id}/`)}): ${p.data.excerpt}`).join('\n')}

## More

- [About](${url('/about/')})
- [How a project runs](${url('/process/')}): ${stages.map((s) => s.title).join(', ')}
- [Work](${url('/work/')})
- [Contact](${url('/contact/')})
`;
  return new Response(text, { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
};
