STATUS: PASS  
Line: section math-grade-6 8.3

I read the complete section plan, opener, Sharing places, Balance arrows and Distance cards against the complete unit plan, relevant course rules, ledger rows and all four days. The progression from equal sharing through balance to average distance and comparison is sound. The four exits preserve the unit's intended evidence, and the ordinary and combined schedules provide separate repair slots. The section is ready for Claude's final read. Two small discrepancies remain in the plan. The day-level key faults are reported separately.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-6/u08-3.md:25` | SOFT | content | Field 3 lists H for E148 but omits G, the second diagnosed wrong answer in `wrongs.csv:1686`. The day and its receiving repair already recognize both. | Add “Dividing nine by the two distinct sizes gives 4.5 counters and loses a sharing place (error G).” |
| `docs/courses/math-grade-6/u08-3.md:156` | SOFT | other | The decimal multiplication is written as 3.6 by 1.7 here and 3.6 by 1.70 in `items.csv:1829`. The values and product agree, but the printed representations differ for a standard-algorithm exercise. | Change the plan to “Multiply 3.6 by 1.70 for 6.12.” |

Counts: 0 FIRM, 2 SOFT.

Data fixes for the lead: none for the section plan and pieces.

For the layer above: none.

For the layers below: Correct the day 147 starred construction key and clarify which construction its written synthesis assesses. See the days report.

Checked / not checked:

- Read `lessons.txt` first, then the specified planning, engine, daily-page and repository rules. Read all four section pieces, including the numerical positions, repeated dots, labels and blank plotting grids in their SVGs.
- Checked `days.csv` in all columns for 147 to 150 and the relevant items, wrong answers, standards parts, errors, materials, handbacks, ledger, visibility and source-map records.
- Verified the four exit stems against their item rows word for word. The section owns no end-of-unit assessment items. Its preparation for P1d, P1h and F4 agrees with `s08.md:61,66,91`.
- Checked the base-text sequence and attribution against [Lesson 9, Mean](https://im.kendallhunt.com/MS/teachers/1/8/9/preparation.html), [Lesson 10, Balance Point](https://im.kendallhunt.com/MS/teachers/1/8/10/preparation.html), [Lesson 11, Variability and MAD](https://im.kendallhunt.com/MS/teachers/1/8/11/preparation.html) and [Lesson 12, Comparisons](https://im.kendallhunt.com/MS/teachers/1/8/12/preparation.html). The adaptation uses supplied paper-object data and follows the planned conceptual sequence. The predicted errors are identified as from memory in the plan and error register.
- The plans engine report found zero exceptions. The course frame and direct course plan checks found zero failures. Direct piece checks and additional piece gates found zero failures.
- The opener has 818 prose words by `lesson.words()`, within its 1,200-word limit.
- Checked the combined calendar against `scope-and-sequence.md:160` and the section 8.2 opener at lines 40 to 57. The two incoming exits have separate five-minute slots, and the older starred attempts retain separate minutes.
- No classroom trial, rendered print inspection or independent blind key read was performed. The prescribed full lesson check did not finish in the sandbox. Direct checks of the named files and the frame check supplied the structural fallback.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:8.3": {"courses/math-grade-6/u08-3/balance.md": "f1bc67527880526a", "courses/math-grade-6/u08-3/distance.md": "05729151643a3953", "courses/math-grade-6/u08-3/opener.md": "8673441166cb8a56", "courses/math-grade-6/u08-3/sharing.md": "c0534364bc4df3cd", "docs/courses/math-grade-6/u08-3.md": "853af86a3556748e"}} -->
