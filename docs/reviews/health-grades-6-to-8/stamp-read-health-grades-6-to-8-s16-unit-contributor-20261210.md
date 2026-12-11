STATUS: FAIL
Line: unit health-grades-6-to-8 16

I read s16.md with its rendered facts, the unit's progression rows and handoffs, the frame, scope and sequence, six day rows and health planning requirements. The day list matched the ledger word for word. The read found six faults in the unit and one conflict between the frame and scope. The six unit faults are fixed. The frame still assigns two incompatible requirements to day 78, so this unit needs an upstream correction before a passing read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:349 | FIRM | Day kind | The unit 16 row calls day 4 Fluency. Frame lines 71 to 78 require Understanding for the first teaching of a method. The scope at lines 197 to 199 and days.csv:79 identify course day 78 as the first teaching of wider-effects judgment. The unit cannot match both labels. | In the frame's unit 16 row change “Day 4 (Fluency)” to “Day 4 (Understanding)”. Keep the decision card, model and paired practice. |
| s16.md:49 | FIRM | Scoring | Item 1 asked for a fairness point, but its full-credit look-for accepted five pushes and a possible result without explaining unequal access. | Require all five pushes, one possible health result and an explanation of why access differs between the casts. |
| s16.md:43 | FIRM | Case evidence | Item 4's sample added food to Ren's usual roll when delivery starts. The case gave neither Ren's rehearsal time nor that usual meal. An afternoon cast member could already reach the stall. | Place Ren in the evening rehearsal and establish that Ren usually shares the rolls. |
| s16.md:50 and s16.md:72 | FIRM | Answer keys | The rental key turned six fewer covered rentals into six fewer actual skaters. The snack-credit key assumed the credit paid the entire price. Neither case establishes what students can pay by other means. | Compare nine covered rentals with three and identify who needs another way to pay. Say the snack credit helps pay for a snack. |
| s16.md:91 and s16.md:93 | FIRM | Response evidence | The plan assigned an “all steps met” task before the teacher had marked case 2. A student could meet every case 1 look-for and still miss the two-level judgment in case 2. | Assign the immediate move from the first slip or a teaching-day observation. After marking case 2, return any newly needed move on the walk case with a changed bus route. |
| s16.md:18 | FIRM | Returning skill | “Decide who can help” presupposed a helper and skipped deciding whether help was needed. That decision is a step on the card in scope-and-sequence.md:50. | Restore the course card, including “ask if it needs help”. |
| s16.md:14 | FIRM | Teaching the progression | The day 75 model gave Luz a taste preference. Culture appeared as a vocabulary word, but the case gave no cultural practice students could trace to her choice as g7-fn-influences-on-eating requires. | Give Luz's family a celebration food and model how familiarity with it shapes her preference. |
| s16.md:71 | SOFT | Day 75 exit | The exit captures a timing barrier and a nutrition reason. It gives little individual evidence about interacting influences after the five-level practice. | Add a market credit that expires at noon and ask which change would help late riders use it, with a reason. |
| s16.md:74 | SOFT | Day 78 exit | The recommendation gives evidence about the chosen option. A student can answer without weighing the time Ari did not choose. | Ask for a recommendation that compares what each time would mean for Ari and the team. |

Counts: 7 FIRM, 2 SOFT.

For the layer above: In docs/courses/health-grades-6-to-8/frame.md:349, change the unit 16 row's “Day 4 (Fluency)” to “Day 4 (Understanding)”. The scope, day row and unit already teach the new judgment that day.
For the layers below: none.

Checked:

- Verified all six day-list rows against days.csv, including the school days, kinds, goals, codes and complete notes. All six belong to 16.1. Confirmed the three owned skills, assessment on day 80, retrieval on days 75 and 78, self-checks on days 76 and 80, the year-end check and the math, PE and later-unit handoffs.
- Checked the food flag, alternate case, private route to help, school meal information, disclosure steps, bilingual day 75 task and adult-student choice. Unit 16 is outside the band's removable units. The cases use invented people and settings.
- Compared the three NHES indicators and four HECAT outcomes with the named standards files. Checked the food access, variety, fitness and community-setting references in the cited CDC 2021 modules. [Food and Nutrition, FN-6](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_fn.pdf) and [Physical Activity, PA-5 and PA-15](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_pa.pdf).
- Traced the objectives, modeling, paired rehearsal, feedback, card withdrawal, individual exits, two unseen check cases, look-fors, paired sample answers, ownership and error letters. Recomputed the comparisons. The court groups have 25 and 0 minutes available. The vouchers cover 9 and 3 rentals.
- Checked the allocation for 30 students in 15 pairs. A retrieval day takes 4 + 10 + 7 + 10 + 7 + 5 + 2 = 45 minutes. Day 80 takes 3 + 14 + 16 + 4 + 7 + 1 = 45. Scanning 30 first slips at 24 seconds takes 12 of the 16 case 2 minutes. Full marking takes 90 minutes after class.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:

1. Item 1 now requires explicit evidence of fairness for full credit (line 49).
2. Case 1 supplies the rehearsal time and usual meal the delivery item uses (line 43).
3. The skating and snack-credit keys use only what the payment details establish (lines 50 and 72).
4. Immediate response uses available evidence. A gap found when marking case 2 receives a follow-up task (lines 91 and 93).
5. The returning decision card includes deciding whether help is needed (line 18).
6. The day 75 model connects a stated family practice to Luz's preference (line 14).

unitplan.py check: 0 failures on s16.md. Result after fixes: FAIL. The checker printed `PASS docs/courses/health-grades-6-to-8/s16.md` and no u16 section line. The frame conflict remains.
<!-- read-hashes {"unit:health-grades-6-to-8:16": {"docs/courses/health-grades-6-to-8/s16.md": "92337ef2db9c2b1b"}} -->
