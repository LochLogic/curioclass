STATUS: PASS
Line: unit health-grades-3-to-5 20

I did the lead read of Unit 20, "Signs and helpers" (sensitive, removable). I read s20.md in full with its generated facts and checked it against frame row 327 and the sensitive-unit lines, the scope's unit 20 section and its leave-out and shorter-path rules, days.csv days 82 to 88, and the progression rows g5-v-body-safety, g4-v-body-safety and g6-v-unwanted-touch-and-help. I also read APPROACH.md, the lens and UNIT-PLAN.md, and grepped the named codes. I opened the latest contributor read first. Five of its six FIRMs are fixed in the current text: the leave-out and disclosure procedures, the skill instruction, the retrieval, the items and exit, and the time and response. The sixth is the generated standards block (facts view lines 17 and 18), which says Unit 20 owns and assesses both codes. That fault is in scripts/unit_skeleton.py, not in the unit plan, so it is a generator note. The written plan correctly says both codes are practiced only and owned in units 12 and 3. I found no FIRM in s20.md. The verdict as found is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| facts view lines 17 and 18 (scripts/unit_skeleton.py) | generator note | Indicator ownership | The rendered block reads "owned and assessed in this unit on its unmarked days" for ~NHES.S4.5.4 and ~NHES.S3.5.1. The frame, the days.csv day 85 note and s20.md:38 all say the unit owns none. | In the generator, read the frame's owners for practice-only (~) codes. Render "practiced here, owned in grade 4 unit 12" for S4.5.4 and "practiced here, owned in grade 3 unit 3" for S3.5.1. |
| s20.md:30 to 34 | SOFT | Language support | The plan gives one model telling line but does not name six to ten health words or give a sentence frame for each help step, as frame lines 110 to 112 ask. APPROACH puts this in section field 9. | In the section plan, list the words (unwanted touch, boundary, trusted adult, tell, secret, hotline, blame, help) and give one frame per help step. |
| s20.md:88 | SOFT | Error letter | The exit's miss ("keep it quiet because teammates keep promises") is filed as C, whose text is about the surprise card. | File it under C only if C reads "misses the part that calls for help", or add a letter. |
| s20.md:74 to 75 | SOFT | Code column | Item 2 (spotting the secret picture request) applies fact 1 about telling an adult, but it is coded to S4.5.4 only. | Code it "NHES.S3.5.1, NHES.S4.5.4" or leave it as practice. |
| s20.md:68 | SOFT | Teacher load | Everyone writes at once while the teacher reads aloud on request. That is fine, but no read-aloud plan is given for several requests at once. | Read each scene aloud once to the whole class before items 1 and 2. |

Counts: 0 FIRM, 4 SOFT.

For the layer above: none in the frame, scope, days.csv or progression. Generator note: scripts/unit_skeleton.py renders the ownership of practice-only codes wrongly, as above.

For the layers below: the section plan for 20.1 should carry the six to ten words with step frames, and the read-aloud plan for day 85.

Checked:
- The day list for days 84 and 85 matches days.csv word for word (checked by script). Checked section 20.1, the kinds, the goals, the codes as practice only, HBO8 and HBO9, and school days 418 and 423 (118 and 123 in grade 5, weeks 24 and 25).
- The leave-out note is on the first page. The family note in English and Spanish goes home on day 82, two weeks before, with the opt-out through the school and the parent deciding at home. The extension to unit 18 if the unit is left out adds no items, and day 88 never samples the unit.
- The retrieval is in the bridge's form ("never a child's fault, telling works") and runs whether or not unit 13 ran. It matches the days.csv `retrieves` cell.
- Disclosure steps match APPROACH and the frame. Rehearsal is written telling lines only, a card plays any pressure, and no personal account is asked. Requests for a secret or a picture are kept to one plain line with no grooming detail.
- Facts 1 to 3 are short and accurate and have sources: HECAT 2021 V pp. V-4 and V-5, NCTSN 2009 (I fetched it; it holds the "Tips to Help Protect Children from Sexual Abuse" section on secrecy, body rights and a calm response), and the hotline service page with its check date. The hotline number 1-800-422-4453 and the 988 Suicide & Crisis Lifeline name are correct.
- Items 1 to 5: new scenes, one ask each, one facts-in-use item per fact, and a valuing item scored on the reason. Each has look-fors and two samples, and the letters are in the register. The day 84 exit has a key.
- Timing. Day 84: 5 + 7 + 8 + 4 + 4 + 2 = 30. Day 85: 5 + 2 + 7 + 9 + 4 + 3 = 30. Marking is 30 x 2 = 60 minutes after class. The retry is counted once at the next lesson's exit.
- unitplan.py check: PASS docs/courses/health-grades-3-to-5/s20.md. No u20 section-file lines.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none.
unitplan.py check: 0 failures on s20.md. Result after fixes: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:health-grades-3-to-5:20": {"docs/courses/health-grades-3-to-5/s20.md": "4fdc98faee27b4d3"}} -->
