STATUS: PASS
Line: section math-grade-6 6.5

I read the complete section plan and all seven non-day pieces against the unit plan, course requirements and relevant CSV records. The section is ready for Claude's final read. It preserves the progression from choosing variables to interpreting graphs and comparing rules, reserves the assessment cases, and provides workable repairs and independent practice. The plotted coordinates and exit grids are mathematically correct. I found one SOFT issue in the section and several substantive discrepancies on the day pages, reported separately below under the upward-alignment rule.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-6/u06-5.md:25 | SOFT | key | E112(b) requires variables and units as table headings. The sample defines both letters but gives the headings as `(minutes, pages)` without the letters. The matching CSV sample has the same omission. Kit lesson 6 asks the meeting sample to demonstrate every requested component. | Replace `(minutes, pages)` with `(t in minutes, p in pages)` in the answer and corresponding key fields. Retain acceptance of other consistently defined letters. |

Counts: 0 FIRM, 1 SOFT.

**Data fixes for the lead:** In `data/plans/math-grade-6/items.csv`, row `s06-X112`, replace `(minutes, pages)` with `(t in minutes, p in pages)` in `answer`, `steps` and the meeting example in `samples`. Preserve the stem, computation, error and item ID. Apply the normal version increment.

**For the layer above:** none.

**For the layers below:**

- **FIRM, wrong answer, `courses/math-grade-6/u06-5/d113.md:53`.** The teacher confirms `(4,20)` and `(5,25)` for `s06-P113-9`. The item specifies a second cart traveling 10 meters per second, beginning with `(1,10)` and `(2,20)`. The next two points are `(3,30)` and `(4,40)`, as required by `u06-5.md:93` and the item key. Replace both confirmation points.
- **FIRM, wrong answer, `courses/math-grade-6/u06-5/d114.md:51`.** The teacher looks for starts of 0 and 11 on `s06-P114-10`. Its equations are `y = 9x` and `y = x + 10`. Substitution gives 0 and 10, matching `u06-5.md:116` and the CSV key. Replace 11 with 10.
- **FIRM, lost teaching, `courses/math-grade-6/u06-5/d113.md:41–45,76–77`.** The section plan at line 91 and opener at lines 12–14 explicitly reserve two minutes in both settings for the midpoint and straight segment. The classroom and home instructions omit that step. The subsequent P1f and P1g keys require continuous straight graphs. Restore the five-minute axis and point work, two-minute demonstration through `(2.5,12.5)`, and three-minute comparison. Include the distinction between continuous time and whole-table counts in both settings.
- **FIRM, marking and handoff, `courses/math-grade-6/u06-5/d114.md:10–11,90–92`.** The day retains 20 marking minutes and eight comparison revision minutes. The section plan at lines 51 and 118 specifies 28 marking minutes at the stated load and seven revision minutes. Each batch requires 600 seconds for marking, 30 for matching and refiling, and 10 × 20 seconds for carried entries, totaling 830 seconds, rounded to 14 minutes. Two batches require 28 minutes. Change the day header, rationale and Tomorrow accordingly. Keep revision at seven minutes, matching `d117.md:56`. Carry the second 14-minute batch into `u06-6.md:101,113`, its opener and days 115–117, changing day 115's combined marking to 74 minutes and the three-day total including that batch from 292 to 296 minutes.
- **SOFT, home handoff, `d113.md:75–80` and `d114.md:73–78`.** The home instructions do not reproduce the unresolved P and Q recording procedure or the two adult marking minutes specified in `u06-5.md:142` and `opener.md:22`. Add short directions to retain the unresolved steps and prepare the ordered cues on E114's reverse. Keep both papers hidden until day 117.

**Checked / not checked:**

- Read the complete section and unit plans, opener, Rate table, Cart grids, Worked contrasts, Two records and both exit grids. Checked the relevant frame, scope, defaults, engine and lesson rules, CSV rows, and adjacent handoffs.
- Both `dayshape.py` reports returned zero days or plans off their engine. The course-wide interleaving notice is advisory. `frame.py check math-grade-6` returned zero failures.
- The ordinary lesson check stopped because the sandbox had no usable temporary directory. The printing-disabled rerun reported zero failures for all ten files in this section. Its day 113 midpoint NOTE corresponds to the lost teaching reported above. Physical print fit remains unverified.
- Each section day has 5 + 10 + 5 + 18 + 7 + 5 = 50 minutes. Removing Partners and extending the independent explanation by two minutes gives 45. A five-minute repair leaves 13 independent minutes. Fifteen pairs work concurrently. The guided scan and response sequence totals 60 + 10 + 90 + 50 + 30 + 30 + 30 = 300 seconds. The ordinary opening totals 10 + 15 + 70 + 10 + 180 + 15 = 300 seconds.
- **E112(a–b).** Section lines 68–70 teach quantities, dependence, units, equations and rows. Checked Rate table and the day’s displayed questions. The printer case and its completed rows remain reserved.
- **E113(a–b).** Lines 91–93 teach axis scales, speed equations, matched rows, plotting and point interpretation. Checked Cart grids and Worked contrasts. Neither supplies the robot answer. Grid 113 has 32 vertical intervals, sufficient for the example scale.
- **E114(a–b).** Lines 91 and 114–116 teach starting outputs, changes per input unit, equation matching, tables and graphs. Checked Two records and both earlier practice sets. The assessed pair remains fresh. Grid 114 has 20 vertical intervals, sufficient for the maximum output of 17.
- **P1a–i.** Lines 68–70 support roles, equations and tables. Lines 91–93 support graph construction and point explanation. Lines 114–116 support comparisons of change. The two assessment rates, shared proportional graphs and three-hour decision remain reserved. The day 113 implementation gap is identified above.
- Verified the SVG coordinates against their scales, including `(8,40)`, `(6,42)`, `(3,18)`, `(1,12)`, `(2,13)` and the three middle-plot points. Checked combined student reading loads using `lesson.words()` and the specified read-aloud exclusions. All three fit the 400-word limit.
- Verified the cited base lesson narratives and adaptation limits against [Lesson 16](https://im.kendallhunt.com/MS/teachers/1/6/16/preparation.html), [Lesson 17](https://im.kendallhunt.com/MS/teachers/1/6/17/preparation.html) and [Lesson 18](https://im.kendallhunt.com/MS/teachers/1/6/18/preparation.html). The linear replacement on day 114 follows the local source map. The science record is conditional and the fictional fallback is supplied.
- Error predictions rest on memory, as the unit register states. Timing estimates are untested. No classroom trial, physical print inspection or complete blind key read was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:6.5": {"courses/math-grade-6/u06-5/cart.md": "c0e8490c92de0087", "courses/math-grade-6/u06-5/contrasts.md": "61323c6b68406501", "courses/math-grade-6/u06-5/grid-113.md": "1c31b7404c4d3836", "courses/math-grade-6/u06-5/grid-114.md": "8d6d96c10112242e", "courses/math-grade-6/u06-5/opener.md": "93d37d2bcb0bc28e", "courses/math-grade-6/u06-5/rate.md": "da690169f7774bce", "courses/math-grade-6/u06-5/records.md": "c8fd8e2f169cd1c7", "docs/courses/math-grade-6/u06-5.md": "04186774d042b580"}} -->
