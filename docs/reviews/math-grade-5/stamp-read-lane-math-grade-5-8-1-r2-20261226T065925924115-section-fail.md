STATUS: FAIL
Line: section math-grade-5 8.1

I read the complete section plan, all 13 accompanying pieces, the unit plan, the applicable course rules and the relevant data rows. The mathematical sequence supports both powers of ten and metric conversion. Two FIRM findings prevent advancement to the final read. The day 112 key accepts an explanation supplied by the question itself, and the day 110 repair depends on a correction the preceding day does not guarantee.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u08-1.md:42-44`, `key-exits.md:16,20`, `exit-112.md:11`, `exit-112-large.md:11` | FIRM | key | E112 asks why the digits move two places. The stem supplies “1 meter = 100 centimeters.” The key explicitly accepts that same relationship as the explanation. A student can copy the given equality after writing “two places” without explaining the distance shifted. This conflicts with the day 112 goal and the section's own instruction at line 128. | Keep the question and conversion equality. Require two factors of ten, two successive tenfold changes or an equivalent place-value explanation. State that repeating the supplied equality alone does not explain the shift. Make the same change to the unit plan and item row. |
| `u08-1.md:90,93` | FIRM | handoff | Day 110 assumes a corrected step in each flagged student's folder. Day 109 collects the rewritten check and records exit scores privately. Its Tomorrow instruction guarantees the exit sheet in the folder and a small-group list, without guaranteeing a corrected exit step. Its 45-minute path explicitly omits the rewritten part (`d109.md:82,103,130,141`). | Return the actual exit sheet. Have students mark the place or operation they need to revisit. During the first ten practice minutes, use the first two minutes to reconstruct and check that step with the flagged group and the remaining eight to rebuild the inverse equations. Retain ten minutes for the missing row. |
| `u08-1.md:56-67,125-126` | SOFT | content | The error table omits I, although `wrongs.csv:1196,1201` identifies using 100 instead of 1,000 on two day 112 tasks. The kilometer model already provides a way to address it. | Add I to field 4. Contrast 149 meters with 1,490 meters for 1.49 kilometers. Have students label the conversion arrow with 1 kilometer = 1,000 meters and trace three shifts during the existing kilometer model. |
| `u08-1.md:156` | SOFT | ladder | The return of the grade 4 two-column table is assigned to day 112. The ledger places it on day 113 (`ledger.csv:758`), where students actually construct the table. Day 112 uses paired scales. | Name the measurement scale on day 112 and the two-column table on day 113. |
| `key-exits.md:10-18` | SOFT | key | Correct answers and misconception examples run together. In particular, “It doubled” immediately follows the correct tenfold explanation. The letter identifies it for a reader familiar with the register, but the distinction could be much clearer. | Introduce each incorrect response with “Wrong example” and its error letter. Keep the correct answers unchanged except for X112's explanation rule. |
| `quick-record.md:10` | SOFT | other | H means “has it” on the quick record and also means the specific doubling misconception in the unit register. The record offers no distinct place for the error letter used in later grouping. | Use a check mark for “has it” and reserve letters for errors. Add a short instruction to record an error letter alongside the pile symbol when applicable. |

Counts: 2 FIRM, 4 SOFT.

Data fixes for the lead:

- `data/plans/math-grade-5/items.csv:414`, `s08-X112`. Replace `answer` with “10². 246 centimeters. Two places left because 100 = 10 × 10 and each factor of ten shifts the digits one place left.” Update `steps` to require a factor or place-value explanation for the distance shifted. Replace the corresponding positive `samples` text. Retain the existing stem, numerical computation, misconception and ID. Increment the item version.
- No change to `days.csv`, `parts.csv` or the handback minutes is needed for these fixes.

For the layer above:

- `s08.md:98,119`. Retain the general rule for explanations about unit size or conversion direction. Add an exception for a question asking **how far digits shift and why**. Remove the alternative accepting the given meter-centimeter relationship alone on day 112. The `days.csv:113` goal requires explaining digit shifts with powers of ten.
- `s08.md:109` and `scope-and-sequence.md:164`. Reconcile the shorter-period instructions. The scope specifies 5 + 10 + 15 + 10 + 5 = 45 minutes. The unit specifies 5 + 8 + 18 + 6 + 8 = 45 minutes, with the 18 practice minutes including guided work. The day pages follow the unit's allocation. Identify the approved distribution explicitly, preserving the independent-work floor, required retrieval and exit evidence.

For the layers below:

- Day 110 must provide a correction step that actually exists or is made during the lesson.
- Day 112 must require a genuine explanation of the two-place shift and complete the centimeter retrieval before accepting the response.
- See the days report for the remaining day-specific recommendations.

Checked / not checked:

- Read `lessons.txt` first, the complete section and unit plans, every accompanying piece, the specified engine and lesson rules, course defaults, applicable frame and scope lines, and relevant ledger, source, material, item, wrong-answer, error, standards and handback rows.
- Both verbose day-shape reports ran. Neither named section 8.1 or days 110 through 113. The reported faults concern earlier units.
- The normal lesson check stopped because the sandbox could not provide a temporary directory. The rerun without browser rendering reported zero failures on all 13 section pieces and four days. `frame.py check math-grade-5` reported zero failures. Printed page fit remains unverified.
- Checked the 22 unit-record decisions, the unscored customary product, the separate exit record and the protected day 117 examples. The fifth power and its value are absent from section teaching and practice.
- Verified the public base lessons [Place Value Patterns](https://im.kendallhunt.com/k5/teachers/grade-5/unit-6/lesson-1/lesson.html), [Powers of 10](https://im.kendallhunt.com/k5/teachers/grade-5/unit-6/lesson-2/lesson.html), [Metric Conversion and Multiplication by Powers of Ten](https://im.kendallhunt.com/k5/teachers/grade-5/unit-6/lesson-3/lesson.html) and [Metric Conversion and Division by Powers of Ten](https://im.kendallhunt.com/k5/teachers/grade-5/unit-6/lesson-4/lesson.html). Their public purposes and license notices support the cited adaptations. Checked the [CC BY 4.0 license](https://creativecommons.org/licenses/by/4.0/).
- The misconception register is explicitly from memory. I found no independent evidence of misconception frequency or classroom timing. The timings remain untested.
- No rendered-art quality review, login-gated source review or classroom trial was undertaken.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-5:8.1": {"courses/math-grade-5/u08-1/exit-110-large.md": "b5e31432e69120e7", "courses/math-grade-5/u08-1/exit-110.md": "51aa36dc44affaa2", "courses/math-grade-5/u08-1/exit-111-large.md": "4598d928ba88d887", "courses/math-grade-5/u08-1/exit-111.md": "5b80a163464b9e82", "courses/math-grade-5/u08-1/exit-112-large.md": "0d8b52ad9a002b3f", "courses/math-grade-5/u08-1/exit-112.md": "4f04bbe5cbede227", "courses/math-grade-5/u08-1/exit-113-large.md": "835a72ad549adbfd", "courses/math-grade-5/u08-1/exit-113.md": "1c3adfee1a685819", "courses/math-grade-5/u08-1/family.md": "809a1ff32b30a052", "courses/math-grade-5/u08-1/key-exits.md": "a6d7dbdcd5146f4b", "courses/math-grade-5/u08-1/opener.md": "7f7cfc962a11b561", "courses/math-grade-5/u08-1/quick-record.md": "0149e9f44485866b", "courses/math-grade-5/u08-1/record.md": "c91e78d5c0767ed0", "docs/courses/math-grade-5/u08-1.md": "d61e97179ff67017"}} -->
