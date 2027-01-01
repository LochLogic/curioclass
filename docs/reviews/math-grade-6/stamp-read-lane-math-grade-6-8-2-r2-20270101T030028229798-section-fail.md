STATUS: FAIL  
Line: section math-grade-6 8.2

I read the complete section plan, all four pieces, the unit plan, the relevant course rules and data rows, and both daily pages. The histogram mathematics, progression from scaled graphs, and ordinary two-day sequence hold together. One FIRM remains on the compressed schedule. The plan requires the same complete description in practice that it explicitly reserves for the exit.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-6/u08-2.md:29,73,93` | FIRM | content | Line 29 reserves the full single-display description for E146. Line 73 requires students to describe shape, cluster, gaps and spread on their own single histogram immediately before E146. `items.csv:1845`, P145-15, implements precisely that four-feature task. This contradicts the section's own reservation, the practice-shape rule in `UNIT-PLAN.md:200` and the distinction in `s08.md:103`. The data differ, so this is a practice-shape fault, not a copied answer. | Keep the two-minute synthesis. Have students describe the shape and decide whether an internal gap exists on their three-bar graph, citing the heights. Have them mark the occupied span and cluster separately during the preceding construction check. Retain all four features together on E146. Update P145-15 and the opener's combined-route directions consistently. |
| `docs/courses/math-grade-6/u08-2.md:66,87,89` | SOFT | content | The plan calls the measurements band widths and refers to the shortest band. Grouping grid and Histogram cards consistently measure paper widths. The numbers agree, but teachers must infer that these are the same objects. | Use “paper widths” and “minimum paper width” throughout the plan and identify the paper bands consistently in the case ledger. |
| `courses/math-grade-6/u08-2/opener.md:44-45` | SOFT | other | The opener gives useful changed cases and answers for the later stars, but those particular questions have no matching practice rows on days 147 and 148. The handback ledger records their routing, not their complete questions and keys. `LESSON-DAY.md:54-58` requires question rows. | When integrating the receiving pages, give the construction and gap stars their own practice IDs, stems, look-fors and wrong examples. Reference them from the corresponding Teach parts. Keep the opener as the explanation of the routes. |

Counts: 1 FIRM, 2 SOFT

Data fixes for the lead:

- `items.csv`, `s08-P145-15`, retain the ID and increment version 1 to 2. Replace the stem with “Describe the shape of your three bars. Is there an internal gap? Use the bar heights as evidence.” Replace the answer, required look-fors and meeting sample with “The first two bars tie at height 2, followed by a bar of height 1. There is no internal gap because all three bins are occupied. Accept evidence consistent with the student's own bars.” Retain the center-only nonmeeting example and error Q.
- `ledger.csv:1786`, case “Band widths at eighteen”, clarify the case as paper-band widths.
- For the later star questions, add practice rows on days 147 and 148 when the receiving pages are integrated, using the changed givens and answers already specified in `opener.md:44-45`. Keep the existing handback rows and their separate time allocations.

For the layer above: none. `scope-and-sequence.md:160` explicitly allows the fold and calls for shape and gaps on the constructed histogram. The correction preserves that instruction and the original exit evidence.

For the layers below: Day 145 needs the compressed-route correction identified above. Day 146's promised separate repair slots conflict with the receiving instructions on days 147 and 148, as detailed in the days report.

Checked / not checked:

- Read all eleven section fields, `group.md`, `histograms.md`, `display-146.md`, `opener.md`, and the full `s08.md`. Checked the pertinent frame, scope, defaults, engine and lesson rules, standards, materials, errors, handbacks, item, wrong-answer and source-map rows.
- Verified the scaled graph gives 6, 12 and 15 papers. The model histogram gives 7, 2 and 4. The lower drawing check gives 2, 2 and 1. A gives 2, 6, 6 and 2, B gives 1, 2, 4 and 9, and C gives 3, 0, 8 and 5. Both Display 146 copies show 1, 5, 4, 0, 0 and 1. The embedded student graphs match their separate pieces.
- Checked the published base lessons and their attribution notices against [Interpreting Histograms](https://im.kendallhunt.com/MS/teachers/1/8/6/preparation.html), [Using Histograms to Answer Statistical Questions](https://im.kendallhunt.com/MS/teachers/1/8/7/preparation.html) and [Describing Distributions on Histograms](https://im.kendallhunt.com/MS/teachers/1/8/8/preparation.html). The adaptations and sequence are supported. The section's error predictions are explicitly from memory. The numerical checks here were recomputed.
- Both verbose day-shape reports returned zero engine exceptions. The frame check returned zero failures.
- The full filtered lesson check stopped because the sandbox had no writable temporary directory. The scoped equivalent with Chrome printing disabled reported zero failures on the four pieces and both days.
- Checked source-level geometry and response-space provisions. Actual print pagination, duplex alignment and handwriting fit remain unverified. No classroom timing was observed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:8.2": {"courses/math-grade-6/u08-2/display-146.md": "58d3d9cb4b132ade", "courses/math-grade-6/u08-2/group.md": "e564057c2d1bcd18", "courses/math-grade-6/u08-2/histograms.md": "02f1e6c4c18d2add", "courses/math-grade-6/u08-2/opener.md": "dacfe6efe89178d8", "docs/courses/math-grade-6/u08-2.md": "72825709cc1f8962"}} -->
