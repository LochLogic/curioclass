STATUS: FAIL
Line: unit physical-education-grades-3-to-5 22

I read the full merged Routines plan with its generated facts against the frame, scope and sequence, day ledger, progression handoffs and seven named standards. The written plan places the eight days, baseline, retrievals and assessment correctly. As found, the closure instructions, conduct handover and 25-minute assessment had practical faults. All three are fixed. Four factual contradictions remain in the generated view, so the unit still fails its contributor read. Locations labeled “rendered” are line numbers in the output of plan_facts.py.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s22.md:94 | FIRM | Mat supervision | The direction to give everyone the same task in personal space put day 220's full routine, including a hands-down shift, outside the teacher's watched group. Field 8 requires a secured mat and direct supervision. | Keep the named group's full performance. Give other movers the upright or seated version with empty-hand rope turns. Fixed in U3. |
| s22.md:70 | FIRM | Short-period check | Each visit allowed 30 seconds to demonstrate two phrases and hear up to ten private oral answers. At three seconds per child, the answers alone use all 30 seconds. The 15-minute rotation also had no margin if the practiced circuits took the full-period allowance of 25 seconds each. | Put the knowledge example at the lane entrance, take answers during the visit and reserve 17 minutes for the check. Fifteen paired turns of 60 seconds leave two minutes for direct demonstrations, oral responses and longer turns. Fixed in field 7. |
| s22.md:33 | FIRM | Conduct evidence | Entry was scored against waiting for the preceding mover to clear the mat. The first mover had no predecessor, and a later mover could arrive after the preceding child had already finished at the rope and left the mat clear. Entering immediately could earn the same mark as waiting safely. | Before each child's first run, have a new partner hold a finish on the mat or standing mark and step out. Observe the child's independent entry and encouragement once. Fixed in fields 5 and 7. |
| s22.md:48 (rendered) | FIRM | Retrieval | The generated table gives grade 3 day 72 as the last use of g3-rope and calls for readiness. Grade 4 day 149 names g3-rope in retrieves, and unit 22 opens with retrieval on day 215. | Include earlier retrieves when computing last use. Display grade 4, day 149, and retrieval for day 215. |
| s22.md:19 (rendered) | FIRM | Carried model | The generated field says the frame names no model. The frame's Models carried table names unit 22 under cue-words, and the unit's progression row names it in model_in and model_out. | Render cue-words for unit 22 from those records. |
| s22.md:113 (rendered) | FIRM | Equipment | The generated field reports no tools or supplies named, although the unit's eight day notes specify mats, height-matched ropes and a music track or drum. | Distinguish the empty instrument list from the supplies in the notes. Display the mats, ropes and beat source. |
| s22.md:133 (rendered) | FIRM | Standards ownership | The generated source note says days.csv does not cite the five S1 indicators. Days 215 through 221 name all five in their notes, exactly where the scope puts indicators used in new settings. | Display S1.5.1, S1.5.2, S1.5.4, S1.5.5 and S1.5.6 as used in new settings, with their owners in grades 3 and 4. |
| s22.md:101 | SOFT | Day 218 exit | A held ending gives evidence for only one boundary of the partner-readable run-through. Both boundaries are practiced. | Ask the watched child to run the card once while the partner follows it. Look for both held shapes. |
| s22.md:102 | SOFT | Day 219 exit | A smooth repaired link alone gives the watcher little evidence of what changed, although the partner comparison happens in practice. | Ask for a demonstration of the link before and after the repair. |

Counts: 7 FIRM, 2 SOFT.

For the layer above: Keep the frame, scope, progression and day rows as written. Correct the shared facts rendering to use the grade 4 retrieval on day 149, show cue-words from the frame, and read the equipment and carried S1 codes from the day notes. These four generated statements persist after the unit edits.

For the layers below: none.

Checked:

- All eight printed day rows match days.csv word for word across day, school day, kind, goal, codes and note. Section 22.1 owns all three items. Day 216 supplies the baseline, day 221 the check and day 222 the response. The year-end check carries the record unscored.
- The five prerequisite skills and the grade 6 dance handoff match the progression. Day 217 retrieves movement ideas. The model, teacher-watched first tries, card withdrawal, shorter paths and dance-course handoff were checked against the frame and scope.
- All six teaching exits and all three check items have look-fors and contrasting samples. The full-period rotation uses 21 of 22 focus minutes. The revised short-period rotation uses 15 of 17. The teacher can score a spoken, signed, drawn or written knowledge answer separately from the motor skill.
- Checked the subject fields, including safe mat and rope spacing, partner contact, the standing and rope-free versions, wet weather, water breaks, medical guidance, prescribed rest, privacy, family activity in both languages and the named safety source to check. There is no named cultural dance or in-water task.
- unitplan.py printed PASS docs/courses/physical-education-grades-3-to-5/s22.md before and after the fixes. It printed no u22 section-file lines.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:

1. U3 limits mat and rope use to the supervised group and keeps everyone else moving safely in personal space.
2. Field 7 fits both routine performances, handovers and an individual knowledge answer into the 25-minute period.
3. Fields 5 and 7 give every mover an occupied mat or standing mark at the observed handover.

unitplan.py check: 0 failures on s22.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:physical-education-grades-3-to-5:22": {"docs/courses/physical-education-grades-3-to-5/s22.md": "afea22bbf0d28251"}} -->
