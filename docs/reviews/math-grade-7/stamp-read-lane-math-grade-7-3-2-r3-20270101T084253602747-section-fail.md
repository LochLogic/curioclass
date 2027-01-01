STATUS: FAIL
Line: section math-grade-7 3.2

Read the full section plan, all six pieces, unit 3, the applicable course rules and CSV records, and the three lesson days. The mathematical progression, grid counts, sector diagrams and exit calculations hold. One guided-practice requirement remains unmet. The section needs a correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-2.md:130 | FIRM | engine | ENGINES.md:34 and LESSON-DAY.md:180 require every student to show each guided answer before proceeding. Day 39 checks one radius-square quotient after the disk estimates and doubling prediction have already been discussed. Neither the plan nor d039.md:41-47 checks every student's estimates or prediction. The final quotient scan cannot reveal whether a student counted correctly or understood the proportional prediction. | Within the six counting minutes, reserve the last 90 seconds to scan each student's two large estimates, 30 × 3 seconds, while students verify their quadrant totals. Post all three class tallies afterward. In minute ten allow 20 seconds to predict, 30 to scan simultaneous comparison signals at one second each and 10 to correct. Keep the quotient scan. Apply both checks on both calendars and in d039.md. |
| u03-2.md:159,165 | SOFT | timing | Four minutes of construction overlap the scan in minutes four and five. If every student uses all four minutes, only 60 seconds remain for 30 × 3 = 90 seconds of scanning, before retracing. A staggered check is possible because one partner has eight pieces and the other sixteen, but the plan never specifies it. | Have the eight-piece partners show first in minute four and the sixteen-piece partners in minute five. Each group needs 15 × 3 = 45 seconds, leaving 15 seconds per minute for correction. Preserve this order on the short day. |
| u03-2.md:115 | SOFT | content | The student goal differs from d039.md:105 and the unit goal at s03.md:183. Saying area changes “faster” than circumference can encourage comparison of numerical changes in unlike units. The intended comparison concerns growth factors. | Use “I can explain why circle area is not proportional to radius.” Retain the doubling-versus-quadrupling comparison in the explanation. |
| u03-2.md:175 | SOFT | other | The assertion that earlier grade 7 sections are planned only is outdated. For example, d006.md:43-55 and items.csv:53 already teach the missing-corner work. | Replace the first sentence with “Review the missing-corner area, constant-rate and doubling methods locally.” Keep the instruction to rebuild the relationships. |

Counts: 1 FIRM, 3 SOFT

Data fixes for the lead: none.

For the layer above: In days.csv:39, change day 38's major-work note from “retrieval of tables and equations in the opening” to “proportional scale-rule retrieval in the first five Together minutes, following the unmarked polygon-area opening.” The present note assigns the same opening to two different retrieval tasks. The unit already resolves their order at s03.md:46,182.

For the layers below:

- Carry the day 39 guided checks into d039.md:41-47. Counted once above.
- For the next section, d041.md:40,48 and d042.md:44 do not explicitly receive the persistent-error retries promised in u03-2.md:65-69, opener.md:18-25 and handbacks.csv:106,108. Put the X39-C retry in day 41 Together minutes 1-2, flag continuing X40-A/E/F during that day's repair scan, and put one assigned X40 retry in day 42 Together minutes 14-15. Retain both calendars. Those receiving pages are outside this section's verdict.

Checked / not checked:

- Read the required kit lessons, engine rules, lesson-day instructions, section-plan rules, course defaults, applicable frame and scope lines, unit plan, section plan, pieces and relevant CSV rows.
- Both `dayshape.py` reports returned zero engine exceptions. `frame.py check math-grade-7` returned zero failures.
- The full filtered `lesson.py check` did not finish in the sandbox. The scoped `lesson_course.py math-grade-7 38 40` check with browser printing disabled returned zero failures across all three days and six pieces. Its three notes concern the kit number 21.
- Independently recomputed the quarter-grid counts, checked the SVG dimensions and alternating-sector geometry, and compared the exit masters with their item rows. Rendered print fit was not checked.
- Verified the mapped preparation narratives and licensing statements for [Estimating Areas](https://im.kendallhunt.com/MS/teachers/2/3/6/preparation.html), [Exploring the Area of a Circle](https://im.kendallhunt.com/MS/teachers/2/3/7/preparation.html) and [Relating Area to Circumference](https://im.kendallhunt.com/MS/teachers/2/3/8/preparation.html).
- Verified the grid and dissection reasoning against the [Geometry Progression, page 8](https://mathematicalmusings.org/wp-content/uploads/2016/03/ccss_progression_g_7_hs_2016_03_27.pdf#page=8) and the proportionality test against the [Ratio Progression, pages 8-9](https://commoncoretools.files.wordpress.com/2012/02/ccss_progression_rp_67_2011_11_12_corrected.pdf#page=8).
- The predicted student errors identified as “From memory” in the unit register remain predictions. No classroom trial or independent blind key read was conducted.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-7:3.2": {"courses/math-grade-7/u03-2/disks.md": "fdb212d230d124f4", "courses/math-grade-7/u03-2/floor.md": "da5b72c1a36bfa43", "courses/math-grade-7/u03-2/opener.md": "d299f794ea168582", "courses/math-grade-7/u03-2/ticket-38.md": "dd20e94d33dfec45", "courses/math-grade-7/u03-2/ticket-40.md": "856e6e08ee87ca53", "courses/math-grade-7/u03-2/wedges.md": "4698f346eaa34cec", "docs/courses/math-grade-7/u03-2.md": "bec4ee0881d5d4da"}} -->
