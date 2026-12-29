STATUS: FAIL  
Line: section math-grade-6 6.5

I read the complete section plan, all seven non-day pieces, the complete unit plan, the relevant course rules and ledger rows, and the three receiving and assessment-day handoffs. The mathematical progression, reserved exits and plotted coordinates are sound. One student sheet supplies the answer to a planned question before students attempt it. The section needs that correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/math-grade-6/u06-5/cart.md:12` and `docs/courses/math-grade-6/u06-5.md:89,122` | FIRM | content | The planned question asks how much one space represents on each axis. The sheet states both answers verbatim before the question in `s06-P113-3`. This breaks the same-question rule in `AGENTS.md:114-116` and `lessons.txt:46`. The top grid itself has no numbered anchors from which to determine either scale independently. | Replace the opening scale directions with “On the top grid, two horizontal spaces represent 2 seconds. Two vertical spaces represent 10 meters.” Keep the question and key. Move the one-second horizontal instruction for the lower plots to the lower-plot directions, revealed after the top-grid attempt. |
| `docs/courses/math-grade-6/u06-5.md:11,66,138` | SOFT | content | The MP4 statement promises a distinction between a measurement and a prediction. The science path reads an observation and then changes contexts. The fallback path contains no measurement at all. Neither explicitly asks students to make the distinction. | In the teacher explanation, contrast an observed temperature with a calculated payment. On the fallback path say that the payments come from an invented rule and are not measurements. |
| `courses/math-grade-6/u06-5/opener.md:10-14` | SOFT | other | The opener describes the models and response routine but omits the specific misconception contrasts that `LESSON-DAY.md:32-34` expects in the section opener. A substitute must reconstruct these from several pages. | Add a short paragraph naming V, P, Q and R in plain words, with the matching correction and the day it is used. Point to Worked contrasts for V, P and Q and the day 117 repair for R. |

Counts: 1 FIRM, 2 SOFT

Data fixes for the lead: none. The cart-sheet correction preserves the existing item and its key.

For the layer above: `docs/courses/math-grade-6/s06.md:265` specifies 5 + 10 + 20 + 10 + 5 = 50 minutes at home. `DEFAULTS.md:8` and `LESSON-DAY.md:257-260` require 30 to 40 minutes for these teaching days. Replace the ordinary teaching-day allocation in field U10 with 5 minutes opening, 10 teaching, 5 guided practice, 15 independent practice including explanation and 5 exit, totaling 40. Retain the separate assessment and response budgets.

For the layers below: day 112 needs a prompt that does not disclose its input choice and a guided check that captures both numerical answers. Day 113 inherits the cart-sheet finding above, counted once here.

Checked / not checked:

- Read `u06-5.md`, `opener.md`, `rate.md`, `cart.md`, `records.md`, `contrasts.md`, `grid-113.md` and `grid-114.md` in full.
- Checked unit 6, the relevant frame and scope lines, `DEFAULTS.md`, the prescribed engine and lesson rules, and the section's days, items, wrong answers, errors, handbacks, materials, parts, ledger, source-map, sources and hard-to-see rows.
- Verified the cited [lesson 16](https://im.kendallhunt.com/MS/teachers/1/6/16/preparation.html), [lesson 17](https://im.kendallhunt.com/MS/teachers/1/6/17/preparation.html) and [lesson 18](https://im.kendallhunt.com/MS/teachers/1/6/18/preparation.html) preparation pages. The source map explicitly replaces lesson 18's nonlinear work with the two permitted linear forms. The science day 19 record is supported by `science-grade-6/s02.md:49,122,214`. Actual classroom measurements were unavailable.
- Checked the plotted points and grid capacity from the SVG coordinates. Grid 113 provides 32 vertical intervals and Grid 114 provides 20. Both accommodate the keyed points.
- Both prescribed day-shape reports returned zero off-engine days and plans. The in-memory piece checks returned no failures.
- `lesson.py check` stopped because the sandbox had no writable temporary directory. The fallback `frame.py check math-grade-6` returned zero failures. Printed pagination and physical ticket fit remain unverified.
- The error predictions are identified as from memory in the unit register. No outside factual claim in this verdict rests on memory. Classroom timings remain untested.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:6.5": {"courses/math-grade-6/u06-5/cart.md": "f8c0fd30c2ee1445", "courses/math-grade-6/u06-5/contrasts.md": "61323c6b68406501", "courses/math-grade-6/u06-5/grid-113.md": "1c31b7404c4d3836", "courses/math-grade-6/u06-5/grid-114.md": "8d6d96c10112242e", "courses/math-grade-6/u06-5/opener.md": "28f39e928179c41c", "courses/math-grade-6/u06-5/rate.md": "da690169f7774bce", "courses/math-grade-6/u06-5/records.md": "c8fd8e2f169cd1c7", "docs/courses/math-grade-6/u06-5.md": "170a0e207d6a91e6"}} -->
