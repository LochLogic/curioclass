STATUS: FAIL
Line: unit english-language-development-grades-3-to-5 22

I read *Decimals at work* in full, including its generated facts, against the frame, scope and sequence, 17 day rows, ELD progression and unit-plan requirements. Three hard faults were present. The sign-tie task and peer revision now match their day goals. One contradiction remains in the generated standards field. It tells the teacher that unit 22 owns and assesses SI Explain, which the frame assigns to grade 4 unit 13.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s22.md:9 (rendered field 2, line 16) | FIRM | Standard ownership | The generated SI Explain entry says “owned and assessed in this unit on its unmarked days.” The progression marks the standard as carried, the frame assigns it to grade 4 unit 13, and neither unit 22 assessment day lists it. | Render “Practiced on days 413 and 419. Grade 4 unit 13 owns this standard.” Keep the two mathematics standards as the unit assessment codes. |
| s22.md:51 | FIRM | Interpretive assessment | The original sign-tie strips described four operations without showing a single worked quantity. A student could put the directions in order without ever reading the worked solution required on day 423. | Put the worked results on the existing four strips and retain one displaced step and the H M K T key. |
| s22.md:118 | FIRM | Peer revision | Day 421 calls for partners to read each other's pieces and each writer to change a sentence. The exit supplied “Subtract 0.19” for everyone to rewrite regardless of what they wrote or heard from a partner. | Have each writer draft a step on the fresh streamer case, exchange feedback and revise their own sentence. |
| s22.md:33 (rendered field 4, line 62) | SOFT | Retrieval display | The generated table shows only the mathematics retrieval on day 410. The written plan gives both tasks, as the scope and the ledger require. | Show both skills in the generated table, including g4-si-explain from the day 410 retrieves cell. |
| s22.md:107 | SOFT | Daily exit | A student can place the slash before “because” on day 410 without understanding why the fraction step fits. The teaching task does take the method apart. | On the exit, ask the student to say in their own words why the chalk line was halved. |

Counts: 3 FIRM, 2 SOFT.

For the layer above: Correct the shared facts display so field 2 identifies SI Explain as carried from grade 4 unit 13 and field 4 lists both day 410 retrievals. The frame, scope, progression and day rows already agree.

For the layers below: none.

Late leans:

- (d) Stands as written. For g5-ma-explain, days 409 and 410 use fraction problems from math unit 4, taught on grade 5 days 42 to 54. Decimal operations begin on ELD day 411, grade 5 day 91, when math unit 7 opens.

Checked:

- Compared all six printed cells in every day-list row with days.csv. All 17 rows match word for word. Section 22.1 owns the three items. Day 410 retrieves both grade 4 skills, days 423 and 424 assess, and day 425 responds. The mid-year and year-end checks and grade 6 handoffs match the layers above.
- Checked all three named standard codes, the two grade 5 skills and their incoming and outgoing rows. Traced the model, shared construction, independent explanation, change of audience, self-check and frame withdrawals across the three entry points.
- Read each retrieval, exit, assessment prompt, key and teacher sample. The sign ties measure 0.46 meter each, the clay available is 1.15 kilograms, and each bottle gets 0.30 liter. Checked accommodations, home-language use, school-based prompts, the bilingual family note, source attributions and the ten ELD unit fields. The course has no DEFAULTS.md.
- Day 423 uses 4 + 6 + 18 + 2 = 30 minutes. Fifteen talk turns at 72 seconds each take 18 minutes. The remaining 15 fit inside day 424's 25-minute writing block, leaving each speaker more than 23 minutes for writing. Day 425 uses 3 + 18 + 6 + 3 = 30 minutes.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:

1. Field 5, lines 51 to 54. The sign-tie strips now show 315 cm on the spool, 276 cm available, 46 cm per tie and 0.46 m per tie. Moving K after M restores the worked method.
2. Field 5, lines 99 and 118. The goal map and exit now use partner feedback on the writer's own streamer directions.

unitplan.py check: 0 failures on s22.md. Result after fixes: FAIL. The generated field 2 still assigns SI Explain to this unit for assessment.

<!-- read-hashes {"unit:english-language-development-grades-3-to-5:22": {"docs/courses/english-language-development-grades-3-to-5/s22.md": "09f363fda1e4c6a8"}} -->
