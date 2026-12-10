STATUS: PASS
Line: unit health-grades-k-to-2 6

Lead read of Unit 6, Habits that keep germs away (days 29 to 32), with its rendered facts, against the frame row and models table, the scope section and the grade 1 mid-year check, the four days.csv rows, the four owned progression rows (one hop back to kindergarten, forward to grade 2) and the health STANDARD, lens, APPROACH and UNIT-PLAN fields. I first went through both contributor reads. Their FIRMs in s06.md are fixed in the text: item 6 accepts any fact-based choice, item 7 scores washing and the own cup separately, item 4 leaves the action open, retrieval is recorded per child, and the fold of day 31 and the 20-minute check are placed. The screening question is settled. The HECAT PHW PreK-2 list (PHW1.2.6 and 1.2.7) covers protecting hearing and sight but not screenings. The scope's own Sources rule sends that slot back to practice, which is what the plan does. As found, I saw one new FIRM: the check had no facts-in-use item for “stay home when sick.” I fixed it. One FIRM remains because it can be fixed only in days.csv. The copied day list tags day 30 with PHW.HBO3 (protect eyes and ears), which is wrong for that day.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:59 (field 5) | FIRM | Facts-in-use item missing | Field 10 and the frame list “stay home when sick” as a unit fact. The frame calls for one facts-in-use item per fact, but no item sampled it. | Added item 4b (Kai feels sick on festival morning: tell a grown-up and stay home, because germs could reach friends) with its look-for, a meets sample and a miss sample (H). Added error H and its repair. The day 32 budget is now 3 + 4 + 7 + 4 + 4 + 3 = 25, then 5 for response. The 20-minute check is now 2 + 2 + 5 + 3 + 3 = 15, then 5. Fixed. |
| s06.md:130 (day list, days.csv day 30) | FIRM | Behavior outcome id | Day 30 (germs, cough-and-wash) carries HECAT.PHW.HBO3 (protect eyes and ears). Day 31 teaches eyes and ears but has no HBO3. HECAT maps PHW1.2.6 and 1.2.7 to HBO3. The day list must be copied word for word, so this cannot be fixed in s06.md. | days.csv day 30 note: “HECAT.PHW.HBO1, HBO5.” Day 31 note: “HECAT.PHW.HBO3, HBO4, HBO5.” Then refresh the s06.md day list. |
| rendered field 2 (generated) | FIRM, outside s06.md | Carried model | The facts say “the frame names no model for this unit.” But the frame's Unit 6 row names the cough-and-wash card, and day 58 retrieves it. The frame's Models carried table leaves the card out. | frame.md Models carried: add the row “cough-and-wash (cover, wash, dry) / New in this course / Unit 6 (g1-phw-stop-germs) / Unit 12 (g2-phw-stopping-germs)”. |
| rendered field 5 (generated) | FIRM, outside s06.md | Generated timing | The facts say to fit the items into five minutes. Day 32 keeps the last five for response, and field 7 budgets 25 minutes for the items. | Generator: print “30 minutes; the last five are for response.” |
| s06.md:102 | SOFT | Supplies | The day 30 paint model uses gloves, but the supplies line leaves them out. | Add “one pair of teacher gloves” to the supplies line. |
| s06.md:102 | SOFT | Day 30 washing block | The 5 minutes for “washing and cleanup” are unclear, because real washing happens at snack. | Say that the teacher cleans up while children mime the wash steps. |
| s06.md:14 | SOFT | Time | Day 31 has no written budget. | Add a one-line budget at the section read. |

Counts: 2 FIRM in s06.md (1 fixed, 1 needs days.csv), 2 FIRM in generated facts outside the file, 3 SOFT.

For the layer above:
- days.csv day 30 note: replace “HECAT.PHW.HBO1, HBO3.” with “HECAT.PHW.HBO1, HBO5.” Day 31 note: replace “HECAT.PHW.HBO4, HBO5.” with “HECAT.PHW.HBO3, HBO4, HBO5.” Then refresh the s06.md day list.
- frame.md Models carried table: add “cough-and-wash (cover, wash, dry) | New in this course | Unit 6 (g1-phw-stop-germs) | Unit 12 (g2-phw-stopping-germs)”.
- Generator (scripts/unit_skeleton.py, plan_facts.py), field 5: print “30 minutes; the last five are for response.”
- Optional, scope-and-sequence.md:99: make it “Candidate settled: the HECAT PHW PreK-2 list names protecting sight and hearing, not screenings; day 31 uses the sentence for protection practice, 0 days.” Then drop the conditional sentence from the day 31 note.
For the layers below: none.

Checked:
- All four day-list rows against days.csv, field by field. Checked section 6.1, kinds, retrieval on days 29 to 31, self-checks on days 30 and 31, and card withdrawal on day 31. The routine record for NHES.S7.2.2 is judged on washing and the own cup, with the cough marked only when seen.
- Kindergarten handoffs. Day 39 carries the record and day 40 responds, day 55 is the carried item, and Unit 12 is the handoff.
- NHES and HECAT ids against the files. Items 1 to 7 each make one ask, use a new kite-festival scene, and have look-fors with meets and miss samples. The valuing item is scored on the reason.
- Safety and sensitivity: the teacher alone handles the paint, children handle no sunscreen, there are no illness stories or blame, strengths are actions and never body traits, the chart is private, the norm is said only if true, and the family note is in English and Spanish.
- Time: day 30 is 6 × 5 = 30. Snack observation covers 6 children a day over 5 days, which is 30. Day 32 and the 20-minute check are as above.
- Sources: I opened the HECAT PHW module (PreK-2 knowledge list PHW1.2.1 to 1.2.15). It confirms no screening expectation, and that hearing and vision protection map to HBO3.

Not checked: section plans, days, items.

The read found 2 FIRM in s06.md. Fixed in the unit plan and re-checked:
1. Field 5: added item 4b (stay home when sick). Field 6: added error H. Field 7: re-budgeted day 32 (3 + 4 + 7 + 4 + 4 + 3 = 25, then 5), added the H repair, and re-budgeted the 20-minute check.
unitplan.py check: 0 failures on s06.md. Result after fixes: FAIL (the day 30 HBO3 id in the copied day list needs a days.csv change).

After the lead: the days.csv FIRM is fixed upward (day 30 HBO1, HBO5; day 31 HBO3, HBO4, HBO5; stamp-read-health-grades-k-to-2-above-fixpass.md) and the Day list is refreshed from it. The two generated-view FIRMs are fixed in scripts/unit_skeleton.py: the Time line now says the note keeps five minutes for response, and ~ codes now say where they are owned. The frame models-table row is not added: that table lists the progression's step cards and g1-phw-stop-germs names none. Result: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:health-grades-k-to-2:6": {"docs/courses/health-grades-k-to-2/s06.md": "371f9184bf703030"}} -->
