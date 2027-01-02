STATUS: FAIL  
Line: section math-grade-7 2.5

I read the complete section plan, all nine supporting pieces, the unit plan, the relevant course rules and the corresponding ledger rows. The mathematical sequence, assessment coverage and response structure are sound. One allocation conflicts with the course's explicit major-work accounting rule. Correct that allocation before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u02-5.md:192 | FIRM | content | Day 31 reserves two minutes for the scaled-path test. `d031.md:69` explicitly spends the first minute finding a length, and `items.csv:314` assigns that question solely to 7.G.A.1. `frame.md:19` permits connected geometry minutes in major work only when the major-code activity and its time are explicit. `days.csv:32` claims 45 major minutes and `s02.md:26` excludes openings. That leaves at most 50 − 5 − 1 = 44 qualifying minutes as written, even crediting the entire remaining fairness discussion. | Keep the two-minute task. In its first minute require the proportional equation for actual length in meters from drawing length in centimeters, then evaluate it at 17. Name 7.RP.A.2c explicitly for that minute. Retain the remaining 45 seconds for conditions and 15 for checking. Update the item and day together. |
| u02-5.md:5-7 | SOFT | other | The header omits the day range, counts by kind and the planning status requested by `UNIT-PLAN.md:238-239`. The linked facts and subsequent day blocks make the scope recoverable. | Add Grade 7 math, unit 2, days 30 to 33, two Application days, one Check and one Respond, and “A plan, not a lesson.” |
| opener.md:10-18 | SOFT | content | The opener explains the mathematical models and return routine but leaves the error register almost entirely to the individual days. `LESSON-DAY.md:32-35` calls for the register in plain words on the opener. | Add a compact A to H reference pairing each error with its first corrective move from section field 4. |
| u02-5.md:149 | SOFT | handoff | The general instruction to return every set at the next opening obscures the distinction between returning the cleaning slip on day 32 and acting on it on day 33. Field 4 and the day pages give the correct sequence. | Add an explicit exception for exit 31, with private reading on day 32 and repair on day 33. |
| u02-5.md:282 | SOFT | other | The remaining-work list still calls for graphs, school records, the assessment and response choices that are present in the section folder. | Replace those entries with any remaining production or print-verification work. Retain the Spanish family-note entry only if it remains outstanding. |

Counts: 1 FIRM, 4 SOFT

Data fixes for the lead:

- `items.csv:314`, `s02-P31-6`. Preserve the goal from `days.csv:32`, “Compare two supplied water-use plans and state which assumptions make the comparison fair,” and the task from `s02.md:236`, “justify equal-task and constant-setting assumptions.” Change `code` to `7.RP.A.2c` and `skill` to `m7-proportional-equations`. Retain the scale connection in the stem. Replace the first two sentences after the practice label with “A path measures 17 cm at 11 m per cm. Write a rule for actual meters L from drawing centimeters c and find the actual length.” Keep the two fairness questions. Begin the answer with “L = 11c, so L = 187 m.” Retain the remaining answer and computation. Increment version 2 to 3.
- `wrongs.csv:284`, `s02-P31-6`. Expand the existing addition example to “L = c + 11, so the path is 28 m.” Retain error A, computation and the separate fairness note.

For the layer above: none. The day 31 allocation can be met without reducing the unit's requirements or changing its minutes.

For the layers below: Carry the first finding into `d031.md:69,92,97` and the corresponding student and home question. Preserve the existing two minutes on every route. The days report records the remaining day-specific observations.

Checked / not checked:

- Read the complete unit and section plans, all nine pieces, relevant frame and scope lines, course defaults, engine and lesson rules, and the named CSV records. Checked the diagram coordinates, table entries, packet counts and response spaces in source.
- Confirmed that E1 and E2 and E4 belong to section 2.4, E3 belongs to section 2.2, and the section administers all 17 scoring components.
- Verified the credited open preparation narratives for [Four Representations](https://im.kendallhunt.com/MS/teachers/2/2/14/preparation.html) and [Using Water Efficiently](https://im.kendallhunt.com/MS/teachers/2/2/15/preparation.html). Both support the stated adaptation purposes and carry CC BY 4.0 licensing.
- The section's missing-label, skipped-row and curvature error hypotheses are explicitly marked from memory. I did not treat their frequency as established evidence.
- Both requested day-shape reports found zero engine mismatches. The filtered lesson check initially stopped because the sandbox had no writable temporary directory. Its nonprinting rerun exited 1 repository-wide but reported zero failures in every section 2.5 file. The scoped check also reported zero failures. `frame.py check math-grade-7` reported zero failures.
- No rendered print verification or classroom trial. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-7:2.5": {"courses/math-grade-7/u02-5/bands.md": "93fee506907c1ff3", "courses/math-grade-7/u02-5/cleaning.md": "383f5a81fe3de78f", "courses/math-grade-7/u02-5/components.md": "f2a7ac3992b4a562", "courses/math-grade-7/u02-5/evidence-retry.md": "0e3c2d2f330c20d6", "courses/math-grade-7/u02-5/graph-30.md": "4a9ead91727452a0", "courses/math-grade-7/u02-5/graph-31.md": "9b23d6a9726f57e8", "courses/math-grade-7/u02-5/graph-33.md": "17006692a525a556", "courses/math-grade-7/u02-5/linked.md": "6ff20de4e4ce3e3c", "courses/math-grade-7/u02-5/opener.md": "ab5e4376f43927ae", "docs/courses/math-grade-7/u02-5.md": "3cd8d57a711f955b"}} -->
