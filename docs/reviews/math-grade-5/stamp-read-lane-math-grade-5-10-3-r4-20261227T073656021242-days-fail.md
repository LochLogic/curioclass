STATUS: FAIL  
Line: days math-grade-5 143-145

I read all three days in order, the five section pieces, the section and unit plans, the applicable course rules and the supporting data. The three days teach the intended progression from matching terms to explaining relationships and graphing ordered pairs. The exits use fresh cases, and the triangle assessment follows prior instruction. One repair gap on day 145 needs correction before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/math-grade-5/u10-3/d145.md:48-54` | FIRM | handoff | A student owing Triangle groups who missed E144 without keeping the first lead has no repair slot. For example, a student who says the gap shrinks by four needs help comparing the two changes. The makeup occupies minutes 1–12, range checking takes 13–15, and plotting takes 16–24. That is 12 + 3 + 9 = 24 minutes on both schedules. Line 54 restricts the separate ten minutes to error M. This loses the repair promised at `d144.md:51`, `u10-3.md:76,134` and `handbacks.csv:169`. | Replace the first sentence of line 54 with “For makeup students needing help on day 144’s exit, supervise ten separate minutes after class. Compare two successive gaps on their returned slips, checking both changes and any claim that the first lead lasts.” Keep the separate five minutes for error L. |
| `courses/math-grade-5/u10-3/d144.md:14-17,25,88` | SOFT | other | The returned Green and Gold table is essential to the opening, and the shorter path uses it for five minutes. Before class names it, but the materials and dependency lines omit it. The paper remains available through the folder directions. | Add “the returned Green and Gold table” to materials and `courses/math-grade-5/u10-3/table.md` to `leans_on`. |
| `courses/math-grade-5/u10-3/d144.md:90-98` | SOFT | other | The combined lesson retains both exits and Triangle groups. Following both ordinary print lists produces four new printed items per student, exceeding the kit 21 limit of two (`voice.txt`, rule 5). The existing board alternatives make the lesson runnable. | Specify the combined printing choice. Print Green and Gold and Triangle groups only. Display each exact exit prompt separately at collection time and have students answer E144 on loose paper. |

**Counts:** 1 FIRM, 2 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 143 | 0 | 0 |
| 144 | 0 | 2 |
| 145 | 1 | 0 |

**Data fixes for the lead:** In `data/plans/math-grade-5/materials.csv:434`, change Green and Gold's `used_days` from `143` to `143 144` to record its return and reuse.

**For the layer above:** None. The existing ten-minute appointment accommodates the day 145 correction.

**Checked / not checked:**

- **Mechanical checks.** Both requested verbose `dayshape.py` reports completed with no finding naming these days or section 10.3. `lesson.py check` stopped because the read-only sandbox had no usable temporary directory. `frame.py check math-grade-5` reported zero failures. The lesson checker's in-memory day, piece and additional gate functions returned no failures for these eight files. Printed page counts and rendered slip fit remain unverified.
- **Engines.** All three ordinary lessons use the explicit engine. Retrieval is visible at `d143:31`, `d144:31` and `d145:32`. Together includes `Show: boards`, a scan of every response and corrective action at `d143:41-43`, `d144:41-43` and `d145:42-44`. Independent blocks provide 23, 27 and 24 minutes respectively. Each exceeds the 15-minute floor. All students answer individual exits.
- **Timing.** The ordinary paths total 60 minutes each. The shorter paths total 45 each, respectively 10 + 5 + 5 + 20 + 5, 5 + 5 + 4 + 27 + 4, and 5 + 5 + 5 + 24 + 6. The combined paths total 60 and 45, including both exits and all 16 hierarchy minutes. Fifteen pairs work simultaneously. Thirty slips at 18 seconds take nine minutes. Thirty triangle records at three minutes add 90 minutes on day 145. These are planning calculations, not classroom trials.
- **E143.** `d143:35-43,47-49` teaches starts, corresponding rows and changing leads. I checked the displayed practice, Growing rows and Green and Gold. The exit's differences are 9, 11 and 13. No worked answer to that case is supplied.
- **H1Qa and H1Qb.** `d139:35-43`, `d140:35-43` and `d141:35-51` teach inclusive categories, inheritance and counterexamples. I checked Shape links, the withheld W slip and the collection sequence at `d143:25,51-55` and `d144:49,65`. The original and revision remain separate.
- **H1Ta and H1Tb.** `d142:36-44` teaches the side hierarchy, separate angle groups and inclusive isosceles membership. `d140:35-37` teaches the direction of inheritance. I checked Triangle groups against both item stems, earlier cases, the revision sequence and the cleared materials at `d144:49-51`. Neither the completed hierarchy nor the requested inheritance explanation is supplied.
- **E144.** `d143:43` and `d144:35-43,47` teach comparing successive gaps and coordinating two changes. I checked both transfer tasks, growing groups, the returned table and the student prompts. The two descending lists yield gaps of 24, 22, 20 and 18. The disputed claim does not supply the correction.
- **M1.** `d063:55`, `d064:71-81` and `d127:31` teach the standard algorithm, place-value shifts and a zero tens multiplier. I checked Two products, its covered reverse, the makeup directions and `d145:32`. The new multiplication example follows private revision.
- **E145.** `d137:35-45`, `d143:37-43`, `d144:43` and `d145:36-44,50-62` teach fractional positions, correspondence, multiplicative comparisons, axis order and regular scales. I checked both strip directions, the twelve-space grid, practice rows and the exit prompt. The pairs are (½,3), (1,6) and (1½,9). No completed graph or sixfold relationship is supplied.
- **Hand-offs.** Checked day 142's outgoing instructions, the relevant handback rows and the receiving section 10.4 plan. Days 146–149 are unwritten in this checkout, so their actual receipt of the promised work cannot yet be verified.
- **Reading, materials and safety.** Checked student reading loads using `lesson.py`'s `words()` convention, including the relevant sheets and read-aloud directions. No demonstrated breach of the 350-word limit, unsafe activity or required personal disclosure.
- **Outside sources.** Opened [Generate Patterns](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-9/preparation.html), [Interpret Relationships](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-10/preparation.html) and [Patterns and Ordered Pairs](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-11/preparation.html). Their purposes, order and published CC BY 4.0 notices support the day credits. The error hypotheses are identified as from memory in the unit register. I did not independently establish their classroom frequency.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:math-grade-5:143": {"courses/math-grade-5/u10-3/d143.md": "42518567c2f9d3b4"}, "day:math-grade-5:144": {"courses/math-grade-5/u10-3/d144.md": "9afc478a2c04452a"}, "day:math-grade-5:145": {"courses/math-grade-5/u10-3/d145.md": "c588c461cb2b372f"}} -->
