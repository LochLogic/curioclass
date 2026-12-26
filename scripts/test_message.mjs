// The message box never keeps a student's email (worker/index.js): node scripts/test_message.mjs
import assert from 'node:assert/strict';
import worker from '../worker/index.js';
const rows = [];
const env = {
  MSG_LIMIT: { limit: async () => ({ success: true }) },
  MSG: { prepare: sql => ({ bind: (...v) => ({ first: async () => ({ n: 0 }), run: async () => { rows.push(v); } }) }) },
};
const send = body => worker.fetch(new Request('https://curioclass.org/api/message', {
  method: 'POST', headers: { origin: 'https://curioclass.org', 'content-type': 'application/json' }, body: JSON.stringify(body) }), env, {});
for (const [role, email, kept] of [['student', 'kid@example.com', ''], ['Student', 'kid@example.com', ''], ['student', 'not an email', ''],
  ['teacher', 'adult@example.com', 'adult@example.com'], ['', 'adult@example.com', 'adult@example.com']]) {
  const r = await send({ kind: 'feedback', message: 'Hello there', role, email });
  assert.equal(r.status, 200, role + ' ' + await r.text());
  assert.equal(rows.at(-1)[4], kept, 'email kept for role ' + JSON.stringify(role));
}
assert.equal(rows.length, 5);
// The work board's count gives a number and nothing else, and says so when the database cannot be read.
const count = (first, method = 'GET') => worker.fetch(new Request('https://curioclass.org/ops/messages.json', { method }),
  { MSG: { prepare: () => ({ first }) } }, {});
let c = await count(async () => ({ n: 3 }));
assert.equal(c.status, 200);
assert.deepEqual(await c.json(), { waiting: 3 });
assert.equal(c.headers.get('cache-control'), 'no-store');
assert.match(c.headers.get('x-robots-tag'), /noindex/);
assert.equal((await count(async () => { throw new Error('down'); })).status, 503);
assert.equal((await count(async () => ({ n: 3 }), 'POST')).status, 405);
console.log('test_message: ok');
