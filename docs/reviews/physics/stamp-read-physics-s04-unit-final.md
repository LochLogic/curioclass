STATUS: PASS
Line: unit physics 04 (trusted final read)

Read docs/courses/physics/s04.md in full. I checked it against the frame's unit 4 row, its seam and model lines and course-level check 1, the scope's unit 4 section and the coverage, costs and shorter-path lines that name it, days.csv days 46 to 64, and the progression rows phys-energy-motion-position and phys-field-energy-interactions plus their assumed rows (s8-kinetic-energy-graphs, s8-potential-energy, s8-fields, chem-energy-accounting). The plan agrees with the layers above on the day span, sections, kinds, codes, assessed days, the day 46 readiness and day 48 reteach, the retrievals and the cost. The storyline is coherent: the anchor is answered by day 59, and models are revised on days 51, 53 to 54, 56 and 58. Every energy balance in the readiness, retrieval, exit, day 60 record and both transfer cases adds up, and the physics is correct. Two FIRMs were found and fixed: the day 60 feedback could not run in its minutes, and the day 55 magnet controls were missing the frame's hands-out-of-travel-path control.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/physics/s04.md:90 | FIRM | minutes | Day 60 gives "ten for teacher written component feedback" on 30 fresh explanations: 10 min / 30 = 20 seconds each, which is not enough to read and write feedback. The scored earlier product depends on that feedback. | Fixed: in those ten minutes, partners mark each draft against the printed five-part checklist while the teacher writes on the drafts whose day 59 feedback flagged a gap (arithmetic stated in the line). |
| docs/courses/physics/s04.md:176 | FIRM | safety vs frame | Day 55 controls left out the frame's "keep hands out of the travel path" and its "stops that contain travel and keep the magnets apart" (also in the days.csv safety cell). | Fixed: "teacher-only mounting on guided carts with stops that contain travel and keep the magnets apart; hands out of the travel path; ...". |
| docs/courses/physics/s04.md:174 | SOFT | minutes | "Run one supervised group at a time" for day 49 with six groups gives no turn length. About 34 working minutes / 6 = about 5.5 minutes a turn for repeated runs. | Name the turn length, or let all six groups run the floor carts at once. |
| docs/courses/physics/s04.md:38 | SOFT | item | Readiness item 1 asks students to "describe the change" from only two points. That is thin evidence of a nonlinear graph. | Add a third point (for example 90 J at 6 m/s). |
| docs/courses/physics/s04.md:127 | SOFT | exits | Section 4.3 has no written exit. It "closes through" the assessment and day 62's fresh explanation, whose case is not given. | Name day 62's fresh short case. |
| docs/courses/physics/s04.md:29 | SOFT | wording | "No day 46 Tomorrow line was provided" is process noise in teacher copy. | Delete the sentence. |
| docs/courses/physics/s04.md:11-25 | SOFT | literacy | The frame's also-met RST.11-12.3 (track and magnet investigations) is never named. | Name it with days 49 and 55. |
| docs/courses/physics/s04.md:20-21 | SOFT | layout | The "Three dimensions" lead-in has an empty block under it. | Fill it or drop the lead-in. |

Counts: 2 FIRM, 6 SOFT.

For the layer above: none
For the layers below: Section plans should write day 62's fresh case and the five-part peer checklist for day 60. If days 59 and 60 are folded, keep the written feedback step that runs in the minutes.

Checked:
- Days 47 to 62, sections 4.1/4.2/4.3, kind counts and codes per day against days.csv; readiness on day 46 and reteach on day 48 (frame seams, scope inventory).
- Day 48 minutes (20 + 30), day 60 (15 + 15 + 10 + 10), day 61 (23 + 22 + 5), day 62 (5 + 15 + 20 + 10); assessment points 20 + 20 + 4 = 44, with 40/44 = 91 percent on the new case.
- Arithmetic: KE readiness (m = 5 kg); 36 = 18 + 7 + 2 + 3 + 6; 12 = 5 + 5 + 2; 24 = 15 + 9; 11 = 3 + 6 + 2; retrievals 14 - 6 and 21 - 13.
- Physics: force directions for attraction and repulsion, a clamp does no work, particle-scale thermal energy, radiation as field energy, the bond-energy caution.
- Safety (carts, springs, magnets, eye protection, cleanup minutes) against the frame and days.csv; cost $120.90 / $13.75 against the scope.
- Sources: OpenStax University Physics license confirmed CC BY-NC-SA on the page; EIA public domain.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s04.md:90, the day 60 feedback block now runs in its ten minutes (peer checklist plus teacher feedback on flagged drafts).
2. s04.md:176, day 55 now carries the frame's containment, magnets-apart and hands-out-of-travel-path controls.
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

<!-- read-hashes {"unit:physics:4": {"docs/courses/physics/s04.md": "3d68d292467883e1"}} -->
