STATUS: PASS
Line: unit statistics 06

I read the full Unit 6 plan and rendered facts against the frame, scope and sequence, daily rows, progression and one-hop prerequisite, course defaults, unit fields, high school rubric and both lenses. As found, four faults affected the bias model, practice placement and the feasibility of the sitting and retry. The corrected plan keeps all parts of CUR-ST.11 and the original schedule.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:22,92 | FIRM | Model | The day 81 map shifts dots by a common amount while the lesson multiplies estimates by 0.9. Translation preserves spread and this rescaling reduces it. | Rescale in both places and separate signed bias −0.04 from the 10% reduction in standard deviation. |
| s06.md:26 | FIRM | Placement | The scope places MP5 on day 84 with the applet beside the paper path. The plan locates it on day 85 with bins instead. | Compare pooled paper results to applet runs and explain the effect of more repetitions on day 84. Retain the county counterexample on day 85. |
| s06.md:58,60,62 | FIRM | Feasibility | The sitting directs students to draw and record a realized fraction and to sample spool lengths. Population summaries supply neither the draws nor the list. The key scores sampling distributions. | Specify hypothetical samples for all three designs and ask students to analyze them without taking draws. |
| s06.md:120 | FIRM | Paper path | The day 89 retry requires normal probabilities in four minutes per case. Its listed deck and simulation tool give no normal areas, and the paper sheet supplies only populations and a simulation display. | Include labeled lower-tail areas for several z scores and use easy square roots. Students still calculate standard errors, standardize and choose tails. |
| s06.md:22,93 | SOFT | Transfer | Digit pairs in practice could leave the same distribution for the exit, or require 100 ordered pairs in five minutes. | Reserve a fresh uniform set of three digits for the exit, giving nine ordered pairs. Fixed on line 22. |
| s06.md:62,72 | SOFT | Scope of prompt | Three sample sizes precede item 3's request for both new errors. | Label the delay case for item 4 only. Fixed on line 62. |
| s06.md:98 | SOFT | Exit | Two independent tails make the five-minute exit tight. | Use a single fresh probability with a method choice and mix both kinds during practice. |

Counts: 4 FIRM, 3 SOFT.

For the layer above: none
For the layers below: none

Checked:
- All 11 day rows matched word for word. Verified sections 6.1 and 6.2, day 79 retrieval after the hook, 45 pooled samples, ownership, models, language, devices and sealed coins. Check 2 carries day 88 unscored. Day 149 samples CUR-ST.11. No owned CCSS code.
- Recomputed eight and five percentage points for retrieval. On the sitting the expected counts are 51.84 and 92.16. Standard errors are 0.04 and 2 meters, then 0.02 and 1 meter. Direct-cutoff normal tails round to 0.0668 and 0.1587. Delay means are 1 and 13/3 minutes, with 0.3 expected long waits. Biases are 0 and +0.03. Checked each teacher judgment, both samples, error routes and exit shapes.
- The linked archive PDF did not open in the web tool. Recalculated from the publisher's [other edition, table 7.4](https://openstax.org/books/introductory-statistics-2e/pages/7-5-central-limit-theorem-cookie-recipes). The 60 observations give mean 3.5667 days, population spread 2.1476 days and 25 lasting at least five days. Both expected counts exceed ten at n = 64.
- Day 79 fits 5 + 3 + 10 + 17 + 5 + 5 + 5 = 50 for 15 simultaneous pairs. Day 88 fits 5 + 10 + 9 + 7 + 8 + 4 + 5 + 2 = 50 with 30 × 3 minutes of private marking afterward. Day 89 fits 5 + 8 + 7 + 5 + (4 + 4 + 3 + 3 + 3) + 3 + 5 = 50.
- unitplan.py check before and after printed PASS docs/courses/statistics/s06.md. No section lines for this unit.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. Lines 22 and 92 now use the same transformation. Its center is 0.9 × 0.4 = 0.36 and its spread is 0.9 times the original.
2. Line 26 places the MP5 comparison on day 84.
3. Lines 58, 60 and 62 make the given designs sufficient for every scored calculation.
4. Line 120 provides the numerical inputs for independent paper retries within the 17 minutes.
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.
<!-- read-hashes {"unit:statistics:6": {"docs/courses/statistics/s06.md": "9908a09241c8db79"}} -->
