STATUS: FAIL  
Line: section math-grade-5 10.4

I read the complete section plan, all nine supporting pieces, the unit plan, the applicable course rules and the relevant ledger rows. The mathematical progression is sound, and the assessment pieces preserve the distinction between scored numerical patterns and unscored rectangle interpretation. Two scheduling conflicts need correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u10-4.md:192,198 | FIRM | timing | The fallback for a completely missed assessment promises 32 minutes from day 149's revision, repair and application windows. On the 45-minute path these provide only 8 + 10 + 12 = 30 minutes. C1 requires 22 minutes and C2 requires 10, even before delayed feedback and revision. The day page already recognizes this problem at d149.md:103. | Make the in-class fallback explicitly exclusive to the 60-minute schedule. Require a separate supervised 32-minute sitting on the short schedule, followed by eight private revision minutes after feedback. Retain the separate missed repair and fresh question. |
| u10-4.md:151,192 | FIRM | handoff | The shorter-period instructions contradict source-map.csv:130–131. The former promises five minutes of repeated shadow practice at day 147's opening. The receiving page spends two of those five minutes returning multiplication and tank work. The latter expressly sends five minutes of repeated rectangle practice to day 149's warm-up, while the plan puts them in application. Day 149's opening is already full with five feedback minutes under s10.md:127. | Give day 147 five actual minutes of shadow practice, moving the two return minutes into its existing tank-label repair. Have the lead reconcile the day 149 receiving slot with the source map as specified below. Keep the five-minute perimeter comparison intact. |
| u10-4.md:42,55,61,64,73 | SOFT | content | Several quoted exit prompts differ from items.csv:692,708,710–711,714. In particular, E147 omits the grid and axis-label directions, and E149 question 2 omits perpendicularity, axis labels and equal intervals. The actual student pieces carry the fuller requirements. | Replace these quotations with the complete corresponding ledger stems. Preserve the existing keys and item IDs. |
| u10-4.md:22 | SOFT | other | The ownership wording is ambiguous. Section 10.1 claims C1 and specifies its administration here, while s10.md:59 identifies section 10.4 in the owner-and-minutes column. The task and its administration are nevertheless present. | Say explicitly that section 10.1 owns the teaching and C1 design, and section 10.4 administers C1 and records its revision. |
| opener.md:10–18 | SOFT | content | LESSON-DAY.md:32–34 calls for the section opener to give the error register in plain words. This opener explains K and the general grouping rule, but gives no compact account of the other coordinate, hierarchy, pattern or multiplication errors needed on response day. | Add a short grouped summary of A–E, F–H, I/J/M, K and L, with the first corrective move for each group. Keep the detailed contrasts on day 149. |

**Counts:** 2 FIRM, 3 SOFT.

**Data fixes for the lead:** In `data/plans/math-grade-5/source-map.csv`, row 131, change the receiving slot for the five-minute repeated-practice tail from day 149's warm-up to the first five application minutes after revision and repair, if the present response schedule is retained. Preserve the five minutes and the restriction against moving first teaching or assessment.

**For the layer above:** The combination of `source-map.csv:131` and `s10.md:127` assigns incompatible work to the same opening. The unit requires five feedback minutes and the map requires five repeated-practice minutes there. Retain the feedback allocation and make the receiving-slot change above. The scope and sequence at line 164 permits a named later parallel-practice slot.

**For the layers below:** Correct the day 147 receiving time and protect unfinished numerical assessments from the frame prompts. Resolve the day 148 cart timing and day 149 response assignment described below. Preserve the more explicit short-day assessment makeup provision already on day 149.

**Checked / not checked:**

- Read all eleven section fields and the complete `axes.md`, `cart.md`, `crossing.md`, `menu.md`, `opener.md`, `patterns.md`, `rectangle.md`, `shadows.md` and `tank.md`.
- Checked the grids from their SVG coordinates. The axes sheet has 16 spaces each way, the cart grid has 20 vertical spaces, the pattern grid has 14 spaces each way, and the rectangle grid has 12. The numbered tank and crossing grids accommodate their requested points. No factual drawing error found.
- Compared the assessment, exit and practice rows with their wrong answers, standard parts, materials, handbacks, error register, source map and relevant ledger entries. The printed assessment prompts agree with their item rows.
- Verified the adapted purposes, source standards and CC BY 4.0 notices against [Illustrative Mathematics, grade 5, unit 7, lesson 12](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-12/preparation.html) and [lesson 13](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-13/preparation.html). The invented shadows replace the original coin context as declared.
- The plan expressly identifies its anticipated errors as coming from memory and its timing as untested. No outside factual conclusion in this report rests on memory.
- Both verbose day-shape reports returned no finding for this section. The normal lesson check stopped because the sandbox has no usable temporary directory. The nonrendering course check reported zero failures for all nine pieces and four days. The fallback frame check reported zero failures.
- Print pagination, physical writing space and classroom trials were not verified. No files were changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-5:10.4": {"courses/math-grade-5/u10-4/axes.md": "0393075e48830514", "courses/math-grade-5/u10-4/cart.md": "32e8182f85406c70", "courses/math-grade-5/u10-4/crossing.md": "a61796c91c4969cc", "courses/math-grade-5/u10-4/menu.md": "bb37573a25196713", "courses/math-grade-5/u10-4/opener.md": "711ff981efe5831d", "courses/math-grade-5/u10-4/patterns.md": "02ea432943ad1b84", "courses/math-grade-5/u10-4/rectangle.md": "4b22c7253d385fe6", "courses/math-grade-5/u10-4/shadows.md": "f665d1f7aea80245", "courses/math-grade-5/u10-4/tank.md": "f6df6b420a87a784", "docs/courses/math-grade-5/u10-4.md": "40111a9f9fe8a718"}} -->
