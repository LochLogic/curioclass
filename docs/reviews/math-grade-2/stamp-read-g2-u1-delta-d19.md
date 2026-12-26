STATUS: PASS

Nodes read: day:math-grade-2:19 (small-change read: its diff and its parent's diff)

## What I checked
Page, short key, full key, u01-4.md and s01.md agree:
- Circles: a different equation with the right □ gets its story number circled; circled stories are left out of the first number; a circle goes beside that number; the teacher adds one for each that fits. The page, short key and u01-4.md all say this. s01.md gives the count and the adding, and does not contradict the mark.
- 5 + 4 = 9 with 9 for □: neither short-key form, so the child circles it, and the full key now counts it. The page and both plans say "whose equation fits", which allows it.
- Packets go out face down on the page and in the plan, so story 1 is not in view during Revision.
- Every key answer computed again: 9, 8, 8, 11, 7, 11, 10, 15, 14, sums 38 and 42, story 11 is 13, and the seven related equations.
- Minutes: 5 + 5 + 7 + 35 + 7 + 1 = 60. Check 20 + 6 + 4 + 5 = 35. Marking 1 + 5 + 1 = 7. After class 25 + 10 + 10 + 5 = 50 seconds, 25 minutes for 30. Roster 28 to 30 takes 6 of the 7 Revision minutes. Before class 6 + 6 + 7 + 2 = 21.
- The short key and story 11 print with no failure (print_check.py).
- Words: lesson_course.py counts 801 and reports 0 failures. That is one over the 800 in the job message. The script gives a check day with a Revision part the 900 cap, so it passes.

## Exit questions: where taught, and whether the answer is in view
Stories 1 to 6 and 8: the add-to, take-from and missing-part equations on days 3 and 6, and day 15. Story 7: day 11, splitting a whole into two parts. Stories 9 to 11: comparisons on days 14 to 16, and the day 17 warm-up repair. (For days 14 to 16 I went by the goals, items and plan rows; their pages are with another reader.) Sums 12 and 13: days 5, 6 and 17. Related facts: days 2 and 3. Notes, models and word lists are put away, the marking keys stay out of sight until Marking, and no sheet prints an answer. The feedback strips and graphs hold different facts and counts.

## Findings
- SOFT. courses/math-grade-2/u01-4/key-assessment.md line 14: the new rule on an equation such as 5 + 4 = 9 sits in the paragraph about stories 1 to 10. Story 11c (line 38 on) asks for "the square standing for Eli's count", so a teacher may not know whether 8 + 5 = 13 with 13 for □ counts there. Fix: "... fits when it tells the story. This holds for story 11c too."
- SOFT. courses/math-grade-2/u01-4/key-short-assessment.md line 16: "Your teacher will count them." The teacher adds only circled stories whose equation fits. Fix: "Your teacher will check them."

RIPPLE: none

<!-- read-kind delta -->
<!-- read-hashes {"day:math-grade-2:19": {"courses/math-grade-2/u01-4/d019.md": "2c44457c2095d14f"}} -->
