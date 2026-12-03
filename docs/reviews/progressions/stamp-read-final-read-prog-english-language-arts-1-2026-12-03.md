STATUS: PASS
Line: prog english-language-arts 1
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/ela.csv, the 31 grade 1 rows in full, with the Kindergarten rows they assume and the grade 2 rows they hand on to; the grade 1 Common Core ELA list (RF, RL, RI, W, SL, L); `progression.py check ela` (0 failures); the latest Codex read v106 and the fixes merged since.

Verdict: Every grade 1 code has an owner, including the lettered parts taught in parent rows, and every Kindergarten prerequisite and grade 2 handoff matches in both directions. The phonics sequence is sound and cumulative (short vowels with digraphs, nasal spellings and blends, then final e and vowel teams, two-syllable words, inflections with doubling deferred to grade 2), irregular words are mapped, and comprehension, writing and language rows sit at grade 1 depth. Every hands_on is picked up.

Earlier findings: v106's nine FIRM rows. Two touch row text and are SOFT below: cycle 9 says it "extends" the doubled finals Kindergarten already teaches (flagged in the Kindergarten read too), and `does` is listed as new grade 1 inventory though Kindergarten maps it. The other seven are day, unit and reader items: an untaught verb -s on card F, a pointer required for heard texts, the "peek" key, -onk and -unk promised but not mapped on day 43, recovery words that need grade 2 patterns, `page` in the last reader, and day 133 asking for RI.2.8 reasoning.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/ela.csv | e1-short-vowels | SOFT | ladder | cycle 9 "extends the set to -ll, -ss, -ff and -zz", all taught in Kindergarten cycle 22 | "Cycle 9 retrieves the four doubled finals from Kindergarten and uses them in words with s-blends" | ledger.csv:805 |
| data/progressions/ela.csv | e1-irregular-words | SOFT | ladder | `does` listed as grade 1 inventory without marking it as Kindergarten retrieval | mark `does` "(retrieved from Kindergarten)" | g1 cycle 19 reader list |

For the lower layers:
- docs/courses/english-language-arts-grade-1/s01.md:59 | card F on days 27 to 31: replace `sits` and `tips`; verb -s comes on day 44.
- docs/courses/english-language-arts-grade-1/s01.md:427 | a source pointer is optional at grade 1; a relevant heard or seen detail answers.
- docs/courses/english-language-arts-grade-1/s01.md:158, :188, items.csv:57 | `peek` means a quick or secret look; the gap belongs to the scene.
- courses/english-language-arts-grade-1 d043.md:53, ledger.csv:735 | map -unk and -onk on day 43, as the row and unit say.
- docs/courses/english-language-arts-grade-1/s02.md:176, s03.md:143 | recovery tasks: avoid `hummed` (doubling) and `colder` (-old) until grade 2.
- courses/english-language-arts-grade-1/texts/g1-u4-cr25.md:20, :41, :53 | `page` needs soft g; swap the word or teach it as a heart word.
- docs/courses/english-language-arts-grade-1/s04.md:14 | day 133: identify the author's reasons (RI.1.8); explaining how a reason supports a point is RI.2.8.

Counts: FIRM 0. SOFT 2. Lower-layer items 7.

<!-- read-hashes {"prog:english-language-arts:1": {"data/progressions/ela.csv#1": "f6a14540bda33caa"}} -->
