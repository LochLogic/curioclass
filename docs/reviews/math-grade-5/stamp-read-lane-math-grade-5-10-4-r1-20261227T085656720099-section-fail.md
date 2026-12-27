STATUS: FAIL
Line: section math-grade-5 10.4

I read `u10-4.md` in full, all nine non-day pieces, the four days, the complete unit plan, the relevant course rules and ledger rows, and the earlier teaching needed to establish the assessment ladder. The section has a coherent progression from contextual graphs to independent evidence and response. It is not ready for the final read. One assessment uses different coordinates from the unit plan, and two interpretation questions supply the very statements students are asked to produce.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/math-grade-5/u10-4/axes.md:11`, `items.csv:704` | FIRM | content | `s10.md:59,72` specifies D(4,6), four units from the y-axis and six from the x-axis. The printed C1b and its version 2 ledger row instead specify D(13,14). Both are mathematically workable, but the assessment and the controlling unit key disagree. `u10-4.md:22,30` explicitly delegates the complete task and key to unit field 5. | Restore the two conditions to 4 on x and 6 on y in the sheet and C1b row. Restore D(4,6), four from y and six from x, throughout the key, sample and reversed-answer row. Keep the independent construction and both distance explanations. |
| `courses/math-grade-5/u10-4/cart.md:11`, `items.csv:705-706` | FIRM | key | C2b asks for the meaning of (3,12) with units. C2a immediately supplies “It reaches 12 meters by minute 3” on the same sheet. That is a complete acceptable interpretation, available to copy without reading the graph. This breaks `AGENTS.md:110-114`. C2 is the sole scored contextual interpretation under `s10.md:55,63`. | Present the observations as two corresponding lists in prose, with minutes and meters named separately. Have students complete and retain their graph, then cover the data and reveal C2b separately. Keep (3,12), both required units and the existing interpretation key. Apply the same sequence to the home and no-printer paths. |
| `docs/courses/math-grade-5/u10-4.md:34-38`, `items.csv:691` | FIRM | key | E146 asks what the lower point tells the student. “After seven minutes it holds 13 liters” is already a complete keyed sentence in the stem. Selecting the lower point still requires some reasoning, but the interpretation itself can be copied. This breaks `AGENTS.md:110-114` and weakens the second part of the day 146 goal. | Give the data as “The readings were taken after 2 and 7 minutes. The amounts, in order, were 18 and 13 liters.” Retain the supplied grid, both plotted points and the request to interpret the lower point. Use the revised stem in the section and ledger. |
| `docs/courses/math-grade-5/u10-4.md:34,42,55,61,64,73` | SOFT | content | Several quoted exit prompts differ from their current ledger versions. E147 omits the explicit axis-label instruction. E149 questions 2, 4, 5 and 8 have different directions in `menu.md:11` and `items.csv:708,710-711,714`. The printed menu agrees with the ledger in substance, and the section keys retain the intended evidence. | Synchronize the section's quoted prompts with the current ledger stems, including the revised E146 wording above. Preserve the additional axis, grid and justification instructions. |

Counts: 3 FIRM, 1 SOFT

Data fixes for the lead:

- `items.csv`, `s10-C1b`: replace 13 and 14 in the two line conditions with 4 and 6. Set the answer and meeting sample to D(4,6), four units from the y-axis and six from the x-axis. Change the nonmeeting sample to D(6,4).
- `wrongs.csv`, `s10-C1b`, error A: change `shown` to `D is (6,4).`
- `items.csv`, `s10-C2a`: use “Invented for practice. A classroom cart is measured at minutes 1, 3 and 5. Its distances in meters, in order, are 4, 12 and 20. Graph these readings with time on x and distance on y. Label both axes with units and regular intervals.” Keep C2b separate until the data are covered.
- `items.csv`, `s10-X146`: use “Use the Tank grid. Invented for practice. The readings were taken after 2 and 7 minutes. The amounts, in order, were 18 and 13 liters. Graph both readings with minutes on x. Explain what the lower point tells you.”
- Increment changed item versions and the affected day versions under `LESSON-DAY.md:320-321`. Retain the stable item IDs.

For the layer above:

- `s10.md:63,80` supplies the same cart observation that C2b asks students to interpret. Keep the quantities, coordinates, standard and expected evidence. Specify that the observation data are covered before the named-point interpretation is revealed. This resolves the disclosure without reducing the unit goal.
- The shorter-period allocations need reconciliation with `source-map.csv:130-131` and `scope-and-sequence.md:164-166`. The named receiving openings do not contain five unused minutes each. The day report identifies the affected paths and arithmetic.

For the layers below:

- Day 146 loses the particular unfinished graph row promised by day 145.
- Day 147 loses the incoming shorter-period practice and leaves the repair group without its area application on that path.
- Day 148 loses the owed-exit window on the shorter path.
- Day 149 loses the incoming rectangle practice and needs a clearer final assignment decision.
- The C1b, C2 and E146 changes originate in the section's pieces or assessment data and are counted here only.

Checked / not checked:

- Read `lessons.txt` first, then the section, pieces, days, complete unit plan, targeted frame and scope lines, defaults, engine and lesson rules, section-plan rules, and relevant CSV rows.
- Verified the cited public [Illustrative Mathematics grade 5 unit 7 lesson 12](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-12/preparation.html) and [lesson 13](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-13/preparation.html). Their purposes and CC BY 4.0 notices support the stated adaptations. The supplied shadow context replaces the source's coin activities.
- Checked the numerical content and available coordinate ranges of the grids. The Tank grid has 10 by 20 spaces, Rectangle grid 12 by 12, Pattern graph 14 by 14, Axes and points 16 by 16, Cart readings 12 by 20 and Crossing grid 11 by 10. No incorrect plotted answer is supplied on those grids.
- Both requested day-shape reports ran successfully. Neither named section 10.4 or days 146-149.
- `lesson.py check` stopped because the sandbox had no writable temporary directory. `frame.py check math-grade-5` returned zero failures. Direct read-only `check_piece` and `new_piece_gates` checks returned no failures for all nine pieces.
- Checked paper materials, indoor supplied observations, privacy, access alternatives and the absence of required personal disclosures. No safety fault found.
- The error examples are identified as from memory in the section and unit records. Their frequency and the classroom timing are untested. No independent claim about their prevalence is made here.
- No rendered print inspection, classroom trial or complete blind key read was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-5:10.4": {"courses/math-grade-5/u10-4/axes.md": "04997f4fd7b65250", "courses/math-grade-5/u10-4/cart.md": "a057800a2711136d", "courses/math-grade-5/u10-4/crossing.md": "a61796c91c4969cc", "courses/math-grade-5/u10-4/menu.md": "bb37573a25196713", "courses/math-grade-5/u10-4/opener.md": "711ff981efe5831d", "courses/math-grade-5/u10-4/patterns.md": "02ea432943ad1b84", "courses/math-grade-5/u10-4/rectangle.md": "4b22c7253d385fe6", "courses/math-grade-5/u10-4/shadows.md": "f665d1f7aea80245", "courses/math-grade-5/u10-4/tank.md": "f6df6b420a87a784", "docs/courses/math-grade-5/u10-4.md": "9ff75993564e5eeb"}} -->
