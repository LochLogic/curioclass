STATUS: PASS
Line: unit calculus 11

I read s11.md in full with its rendered facts, the Calculus frame and scope, the 13 day rows, the relevant progression rows and handoffs, the named prerequisite standards and the shared math guidance. As found, the plan failed on an inaccurate account of the assessment and an incorrect instruction for repairing a substitution error. The prompts and keys themselves held up.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s11.md:29 | FIRM | Assessment evidence | The overview counts items 3 through 6 as showing where expansions converge. Item 5 asks only for two general terms and their starting indices. Its key gives no interval. | List 3, 4 and 6 for intervals and 5 and 6 for transformations. |
| s11.md:137 | FIRM | Mathematical repair | Error M directs students to square the whole input for a general kth term. For k = 3 and x = 1 this gives 49 instead of −343 before division by 3!. | Raise the entire substituted expression, including its coefficient, to the kth power. |
| s11.md:84 | SOFT | Language support | “Stays below” suggests a strict inequality. In item 2 the derivative magnitude equals the proposed bound at zero. The key correctly allows equality. | Use “Throughout ___ the magnitude is at most ___ because ___.” |
| s11.md:97 | SOFT | Exit transfer | Reordering the five function names changes little about the independent writing task on day 152. | Ask for the five series with a new indexing condition, such as starting the sine sum at k = 1. |

Counts: 2 FIRM, 2 SOFT.

For the layer above: none
For the layers below: none

Checked:
- All 13 day-list rows matched days.csv word for word. Sections split after 149. Counts are 7 understanding, 1 fluency, 3 application, 1 check and 1 respond. Day 145 retrieves polynomial arithmetic for ten minutes through the Precalculus handoff. No readiness check is due. Day 158 reuses the dated record unscored.
- Checked the owned clauses against the progression and frame, CUR-CA.28 as prior learning, A-APR.A.1 and A-SSE.A.1a as context, the carried graph and table, MP6 and MP7, language goals, all 11 exit shapes, item ownership and the look-fors and paired samples for 2, 3 and 6.
- Recomputed the retrieval product 6x² + 19x − 77, the sine estimate 0.564 with bound 0.0054 and the integral estimate 23/30 with bound 1/42. Three terms for the exit integral give 129/320 with bound 9/1792.
- Solved all six assessment prompts. The log errors round to 0.026856, 0.004394 and 0.000815. The exponential cubic gives 0.7405 with bound 0.0003375. Item 3 gives [−11, −1). Checked the five standard sums in item 4 and the substitution and multiplication in item 5. Item 6 gives (−4, 4) for the derivative and [−4, 4) for the integral.
- For 30 simultaneous writers the six items take 7 + 7 + 5 + 8 + 3 + 7 = 37 minutes as planned. Day 156 totals 5 + 37 + 5 + 3 = 50. Marking takes 30 × 5 = 150 minutes after class. Day 157 totals 5 + 2 + 5 + 8 + 27 + 3 = 50.
- Checked device counts, calculator and paper routes, safety, family note, print estimate and archive attribution against the frame and rendered source placements. No real-world data needed outside verification.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. Field 2, line 29 now maps the interval and transformation evidence to the prompts that elicit it. It also separates endpoint work from the day 155 tail bound.
2. Field 7, line 137 now uses the kth power. Substituting −7x² gives (−7)ᵏx^(2k), matching item 5 before division by k!.

unitplan.py check: 0 failures on s11.md. Result after fixes: PASS.
<!-- read-hashes {"unit:calculus:11": {"docs/courses/calculus/s11.md": "20ab966d8cee2632"}} -->
