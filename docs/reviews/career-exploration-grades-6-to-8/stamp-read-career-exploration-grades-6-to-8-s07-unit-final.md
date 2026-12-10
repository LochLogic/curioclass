STATUS: FAIL
Line: unit career-exploration-grades-6-to-8 07

I read the unit 7 plan (docs/courses/career-exploration-grades-6-to-8/s07.md) in full, together with its facts view from plan_facts.py. I checked it against the frame's unit 7 row and every frame line that names unit 7, the scope and sequence's unit 7 section and course-level checks, days.csv days 84 to 96, the nine owned rows in data/progressions/cte.csv, and the career education APPROACH, lens and UNIT-PLAN fields. As found, the plan matches the layers above on everything checked: day span, kinds, codes, retrievals, readiness on day 84, the reteach on day 86, the assessment on day 93, the respond day 94, the short-path folds, sensitivity, and the rights and disability notes. The BLS figures were checked against their live pages. One FIRM was found: a wrong answer on item S2 was filed under an error letter that does not describe it. That FIRM is fixed. Verdict: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s07.md:42 | FIRM | key (error letter) | S2's not-yet answer "Wait for my family to choose everything." is filed under F ("Naming a wish counts as taking a step"), which does not describe it. UNIT-PLAN.md field 6 says a wrong answer is filed only under a letter whose text describes it, and that letter sets the respond-day group. | Replaced with "Get ready for high school somehow." (F). Done. |
| s07.md:48 | SOFT | item | S8's prompt ("from finding the opening to meeting the hiring team") gives away the first step (lead) and the last step (interview), so a student only needs to recall three of the five. | Optional: "Outline one plausible job search for this opening, step by step." |
| s07.md:155 | SOFT | sources | The BLS rows give no date read. The handbook figures used in D1 (forest and conservation workers; surveying and mapping technicians) and on day 85 are not named in the table, only "the federal handbook". | Add the two profiles and "read 2026-12-10". |
| s07.md:44 | SOFT | item | S3 asks about a job on the student's own plan, not a new case, and its answer depends on the local lists. This is acceptable for a K item but weaker. | none needed |
| s07.md:27 | SOFT | sensitivity | Ren's hook sets the wheelchair beside the change of plan. The sensitivity read should confirm the change does not read as caused by the disability (the text says it was caused by missing curb cuts on a map). | Sensitivity agent to confirm. |

Counts: 1 FIRM, 4 SOFT.

For the layer above: frame.md, Units table, the "Course-level check 2, year-end" row says "Samples units 4 to 6". Its own text then draws from units 1, 3 and 6, and scope-and-sequence.md and days.csv day 95 both say "units 1 and 3 to 6". Suggested change: "Samples units 4 to 6" to "Samples units 1 and 3 to 6". s07 already follows days.csv. Generator notes (unit_skeleton.py, facts view only): field 5 says "13 rows below to sample" while the table holds 14 rows, because practice 2 has two items. Practice 2 shows "(no own-word line in the standards file)", which may be worth a words line.
For the layers below: none (section plans not opened).

Checked:
- The day list matches days.csv days 85 to 94 word for word. Kinds are 4 Understanding, 4 Application, 1 Check and 1 Respond. School days 142 to 157 fall in weeks 29 to 32. Retrievals match the retrieves column.
- The codes and skills match the frame's row and cte.csv. Hands_on goes to grade 10. No assumes.
- Readiness: day 84, two items, the reteach on day 86 (5 + 5 minutes).
- The end test fits 45 minutes: 5 + 30 (14 + 6 + 6 + 4) + 5 + 5. Day 89 is 4 + 30 + 6 + 5. Day 90 is 5 + 12 + 12 + 11 + 5. Day 92 is 5 + 12 + 10 + 13 + 5. Day 94 is 5 + 15 + 20 + 5. All equal 45.
- Every teacher-judged item has look-fors and a meets and a not-yet sample. Every item is taught before day 93, and scored work is revised on day 92.
- The data items' arithmetic is correct ($10,560; 107; unknown).
- Facts checked on the live BLS pages: cartographers $81,390 (May 2025), 7% growth 2025 to 2035, about 900 openings a year; surveying and mapping technicians $54,240 with a high school diploma at entry; forest and conservation workers $43,680; 3.1% total growth for 2024 to 2034 (release of August 28, 2025).
- The APPROACH unit fields 1 to 10 are all present, including the no-study and logic model line and the four lens errors (A to D).
- The six sensitive sub-clusters and the health disclosure steps match the frame. The family's work status is never asked. The resume line uses a school address or none.
- No em dashes, US spelling, Curio Class in full, no product names.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s07.md line 42 (S2): the not-yet sample is now "Get ready for high school somehow." (F).
unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:career-exploration-grades-6-to-8:7": {"docs/courses/career-exploration-grades-6-to-8/s07.md": "18744140fa705a4f"}} -->
