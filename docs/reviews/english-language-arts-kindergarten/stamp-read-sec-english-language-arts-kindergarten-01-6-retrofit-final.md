STATUS: PASS
Line: section english-language-arts-kindergarten 1.6

Read cold: the section plan docs/courses/english-language-arts-kindergarten/u01-6.md in full and the pieces opener, battery-cards, cards-exits-26-30, cards-m-r and portrait-sheet. I read them against s01.md fields 5 to 7, U3 and U6, the days.csv rows for days 26 to 30 (including check_min on days 28 and 29), the items rows (I, B, P1, X26 to X30), the texts gk-u1-03, -04, -08 and the folio C row, and ENGINES.md. Verdict as found: the plan names `writing` for day 26 (Understanding) with a reason, runs d026 to d030 as a writing run with phases, and puts Partners before On your own on days 26 and 27, saying why. This is allowed, and the `Show:` sits in Together before the pairs. Floors are met (On your own 20, 23 and 29 min against 18; foundations Teach and Together 20 to 22 min; Rotation and On your own 28 to 30 min). The battery arithmetic (225 s × 8 + 2 min = 32 min; 7 × 225 s + 105 s = 28 min) and the interview arithmetic (5 × 30 s + 30 s = 3 min per circuit) check out. I found three FIRM faults. The day 26 cycle check left no minutes for its moves, the same fault as on day 20. The day 28 plan block's topic parts differ from days.csv check_min. The battery-cards piece gave a syllable item (puppet, wagon) that contradicts B11 in the unit plan and items.csv (napkin, helmet). All three are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/english-language-arts-kindergarten/u01-6.md:140 | FIRM | one-adult | Day 26 cycle check: ten 45-s turns (7.5 min) plus 2.5 min of dictation is 10 min per group "including moves", so 0 s to move ten children, three times. | Ten 40-second turns (about 7 min), dictation in 2 min, collect and move in the last minute: 9 min 40 s per group. |
| docs/courses/english-language-arts-kindergarten/u01-6.md:173-175 | FIRM | content | Day 28 topic parts ran Interview follow-up 12, Shared reading 10, Class book 7. days.csv check_min for day 28 is "Shared reading 12; Class book page 10; Turn and talk 7". | Re-timed to Shared reading 12, Class book page 10 and Turn and talk 7. Turn and talk: pairs tell each other what their page shows while the teacher hears up to eight missing or longer interview exchanges at 45 s (6 min), so the follow-up purpose is kept. Line 41's pointer now names "the day 28 Turn and talk". |
| courses/english-language-arts-kindergarten/u01-6/battery-cards.md:34, :47 | FIRM | key | The syllable item used puppet and wagon ("pup and pet; wag and on blend to wagon"). s01 B11, u01-6 B11 and items s01-B11 to B11d use napkin (say, count, split) and hel + met → helmet. The card would give a different test and key to the one recorded. | Card: "One picture of a napkin and one of a helmet, shown only after the child has answered ... napkin is said, counted and split; the parts hel and met are blended." Key: "napkin said back, two beats, nap and kin; hel and met blend to helmet. Not yet: counting the separate sounds in napkin (R)." |
| docs/courses/english-language-arts-kindergarten/u01-6.md:159 | SOFT | timing | Day 27 foundations response: two groups at 5 + 3 + 2 = 10 min each, with 0 s to move, then 12 × 45 s = 9 min of dictation. The block has 1 minute spare in all. | Make it "Model four minutes" so each group has a minute to move. |
| courses/english-language-arts-kindergarten/u01-6/cards-m-r.md:22 | SOFT | content | "The two letters begin with a curve and a line" is not true of M. | Drop the clause and keep the M/N and R/P comparison. |
| u01-6.md days 28 to 30 foundations | SOFT | engine | On battery days the teacher is at the battery table for 28 to 32 min, so the engine's daily lowest-readers group does not run. The unit plan sets this. | Listed for the layer above. |
| items.csv s01-X26f | SOFT | other | It is used as the day 26 foundations exit, but check = practice. | Data fix listed. |

Counts: 3 FIRM, 4 SOFT.
Items whose printed task or key changed: none in items.csv. The battery-cards piece was brought to the existing s01-B11 to B11d rows.
Data fixes for the lead: items.csv s01-X26f check practice → exit (SOFT).
For the layer above:
- s01.md field 5 (days 28 to 31 battery in foundations) and ENGINES foundations: the engine's daily teacher group by last exit cannot run on the four battery days or the day 32 checks. ENGINES should name a unit's check window as an exception, or s01 should say how the lowest readers are seen in that week.
- days.csv day 26 note ("next foundations block begins with 10 minutes of response"): as in 1.5, write it as response in the teacher-table groups.
For the layers below: day faults are in days-english-language-arts-kindergarten-01-6.md: d029 (exit giveaway, text misquote, M formation, revision arithmetic), At home over 30 minutes on d028 and d029, and d026 and d028 fixed with the plan.
Checked / not checked:
- Checked: parts, minutes and `Show:` lines plan against day (all five agree after the fix). Battery prompts and keys against s01 and items. Folio C (15 words; pat/mat/pal; I pat my hat). A Toy Can Turn pages 2 to 6 for P1, P27-1, P30-1 and the handle and curve. Interview and battery one-adult arithmetic.
- Not checked: art; the record-sheet piece in 1.1; git history.
The read found 3 FIRM. Fixed and re-checked:
1. u01-6.md day 26 cycle check (and d026): 40-second turns, 2-minute dictation, 1 minute to move.
2. u01-6.md day 28 topic parts (and d028): Shared reading 12, Class book page 10, Turn and talk 7 with the make-up hearings inside.
3. battery-cards.md: syllable item and key now napkin and helmet.
Checks after fixes: clean. dayshape --plans names none of days 26 to 30; unitplan.py check passes u01-6.md; lesson.py check has 0 failures on all u01-6 files.

<!-- read-hashes {"section:english-language-arts-kindergarten:1.6": {"courses/english-language-arts-kindergarten/u01-6/battery-cards.md": "c46c810970345527", "courses/english-language-arts-kindergarten/u01-6/cards-exits-26-30.md": "218eab6652c7c605", "courses/english-language-arts-kindergarten/u01-6/cards-m-r.md": "c467a09a1e1417fc", "courses/english-language-arts-kindergarten/u01-6/opener.md": "194b1bda62eb2f9a", "courses/english-language-arts-kindergarten/u01-6/portrait-sheet.md": "29b0d977e3fc05bc", "docs/courses/english-language-arts-kindergarten/u01-6.md": "9ce10cab2ad75dc2"}} -->
