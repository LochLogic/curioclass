STATUS: FAIL
Line: section math-grade-5 10.2

I read the complete section plan, all seven supporting pieces, Unit 10, the applicable course rules and the relevant data rows. The mathematics, inclusive definitions, assessment progression and reserved figures are sound. One FIRM remains in the allocation of independent work for students receiving repairs. The section needs that correction before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u10-2.md:101,118,135,152` | FIRM | engine | `ENGINES.md:54,91,155-156` and `DEFAULTS.md:6` require 15 minutes of genuine independent work. Day 139 assigns a student needing both repairs 1 minute opening the folder, 9 minutes with the sort group and 5 minutes with the multiplication group. That leaves 25 − 1 − 9 − 5 = 10 independent minutes. Even counting the folder check gives only 11. Days 138, 140 and 141 likewise specify ten-minute teacher groups followed by only 23 − 10 = 13 explicitly independent minutes. The corresponding day pages do not establish sufficient independent work within those group slots. | On days 138, 140 and 141 split the ten-minute group window into five guided minutes and five independent minutes on the named drawing or tracing task, followed by the existing thirteen. On day 139 use one folder minute, five guided sorting minutes, four independent table minutes, four guided multiplication minutes, one independent partial-product check and ten independent hierarchy minutes. This preserves both repair windows and gives the overlapping group 4 + 1 + 10 = 15 independent minutes. Carry these subdivisions into the day pages. |
| `u10-2.md:118` | SOFT | timing | The students outside the multiplication group have five minutes to circle two counts in a table they already completed. Day 139 adds verification, but the plan does not specify enough work to sustain the interval. | Have students extend the sides of each of their three sketches, verify each count and write why zero fails and both positive counts qualify. |

Counts: 1 FIRM, 1 SOFT

Data fixes for the lead: none. The independent-work correction fits the existing `days.csv` and `handbacks.csv` allocations.

For the layer above: `scope-and-sequence.md:164-166` needs an explicit shorter-period exception for day 142. The general allocation of 5 retrieval + 10 teaching + 15 independent + 10 synthesis + 5 exit already consumes 45 minutes. The retained H1Q alone needs 20 independent minutes under `s10.md:60-61,68`. Specify that day 142 uses five multiplication minutes, eleven teaching and guided minutes, twenty H1Q minutes, four minutes integrating triangle practice and the delayed return, and five exit minutes. Preserve both saved products.

For the layers below: Apply the independent-work correction to `d138.md:47-49`, `d139.md:47-49`, `d140.md:47-49` and `d141.md:47-49`. The fault is counted here once. The days report identifies the remaining page-specific points.

Checked / not checked:

- Read `lessons.txt` first, then the section plan and `cards.md`, `links.md`, `opener.md`, `products.md`, `sort.md`, `v.md` and `w.md` in full.
- Checked the unit plan, applicable frame and scope lines, defaults, engine rules, lesson and section specifications, assessment rows, error register, materials, handbacks, hard-to-see entries, source map and ledger.
- Verified the five cited preparation narratives and their CC BY 4.0 notices against [Sort Quadrilaterals](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-4/preparation.html), [Trapezoids](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-5/preparation.html), [Hierarchy of Quadrilaterals](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-6/preparation.html), [Rectangles and Squares](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-7/preparation.html) and [Sort Triangles](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-8/preparation.html).
- Checked the SVG coordinates, lengths, angle marks and parallel markings against the intended classifications. No factual picture fault found.
- Both requested `dayshape.py report` commands produced no finding for this section. The filtered `lesson.py check` returned zero failures for all seven pieces and five days before I stopped the remaining repository-wide run. The separate course-range check confirmed zero failures. `frame.py check math-grade-5` returned zero failures. Browser print checks could not run in the read-only sandbox.
- Error-frequency examples are marked from memory in the plan. Classroom timing remains untested. I used no earlier review reports.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-5:10.2": {"courses/math-grade-5/u10-2/cards.md": "9ef6043644887410", "courses/math-grade-5/u10-2/links.md": "ae885739e16c4e9d", "courses/math-grade-5/u10-2/opener.md": "e5f53c8a63b60eaa", "courses/math-grade-5/u10-2/products.md": "6015649d41af237b", "courses/math-grade-5/u10-2/sort.md": "8c6e39a93448ab60", "courses/math-grade-5/u10-2/v.md": "b36909442861a725", "courses/math-grade-5/u10-2/w.md": "ab2935e8b307c7b0", "docs/courses/math-grade-5/u10-2.md": "ace7e3fd99bc7eb7"}} -->
