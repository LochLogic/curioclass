STATUS: FAIL
Line: section math-grade-7 3.2

I read the complete section plan, all six pieces, the unit plan, the applicable course rules and the supporting data. The progression from decomposition through estimation to an informal derivation is mathematically sound. The diagrams and independent grid counts agree with the keys. One allocation conflicts with the required major-work minutes when the whole class needs repair. Resolve that before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u03-2.md:54,129-132` | FIRM | timing | `s03.md:183` assigns day 39 five opening minutes and 25 further minutes of proportional reasoning. `days.csv:40` requires 30 major-work minutes. When more than a third miss exit 38, five minutes of grade 6 area repair replace the table work for everyone. Even crediting the entire opening, the named proportional work then totals 5 + 10 + 3 + 2 + 5 = 25 minutes. The frame at line 19 excludes earlier-grade rebuilding. | Protect five additional minutes of explicit proportional reasoning in Together on that path. Following the quadrant estimates, have students compare the three area-to-radius-squared quotients, interpret the approximately common multiplier and contrast it with area per radius. Use the existing five-minute radius-square block, including the board check. Identify those five minutes as the replacement major work, counted once. Preserve the repair and solo floor. |
| `u03-2.md:157,163` | SOFT | timing | The outline scan starts during the fourth minute of a four-minute construction. Thirty checks at three seconds require 90 seconds. If everyone finishes at minute four, only 60 seconds remain before the swap or short-day collection. The simultaneous construction permits staggering, but the plan leaves that dependency implicit. | Have the 15 students building eight-sector strips show their outlines by 3:15. Scan those for 45 seconds, then the sixteen-sector outlines for 45 seconds, leaving 15 seconds for correction before minute six. |
| `u03-2.md:83,93` | SOFT | other | The handwritten preparation instruction can be read as five minutes for each of two separate masters. The budget is five minutes for the combined set, as `materials.csv:73` confirms. | Say “Allow five minutes per student for a complete Floor and grid and Two patches set, 150 minutes for 30 sets.” |

Counts: 1 FIRM, 2 SOFT

Data fixes for the lead: Extend `items.csv` row `s03-P39-3` to ask students to compare the class quotients and interpret the approximately common multiplier. Keep the existing square construction. Add the three rounded quotients to `compute` and `value`, with values `3.06|3.09|3.04`, and explain in `answer` that the disk covers approximately three radius squares across these estimates. Retain its ID and increment its version. No change to the required minutes in `days.csv`.

For the layer above: none. The existing minutes can accommodate the correction.

For the layers below: Carry the revised major-work allocation into day 39. Make the outline scan explicit on day 40. The receiving pages in section 3.3 need the promised persistent-error retries, detailed in the days report.

Checked / not checked:

- Read all eleven section fields, the opener, Floor and grid, Three disks, Wedge sets, Two patches and Alternating strip. Checked the actual SVG geometry against the mathematical tasks.
- Independently counted whole and positive-coverage quadrant cells. Radius 8 gives 41 and 56. Radii 6, 9 and 12 give 22/33, 54/71 and 98/121. The separate radius-5 fourth row has three full cells and one partial.
- Checked E1 and E3 ownership and reservation against `s03.md:55-61` and the assessment rows. Neither complete assessment task appears in the practice pieces.
- Verified the three credited preparation narratives and their attribution against [Estimating Areas](https://im.kendallhunt.com/MS/teachers/2/3/6/preparation.html), [Exploring the Area of a Circle](https://im.kendallhunt.com/MS/teachers/2/3/7/preparation.html) and [Relating Area to Circumference](https://im.kendallhunt.com/MS/teachers/2/3/8/preparation.html). The day 39 adaptation uses radius where the source investigates diameter. The mathematical comparison remains valid.
- Verified the supporting arguments in the [Geometry Progression, page 8](https://mathematicalmusings.org/wp-content/uploads/2016/03/ccss_progression_g_7_hs_2016_03_27.pdf#page=8) and [Ratio Progression, pages 8–9](https://commoncoretools.files.wordpress.com/2012/02/ccss_progression_rp_67_2011_11_12_corrected.pdf#page=8). Expected student misconceptions identified as predictions in the plan remain from memory and untested.
- Both required `dayshape.py report` commands returned zero engine faults. `frame.py check math-grade-7` returned zero failures.
- The full filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. Read-only checks of the six pieces returned zero failures. Printed pagination and physical handwriting space were not verified by rendering.
- No classroom trial, visual-quality review or file changes.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-7:3.2": {"courses/math-grade-7/u03-2/disks.md": "fdb212d230d124f4", "courses/math-grade-7/u03-2/floor.md": "da5b72c1a36bfa43", "courses/math-grade-7/u03-2/opener.md": "d299f794ea168582", "courses/math-grade-7/u03-2/ticket-38.md": "dd20e94d33dfec45", "courses/math-grade-7/u03-2/ticket-40.md": "856e6e08ee87ca53", "courses/math-grade-7/u03-2/wedges.md": "4698f346eaa34cec", "docs/courses/math-grade-7/u03-2.md": "7b4ca56e983dbc3d"}} -->
