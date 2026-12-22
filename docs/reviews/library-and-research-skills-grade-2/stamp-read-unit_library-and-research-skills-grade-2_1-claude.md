STATUS: PASS
Line: delta unit:library-and-research-skills-grade-2:1
RIPPLE: none

The plan-fix (71f6afa51) changed seven parts of s01.md to match section 1.1 and days 1 to 6: the day 1 hook and goal-map row (a board-card wonder opens the day, and the sound slip s01-X1b is the exit), the skill card named as a four-picture question card (Know, Wonder, Ask, Which kind of source), the day 2 know and wonder sheet going home on day 6, the grade 1 builds-on and readiness wording (grade 1 day 1 sheet, grade 1 day 3 sort), the day 2 practice shape, the day 2 to 4 minutes, and error letters E and F. I checked each change against u01-1.md (Teaching evidence, E1, the day 1 closing slip, the register and the Day 1, 2, 3, 4 and 6 blocks), against d001 to d004, d006 and skill.md, and against items.csv (X1a is practice, X1b is the exit), errors.csv (E and F rows match word for word), handbacks.csv and materials.csv. Everything agrees. The minutes add to 25 on each day: day 2 is 5+6+6+4+2+2, day 3 is 4+5+2+6+4+1+3 and day 4 is 3+2+7+6+3+4, matching the day-page headings. The caller listed two possible leftovers. (a) The day 6 minutes are NOT a conflict. s01's 3 setup, 5 share, 14 reteach and fresh try, and 3 clean-up maps onto d006's 3 return and sort, 5 share, 5 repair + 6 alone + the 3-minute fresh try inside the exit, and the exit's last 3 minutes of collection. It totals 25, it agrees with the days.csv note ("about 14 minutes of reteach"), and it stays a SOFT wording point. (b) The day 6 repair list is CONFIRMED and was FIXED. It named only letters A to D, while d006 and u01-1 also run repair groups for E (with C) and F (the day 4 map exit, as handbacks.csv routes X4 F to day 6). I made the smallest edit that adds them. `unitplan.py check` passes for every plan in the course. Section 1.1 already says everything the changed lines now say, so no parent-diff check is needed below. Verdict: PASS after one fix.

| File:line | Severity | What | Fix |
|---|---|---|---|
| s01.md:76 | FIRM | The day 6 repairs named A to D only, but the register now has E and F and d006 and u01-1 Day 6 run C/E and F repair groups. The plan left the F group and the yes-or-no opening with no repair. | FIXED: "For C or E, turn a statement or a yes-or-no opening into a question-word question. For D, sort a factual question and a future preference. For F, from day 4's map exit, trace a position to both landmarks." |
| s01.md:76 | SOFT | The day 6 minutes (3, 5, 14, 3) group d006's five blocks (3, 5, 5, 6, 6) more coarsely. The totals reconcile, so this is not a fault. Optional clarity wording: "Allow three minutes to return and sort, five for sharing and self-check, five for group repair by missed step, six for a matched task alone and six for the fresh try and collection, the last three to collect." | not fixed |
| s01.md:59 | SOFT | "Each day keeps at least six minutes of work alone and at most four of partner talk" over-reaches. Day 4 (project engine) has 7 minutes of paired source search, day 6 has group blocks, and day 5 has no partner work. The rule applies to days 1 to 3, the explicit engine. Suggested wording: "Days 1 to 3 keep at least six minutes of work alone and at most four of partner talk." | not fixed |

For the layer above: none.

Data fixes for the lead:
- days.csv day 3 note still says "Retrieval folded into the show-me (about 2 minutes)" and "Pair tries with the card in the last 9 minutes", but s01, u01-1 and d003 now run 4 minutes of retrieval, 6 alone on the five matches and 4 of partner comparison. Suggested wording: "Retrieval in the Warm-up (about 4 minutes) ... each child matches three new questions and then two more alone with the card (6 minutes), then partners compare (4 minutes), so the move shown today is tried before day 4 withdraws the card."
- materials.csv row "know and wonder sheet,2,2 4,private folder,student,Save for anonymous chart.,no" leaves out the day 6 return. Suggested change: uses "2 4 6" and note "Save for anonymous chart; return on day 6 to go home."
- days.csv day 1 note does not name the exit. Optional addition: "Exit: the sound slip (s01-X1b), a wonder about a pop behind a screen."

<!-- read-kind delta -->

<!-- read-kind delta -->
<!-- read-hashes {"unit:library-and-research-skills-grade-2:1": {"docs/courses/library-and-research-skills-grade-2/s01.md": "3d8d2713a4d9aa98"}} -->
