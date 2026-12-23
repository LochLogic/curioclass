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
console.log('test_message: ok');
