STATUS: FAIL  
Line: section math-grade-5 10.4

I read the complete section plan, all nine accompanying pieces, the unit plan, the relevant course rules and data rows, and the four receiving day pages. The mathematical progression is sound, the grids accommodate the required coordinates, and the distinction between scored numerical work and unscored rectangle interpretation is preserved. The section needs a fix before the final read because several exit prompts in its check field differ from the questions students actually receive.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u10-4.md:42,55,61,64,73` | FIRM | content | UNIT-PLAN.md:249-252 requires the exit questions in full. Kit 21, `voice.txt:12`, requires changes to item wording to reach the section plan. E147 omits the grid and explicit axis-labeling directions in `items.csv:692`. E149 questions 2, 4, 5 and 8 differ from rows 708, 710, 711 and 714. In particular, question 2's plan key requires labeled, perpendicular, regularly numbered axes without the full printed instruction. | Replace these five quoted prompts with the complete `stem` cells of `s10-X147`, `s10-X149b`, `s10-X149d`, `s10-X149e` and `s10-X149h`. Preserve their keys and error letters. The student menu already carries the revised wording. |
| `u10-4.md:130,149,170,188` | SOFT | other | The four “Hard to see” statements paraphrase `hard-to-see.csv:147-150`. Their mathematical meanings agree, but they are not verbatim copies of the recorded ideas. | Use the four `idea` cells verbatim, retaining the `hidden` classification. |
| `u10-4.md:194` | SOFT | handoff | The short day 149 places the five-minute perimeter return in application. `source-map.csv:131` names the warm-up. The repeat does occur, and the unit's opening feedback is protected, so this is a placement discrepancy rather than a lost activity. | Identify the changed placement explicitly in the short-path paragraph and reconcile the source-map wording through the lead, as specified below. |
| `u10-4.md:218` | SOFT | other | Field 9 supplies a sentence frame and physical access alternatives but leaves the English learner vocabulary implicit. UNIT-PLAN.md:276-279 asks for the words as well as the frame. | Name *coordinate*, *axis*, *length*, *width*, *perimeter*, *area* and *unit*. Pair each quantity with its axis or drawing before students use the frame. |

Counts: 1 FIRM, 3 SOFT.

Data fixes for the lead: In `data/plans/math-grade-5/source-map.csv:131`, IM G5 U7 L13, change the short-period destination in `why` from “day 149 warm-up, replacing parallel practice” to “the first five application minutes on day 149, after private revision and repair, replacing parallel practice.” Preserve the five minutes and the original lesson decision.

For the layer above: The source-map destination conflicts with the opening feedback allocation in `s10.md:125-127`. The short response schedule already uses 5 + 8 + 10 + 12 + 10 = 45 minutes. Moving the repeat into the prescribed opening without a corresponding change would displace feedback. The source-map correction above preserves both obligations.

For the layers below: Day 148 needs a completion-dependent reveal of the second cart question. Day 149 needs a corrected goal-to-item trace. See the days report for the findings and smaller points.

Checked / not checked:

- Read `lessons.txt` first, the required engine and lesson rules, the section-plan rules, DEFAULTS, the full unit plan, relevant frame and scope lines, and the section's referenced CSV records. Checked the preceding sections where needed to establish teaching and handoffs.
- Read `opener.md`, `axes.md`, `cart.md`, `crossing.md`, `menu.md`, `patterns.md`, `rectangle.md`, `shadows.md` and `tank.md` in full. Checked grid intervals, ranges, orientation, labels and question placement in the source. No incorrect mathematical figure found.
- Verified the two adapted lesson credits against [Illustrative Mathematics, grade 5, unit 7, lesson 12](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-12/preparation.html) and [lesson 13](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-13/preparation.html). Both preparation pages identify the [CC BY 4.0 license](https://creativecommons.org/licenses/by/4.0/). The supplied shadow measurements and revised rectangle tasks are consistent with the recorded adaptations.
- The section's anticipated errors are expressly marked as from memory. I did not independently establish their prevalence. The classroom timings remain untested.
- `dayshape.py` reported no fault naming this section. The four reported exceptions concern earlier sections. `frame.py check math-grade-5` returned zero failures. `kit21.py check math-grade-5` returned zero failures.
- The full filtered `lesson.py check` stopped because there was no writable temporary directory. The scoped `lesson_course.py math-grade-5 146 149` fallback with printing disabled reported zero failures for these days and pieces. Printed pagination and physical fit remain unverified.
- Reviewed paper handling, indoor measurement alternatives, optional public participation and privacy. No safety or personal-disclosure fault found.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-5:10.4": {"courses/math-grade-5/u10-4/axes.md": "0393075e48830514", "courses/math-grade-5/u10-4/cart.md": "32e8182f85406c70", "courses/math-grade-5/u10-4/crossing.md": "a61796c91c4969cc", "courses/math-grade-5/u10-4/menu.md": "bb37573a25196713", "courses/math-grade-5/u10-4/opener.md": "711ff981efe5831d", "courses/math-grade-5/u10-4/patterns.md": "4f21962b5bbeb0b8", "courses/math-grade-5/u10-4/rectangle.md": "4b22c7253d385fe6", "courses/math-grade-5/u10-4/shadows.md": "f665d1f7aea80245", "courses/math-grade-5/u10-4/tank.md": "f6df6b420a87a784", "docs/courses/math-grade-5/u10-4.md": "0a9b3777a68d4112"}} -->
