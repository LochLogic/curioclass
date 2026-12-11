STATUS: PASS
Line: unit health-grades-6-to-8 16

Lead read of unit 16 (What shapes eating and activity, days 75 to 80, section 16.1). I first opened the two contributor reads (stamp-read-health-grades-6-to-8-s16-unit.md and the 20261210 contributor read) and listed their FIRMs. Then I read s16.md in full with its plan_facts view against the frame row and every frame line that names the unit, the scope section, the six days.csv rows, the five progression rows (three owned, two assumed), APPROACH.md, UNIT-PLAN.md, the health lens and STANDARD.md, and the named NHES and HECAT codes. Every unit-level FIRM from the contributor reads is fixed in the current text: item 1 fairness, Ren's evening rehearsal, the voucher and snack-credit keys, matched retries, "ask if it needs help" on the card, Luz's family practice, separate food and activity retries, decision-step frames, and dated food-flag sources. The only finding left in both reports is the day 78 kind. The frame's unit 16 row says "Day 4 (Fluency)". The frame's own day-kinds rule says first teaching is always Understanding and "GLOSSARY wins". The GLOSSARY's teaching-day row makes "a standard's first day in the course" Understanding, and scope-and-sequence.md:198-199 and days.csv day 78 both call the day Understanding. The unit plan follows that governing rule, and the frame row is a stale cell in the frame. I therefore do not count it as a FIRM against s16.md. It goes under "For the layer above". Verdict as found: PASS, with 0 FIRM in s16.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:349 (not s16.md) | layer above, not counted | Day kind | The unit 16 row calls day 4 Fluency. The frame's own day-kinds rule ("GLOSSARY wins"), the GLOSSARY, scope-and-sequence.md:199 and days.csv day 78 all make it Understanding, and s16.md follows them. | See "For the layer above". |
| s16.md:71 | SOFT | Day 75 exit | The exit asks for one access change and a nutrition reason. It gives little individual evidence of the five-level trace or the fairness point the day teaches. | Ask which change would help late-bus riders more than early arrivals, and why. Look for a reason tied to the two arrival times and access to variety. |
| s16.md:72 | SOFT | Day 76 sample | "At the far field Ayo can't get the yogurt" uses a field the case does not name. | "At any other field Ayo can't get the yogurt." |
| s16.md:74 | SOFT | Day 78 exit | Students can recommend a time without weighing the one not chosen. | Ask for one effect of each time on Ari and on the team, then a recommendation. |
| s16.md:18 | SOFT | Card directions | "On day 79 withdraw both cards" leaves the teacher to infer that the influence card came back on day 78. | "Collect the decision card after day 78. Students do day 79 without either card." |
| s16.md:20 | SOFT | Words | The progression rows' words *park*, *community*, *personal* and *family* are not in the taught list. They are used in the cases but are not named for teaching. | Add *community* and *park* to the list of words taught with the cases. |
| s16.md:93 | SOFT | Response | "With no gap, change one detail and retry" does not say what a student who met every look-for does. | "With no gap, the student writes a new detail into the Jo case and judges its effect at two levels." |

Counts: 0 FIRM, 6 SOFT.

For the layer above: In docs/courses/health-grades-6-to-8/frame.md:349 (unit 16 row), replace "Day 4 (Fluency): decision steps for one day" with "Day 4 (Understanding): decision steps for one day". Optionally add "unit 16 day 4" to the "GLOSSARY wins" list in the Day kinds bullet (frame.md about line 78). This matches the frame's own first-teaching rule, the GLOSSARY teaching-day row, scope-and-sequence.md:198-199 and the days.csv day 78 note "Understanding, not Fluency". The two contributor reads treated this as a FIRM that keeps s16 failing. This lead read rules it a frame fault, not a unit fault. The owner may overrule that ruling.
For the layers below: none.

Checked:
- Day list: all six rows match days.csv word for word (school day, kind, goal, codes, note), checked by script. Header days, section 16.1, the kind counts (3 Understanding, 2 Application, 1 Check), school days 250 to 267 = grade 7 days 90 to 107, weeks 18 to 22.
- Skills and codes per day, retrieval on days 75 (g6-phw-influences-interact) and 78 (g6-fn-decision-process) with prompts, meets and misses and the repair, no readiness check (correct: both rows are from the year before), self-checks on days 76 and 80, assessed day 80 only.
- Handoffs: unit 18 day 85, year-end check day 95 and respond day 96, grade 8 days 98, 102 and 134, all confirmed in days.csv. PE g7-eat-move-well and g7-challenges, math grade 7 unit 8 boundary (grade 6 comparisons only), and the candidate line on active places (day 77).
- Cards: the influence card is used on day 75 and withdrawn before day 76. The decision card is back on day 78 only. No cards on day 79 or at the check. The decision-steps wording matches the frame's carried model.
- Safety: the day 75 food flag, the alternate case, school meals named for everyone, the private route to the nurse or counselor, no tasting, calories, weight, size or food rankings, invented neighborhoods with none described by students, disclosure steps, and a bilingual home task with a chosen adult (a school adult counts) and the 18-or-older rule. Not a sensitive or removable unit.
- Items: seven check items and five exits solved. Court windows 25 and 0 minutes. Swim window moved to 3:45 gives 30 and 30 minutes. Vouchers $54/$6 = 9 and $18/$6 = 3 rentals. One facts-in-use item per unit fact (items 7, 4, 5), and the valuing item scored on the fact, not the choice. Every item has look-fors, a meeting sample and a missing sample with an error letter. Error letters are one idea each. Goal map rows match the verbs. All items are owned by 16.1.
- Facts: variety and nutrients, and brisk activity and endurance, cited to the CDC HECAT 2021 FN and PA modules with pages. NHES and HECAT codes match the standards files. No figures need a year. No web check was needed (0 WebFetch used).
- Time: teaching days 4 + 10 + 7 + 10 + 7 + 5 + 2 = 45. Day 80: 3 + 14 + 16 + 4 + 7 + 1 = 45, with 14 + 16 = 30 assessment minutes. The slip scan of 30 × 24 s = 12 minutes fits inside the 16 minutes for case 2. Marking after class takes 30 × 3 = 90 minutes, named separately. 15 pairs for 30 students.
- APPROACH unit field 2: standards in our words, behavior outcomes per day, three objectives, skill steps, dated facts, three or more scenarios. Fields 5, 7, 8, 9 and 10 are present.
- unitplan.py check: "PASS docs/courses/health-grades-6-to-8/s16.md". No u16 lines.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none (all contributor FIRMs in s16.md were already fixed in the current text).
unitplan.py check: 0 failures on s16.md. Result after fixes: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:health-grades-6-to-8:16": {"docs/courses/health-grades-6-to-8/s16.md": "b967278fe3a651d7"}} -->
