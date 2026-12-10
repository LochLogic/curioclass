STATUS: FAIL
Line: unit social-and-emotional-learning-grades-k-to-2 04

Read cold: docs/courses/social-and-emotional-learning-grades-k-to-2/s04.md in full, against the frame's unit 4 row and every frame line naming unit 4 (Seams, feelings faces in Models carried, year-end check, social studies lean ssk-rules-why, Leave-out, Equity, Sensitivity), the scope's unit 4 section and course-level checks, days.csv days 31 to 38 (and days 42, 46, 51, 94, 97 and 100 for the return and handoff claims), the six K rows in data/progressions/sel.csv, CASEL codes SA6, SO1, SO3, SO4, SO5 and SO8, SEL APPROACH, the lens, UNIT-PLAN and health APPROACH's disclosure steps. As found the plan was safe and well aligned on days, codes, cases, sensitivity and timing of the full path, but field 4 left out days.csv's retrievals on days 32 to 35, field 5 scored three parts on Application day 36 beyond the frame's end-of-unit evidence (and again on day 37), and the error register cited the frame and progression rows for errors those rows do not state. All three were fixed in s04.md; verdict after fixes PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:45-46 | FIRM | retrieval days drift from days.csv | days.csv retrieves k-sa-name-feelings on day 32 and k-sm-calm-down on days 33 to 35; field 4 listed day 31 only (day 32 and the calm routine appeared only under the leave-out branch). | Added rows: day 32 `k-sa-name-feelings` (new chart-face prompt and repair) and days 33 to 35 `k-sm-calm-down` (the opening routine and repair). Done. |
| s04.md:52 | FIRM | contradicts the layers above | Day 36 was headed "End-of-unit assessment" and items 1 to 3 (SO5, SA6, SO8) were scored on the Application day, the first unaided turn for group 2's steps, while the frame and days.csv place the end-of-unit page in the Check session and mark only the watched caring action on day 36; items 8 to 10 score the same parts on day 37. | Heading now: "observation of item 4; items 1 to 3 are the day's exits, marked seen / not yet to plan day 38 and not scored, since items 8 to 10 score those parts on day 37". Done. |
| s04.md:95-100 | FIRM | claim the source does not support | Error sources read "Unit 4 frame, SO4" and "K progression, SO1" (and so on); neither the frame row nor the progression notes name these errors. | Each source now "From memory, read against the K row <skill id>". Done. |
| s04.md:76 | SOFT | time (short path) | Short path observes 15 pairs at 50 s (12½ minutes) in the Application session, which with the 4-minute opening and 3-minute close leaves 30 seconds to launch both groups' new cases. | State 4 open, 1¾ launch, 11¼ watching at 45 s a pair, 3 close; or take the close to 2½. |
| s04.md:85-86 | SOFT | goal map wording | Goal verbs "model", "rehearse" and "makes" are the teacher's or the day's verbs, not the goal's (gate passes). | Use "thank", "ask" and "thank" from the days.csv goals. |
| s04.md:13-28 | SOFT | missing note | No "before you teach" line (the skill as an adult uses it, one thing to model) as unit 3 carries; APPROACH puts it in the section field, the frame on each unit's teacher page. | Add one line: an adult reading a colleague's face clue and asking before guessing. |
| s04.md:57 | SOFT | item | Item 4's scraped elbow is close to day 31's scraped knee; acceptable, but the case is barely new. | Use a pinched finger in a door or a dropped lunch. |
| s04.md:55 | SOFT | wording | Item 2's meets sample "Do you want a ring?" is unclear for a "ring game". | "Do you want to play the ring game?" |

Counts: 3 FIRM, 5 SOFT.

For the layer above: none
For the layers below: u04-2 (if written) should treat day 36's items 1 to 3 as the day's exits for day 38's groups, not scored parts, and carry the day 32 and days 33 to 35 retrieval openings.

Checked:
- Header, sections and days, kinds, school days 78 to 95, weeks 16 to 19; day list (gate) against days.csv.
- Codes and skills per day; three sub-skills per Understanding day; limits against the K progression notes and casel-5.txt.
- Field 4 `Retrieval only:` against days.csv retrieves; leave-out bridge against frame and scope.
- Field 5: day 37 page one prompt per sub-skill (six), SO3 watched on days 36 and 37 with fresh pictures; look-fors and meets / miss samples on every teacher-judged item; new cases; item 9's three choices.
- Time: day 36 (4 + 2 + 10 + 1 + 3), day 37 (4 + 3 + 9 + 1 + 3), day 38 (4 + 13 + 3).
- Model withdrawn on days 33 and 36; teacher voices hurt or mistaken parts; SA6 on a neutral trait; thanks name an act; no family, culture or own feelings asked; plain feeling words.
- Field 3 returns (days 42, 46, 51) and grade 1 unit 10 handoffs (days 94, 97, 100) against days.csv; ssk-rules-why taught before.
- Disclosure line names health's steps; family note in English and Spanish with leave-out ids; tools, cost, fidelity checklist; sources and logic-model line; unitplan.py check.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s04.md lines 45 and 46: field 4 rows for day 32 (`k-sa-name-feelings`) and days 33 to 35 (`k-sm-calm-down`).
2. s04.md line 52: day 36's items 1 to 3 are the day's exits, not scored end-of-unit parts.
3. s04.md lines 95 to 100: error sources "From memory, read against the K row <id>".
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-k-to-2:4": {"docs/courses/social-and-emotional-learning-grades-k-to-2/s04.md": "dab7a0b3b2fca5f6"}} -->
