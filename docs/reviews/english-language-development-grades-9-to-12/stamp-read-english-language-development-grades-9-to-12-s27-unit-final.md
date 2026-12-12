STATUS: PASS
Line: unit english-language-development-grades-9-to-12 27

I read docs/courses/english-language-development-grades-9-to-12/s27.md in full, both raw and with its data facts from plan_facts.py. I judged it against the frame (row 27, the handoff rows 232 and 239, the story map and claim chart rows, host table row 449, the year-end check row and the stated cost of units 9, 18 and 27), the scope section for unit 27, the grade 11 checks, the shorter path (fold days 463 and 468 to 473), the days.csv rows 453 to 477, and the progression rows g11-ma-argue, g11-si-narrate and g10-ma-argue, plus g12-ma-argue one hop on. Context came from APPROACH, the lens, the rubric, UNIT-PLAN and DEFAULTS.
- The day list matches days.csv word for word (25 rows, checked by script), and so do the kinds (5/5/12/2/1).
- The retrievals on 454 and 460, the withdrawal days (457 for levels 5 and 6, 474 for levels 3 and 4 and the cloze), the "If later" handling of 453 to 456, the end-of-unit assessment on 475 and 476 and the respond day on 477 all match.
- The record is carried unscored through 478 to 480.
- Every range and significance verdict in the teaching strips, the retrieval prompts and the items I, T and W is correct:
  - 54±7 gives 47 to 61.
  - 69±6 gives 63 to 75.
  - 56±11 gives 45 to 67.
  - East, West and North: 55 to 73, 42 to 62 and 33 to 43.
  - Stamps: 46±12 gives 34 to 58.
  - Under the 5% rule, 3% and 1% are significant; 19%, 16% and 13% are not.
- All minutes add to 45.
Verdict as found: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s27.md:7-13 | SOFT | header | A "For the lead" list proposes five section breaks inside a unit that days.csv and the scope hold as one section, 27.1. A note to the lead does not belong in the teacher's plan. | Cut lines 7 to 13. Raise the proposal in the lead's notes instead. |
| s27.md:50 | SOFT | wording | "No last-day Tomorrow line exists." tells a teacher nothing. | Cut the sentence. |
| s27.md:187 | SOFT | sources | "the sensitivity read starts with multilingual learners' and immigrant families' own accounts and the frame's toolkit and report" is unclear about what is read and when. | Change it to "Before use, a sensitivity read (multilingual learners and immigrant families) of both models, the polls, the seminar roles and the family note, and a Spanish read of the cards and note." |
| s27.md:96 | SOFT | check item | W asks what the margin allows "about opposition" when only a support range is printed. Students must turn support into opposition, a step not taught as a form, though the samples avoid arithmetic. | Print the opposition range (42% to 66%) on the W card, or ask about majority support. |

Counts: 0 FIRM, 4 SOFT.

For the layer above:
- days.csv day 457 note: "Algebra II opens unit 7 today: the inference work (significance and margin of error) starts here." Algebra II's own days.csv shows its days 137 to 139 on study design, its margin work on days 140 and 145 to 150, and significance by reassignment on days 151 and 152. Suggested change: "Algebra II opens unit 7 today with study design; its margin work runs days 145 to 150 and its significance work days 151 and 152, so ELD supplies the ranges, chance rates and study rule until then."
- days.csv goals for 461 and 466: "a simulation result from Algebra II unit 7" falls on school days 141 and 146, before the host's reassignment simulations. Suggested change: "a practice simulation result set in Algebra II unit 7's reassignment task".
- The plan already handles both points (line 32: "Supply ranges, chance frequencies and the rule even before Algebra II days 148 and 151 to 152").
For the layers below: none (no u27-* section plan exists; unitplan.py lists none).

Late leans:
- g11-ma-argue leans on math:alg2-experiments-significance (week 31): (a) the demand is already lowered. Line 32 supplies chance frequencies and the 5% study rule and leaves all simulation to math, so the days run without the host lesson.
- g11-ma-argue leans on math:alg2-sample-estimates-margin (week 28): (a) the same. Ranges are supplied and no computation is asked.

Checked:
- Header days, weeks and kinds against the scope and days.csv. The day list against days.csv by script.
- Ids and own words against wida-2020-words.txt. The forms and words against frame row 27 and the progression rows.
- Withdrawal days per entry point. SI narrate review on 457, 465 and 468 with its look-for.
- Retrievals on 454, 457 and 460, including the triangle math on 454.
- Handoffs: units 12, 13, 19 and 26 in; 478 to 480, 482, 582, 585 and 638 out, confirmed in days.csv.
- Items I, T and W: math, look-fors, samples per level, the error letters filed correctly, timing on 475 and 476 (3+5+36+1 and 2+24+2+15+2).
- Daily, 454, 473 and shorter-year arithmetic against the scope's fold days. Respond day 477 (4+32+9). Marking time (90 minutes).
- APPROACH fields: entry points; notes for newcomers, long-term learners and learners with disabilities; the language-or-learning-need line; polls on school topics only; disclosure steps (the health APPROACH anchor resolves); family note in English and Spanish; host-teacher note in the week of 474; C16 line.
- No prior use of the item contexts in docs/ or data/ (grep).
- unitplan.py check.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s27.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-development-grades-9-to-12:27": {"docs/courses/english-language-development-grades-9-to-12/s27.md": "a41131aaa7c31066"}} -->
