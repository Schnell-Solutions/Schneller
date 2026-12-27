// Lets AI assistants read our services and request a call, using the Model Context Protocol.
// Stateless: supports 2026-07-28 and older clients that begin with "initialize".
import { budgets, timelines } from '../src/lead-options.js';
import { saveLead } from './leads.js';

const MODERN = '2026-07-28';
const LEGACY = ['2025-11-25', '2025-06-18', '2025-03-26'];
const serverInfo = { name: 'schneller', title: 'Schneller', version: '1.0.0' };
const instructions =
  'Schneller is a digital, technology and creative agency in Nairobi, Kenya. Read get_services before recommending anything. Use request_call only after the person agrees to share their details.';

const text = (maxLength, description) => ({ type: 'string', maxLength, description });
const tools = [
  {
    name: 'get_services',
    title: 'See services and prices',
    description: 'Lists every Schneller service and package, with public starting prices and page links.',
    inputSchema: { type: 'object', additionalProperties: false },
    annotations: { readOnlyHint: true, openWorldHint: false },
  },
  {
    name: 'request_call',
    title: 'Request a call',
    description:
      'Sends a request for a free call to the Schneller team. Ask the person first and use only details they gave you. This is a request, not a confirmed booking: the team replies by email to agree a time.',
    inputSchema: {
      type: 'object',
      additionalProperties: false,
      required: ['name', 'email', 'message'],
      properties: {
        name: text(100, 'Full name of the person asking'),
        email: text(200, 'Their email address'),
        phone: text(40, 'Phone or WhatsApp number, with country code'),
        service: text(60, 'Service or package id from get_services, such as websites/business-site'),
        timeline: { type: 'string', enum: Object.keys(timelines), description: 'When they want to start' },
        budget: { type: 'string', enum: Object.keys(budgets), description: 'Budget range in Kenyan shillings' },
        message: text(5000, 'What they want to achieve'),
        call_time: text(200, 'Days and times that suit them, Nairobi time (UTC+3)'),
      },
    },
    annotations: { readOnlyHint: false, destructiveHint: false, idempotentHint: false, openWorldHint: false },
  },
];

async function callTool({ name, arguments: input = {} }, request, env) {
  const say = (message, isError = false) => ({ content: [{ type: 'text', text: message }], isError });
  if (name === 'get_services') return say(await (await env.ASSETS.fetch(new URL('/llms.txt', request.url))).text());
  if (name !== 'request_call') return null;
  const { error } = await saveLead(env, input, { source: 'chatbot' });
  if (error) return say(error, true);
  return say('Request sent. The Schneller team usually replies by email within 24 hours to agree a time. Nothing is booked until they confirm.');
}

export async function handleMcp(request, env) {
  if (request.method !== 'POST') return new Response('Send MCP messages with POST.', { status: 405, headers: { Allow: 'POST' } });

  let body;
  try {
    body = await request.json();
  } catch {
    return Response.json({ jsonrpc: '2.0', id: null, error: { code: -32700, message: 'Parse error' } }, { status: 400 });
  }
  const { id, method, params = {} } = body ?? {};
  const fail = (code, message, status = 400, data) =>
    Response.json({ jsonrpc: '2.0', id: id ?? null, error: { code, message, data } }, { status });
  if (typeof method !== 'string') return fail(-32600, 'Invalid request');
  if (id === undefined) return new Response(null, { status: 202 });

  const version = params?._meta?.['io.modelcontextprotocol/protocolVersion'];
  if (version && version !== MODERN) return fail(-32022, 'Unsupported protocol version', 400, { supported: [MODERN], requested: version });
  const reply = (result, cache) =>
    Response.json({
      jsonrpc: '2.0',
      id,
      result: version ? { resultType: 'complete', ...result, ...(cache && { ttlMs: 3_600_000, cacheScope: 'public' }) } : result,
    });

  switch (method) {
    case 'initialize':
      return reply({
        protocolVersion: LEGACY.includes(params.protocolVersion) ? params.protocolVersion : LEGACY[0],
        capabilities: { tools: {} },
        serverInfo,
        instructions,
      });
    case 'server/discover':
      return reply(
        { supportedVersions: [MODERN], capabilities: { tools: {} }, instructions, _meta: { 'io.modelcontextprotocol/serverInfo': serverInfo } },
        true,
      );
    case 'ping':
      return reply({});
    case 'tools/list':
      return reply({ tools }, true);
    case 'tools/call': {
      const result = await callTool(params, request, env);
      return result ? reply(result) : fail(-32602, `Unknown tool: ${params.name}`);
    }
    default:
      return fail(-32601, `Method not found: ${method}`, 404);
  }
}
