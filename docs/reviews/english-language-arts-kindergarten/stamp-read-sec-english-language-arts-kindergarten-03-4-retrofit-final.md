STATUS: PASS
Line: section english-language-arts-kindergarten 3.4

Read docs/courses/english-language-arts-kindergarten/u03-4.md in full and its pieces (opener, feedback-slips, source-cards-c2, cards-exits-95-96) against s03.md field 5 (R1, C2 cards, T2, P1, P4c, P5, cycle 14), U3 and U6, days.csv rows 95 to 99, items.csv rows, and texts 04, 05a, 06 and cr3. Day 95 (`text`) and day 96 (`writing`, one day) keep the engine order with `Show: boards` and real moves; R1 days 97 to 99 keep the check shape: two groups of five in 20 minutes, 5 x 45 s + 5 x 45 s = 7.5 min plus inspection per ten-minute group, ten children a day, all thirty by day 99, as the unit plan sets. The C2 cards match s03 word for word. Day 96's 30 dictations at 45 s = 22.5 min fit its 26 minutes with the E95 group seated nearest. No FIRM in the plan or pieces.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-4.md Day 95, 96 `30 min. Rotation` | SOFT | one-adult | Day 95: cycle 14 30 x 34 s = 17 + 1 + 3 + P4c 9 = 30 min of turns; day 96: repair 10 + P4c 9 + P1 10 = 29. | Clarifying sentence applied; density to the unit plan. |
| u03-4.md field 3, "R1 materials" | SOFT | other | "These exact cards need a text register row before use." is a writer's note; the cards are invented practice cards (needs_text no under DEFAULTS), and no gk-u3 C2 row exists in ela-texts.csv. | Optional: drop the sentence, or the lead adds a register row. |
| u03-4.md Day 97 to 99 `Check: R1` | SOFT | one-adult | "Others draw familiar details" for 20 minutes beside a 10-minute revise; long for K but named. | None needed. |

Counts: 0 FIRM, 3 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: optional, a data/plans/ela-texts.csv row for the C2 cards if the lead keeps the plan's sentence.
For the layer above:
- s03.md U3 day 96 row ("A bird rests in tree branches / The branches hold its nest") differs from items.csv s03-X96a/b (sloth card). Align U3.
- Rotation density on day 95 (cycle check plus P4c fills all 30 minutes).
For the layers below: d099 At home used a boy on a rope swing for the animal-needs piece (fixed; see days report).
Checked / not checked:
- Checked: block order and minutes, R1 arithmetic, T2 finish on 04 (builder, wood, "it" = wood), C2 text, field 4 letters, keys E95 (05a p.6) and E96.
- Not checked: art.
The read found 0 FIRM. Fixed and re-checked:
1. (SOFT, applied) rotation sentence clarified on days 95 and 96.
Checks after fixes: clean (dayshape --plans names no 3.4 day; lesson.py: no FAIL; NOTEs on d097 to d099 are information).

<!-- read-hashes {"section:english-language-arts-kindergarten:3.4": {"courses/english-language-arts-kindergarten/u03-4/cards-exits-95-96.md": "9316a6e0a1517d36", "courses/english-language-arts-kindergarten/u03-4/feedback-slips.md": "59e0fee5fee0230d", "courses/english-language-arts-kindergarten/u03-4/opener.md": "c50ca2119e1169b4", "courses/english-language-arts-kindergarten/u03-4/source-cards-c2.md": "de226a0bea41acc7", "docs/courses/english-language-arts-kindergarten/u03-4.md": "ad33de3d32063050"}} -->
