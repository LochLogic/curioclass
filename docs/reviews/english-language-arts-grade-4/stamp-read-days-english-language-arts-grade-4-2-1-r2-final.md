STATUS: PASS
Line: days english-language-arts-grade-4 39-44

Read cold: days 39 to 44 in full, in order, against their section plan blocks, days.csv rows, items.csv rows (exits, R42, K and P practice, skills exits, A44), skills-sequence rows, the texts each day uses, ENGINES.md and LESSON-DAY.md. Each teaching day runs `text` in the Unit block and `skills` in the Skills block. Each has a real Warm-up retrieval every child shows, a `Show:` line with a teacher move, `On your own` above the floors, an exit every child does alone, and a two-sided Tomorrow. Day 44 runs `check`, and its 35-minute wave plan sums exactly. Exits sit on reserved passages that are kept out of teaching, and the keys are right. Two parts could not run in their minutes (the day 40 discussion and the day 43 lookups). Both are fixed. Verdict: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/english-language-arts-grade-4/u02-1/d040.md:42 | FIRM (fixed) | timing, one-adult | Formal discussion, 10 min: 5 × 45 s + 5 × 45 s + 2½ min reflection = 10.0 min. Returning the day 38 record and forming six groups with roles had 0 min. | First 1¼ min to return the record and form groups; replies cut to 30 s: 1¼ + 3¾ + 2½ + 2½ = 10. The teacher still hears 6 turns (≤ 4½ min) within the 6¼ min of rounds. |
| courses/english-language-arts-grade-4/u02-1/d043.md:32-34 | FIRM (fixed) | timing, engine (I2) | Together, 12 min: two 5-min device turns = 10. The remaining 2 min had to cover 5 teacher reviews (reference, band sense, sound guide, barrier, thesaurus) plus the `Show: boards` check on pigment's stress. | "In the first three minutes ..."; "two four-minute turns"; "In the last minute check the stressed beat": 3 + 8 + 1 = 12. |
| courses/english-language-arts-grade-4/u02-1/d041.md:34 | SOFT | engine | "Point out how a sketch detail can be true yet irrelevant" previews the answer to s02-P41-inspect (fallen branches, the field sketch) before children try it alone. | Delete that sentence, or use a detail that is not from the field sketch. |
| courses/english-language-arts-grade-4/u02-1/d042.md:56-64 | SOFT | timing | Word work and Grammar, 6 min, holds sentence combining (about 1½), blending 5 words (about 1½), boards (about 1), dictating 2 words and a sentence (about 1½) and a dictionary check (about 1½): about 7 min. The same load gets 9 min on day 39. | Make the dictionary check a single compare, about ½ min, or move the combining sentence to the 1-minute Warm-up as on day 39. |
| d039.md:64/78; d041.md:58/66; d042.md:60-64/78; d043.md:54-58 | SOFT | engine | Skills exits are near-forms of words practised minutes earlier: attracted/distracting, graphs/paragraphs, photographers (after dictating photographer with a reference check), biographer (after biography). The days copy skills-sequence.csv. | Data fix (see below). The days then copy the new rows. |
| courses/english-language-arts-grade-4/u02-1/d044.md:57-60 | SOFT | other | At home totals 35 + 5 + 5 = 45 min. Plan field 10 sets 35 minutes for home. | Fold the word check and the Respond step into a later evening, or say that the check day's home version runs 45 minutes. |
| courses/english-language-arts-grade-4/u02-1/d044.md:37 | SOFT | one-adult | D44l's private reading of photographic and retraction happens while 29 peers read in the room. The plan wants the words kept out of earshot until each child's first turn (rotation through 59). | Add: "Seat reader 1 at the far table and keep the voice low." |

Counts: 2 FIRM, 5 SOFT. Per day: 39: 0 FIRM, 1 SOFT (shared skills-exit row); 40: 1 FIRM (fixed), 0 SOFT; 41: 0 FIRM, 2 SOFT; 42: 0 FIRM, 2 SOFT; 43: 1 FIRM (fixed), 1 SOFT (shared skills-exit row); 44: 0 FIRM, 2 SOFT.
Engine verdict per day:
- 39: text + skills, all four invariants met. Catch-up group in the Unit Notebook on this paired day, as the plan says. Fluency 5 × 2 = 10 of 12 min; fresh reads 3 × 1 min.
- 40: text + skills, I1 to I4 met after the fix. Discussion: six groups run in parallel, which is Partners content and not counted as I2.
- 41: text + skills, I1 to I4 met.
- 42: text + skills, I1 to I4 met. X42, then R42 in the last 2 min of Independent reading: 3 fresh reads + 2 + 1 = 6.
- 43: text + skills, I1 to I4 met after the fix.
- 44: check. Waves: 11 + 11 + 11 + 2 = 35. Probe: 3 (reader 1) + 2 (m) + 5 = 10. Rereading: 5 × 2 = 10 of 15.
Items whose printed task or key changed: none
Data fixes for the lead:
- items.csv s02-R42-organization, samples: "last two minutes of Partner rereading" -> "last two minutes of Independent reading". Partner rereading must keep the row's 15 minutes.
- skills-sequence.csv rows 39, 41, 42, 43: practice words that do not share the exit word's form (exact changes in sec-2.1.md).
For the layer above: by day 44 only 15 of 30 children have new RF.4.4 records: 5 on day 39 + 5 on day 42 + up to 5 on day 44, at 2 min each. A44n relies on reuse or stays open for the rest (s02.md line 92). This is an owner call; details in sec-2.1.md.
Checked / not checked:
- Checked: the minutes of every part, and the sums per block (Unit 60, Skills 30) on all six days; one-adult arithmetic for small groups, fluency, fresh reads, discussion, collection and after-class marking; each exit and practice against its reserved passage; keys against the texts; return dates and Tomorrow both ways (38 -> 39, 43 -> 44 -> 45); quotations on d043 against g4-u2-01; safety (private pairing, private returns, no disclosure, no handling animals).
- Not checked: a full blind key solve; the u01-8 d038 page beyond its Tomorrow; the day 45 page.
The read found 2 FIRM. Fixed and re-checked:
1. d040.md:42: discussion timing (1¼ min return and grouping, 30-second replies), matching plan line 270.
2. d043.md:32-34: lookup turns of 4 min, a 3-min model and the 1-min `Show: boards` check, matching plan line 364.
daycheck.py after fixes: clean

<!-- read-hashes {"day:english-language-arts-grade-4:39": {"courses/english-language-arts-grade-4/u02-1/d039.md": "857de004a013ed56"}, "day:english-language-arts-grade-4:40": {"courses/english-language-arts-grade-4/u02-1/d040.md": "746ad01129d081e3"}, "day:english-language-arts-grade-4:41": {"courses/english-language-arts-grade-4/u02-1/d041.md": "487f144ecade4d93"}, "day:english-language-arts-grade-4:42": {"courses/english-language-arts-grade-4/u02-1/d042.md": "bdaa277666e9d9ad"}, "day:english-language-arts-grade-4:43": {"courses/english-language-arts-grade-4/u02-1/d043.md": "47059204d0c430bc"}, "day:english-language-arts-grade-4:44": {"courses/english-language-arts-grade-4/u02-1/d044.md": "4001bf120f008bb0"}} -->
