import assert from 'node:assert/strict';
import test from 'node:test';
import { gradeLead, readLead } from './leads.js';
import { handleMcp } from './mcp.js';

const lead = (input) => readLead({ name: 'A', email: 'a@example.com', message: 'Hello', ...input });

test('grades leads from their answers', () => {
  const grade = (input) => gradeLead(lead(input)).grade;
  assert.equal(grade({ timeline: 'As soon as possible', budget: 'KES 150,000 to 500,000' }), 'hot');
  assert.equal(grade({ timeline: 'In 1 to 3 months', budget: 'Not decided yet' }), 'warm');
  assert.equal(grade({ timeline: 'Just looking', budget: 'Under KES 50,000' }), 'cold');
  assert.equal(grade({ message: 'We sell backlinks', timeline: 'As soon as possible', budget: 'Over KES 1,000,000' }), 'spam');
});

test('drops made-up choices and bad references', () => {
  const read = lead({ budget: 'constructor', timeline: 'Now!!', ref: "x' OR 1=1" });
  assert.equal(read.budget + read.timeline, '');
  assert.match(read.ref, /^[0-9a-f-]{36}$/);
});

test('answers old and new MCP clients', async () => {
  const send = async (body) => {
    const response = await handleMcp(new Request('https://x.test/mcp', { method: 'POST', body: JSON.stringify(body) }), {});
    return { status: response.status, body: response.status === 202 ? null : await response.json() };
  };
  const old = await send({ jsonrpc: '2.0', id: 1, method: 'initialize', params: { protocolVersion: '2025-06-18' } });
  assert.equal(old.body.result.protocolVersion, '2025-06-18');
  assert.equal((await send({ jsonrpc: '2.0', method: 'notifications/initialized' })).status, 202);

  const _meta = { 'io.modelcontextprotocol/protocolVersion': '2026-07-28', 'io.modelcontextprotocol/clientCapabilities': {} };
  const list = await send({ jsonrpc: '2.0', id: 2, method: 'tools/list', params: { _meta } });
  assert.deepEqual(list.body.result.tools.map((t) => t.name), ['get_services', 'request_call']);
  assert.equal(list.body.result.resultType, 'complete');

  const bad = await send({ jsonrpc: '2.0', id: 3, method: 'tools/call', params: { name: 'request_call', arguments: { name: 'A' } } });
  assert.equal(bad.body.result.isError, true);
  assert.equal((await send({ jsonrpc: '2.0', id: 4, method: 'nope' })).status, 404);
});
