STATUS: FAIL
Line: unit computer-science-grade-11 2

I read docs/courses/computer-science-grade-11/s02.md in full, both on its own and as plan_facts renders it. I checked it against the frame's unit 2 row, Seams (g10-analyze-code, g10-apis-docs), Models carried, Devices and Course order; the scope and sequence's unit 2 section and the day 34 sample; days.csv days 9 to 22; progression rows g11-evaluate-vs-spec, g11-evaluate-generated-code, g10-analyze-code and g10-apis-docs; the subject APPROACH, STANDARD, lens, UNIT-PLAN and DEFAULTS; and the lines for HS-PRO-TR-19, HS-PRO-RD-18, HS-PRO-PD-14 and S1-SWD-TR-07. The plan agrees with the layers above: the day span, the sections, the kinds (5 understanding, 6 application, 1 check, 1 respond), the codes, the device days 13, 14, 15, 18 and 20, the six unplugged days, the day 9 readiness check, the retrieval rows for days 10, 11, 14, 17 and 18 to 20, and the test-table use in unit 4. I traced every program. On the hook, `due <= today` lists 7 and 8. On [4,9,9], sorted(set) gives 4 and sorted gives 9. `length` rejects 36 because of `< 36`. `peak` sorts the queue in place, so [35,25] becomes [25,35]. Every key is right. One fault was found: day 21 opened with a three-minute prediction task before the check sitting. APPROACH ("How a day opens") says a check sitting opens with settling and instructions, not a retrieval task. That was FIRM, and it is fixed. Verdict after the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:50 | FIRM | contradicts the layer above (APPROACH "How a day opens") | The day 21 check sitting opened with "a prediction on an earlier checkout call" (a retrieval task) and put settling inside the 40 minutes. | Fixed: "Three minutes to settle and give instructions before the sitting (no retrieval task opens a check sitting) ... In a 40-minute period give the instructions as sheet one goes out and collect at the bell. Inside the sitting allow five to read". |
| s02.md:147 | SOFT | tools field | The [course tool asks](TOOL-ASKS.md) link points to a file that does not exist yet. | Mark it "(planned)" until TOOL-ASKS.md exists. |
| s02.md:44 | SOFT | error letter | The day 20 retrieval files "a blank checkout followed by listing" under C (isolated tests called integration). The fit is loose: the miss is a list that stays unchanged. | File it under C only if the prompt asks students to label the test unit or integration. Otherwise use E. |
| s02.md:94 | SOFT | coverage | Item 4 judges the responsible-values part only through access and messages. The privacy value the class set is not sampled. Allowed, since the frame's prompt is "correctness, use and values". | Optionally add one line to the cutter specification about what the queue display may show. |
| s02.md:22 | SOFT | wording | "carrying day 21 unscored" is unclear. | Write "in forms not given on day 21". |
| s02.md:56 | SOFT | item stem | Item 1 calls the suggestions "AI" suggestions. The course elsewhere says "generated". | Write "saved generated suggestion". |

Counts: 1 FIRM, 5 SOFT.

For the layer above: none
For the layers below: none (no section plans exist for unit 2)

Checked:
- Header days, school days, weeks, sections and kinds against days.csv.
- Field 2: parts in our own words, limits (~HS-PRO-PD-14 sampled only), practices CT6, CT7, CT9, HCD11, ESR2 and IC5 each with its day, the anchor shown, withdrawn and first built alone, and six unplugged days counted.
- Field 4: the "Given:" day 9 line, the keys (spread gives 6 and -2; count_of gives 2), at least half the items serving 2.1, the reteach on days 10 and 17 (3 + 5 + 2), and the retrieval rows against days.csv `retrieves`.
- Field 5: every item traced and keyed, the minutes (3 + 40 + 2; 5 + 4 + 11 + 6 + 5 + 6 + 3), every part the frame names prompted, owners, assessment only after teaching, and meets and does-not-meet samples.
- The goal map, the error register, and the day 22 minutes (5 + 5 marking + 25 + 10 readiness; repeat 3 + 8 + 4 + 4 + 4 + 2 = 25).
- Field 8: the tool's jobs, the four paths and the device minutes (3 + 3 + 33 + 2 + 4), the $6 supplies, the technical staff and safety lines.
- Fields 9 and 10, including the sensitivity notes for days 10 and 16.
- unitplan.py check: PASS.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s02.md:50, day 21: the retrieval opening was replaced by three minutes of settling and instructions before the sitting, the shorter-period line was reworded, and the minutes inside the sitting are unchanged (5 to read + 35 = 40).
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:computer-science-grade-11:2": {"docs/courses/computer-science-grade-11/s02.md": "38f71e1f8e48232d"}} -->
