import { budgets, HOT, spamWords, timelines, WARM } from '../src/lead-options.js';

const clean = (value, max) => (typeof value === 'string' ? value.trim().slice(0, max) : '');
const UUID = /^[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$/;

/** Reads and trims every field. Unknown choices are dropped, so they can't affect the score. */
export function readLead(input) {
  const choice = (value, list) => (Object.hasOwn(list, value) ? value : '');
  return {
    ref: UUID.test(input.ref) ? input.ref : crypto.randomUUID(),
    name: clean(input.name, 100),
    email: clean(input.email, 200),
    phone: clean(input.phone, 40),
    service: clean(input.topic, 60) || clean(input.service, 60),
    timeline: choice(input.timeline, timelines),
    budget: choice(input.budget, budgets),
    message: clean(input.message, 5000),
    call_time: clean(input.call_time, 200),
  };
}

export function gradeLead(lead) {
  const links = lead.message.match(/https?:\/\//gi)?.length ?? 0;
  if (links > 2 || spamWords.test(lead.message)) return { score: 0, grade: 'spam' };
  const score =
    (timelines[lead.timeline] ?? 0) + (budgets[lead.budget] ?? 0) + (lead.phone ? 1 : 0) + (lead.call_time ? 1 : 0);
  return { score, grade: score >= HOT ? 'hot' : score >= WARM ? 'warm' : 'cold' };
}

/** True only when DNS says the domain does not exist. If the lookup itself fails, the lead goes through. */
async function domainMissing(email) {
  try {
    const url = `https://cloudflare-dns.com/dns-query?type=MX&name=${encodeURIComponent(email.split('@').pop())}`;
    const response = await fetch(url, { headers: { Accept: 'application/dns-json' }, signal: AbortSignal.timeout(1500) });
    return (await response.json()).Status === 3;
  } catch {
    return false;
  }
}

/** Saves a lead, or updates it while it is still partial. Returns { error, field } if something needs fixing. */
export async function saveLead(env, input, { source, partial = false }) {
  const lead = readLead(input);
  if (!lead.name) return { field: 'name', error: 'Add your name.' };
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(lead.email)) return { field: 'email', error: 'Enter an email address like name@example.com.' };
  if (!partial && !lead.message) return { field: 'message', error: 'Add a short message.' };
  if (await domainMissing(lead.email)) return { field: 'email', error: 'That email address doesn’t seem to exist. Check the part after the @.' };

  const row = { ...lead, ...gradeLead(lead), source, status: partial ? 'partial' : 'complete' };
  const columns = Object.keys(row);
  await env.DB.prepare(
    `INSERT INTO enquiries (${columns.join(', ')}) VALUES (${columns.map(() => '?').join(', ')})
     ON CONFLICT (ref) DO UPDATE SET ${columns.map((c) => `${c} = excluded.${c}`).join(', ')}
     WHERE enquiries.status = 'partial'`,
  ).bind(...Object.values(row)).run();
  return {};
}
