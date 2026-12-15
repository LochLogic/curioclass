STATUS: PASS
Line: unit media-arts-grades-3-to-5 7

Cold contributor read of `docs/courses/media-arts-grades-3-to-5/s07.md` (Unit 7: Balance and contrast, days 99 to 112) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv` (`ma-g4-make`, `ma-g4-judge`, and assumed/handed-on rows), `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and live source checks for both studied works. As found, the plan had 3 FIRM faults (an incomplete Meets look-fors sample for the `MA:Re9.1.4` talk item that omitted the piece's purpose, incomplete day lists on three safe-use rules in Field 8, and imprecise carried/withdrawn day spans for `revision-log` and `critique-protocol` in Field 2) and 3 SOFT notes. All 3 FIRM faults were fixed in `s07.md`, re-read, and verified against `unitplan.py check`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/media-arts-grades-3-to-5/s07.md:22` | FIRM | contradiction | `Carried` said `revision-log` is withdrawn on day 107 (when days 107 and 108 are when students log refinements on it) and `critique-protocol` is used from memory on days 109 to 110 (day 109 does not test `MA:Re9.1.4`). | Clarified that the `revision-log` model is withdrawn day 107 while the blank log is filled from memory 107 to 108 (confirmed 109), and `critique-protocol` is withdrawn and used from memory day 110 (fixed). |
| `docs/courses/media-arts-grades-3-to-5/s07.md:69` | FIRM | wrong key | The `Meets look-fors` sample for the day 110 `MA:Re9.1.4` talk item named the classroom-viewing setting but omitted the piece's purpose, committing the unit's own Error H. | Added the piece's calm-mood purpose beside the classroom-viewing setting in the `Meets look-fors` sample (fixed). |
| `docs/courses/media-arts-grades-3-to-5/s07.md:111` | FIRM | safety | Safe-use day lists omitted days where risks are in students' hands: pencils away from faces omitted days 99 to 103 and 110 (writing and pencil-shading days); flashlights omitted day 106 (Making 2); non-toxic/hand-washing omitted days 99, 101, 103, 104, 109, 110. | Updated day lists to `99 to 112` for pencils/sticks away from faces and non-toxic supplies, `105 to 108, 111` for flashlights, and `100, 102, 104 to 109, 111, 112` for hand-washing after glue, ink, and found objects (fixed). |
| `docs/courses/media-arts-grades-3-to-5/s07.md:16` | SOFT | setting | Graciela Iturbide's *Nuestra Señora de las Iguanas* states maker, place, date, and subject, but does not explicitly name the photograph's purpose (documentary portrait series in Juchitán). | Name the documentary portrait purpose on day 101's work card when section 7.1 is written. |
| `docs/courses/media-arts-grades-3-to-5/s07.md:26` | SOFT | style | `Builds on` cites the internal filename `s06.md` in prose alongside Unit 5 and Unit 6 carried models. | Use plain prose ("Unit 6") rather than a filename if edited later. |
| `docs/courses/media-arts-grades-3-to-5/s07.md:71` | SOFT | timing wording | Day 110 prose says `= 18 while waiting students self-check 5 ... clean-up 3, slack 10`, which reads like 35 minutes rather than the `4 + 18 + 5 + 3 + 10 = 40` budget in `days.csv` and Field 7. | Keep the 5-minute self-check budgeted explicitly alongside the 18-minute table window when writing section 7.1. |

Counts: 3 FIRM, 3 SOFT.

For the layer above: none.
For the layers below: Section 7.1 should state the documentary portrait purpose of Iturbide's *Nuestra Señora de las Iguanas* on day 101's work card and preserve the `4 + 18 + 5 + 3 + 10` (40-minute) structure on day 110.

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, and `data/standards/ncas-performance-standards-words.txt` (day span 99 to 112, 4 owned codes, retrieval days 100 and 105, showing day 112, check days 109 and 110, respond day 111, exact day list).
- Making arc, step-card withdrawal before the check, all 4 assessment items and error letters A to H, scoring guide look-fors, samples at two levels, Goal map (all 11 teaching days), and time budgets for 30 students in 40 minutes.
- Live source spot-checks: Ansel Adams *The Tetons and the Snake River* (NARA `519904`, 1942, NPS mural project, PD-USGov; Grand Teton NPS 24 associated tribes including Eastern Shoshone and Shoshone-Bannock) and Graciela Iturbide *Nuestra Señora de las Iguanas* (Getty `109AAT` / `2007.65.35`, 1979 negative, In Copyright; living as of December 2026, SFMOMA *Between Two Worlds* July 11 to November 29, 2026).
- Safe-use rules verbatim from `frame.md` with complete day coverage, English and Spanish family notes with 18+ rule and leave-out ids, US spelling, UTF-8 LF, no em dashes, and "Curio Class" in full.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. `docs/courses/media-arts-grades-3-to-5/s07.md:22`: clarified `revision-log` model withdrawal (day 107) vs. blank log filled from memory (days 107 to 108, confirmed 109) and `critique-protocol` from memory on day 110.
2. `docs/courses/media-arts-grades-3-to-5/s07.md:69`: added the piece's calm-mood purpose to the `Meets look-fors` talk-item sample.
3. `docs/courses/media-arts-grades-3-to-5/s07.md:111`: completed safe-use day lists for pencils/sticks away from faces (`99 to 112`), flashlights (`105 to 108, 111`), non-toxic supplies (`99 to 112`), and hand-washing (`100, 102, 104 to 109, 111, 112`).

unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.

<!-- read-hashes {"unit:media-arts-grades-3-to-5:7": {"docs/courses/media-arts-grades-3-to-5/s07.md": "51c59f760399dcf1"}} -->
