// What /search/ understands (site/assets/find-words.js): node scripts/test_search.mjs [search-index.json]
// With an index (dist/search-index.json after a build) it also checks that everyday searches find something ready.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
await import(new URL('../site/assets/find-words.js', import.meta.url));
const { ask, found, split } = globalThis.CurioFind;
const page = t => ({ words: split(t), title: split(t) });
const hit = (q, t) => ask(q).wants.every(w => found(page(t), w));

for (const [q, g] of [['3rd grade', [3, 3]], ['third grade fractions', [3, 3]], ['games for 1st graders', [1, 1]], ['grade 3', [3, 3]],
  ['grade three', [3, 3]], ['12th grade', [12, 12]], ['grades 3-5', [3, 5]], ['grade 6 to 8', [6, 8]], ['k-2 phonics', [0, 2]], ['grade k', [0, 0]],
  ['kindergarten', [0, 0]], ['kinder math', [0, 0]], ['middle school science', [6, 8]], ['high school', [9, 12]], ['elementary school art', [0, 5]],
  ['fractions', null], ['MS-PS1-4', null], ['3.NF.A.1', null], ['1984', null], ['world war 2', null], ['second', null]])
  assert.deepEqual(ask(q).grades, g, q);
assert.deepEqual(ask('3rd grade').wants, []);
assert.deepEqual(ask('MS-PS1-4').wants, [[['ms-ps1-4']]]);
assert.deepEqual(ask('practice').wants, [[['practice']]]);
for (const [q, t] of [['times tables', 'Multiplication Facts'], ['take away', 'Subtract within 20'], ['fractions', 'Fraction Kitchen'],
  ['fraction', 'Equivalent Fractions'], ['worksheets for telling time', 'Worksheet: Clock hands'], ['gym', 'Animal Moves Health and PE'],
  ["who's my hero", 'Whos my hero']]) assert.ok(hit(q, t), q + ' should find ' + t);
for (const [q, t] of [['times tables', 'Times of day'], ['1', 'Grade 12'], ['art', 'Smart moves'], ['class', 'Glass'], ['gas', 'Ga']])
  assert.ok(!hit(q, t), q + ' should not find ' + t);

if (process.argv[2]) {
  const data = JSON.parse(readFileSync(process.argv[2], 'utf-8'));
  data.forEach(d => { d.words = split([d.t, d.s, d.f, d.w, d.c, d.d].join(' ')); });
  const bad = [];
  for (const q of ['times tables', 'take away', 'telling time', 'coins', 'alphabet', 'phonics', 'handwriting', 'reading comprehension', 'coding', 'gym', 'esl',
    'sign language', 'emotions', 'planets', 'food chain', 'maps', 'bill of rights', 'budgeting', 'flashcards', 'essay', 'word problems', 'shapes', 'games', 'printables']) {
    const n = data.filter(d => d.b && ask(q).wants.every(w => found(d, w))).length;
    if (process.argv[3]) console.log(String(n).padStart(5), q);
    if (!n) bad.push(q);
  }
  assert.deepEqual(bad, [], 'nothing ready found for');
}
console.log('test_search: ok');
