STATUS: FAIL  
Line: section physical-education-grades-3-to-5 2.1

I read the complete section plan for days 12 to 22 against the unit plan, course rules, progression, applicable ledger entries and all eleven days.csv rows. No section pieces exist in this checkout. The full sequence preserves the seven assessment items, separate performance marks and private baseline comparison. Two FIRM findings remain. The 64-session path removes the guided introduction to the stepping-receiver task, and day 22 lacks the respond engine's check of every child's sort before group work.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u02-1.md:194 | FIRM | safety | The 64-session path drops day 18, including its demonstration, rehearsal and teacher check of stopping before signaling readiness. Day 19 puts that exchange directly into a changing-target game. Its Together part checks only rolling. The first use of the new receiving sequence is consequently inside the game, contrary to frame.md:71-78 and DEFAULTS.md:9. | Keep the ten-minute fold-in. Use one minute for the roll check, three for wall feedback, three for roll and catch cards, one for the teacher's step, stop and ready demonstration and a whole-class `Show: try it on the signal`, then two for the game. Scan for continuing movement, model the pause and recheck before releasing balls. |
| u02-1.md:224-225 | FIRM | engine | Day 22 asks children to choose a retry cue and then assigns groups. Nothing requires every child to show the selection or tells the teacher how to check and correct it. ENGINES.md:53,108 places I2 in the respond sort. The nine-minute independent retry meets I3 but cannot supply the missing earlier check. | Within Return and sort, display the four task symbols without names or marks. Add `Show: cards.` Each child privately indicates the matching task on the folded return. Scan all six groups, correct mismatches against the teacher's record and recheck before release. Reserve six ten-second scans within the three-minute pace build, leaving two minutes for movement and assignment. |
| u02-1.md:99,146 | SOFT | timing | The one-lane instruction allows 20 seconds per pair but does not clearly confine that allowance to the final exchange. Fifteen pairs × 20 seconds = 300 seconds, which fits the final five minutes exactly but exceeds each earlier four-minute round by 60 seconds if applied throughout. | Say explicitly that the 20-second allowance applies to the final exchange. For the earlier rounds, specify which pairs use the lane and which rehearse with picture feedback. Rotate the live assignments so every pair gets both wall and hoop work before the final feeds. |
| u02-1.md:180 | SOFT | timing | E18 uses all 240 seconds: 6 × (5 × 5 seconds + 10 seconds) + 30 seconds. Watchers three through five each have just one intervening five-second turn between observing and becoming the thrower. The instruction to sketch immediately leaves their drawing and equipment transition unclear. | Let watchers three through five make a quick identifying mark, take their own throws and finish the sketch immediately after their turn. Keep their paper at the waiting spot and retain the final 30 seconds for unfinished sketches. |
| u02-1.md:190 | SOFT | handoff | Day 19 tells children to choose a not yet cue, then a partly cue. A child with all observed cues met, or only open cells remaining, has no stated choice for the circuit. | For all met, select one previously met cue to maintain at a different safe distance. For open cells, assign a familiar cue for teacher observation and leave the earlier cell open. |
| u02-1.md:15,95 | SOFT | safety | The small-room alternative specifies controlled sends and clear paths but gives no explicit perimeter buffer for the paper wall target and collection route. | Mark a clear perimeter buffer of at least one meter in an alternative activity room. Keep waiting spots and movement inside the safe area, inspect the target wall for projections and use the shadow option if clearance cannot be maintained. |

Counts: 2 FIRM, 4 SOFT

Data fixes for the lead: none. The two FIRM fixes belong in the section plan.

For the layer above: none. The unit's shorter-path allocation permits the missing rehearsal within its existing ten minutes. The respond engine's written I2 requirement is explicit in ENGINES.md even though the current engine CSV leaves `show_in` blank for Respond.

For the layers below: none. No day files were submitted for this section read.

Checked / not checked:

- Read u02-1.md and s02.md in full, DEFAULTS.md, the specified course rules and engine requirements, relevant progression and standards entries, all section ledger entries and all columns of days.csv for days 12 to 22.
- Verified all eleven daily totals at 35 minutes. The eight teaching days provide 15 to 19 minutes of qualifying individual or partner practice. Day 22 provides nine independent minutes.
- Checked the principal one-adult rotations. Day 12 baseline uses 6 × (5 × 18 + 30) seconds = 12 minutes, leaving two minutes for retries. Day 20 uses 5 × (120 + 90 + 30) seconds = 20 minutes. Day 21 uses 6 × (40 + 5 × 20 + 40) seconds = 18 minutes, with four additional minutes for Sky.
- Checked the assessment criteria against unit field 5, including the requirement that successful catches represent both heights, separate marks for throwing form and accuracy, and credit for an accurately observed departure from the expected throw pattern.
- Both requested dayshape reports ran. Neither identified section 2.1 or its days. The 16 reported plan findings concern other sections. `frame.py check physical-education-grades-3-to-5` returned zero failures.
- The filtered `lesson.py check` stopped with `FileNotFoundError: No usable temporary directory found` in the read-only sandbox. No section-specific FAIL appeared before termination.
- The section folder is absent. The course data directory contains days.csv and ledger.csv only. There were no separate pieces, item keys, wrong answers, parts, materials, hand-back rows or rendered pictures to inspect.
- Checked equipment, spacing and alternative-room guidance against the [Nova Scotia Physical Education Safety Guidelines](https://curriculum.novascotia.ca/sites/default/files/documents/resource-files/Physical%20Education%20Safety%20Guidelines%20%282021%29%20EN.pdf) and [SPHEReS indoor facilities guidance](https://myspheres.ca/en/fundamental-reading/indoor-facilities/). The latter specifically recommends a one-meter perimeter safety zone in alternative activity rooms. The [Alberta Education target activity](https://education.alberta.ca/media/3402228/physicaleducationonline/Edmonton2001/pdf/playday/hit_the_target.pdf) also supports supervised retrieval and opposite-foot stepping.
- The plan identifies its low-roll and underhand teaching cues and example errors as drawn from memory. Its activity timings remain original, untested estimates. No classroom trial, individualized adapted PE assessment or separate final flying-object safety read was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:physical-education-grades-3-to-5:2.1": {"docs/courses/physical-education-grades-3-to-5/u02-1.md": "e0ea998a6c31fd89"}} -->
