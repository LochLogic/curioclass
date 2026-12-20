STATUS: PASS
Line: unit music-grades-9-to-12 06

Cold contributor read of `docs/courses/music-grades-9-to-12/s06.md` (Unit 6: Review and placement, Level 2, days 161 to 166) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, and Level 1 unit plans (`s01.md` to `s05.md`). One FIRM was found and fixed (Field 4 omitted the `days.csv` `retrieves` rows for days 163 to 165 and put four 10-minute stations on day 162 beside the voice warm-up, slightly exceeding 45 minutes). Four minor SOFTs remain.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/music-grades-9-to-12/s06.md:36-38 | FIRM | agreement with days.csv / time | Field 4 listed only day 162's four `retrieves` rows (`mu-g9-invent`, `mu-g9-choose`, `mu-g9-document`, `mu-g9-revise`) and omitted `days.csv` `retrieves` rows on days 163 (`mu-g9-invent`, `mu-g9-read`), 164 (`mu-g9-perform`, `mu-g9-respond`), and 165 (`mu-g9-express`, `mu-g9-perform`); day 162 also set four 10-minute stations beside a voice warm-up and collecting, exceeding 45 minutes. | Added retrieval rows for days 163, 164, and 165 matching `days.csv`, and adjusted day 162 to four 9-minute stations (36 min) plus 5 min voice warm-up and 4 min collect/key check (45 min). |
| docs/courses/music-grades-9-to-12/s06.md:23 | SOFT | models carried | `Carried` lists seven Level 1 models and omits `describe-interpret-judge` (from Level 1 Unit 5). | Include `describe-interpret-judge` in the list of retrieved Level 1 models on next edit. |
| docs/courses/music-grades-9-to-12/s06.md:25-28 | SOFT | field structure | Field 3 (`Where it sits`) has `Builds on:` and `Comes back:` but omits an explicit `Leads to:` label. | Add a `Leads to:` bullet pointing to Unit 7 (days 167 to 202). |
| docs/courses/music-grades-9-to-12/s06.md:48 | SOFT | no-device exemplar | Item 2 offers an unseen Curio Class binary score card for no-device rooms even though Petzold's *Minuet in G* is itself a public domain printed score card (as line 54 notes). | Clarify that no-device rooms may perform Petzold's *Minuet in G* directly from its printed score card or use a Curio Class binary exemplar. |
| docs/courses/music-grades-9-to-12/s06.md:61 | SOFT | timer rule | Goal map day 162 says "Timed rotating partner review stations" without naming station-rotation pacing as the grounded purpose (UNIT-PLAN Rule 14). | Phrase as "Rotating partner review stations (pace cue for station rotation)." |

Counts: 1 FIRM, 4 SOFT.

For the layer above: none.
For the layers below: In section 6.1, day 165's no-device path must use a Curio Class vocal-texture exemplar rather than copying Caroline Shaw's protected *Partita for 8 Voices* score (days.csv note says "from the score card"); ensure the placement checklist notes the connecting prerequisite alongside creating, performing, and responding.

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, and `days.csv` (days 161 to 166, kinds 1/1/3/1, 0 owned ids, placement rules, planning cost `$5/class of 30`, verbatim Day list).
- Making arc: Level 1 review technique in 4 steps; 3 revisited Level 1 works (Mussorgsky, Petzold, Caroline Shaw, living as of December 2026) with rights lines; day 164 showing (45 min: 5+10+22+5+3 = 45) and day 166 check (45 min: 3+5+34+3 = 45); no forced singing alone; paper/no-device path named.
- End-of-unit placement items (4 look-fors, two-level samples, goal map, error register, response allocation, family note in English and Spanish under 150 words).
- Ladder check against Level 1 (`s01.md` to `s05.md`): all eight `mu-g9-*` rows are taught in Level 1 to the depth Unit 6 retrieves.
- House rules: US spelling, no em dashes, "Curio Class" in full, LF line endings, no "grade 10" for the level.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. Updated `docs/courses/music-grades-9-to-12/s06.md` Field 4 table (lines 36 to 41) to include `days.csv` `retrieves` rows for days 163, 164, and 165 and fit day 162's four stations plus warm-up and collect into 45 minutes (5+36+4 = 45).
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

<!-- read-hashes {"unit:music-grades-9-to-12:6": {"docs/courses/music-grades-9-to-12/s06.md": "49d5e6c67276becc"}} -->
