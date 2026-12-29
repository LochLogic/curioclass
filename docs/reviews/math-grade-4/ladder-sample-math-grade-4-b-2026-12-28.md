# Ladder sample, math grade 4, set b (days 22, 50, 95, 118, 153)

Read cold on 2026-12-28 by a reader who wrote none of it. Read only: nothing was fixed. No earlier read report of this course was opened. Day 153 has no block in a section plan; its plan is docs/reviews/math-grade-4/plan-days-150-160.md, which the day leans on.

## Days read

| File | Kind | Verdict |
|---|---|---|
| courses/math-grade-4/u02-3/d022.md | Fluency | Sound and teachable: the exit is a new pair and measures the goal, with small gaps in the marking letters and one direction. |
| courses/math-grade-4/u04-2/d050.md | Understanding | Clear and well modeled, but the exit's equal pair was already the answer to the day 45 exit. |
| courses/math-grade-4/u06-4/d095.md | Respond | Well-run repair day, but its only exit tests comparison, so a unit-size repair is never checked. |
| courses/math-grade-4/u08-1/d118.md | Understanding | A strong first lesson on partial quotients; the exit's first line is worked in class, and four-digit division gets three minutes. |
| courses/math-grade-4/u09-5/d153.md | Check | Items, keys and minutes hold, but the page does not tell the teacher to print two of the five large-print sheets. |

## Findings

| # | Day | Severity | Kind | What is wrong | The exact fix | Stage | Gate? |
|---|---|---|---|---|---|---|---|
| 1 | 153 | FIRM | other (materials) | The materials and print lines name large print "part A", "part B" and "part C". Large print is five sheets: B and C each have a second file titled "sheet 2" (check-three-large-b2.md and check-three-large-c2.md). They appear only in `leans_on`. Sheet 2 holds B1 (c), B2, C4 and C5. A teacher who prints what the page lists gives a large-print child a check with 8 of its 20 items missing, and nothing on the first sheets says there is more. | In `materials` and `print`, write "Course Check 3, large print, part B, with part B, sheet 2, and part C, with part C, sheet 2 (five sheets in all)". Add to Before class: "Large print is five sheets." Day 154 has the same fault for part D, sheet 2. | day | yes: every leaned-on student piece should be named in materials or print |
| 2 | 95 | FIRM | exit-goal | The goal is "Reteach the comparison or unit-size error". s06-X95 is the only item days.csv `shows` for it, and it asks only for a comparison (54 is 6 times s). Students repaired for D, E, F, G or H leave with no evidence on what they were retaught. Their new-number set is done with the teacher walking around with the key, and no mark is kept for it. Judgment call: the exit is sound in itself, and it follows the unit plan. | See Fix 2, and "For the layer above". | unit plan | yes: a goal with two parts and one code on its exit |
| 3 | 50 | SOFT | rule4 | The exit uses 0.4, 0.04 and 0.40, and its key is 4/10 = 40/100. That is the key of the day 45 exit, s04-X45 (b): "A student wrote 4/10 = 4/100 ... Fix the equation", where 4 columns and 40 small squares are the reason. Students got that slip back. 4/10 = 40/100 is also the last question of the day 16 page. Day 48 teaches $0.04 with "there are no dimes", which is the second reason. The section plan bars the digit 4 only "on this day". | Use 1.7, 1.07 and 1.70. Key: 1.7 = 1.70, because 17/10 = 170/100; 1.07 is only 107/100. Search the course for these three first. Copies: items.csv, wrongs.csv, exit-50.md, d050.md (letters and Tomorrow), s04.md, u04-2.md. | unit plan | yes: search exit numbers against earlier exits |
| 4 | 118 | SOFT | rule4 | The exit is 738 ÷ 6. In Together the class records 852 ÷ 6, so "100 takes away 600" is on every board that day. It is also the first line of the exit key and a full answer to part (c). Practice problem 3 (696 ÷ 6) starts with the same 100. Everything is put away, and the rest of the record is new, so this is not FIRM. | Change Together to 852 ÷ 3: 600, 240 and 12 still go, with 200 + 80 + 4 = 284, and the wrong answer is 84. Change problem 3 to 812 ÷ 7, which is still 116 both ways. Copies: d118.md, u08-1.md, partial-quotients.md, key-practice.md. errors.csv row O can keep its example. | section plan | yes: same divisor in class and exit |
| 5 | 118 | SOFT | exit-goal (shape) | "One alone" (791 ÷ 7) asks for a record, the total and a sentence on one line: how many groups, and what amount it uses up. The exit asks for the same three things in the same order with new numbers. DEFAULTS.md asks for "a new case that needs the day's idea, not the worked example in new numbers". | Keep the exit. In One alone, give the finished record with one amount wrong (10 takes away 10) and have students fix the line and tell why. | section plan | no |
| 6 | 118 | SOFT | timing | 5,287 ÷ 4 is the first written four-digit division in the course. It gets 3 minutes on boards: four lines, a remainder, a check equation and a look at every board. The teacher models none of it, though s08.md, Teaching, says to model "partial-quotient records on day 118, with four-digit division". | Have the teacher write the first line (1,000 takes away 4,000, 1,287 left) and the class finish. Take one minute from 852 ÷ 6. | section plan | no |
| 7 | 118 | SOFT | key | The letters after class are O, B, "record", "count" and "fact". None fits a student who stops too soon, such as 100 with 138 left or 120 with 18 left. That is error C, the error this day's own warm-up and small group repair. | Add: "Write C for 100 or 120, where 138 or 18 were not taken away." Add C to Tomorrow and a wrongs.csv row. | data | yes: a unit error repaired that day but absent from its exit letters |
| 8 | 118 | SOFT | timing | The small group goes back with 4 minutes left and is told to "do problems 1 and 2". Problem 2 is a full record, a rectangle and a sentence. | "Then they go back to their seats and do problem 1." | section plan | no |
| 9 | 50 | SOFT | handoff | The small group goes back to do "problems 1 and 3", but Partners works only on the signs in problem 4, and "Everyone should finish problem 4 before Partners." The students who most need it arrive with nothing to compare. | "... and do problems 1 and 4." Copy: u04-2.md. | section plan | no |
| 10 | 95 | SOFT | timing | "Mark, 5 minutes" covers about 35 separate checks: 1 in item 1, 8 in item 2, 21 in 3(a) and 5 in 3(b). That is under 9 seconds each, with uncovering, marking and correcting. | Have students check items 1 and 2 and the last column of 3(a). The teacher records the circles and the middle column after class, or the time grows to 7 minutes from On your own. | unit plan | yes: count of short answers against minutes |
| 11 | 95 | SOFT | exit-goal (shape) | Everyone does New numbers problem 1 minutes before the exit: a bench is "4 times as long as a box", write an equation with b, find the box. The exit is a strip "6 times as long as a short strip", an equation with s, find s. Only the drawing is new. | Make problem 1 ask for the larger length, or for how many times as long. For example: "A bench is 11 feet long. A shelf is 33 feet long. Write both in inches. How many times as long is the shelf?" 132 inches, 396 inches, 3 times. Copies: repair-and-new-numbers-b.md, key-practice.md, d095.md, u06-4.md. | section plan | no |
| 12 | 153 | SOFT | rule4 | Two parts repeat taught cases. B1 (a), 3/4 with every part cut into three, is worked on days 12, 15, 16 and 20, and day 15 also shows the wrong answer 9/4. In C5 (a), 0.1 = 0.10 is the answer to problem 1A on the day 50 page. The rest of the check is new. | B1: a bar in 5 parts with 4 shaded, cut into three, 12/15 (search first). C5 (a): 2.4 __ 2.40. Copies: items.csv, wrongs.csv, both print sizes, key-check-three.md, the plan. | data | yes |
| 13 | 22 | SOFT | words | "Problem 1 asks only for the common denominator. In problem 2, use it to write both equations." Problem 1 lists 2 and 5, 4 and 6, 3 and 8. Only the first pair matches a pair in problem 2, so "use it" sends students to the wrong list. | "In problem 2, find a common denominator for each pair. Then write both equations." | day | no |
| 14 | 22 | SOFT | key | The letters after class are D, G, "fact" and "why?". A wrong reason has none: "11/12 is greater because 11 is more than 4" (C), or "twelfths are smaller, so 11/12 is less" (E). Both are this unit's errors, and the small group today is built on them. | Add: "Write C if the numerators alone decided it. Write E if the size of the parts alone decided it." Add both to Tomorrow and to wrongs.csv. | data | yes, as 7 |
| 15 | 22 | SOFT | rule4 | The key accepts "1/12 less than 1 is a smaller gap than 1/5" for part (b). The day 19 exit already used 11/12 with its 1/12 gap, against 7/8. A student can settle (b) from memory of day 19. Part (a) still tests the goal. | Keep the item. If it is ever changed, use 7/12 and 3/5 (35/60 < 36/60), where no benchmark helps. | unit plan | yes |
| 16 | 153 | SOFT | other (marking) | "If you cannot mark in class, mark part B and then 17 of part C tonight, in about 35 minutes" never says what happens to part A. Day 154 picks it up, but a teacher reading day 153 alone will think 10 minutes of marking was missed. | Add: "Part A waits until tomorrow night." | day | no |

## Exact words for the FIRM findings

**Fix 1 (day 153).** Given in the table.

**Fix 2 (day 95, s06-X95).** Add one short part. Keep (a) and (b) as they are.
- New part (c): "A rug is 13 feet long. Write its length in inches. Tell how you know."
- Key: "156 inches. Each foot is 12 inches, and 13 × 12 = 156." Search the course for 13 feet first.
- Letters: D for 13 inches, E for 1,300 inches.
- Room: the drawing box on the slip can drop from 1.70 to about 1.2 inches. Six minutes of work still fits, but the sort in class would be on (a) and (b) only, and marking grows by about 3 minutes.
- Copies: items.csv, wrongs.csv, days.csv `shows`, exit-95.md, d095.md, u06-4.md, s06.md, and the day 96 warm-up letters.

## Keys, facts and timing

- **Keys.** I reworked every exit and end item by hand: s02-X22, s04-X50, s06-X95, s08-X118 and the 20 items sC-E153a to t. All are right. The six sums and differences in each form of part A were also run by script, and all twelve are right. The wrong answers named for form 1 of part A follow from the errors they claim.
- **Class and practice numbers.** Rework found no wrong number on any of the five days.
- **Facts.** The only outside facts are unit sizes (12 inches, 16 ounces, 1,000 meters, 60 minutes). They are standard; I judged them and opened no source. No safety risk was found.
- **Timing.** Each day adds to 60 minutes. Collecting, sorting and marking times multiply out for 30 students, apart from findings 6, 8 and 10. Day 153's in-class marking (10 and 18 minutes) fits only if few students need help; the page says what to do if it does not.
- **Keys on child pages.** None. The practice keys and Course Check 3 Key are marked for the teacher only.
- **Where each question was taught.** Day 22: Teach and Together, same day. Day 50: Teach and Together, same day. Day 95: days 78 to 80 and the repair boxes. Day 118: Teach and Together, same day. Day 153, from the table "Where each part was done alone before" in its plan (I opened only some of those days): part A on days 70 to 74; B1 on days 14 and 18; B2 on days 20 and 25; C1 and C2 on days 36 and 38; C3 on days 29 and 44; C4 on days 49 and 53; C5 on days 52 and 55. I found no question that asks for something untaught.
- **Gate.** `lesson_course.py` was run one day at a time. All five days gave 0 failures.

## Ladder

- **What the grade gap caused.** Nothing FIRM. No day in this set teaches a grade 3 idea as new. Day 22 opens on the size of thirds and sixths as review, and the new step (rename both) is marked as new to the section.
- **Words.** "Exchange" is the word grade 1 and grade 2 used, and it is kept. "Quotient" is a grade 3 term (grade 3, day 64); day 118 calls it "review from this unit", which is true but hides the older link. "Common denominator", "decimal" and "partial quotient" have no earlier entry in the ledger and are taught as new in this grade.
- **Review claims.** I checked the written day behind each: day 12 (same point), day 29 (groups of a fraction), day 67 (halfway rounds up, with the grade 3 rule named), day 84 (kilometers to meters) and day 115 (missing side). All hold.
- **Inside the grade.** The weak spot is reuse between units, not between grades. Findings 3, 12 and 15 all come from reserving numbers only "on this day".

## For the layer above

- **s06.md, day 95.** The unit plan closes the day with "one new comparison", while the days.csv goal names "the comparison or unit-size error". One of the two has to change. Either the exit gains a unit part (Fix 2), or the plan says in words that unit-size repairs are first checked again on day 111 (sC-E111s to u) and the goal is narrowed. I would add the part.
- **s08.md, Teaching.** It asks for modeled four-digit division on day 118. The day can hold a modeled first line, not a full model. If a full model is wanted, day 119 is the better place.

## Counts

| Day | FIRM | SOFT | TEMPLATE |
|---|---|---|---|
| 22 | 0 | 3 | 0 |
| 50 | 0 | 2 | 0 |
| 95 | 1 | 2 | 0 |
| 118 | 0 | 5 | 0 |
| 153 | 1 | 2 | 0 |
| **All** | **2** | **14** | **0** |
