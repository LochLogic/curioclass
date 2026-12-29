STATUS: FAIL  
Line: section math-grade-6 6.4

I read the complete section plan, all three pieces, the unit plan, the applicable frame and scope and sequence provisions, and the relevant course records. The sequence develops exponent notation, grouped bases, formula evaluation and numerical equivalence coherently. The four exits preserve the unit's intended evidence. One required repair starts a day late in the section's instructions. The section needs that correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u06-4.md:46, 96–99 | FIRM | handoff | Unit plan s06.md:128 requires the equal-factor repair to include a nonzero base raised to zero **from day 109**. The section says “After day 109” and its day 109 repair covers positive powers alone. The ordinary lesson teaches zero powers, but the specified repair does not connect the two cases. The same discrepancy appears between `shows` and `if_many` in errors.csv:79. | Change the instruction to “Starting on day 109, contrast a positive exponent with a zero exponent on a nonzero base.” After teaching the zero convention, have the M group contrast `5^3` with `11^0 = 1`. If the positive-power repair occupied Warm-up, make that connection during the existing zero-power practice. Carry the instruction into d109.md:53. |
| u06-4.md:58, 65, 88, 111, 134 | SOFT | timing | The ten-minute marking allocation accounts for sorting exactly, since 30 × 20 seconds = 600 seconds. The days also require written corrections and recording persistent needs. The plan does not explain whether these actions occur within each 20-second look. The multipart exits make that assumption particularly ambitious. | Specify the priority look-for and include a short cue in each 20-second pass. If corrections take additional time, state the additional minutes, marking split and applicable days consistently in the plan and corresponding headers. |
| u06-4.md:157 and opener.md:12 | SOFT | timing | The opening consumes all 300 seconds in its stated allocations, since 15 + 15 + 90 + 75 + 90 + 15 = 300. The days also uncover choices and have students prepare and raise letters after calculating. There is no explicit allowance for those transitions. | Include the choice reveal and letter preparation inside each solution interval, or reserve five seconds per reveal by scanning each set of 30 marks in 85 seconds. Retain the complete five-minute opening. |
| dots.md:12–16 and materials.csv:213 | SOFT | other | The first sketch has a ruled line on the master. Day 108 supplies separate folder paper, so the classroom task can run. The material record nevertheless describes an assigned repair letter for a dot sheet that has no lettered repairs. | Give the first sketch an open box. Replace the material note with “Display one unfilled master. Each student draws the two missing collections and completes the factor chain on Unit 6 paper.” |

Counts: 1 FIRM, 3 SOFT

**Data fixes for the lead**

- `errors.csv`, stretch `6`, letter `M`, `if_many` → `Draw a space for each factor. Starting on day 109, contrast the positive power with 11^0 = 1 after teaching the zero convention.`
- `materials.csv`, material `Dot collections`, `note` → `Display one unfilled master. Each student draws the two missing collections and completes the factor chain on Unit 6 paper.`

**For the layer above**

- `s06.md:265` specifies 5 + 10 + 20 + 10 + 5 = 50 minutes at home. `DEFAULTS.md:8` and `LESSON-DAY.md:257–260` require 30 to 40 minutes on teaching days. Replace the ordinary home schedule with five opening minutes, ten model minutes, five guided minutes, fifteen independent minutes including explanation, and five exit minutes. Preserve the separate assessment budgets. The four home pages already fit 40 minutes.
- The source map's lesson 15 description includes testing candidates in equations with powers. The unit plan at s06.md:158 deliberately omits the exponent-equation extension, and scope-and-sequence.md:7 explains that source goals include omitted content. No change to day 111's mathematical goal is warranted.

**For the layers below**

- Day 109 needs the M repair connection above and more inclusive practice keys.
- Day 110 needs a check of every student's guided mathematical result.
- Day 111 would benefit from distinct work for students who begin the grouping task during the repair interval.

**Checked / not checked**

- Read `u06-4.md`, `opener.md`, `contrasts.md`, `dots.md`, all of `s06.md`, applicable course requirements, engine rules, lesson rules and section-plan rules.
- Checked section-specific days, items, wrong answers, error letters, handbacks, standards parts, materials, source records, ledger entries and hard-to-see records.
- Both day-shape reports found zero departures from the engine. The frame check reported zero failures.
- `lesson.py check` stopped with a sandbox temporary-directory error. Direct read-only lesson checks found no failures in the three pieces or four day files.
- Verified the dot collections contain the intended 1, 2, 4 and 8, 32 dots. The grouping and operation contrasts calculate correctly.
- Checked the cited original lesson narratives and adaptation sequence against [Meaning of Exponents](https://im.kendallhunt.com/MS/teachers/1/6/12/preparation.html), [Expressions with Exponents](https://im.kendallhunt.com/MS/teachers/1/6/13/preparation.html), [Evaluating Expressions with Exponents](https://im.kendallhunt.com/MS/teachers/1/6/14/preparation.html) and [Equivalent Exponential Expressions](https://im.kendallhunt.com/MS/teachers/1/6/15/preparation.html). The first-edition pages identify the [CC BY 4.0 license](https://creativecommons.org/licenses/by/4.0/).
- Error predictions are identified as from memory in the supplied plan. Timing estimates remain untested classroom estimates. Printed pagination and physical slip fit were not verified.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:6.4": {"courses/math-grade-6/u06-4/contrasts.md": "79551c5044601a83", "courses/math-grade-6/u06-4/dots.md": "0becd6386a79004a", "courses/math-grade-6/u06-4/opener.md": "39084349d0ff69d5", "docs/courses/math-grade-6/u06-4.md": "73d1122f91e92b74"}} -->
