STATUS: FAIL
Line: section math-grade-7 3.3

I read the complete section plan, all five supporting pieces, the unit plan, the applicable course rules and the associated data rows. The mathematical sequence and assessment coverage agree with Unit 3. Two FIRM findings prevent a pass. The general derivation retry repeats the assessed task, and several student comparison tasks have no corresponding item records.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u03-3.md:219,227`, `repair.md:54` | FIRM | engine | The Respond engine requires a parallel case, never the same item (`ENGINES.md:108`). E3b asks for the general area derivation from rearranged sectors. The Rule retry asks for that same general derivation from the same two dimensions. Removing the numerical sketch and shortening the question leaves the assessed general reasoning unchanged. Students returning from coaching also skip the new mistake, leaving them only this repeated task. | Give Rule a changed starting representation. Supply a circle with diameter `d` and circumference `πd`. Ask students to derive the two approaching strip dimensions in terms of `d`, multiply them, then substitute `d = 2r` and explain preservation. Expect `πd/2`, `d/2`, `πd²/4 = πr²`. Keep the existing mistaken `Cr` claim for students doing the additional diagnosis. Update the plan, repair sheet, display, day and item together. |
| `repair.md:18-34`, `d044.md:45-50` | FIRM | lost | `LESSON-DAY.md:54-56,291-294` and `DEFAULTS.md:10` require every student question, including wrong answers to fix, to have an item row. Compare directs students working without the teacher to construct, diagnose and explain their assigned case. Only H has a corresponding day 44 Compare row, `s03-P44-13`. For example, the quotient for 6 across and 6π around, the 19-square covering and the point `(6,6π)` have no matching item stems. The opener's display cannot substitute for those records. | Register the missing Compare tasks and their wrong answers as specified below. Reference their IDs in the day 44 repair part, keeping the displayed checks separate from the student prompts. Retain one assigned row per student. |
| `u03-3.md:107` | SOFT | other | The fixed threshold of ten assumes thirty students. The opener and day pages correctly use the course-wide fraction and combine nearly with not yet. | Replace the opening condition with “When more than a third of the class is nearly or not yet, replace five minutes of parallel work with the relevant comparison.” |
| `u03-3.md:227`, `opener.md:14,29-31` | SOFT | handoff | The repair labels F height and F area extend F beyond the error register's finite-rectangle misconception. The wrong-answer records classify diameter for height as A and failure to preserve area as an unlettered error. The repair tasks exist, but a teacher following the recorded letter alone could select the wrong one. | Identify these as separate feature names under Rearrangement. Route the recorded height error A to Height, preservation to Preserve, and the exact-rectangle error F to Arcs. Retain the corresponding mathematical tasks. |

Counts: 2 FIRM, 2 SOFT.

Data fixes for the lead:

- `items.csv:474`, `s03-P44-12`. Replace the stem, answer, look-fors and samples with the diameter-based derivation above. Require both approaching dimensions, preservation and conversion to the general radius formula. Increment its version. Retain `7.G.B.4` and `m7-circles`.
- `wrongs.csv:461`, `s03-P44-12`. Retain E and specify the erroneous base as `πd` instead of `πd/2`.
- Add the following day 44 practice rows to `items.csv`, with `stretch=3`, `unit=3.3`, `practice=Compare`, and matching `wrongs.csv` records. Use the existing Compare examples and mistakes in `repair.md:24-34`, including the directions at lines 18-20. Keep `s03-P44-13` for H.

| Proposed item ID | Compare row | Required answer | Wrong-answer code |
|---|---|---|---|
| `s03-P44-25` | A | Two radii of 7 span 14 | A |
| `s03-P44-26` | G | `6π/6 = π` around per unit across | G |
| `s03-P44-27` | B | `12.25π` square units inside, `7π` units around | B |
| `s03-P44-28` | C | 19 square units | C |
| `s03-P44-29` | D | `18π` units around, `81π` square units inside | D |
| `s03-P44-30` | F arcs | Both outlines retain curved arcs | F |
| `s03-P44-31` | Height | The radial side approaches perpendicular and height approaches `r` | A |
| `s03-P44-32` | Preserve | Every piece occurs once without gaps or overlaps | x |
| `s03-P44-33` | Rule | Base approaches `C/2`, height approaches `r` | E |
| `s03-P44-34` | I | Diameter 6, circumference `6π` | I |
| `s03-P44-35` | Extension | Doubling both dimensions quadruples the tile count | x |

Use `7.RP.A.2d` for G and I, `7.G.A.1` for the extension and `7.G.B.4` for the remaining rows. Give numerical rows reproducible computations and judged explanations their look-fors and samples. Update the corresponding `ledger.csv` case at line 2109 to describe the changed Rule retry.

For the layer above: none.

For the layers below: Days 41 and 42 need usable work during their shared repair scan. Day 43 needs a task during its retrieval scan. Day 44 inherits the Rule retry and Compare data findings above, counted only here.

Checked / not checked:

- Read `lessons.txt` first, then the complete section plan, `areas.md`, `choices.md`, `disk.md`, `opener.md`, `repair.md`, and the four day files in order. Checked the unit plan, applicable frame and scope lines, defaults, engine rules, lesson-day rules, section-plan rules, ledger, materials, handbacks, parts, items, wrong answers and source records.
- Both verbose day-shape reports returned zero engine mismatches. The frame check returned zero failures.
- The ordinary filtered lesson check stopped because the sandbox had no usable temporary directory. The scoped check with printing disabled returned zero failures across all four days and five pieces. The full nonprinting rerun also reported zero failures for the four day files before this report. Printed pagination and physical writing space remain unverified.
- Verified the preparation narratives and attribution against [Applying Area of Circles](https://im.kendallhunt.com/MS/teachers/2/3/9/preparation.html) and [Distinguishing Circumference and Area](https://im.kendallhunt.com/MS/teachers/2/3/10/preparation.html).
- Verified the sector argument against the [Geometry Progression, page 8](https://mathematicalmusings.org/wp-content/uploads/2016/03/ccss_progression_g_7_hs_2016_03_27.pdf#page=8) and proportionality tests against the [Ratio Progression, pages 8-9](https://commoncoretools.wordpress.com/wp-content/uploads/2012/02/ccss_progression_rp_67_2011_11_12_corrected.pdf#page=8).
- The predicted misconceptions A, B, C, D, G and I are marked from memory in the register. Their prevalence has not been established with students. No external factual conclusion in this report rests on memory.
- Checked the SVG geometry for factual agreement. No artistic review or classroom trial was undertaken.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-7:3.3": {"courses/math-grade-7/u03-3/areas.md": "21b69d2cb960f3df", "courses/math-grade-7/u03-3/choices.md": "05b3a3ab97988d73", "courses/math-grade-7/u03-3/disk.md": "08f78222e2ccaed6", "courses/math-grade-7/u03-3/opener.md": "668257b5c8c941ae", "courses/math-grade-7/u03-3/repair.md": "432dc76194eee2ff", "docs/courses/math-grade-7/u03-3.md": "d0f938833eef8486"}} -->
