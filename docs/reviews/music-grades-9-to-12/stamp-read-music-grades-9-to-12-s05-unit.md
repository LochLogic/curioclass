STATUS: PASS
Line: unit music-grades-9-to-12 05

Read `docs/courses/music-grades-9-to-12/s05.md` cold with `plan_facts.py` against `frame.md`, `scope-and-sequence.md`, `data/plans/music-grades-9-to-12/days.csv`, `data/progressions/arts.csv`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, `docs/courses/UNIT-PLAN.md`, `data/standards/ncas-performance-standards-words.txt`, and `music-grades-6-to-8` (`s09.md`, `s12.md`). The unit plan matches the layers above on day span (days 117 to 158, 42 days), kinds (9 understanding, 11 fluency, 15 application, 4 check, 3 respond), all eight owned NCAS codes plus four reviewed Unit 3 and 4 codes on days 154 to 158, day 116 readiness check and days 118 to 119 retrieval openers, two mid-unit checks (days 128, 142) and end-of-unit assessments (days 145, 146, 148, 149, 150, 152), recording/no-solo/18+ consent rules, Sowande (*African Suite*, "Joyful Day") and Lecuona (*Malagueña*, 1928 US PD verified), and 45-minute timing. One FIRM was found on the day 152 sitting item (unnamed exemplars using "e.g.") and fixed in `s05.md`; `unitplan.py check` passes with 0 failures.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s05.md:117 | FIRM | no-device-exemplar | Day 152 sitting item (`MU:Re9.1.C.Ia`) lists generic examples (`e.g., short piano/vocal public domain recordings or Curio Class original score cards`) instead of naming concrete legally usable performable exemplars with teacher preparation notes (`frame.md` Devices). | Named two unseen Curio Class original score-card performances (a short binary-form vocal/keyboard piece and a chordal cadence study, each heard twice or performed live in no-device rooms with teacher preparation notes). |
| s05.md:31 | SOFT | alignment | Discipline words bullet lists 5 words (`rehearsal plan`, `repetition`, `variation`, `critique`, `feedback`), omitting `audience` from `frame.md`'s 6-word list. | Add `audience` to the discipline-words bullet when next edited. |
| s05.md:50,56 | SOFT | pacing | Day 118 holds both the 10-minute day 116 readiness reteach (when needed) and the 10-minute Unit 4 retrieval opener, leaving 25 minutes for comparing two performances against criteria (matches `days.csv`, tight but workable). | Note the 20-minute opener split explicitly in Section 5.1's day 118 plan. |
| s05.md:191 | SOFT | sources | Sowande links (`archive.org`, `classicalarchives.com`) are site homepages pending browser check. | Replace with direct work/archive URLs during the browser check noted in field 10. |

Counts: 1 FIRM, 3 SOFT.

For the layer above: none.
For the layers below: Section 5.1 should resolve the direct archive URL for Fela Sowande's *African Suite* ("Joyful Day") and write teacher preparation notes for the two day 152 Curio Class score-card performances.

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, `days.csv`, `arts.csv` (`mu-g9-perform`, `mu-g9-respond`), and `ncas-performance-standards-words.txt` (all 8 owned codes + 4 reviewed codes on days 154 to 158, days 117 to 158, kinds, critique day 144, revision days 145 to 146, day 116 readiness check, days 118 to 119 retrieval openers, day list verbatim).
- Grade 8 seam (`music-grades-6-to-8/s09.md`, `s12.md`): `mu-g8-perform` (day 190) and `mu-g8-respond` (day 192) are taught to the depth Unit 5's readiness check leans on.
- Making arc: three-step group rehearsal technique (sight-singing own/classmates' scores, balance/blend, run-mark-fix-run loop), works studied (Sowande, Lecuona 1928 US PD with non-US life+70 note, class final versions, Curio Class originals), step cards withdrawn before checks, concert showing day 148 (holds only the showing, no solo required, recording consent and 18+ rule), 45-minute arithmetic (days 129, 143, 148, 152, 153).
- House rules: US spelling, no em dashes, "Curio Class" in full, LF line endings, no "grade 9" for Level 1.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. `docs/courses/music-grades-9-to-12/s05.md` line 117: named two unseen Curio Class original score-card performances (a short binary-form vocal/keyboard piece and a chordal cadence study, with teacher preparation notes for no-device live performance) as the day 152 sitting exemplars.

unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

<!-- read-hashes {"unit:music-grades-9-to-12:5": {"docs/courses/music-grades-9-to-12/s05.md": "5fc18e9d5ec50cd5"}} -->
