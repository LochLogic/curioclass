STATUS: PASS
Line: unit dance-grades-3-to-5 12

Read `docs/courses/dance-grades-3-to-5/s12.md` cold against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv` (`da-g5-revise`, `da-g5-stage`, and one hop along `assumes`/`hands_on`), `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and `docs/courses/UNIT-PLAN.md`. The draft matched `days.csv`, time budgets, error mapping, ground-level-only controls, unit 11 fallback, and one-room school recorded second venue, with 4 FIRM issues found and fixed in `s12.md` (missing health's steps reference in sensitive ground, `Carried` withdrawing student-kept `change-log` on day 189 when it is submitted on day 191, Field 8 floor rule and lawn check omitting moving days 183 and 186 and respond day 192, and family note saying "your chosen name" instead of "your child's chosen name"). After fixes and trimming minor prose to stay under the 1,600-word cap, `unitplan.py check` passes with 0 failures on `s12.md`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/dance-grades-3-to-5/s12.md:21 | FIRM | frame agreement | Sensitive ground omits `frame.md`'s requirement that each section carries health's steps (`docs/courses/health/APPROACH.md`) on its teacher page. | Add `Health's steps (docs/courses/health/APPROACH.md).` to Sensitive ground. |
| docs/courses/dance-grades-3-to-5/s12.md:23 | FIRM | self-contradiction | Field 2 `Carried` lists `change-log` as withdrawn on day 189, contradicting day 191 where students submit the kept `change-log`. | Separate teacher step cards (withdrawn day 189, memory 190 to 191) from student-kept `change-log` and staging note (submitted day 191). |
| docs/courses/dance-grades-3-to-5/s12.md:114 | FIRM | safe-use coverage | Floor rule day list omits moving days 183 (log rounds) and 186 (peer suggestions tried in movement), and outdoor lawn check omits respond day 192. | Update floor rule days to `181, 183, 184, 186 to 192` and outdoor lawn check days to `187 to 189, 191, 192`. |
| docs/courses/dance-grades-3-to-5/s12.md:118,120 | FIRM | APPROACH agreement | Family note says "your chosen name" instead of "your child's chosen name" (`APPROACH.md` "Rights"). | Change to "your child's chosen name" in English and "el nombre elegido por su hijo" in Spanish. |
| docs/courses/dance-grades-3-to-5/s12.md:17,126 | SOFT | work link | Brazilian cultural body URL for *frevo* is still "to confirm" (UNESCO link is present). | Confirm Brazilian cultural body URL during sensitivity read before lesson writing. |

Counts: 4 FIRM, 1 SOFT.

For the layer above: none
For the layers below: Confirm the Brazilian cultural body URL for *frevo* before writing section 12.1 and day pages; include health's steps (`docs/courses/health/APPROACH.md`) on the teacher page.

Checked:
- Day list (days 181 to 192) matches `days.csv` word for word; day-kind counts (5/1/3/2/1) match.
- All 4 grade 5 owned standards (`DA:Cr3.1.5a`, `DA:Cr3.1.5b`, `DA:Pr6.1.5a`, `DA:Pr6.1.5b`) and every `frame.md` evidence part are assessed across days 190 and 191 plus kept change log and staging note; error letters A to I map 1-to-1 to single misconceptions.
- Minutes arithmetic fits 40 minutes on day 182 (3+5+10+15+4+3=40), day 190 (3+5+24+5+3=40), day 191 (3+5+24+5+3=40), and day 192 (3+5+25+4+3=40).
- Field 4 retrieval matches `days.csv` day 182 (`da-g4-revise`, `da-g4-stage`) with 10-minute reteach for misses/mixed-grade students.
- Field 8 copies `frame.md` floor rule and standing rules word for word across all moving, check, and respond days; no broken `TOOL-ASKS.md` link.
- Sensitive ground enforces ground-level venues only (no rooftop, balcony, stage edge, or height), soft/paper umbrellas without points or metal ribs, low steps without held squats, fallback Curio Class original study days 181 to 183 if unit 11 left out, one-room school recorded second venue with family yes, and family yes for outside showings/photos/feet-hands recordings.
- House rules: US spelling, no em dashes, "Curio Class" in full, no product/company names, under 1,600 words.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. Line 21: added health's steps (`docs/courses/health/APPROACH.md`) to Sensitive ground.
2. Line 23: separated step cards withdrawn day 189 from student-kept `change-log` and staging note submitted day 191.
3. Line 114: added moving days 183 and 186 to the floor rule list and respond day 192 to the outdoor lawn check.
4. Lines 118 and 120: updated English and Spanish family notes to "your child's chosen name" / "el nombre elegido por su hijo", and trimmed minor wording in Fields 2 and 10 to stay under 1,600 words.
unitplan.py check: 0 failures on s12.md. Result after fixes: PASS.

<!-- read-hashes {"unit:dance-grades-3-to-5:12": {"docs/courses/dance-grades-3-to-5/s12.md": "0bb9981a462fca50"}} -->
