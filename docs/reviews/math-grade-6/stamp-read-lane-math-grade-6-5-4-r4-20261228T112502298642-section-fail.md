STATUS: FAIL
Line: section math-grade-6 5.4

I read the complete section plan, all nine pieces, the unit plan, the relevant course rules and ledger rows, and the incoming and outgoing handoffs. The assessment covers both standards, preserves independent evidence and assigns fresh retries. One FIRM remains in the day 95 independent-work design. The section needs a fix before Claude’s final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u05-4.md:147–152` | FIRM | engine | `ENGINES.md:108` requires Respond independent work on a parallel case, never the same item. Lines 147–151 reserve only 3½ of the 15 minutes for a fresh case. The first 8 + 3½ = 11½ minutes revisit the original assessments, whose short numerical key students may already have seen. Even crediting all 3½ fresh minutes gives less than the 13-minute independent floor. The separate ten-minute exit cannot supply those minutes. The same design appears in `d095.md:55–68`. | Make the assigned parallel case the basis of the independent revision. Give 13 minutes to reconstruct the corresponding calculation, explain the repaired step and verify independently, then two minutes to transfer the correction to the original record. Use the five Share minutes to review the remaining flagged entries and collect revisions. Preserve the separate unseen E95 card. Update the nine practice rows and both classroom and home directions together. |
| `u05-4.md:125` | SOFT | content | When attempts are outstanding, students estimate result sizes from lists containing only their answers. The original operands have been collected. Rounding a recorded answer gives little independent evidence that its magnitude makes sense. | Have students retain the horizontal expressions alongside their results on private scrap. Use the same two minutes to estimate from those expressions, followed by three minutes to identify discrepancies. Collect the scrap privately. |
| `u05-4.md:163` | SOFT | timing | The scoring allowance assumes two changes per student and enough identical ratings to reduce 45 fields to 20 marks. At the stated rates, three changes and 25 marks would take 45 + 25 + 10 = 80 seconds per student, or 40 minutes for 30, before the ten-minute retry sort. This is a workload risk, not a demonstrated classroom timing failure. | Keep the stated average, but add an overflow rule. Reserve another 15 seconds per additional changed entry and one second per additional rating mark, and spread overflow over another marking period without delaying the day 96 retry return. |

Counts: 1 FIRM, 2 SOFT

Data fixes for the lead: For the independent-work fix, expand the `items.csv` stems, answers, computed values, look-fors and samples for the following existing practice IDs. Retain each current targeted question and require the surrounding calculation and an independent check. Increment the affected versions. Keep the E95 rows unchanged.

| Item | Calculation to complete | Correct result |
|---|---|---|
| `s05-P95-2` | 9.36 + 0.825 | 10.185 |
| `s05-P95-7` | 6.003 − 2.418 | 3.585 |
| `s05-P95-8` | 1.32 × 0.7 | 0.924 |
| `s05-P95-3` | 2.09 × 1.15 | 2.4035 |
| `s05-P95-4` | 32,240 ÷ 62 | 520 |
| `s05-P95-10` | 6.93 ÷ 21 | 0.33 |
| `s05-P95-9` | Share 31 meters among nine teams | 3 4/9 meters each |
| `s05-P95-5` | 13.23 ÷ 0.63 | 21 |
| `s05-P95-11` | 736 ÷ 23 | 32 |

For the layer above: `s05.md:100` assigns twenty revision minutes. Clarify that these include written revision through parallel calculations and transfer to the initial papers. If twenty minutes exclusively on the original papers are required, the Respond engine cannot also receive its independent parallel-work floor within the allocated 50 minutes. Preserve the original evidence and the separate changed retry.

For the layers below: Carry the independent-work fix into `d095.md:55–68,95,130–152`. The separate no-copy delivery fault and home directions appear in the days report.

Checked / not checked:

- Read `lessons.txt` first, the complete section plan, opener, short key, four-route sheet, and all six retry masters. Checked the Algorithm record against its 45 scored fields.
- Checked `s05.md` in full, the specified frame and scope passages, DEFAULTS, ENGINES, LESSON-DAY, UNIT-PLAN rules and section fields, and AGENTS.md read rules.
- Checked all three `days.csv` rows and relevant items, wrong answers, standards parts, errors, materials, handbacks, ledger and source-map rows. The day 92 handoff reaches day 95. Section 6.1 plans the day 96 return, parallel algorithm practice and further repair.
- Both verbose `dayshape.py` reports returned zero engine findings. The printed shape sets the Respond floor at 13 minutes. The mechanical report does not resolve whether the work is genuinely parallel.
- The standard verbs agree with [6.NS.B.2](https://www.thecorestandards.org/Math/Content/6/NS/B/2/) and [6.NS.B.3](https://www.thecorestandards.org/Math/Content/6/NS/B/3/). The [first-edition lesson 6.5.14 preparation page](https://im.kendallhunt.com/MS/teachers/1/5/14/preparation.html) supports the operations, measurement-diagram structure and CC BY 4.0 credit. No protected assessment material was consulted.
- The error predictions are marked from memory in the plan and error register. Timing estimates are untested. No verdict rests on an earlier review.
- No image-quality judgment, classroom trial or full independent key read was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:5.4": {"courses/math-grade-6/u05-4/key-94.md": "20e7308091f0984b", "courses/math-grade-6/u05-4/opener.md": "da6aa96dc8f69be6", "courses/math-grade-6/u05-4/retry-1.md": "0c436bd5cb9624f2", "courses/math-grade-6/u05-4/retry-2.md": "fc4eb03b57e5457e", "courses/math-grade-6/u05-4/retry-3.md": "052ed5dc5b4d6192", "courses/math-grade-6/u05-4/retry-4.md": "751505a5dd154ad7", "courses/math-grade-6/u05-4/retry-5.md": "5a2156ea37e9d695", "courses/math-grade-6/u05-4/retry-6.md": "11dcbfb96bf07d97", "courses/math-grade-6/u05-4/routes.md": "4d95430af8125a19", "docs/courses/math-grade-6/u05-4.md": "072ecedfad152895"}} -->
