STATUS: FAIL
Line: unit physical-education-grades-3-to-5 22

I read the full unit 22 plan with its rendered facts against the frame, scope and sequence, eight day rows, named indicators, progression handoffs and PE planning requirements. As found, the day list was accurate, but the starter lacked a teachable routine, safe station instructions, assessment items and a response plan. The authored plan now passes the mechanical check. Its rendered facts still give a teacher conflicting instructions, including a readiness check that the frame explicitly rules out.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s22.md:69 (as found) | FIRM | Safety and access | The day notes require mats and height-matched ropes, but the plan never says how to run simultaneous stations, what replaces each floor skill on a hard floor, or what to record for an injured child. The safety source field is empty. | Separate rope and mat spaces, supervise floor work, replace rolls with standing turns and hands-down shifts with standing weight shifts, record adaptations, follow the child's movement restrictions, and name the mat guidance to check. |
| s22.md:19, 48, 111, 131 (final rendered view) | FIRM | Incorrect generated facts | The rendered fields say the frame names no model, rope was last used on day 72 and needs readiness, no supplies are named, and the five S1 codes are absent from days.csv. Frame line 268 lists cue-words for unit 22. Scope lines 74 to 75 and 294 to 300 place rope practice on day 149. Every unit 22 day note names supplies and the teaching/check day notes cite the motor codes. The rendered standards lines 13 to 14 also present whole standards where this unit reviews only a part. | Have the facts producer carry cue-words, show grade 4 day 149 and retrieval day 215, read the equipment and reviewed codes from the notes, and label the S2 and S3 evidence as samples. Regenerate the facts and reread the rendered unit. This remains open. |
| s22.md:10 (as found) | FIRM | Skill progression and handoff | No teacher demonstration, skill cues, first supervised attempt, withdrawal day or baseline guide was written. The plan lacked an instructional bridge from the earlier skills into the combined routine. | Teach the eight-part routine, watch a first link and the first complete try on their assigned days, use the symbol card with a partner, withdraw it before the check, and identify the later use and grade 6 handoff. |
| s22.md:31 (as found) | FIRM | Retrieval | The starter tells the writer that rope needs readiness and gives no retrieval prompt. It omits the day 217 movement-idea retrieval. | Use a day 215 instant activity for rope, chains, weight shift, sequences and dance elements. Retrieve g4-dance-ideas on day 217 and give a repair for each miss. |
| s22.md:46 (as found) | FIRM | End-of-unit assessment | The check description names three tasks but contains no items, keys, look-fors or samples. It cannot produce comparable day 216 and 221 marks. | Write the repeated performance, a fresh two-part movement demonstration, and an observed station handover. Give each a prompt, criteria, meeting and missing examples, access path and section 22.1 ownership. |
| s22.md:51 (as found) | FIRM | Daily evidence | The required goal map and six teaching-day exits are missing. There is no task to observe on the last practice day. | Map days 215 to 220 to their goal verbs and practice, then supply one exit per day with look-fors and two examples, including the named-group full performance on day 220. |
| s22.md:57 (as found) | FIRM | Marks, time and response | The error register and response allocation are blank. The plan gives no way for one teacher to watch 30 children, make the marks or assign the day 222 groups. | Time the check in pairs, budget marking separately, and use the missed cue to assign a six-part repair, the rebuilt eight-part routine or the unison extension. |
| s22.md:1 (as found) | FIRM | Unit identification | The title repeats the number in place of the frame's unit name, and the header gives 110 to 124 as school days without identifying these as within-year numbers. The ledger uses 430 to 444. | Use “Routines” and label both the band and grade 5 school-day ranges. |
| s22.md:73 (as found) | FIRM | Family note | Neither required language has a note. Field 9 fails the PE check and supplies no home activity. | Provide the same short, equipment-free active break in English and Spanish. |

Counts: 9 FIRM, 0 SOFT.

For the layer above: Correct the generated facts as specified in the second finding. Keep the existing day 215 retrieval and the existing day rows. In frame.md:304, replace “before the year-end check so the check can sample it” with “before the year-end check so the day 221 record can be carried unscored,” matching frame.md:327 and scope-and-sequence.md:441.

For the layers below: none.

Checked:

- Compared all six day-list cells on all eight days directly with days.csv. All matched verbatim. Checked section 22.1, kinds, assessment flags, grade 5 weeks, short path and year-end carry.
- Traced g5-gym-dance-sequence to its five inputs and g6-dance-sequences, and checked the day 217 retrieval, art/PE boundary, five S1 uses, S2 review and S3 conduct sample against the named indicator rows.
- Compared the day 221 ledger goal, “skill task, the routine performed twice, against the first full try,” with the frame's “the routine performed twice, against the child's first full try.” The skill check keeps the student's own routine, with the same cues and a fresh observation setting.
- Checked all three assessment items and all six exits for their ask, prior teaching, response mode, look-fors and samples. Checked direct supervision, rope clearance, hard floors, wet weather, heat, partner conduct, privacy, medical restrictions, room-with-nothing and one-child options. Water activities sit in unit 23.
- Check budget: 15 pairs × 80 seconds = 20 minutes of the 22-minute focus. Setup and cleanup 4, instant movement 3, warm-up 3, focus 22, cool-down 2 and closure 1 total 35. Thirty short answers at 10 seconds each require 5 minutes of teacher marking after class. Day 222 supplies a separate response block.
- As found, unitplan.py check reported TODO lines, a missing Spanish note and a missing goal map for s22.md. After edits it printed “PASS docs/courses/physical-education-grades-3-to-5/s22.md”. It printed no u22 section-file lines.

Not checked: section plans, days, items.

The read found 9 FIRM. Fixed in the unit plan and re-checked:

1. Fields 8 and 10 supply station controls, substitutions, recording rules and the safety source.
2. Fields 2 and 3 give the modeled skill arc, baseline, card withdrawal and handoffs.
3. Field 4 places the prompts and repairs on days 215 and 217.
4. Field 5 gives the three teacher-judged items, accommodations and examples.
5. Field 5 and U3 give the six goal-map rows and teaching-day evidence.
6. Fields 6 and 7 connect errors to marks, timing and day 222 repairs.
7. The title and header identify the unit and both school-day ranges.
8. Field 9 gives the home activity in both languages.

unitplan.py check: 0 failures on s22.md. Result after fixes: FAIL. One FIRM remains in the generated facts.

<!-- read-hashes {"unit:physical-education-grades-3-to-5:22": {"docs/courses/physical-education-grades-3-to-5/s22.md": "81c6f0f03d21bc2b"}} -->
