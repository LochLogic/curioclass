STATUS: FAIL
Line: days world-geography-and-ancient-civilizations-ii 26-29

I read days 26 through 29 in order, including their home routes, student pages, all twenty practice items, four exits, associated wrong answers, materials and handbacks. All four days have the correct engine order, visible retrieval, an actionable whole-class check, an independent route and a next-day response. Two day-level faults remain. Day 26 requires an unlisted retained paper, and day 29 omits the population-prediction model explicitly required by its section plan. The map faults are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d026.md:14–17,25,33 | FIRM | lost | Line 33 requires every student to point to the clue on their own day 25 written task. The materials and print lines omit that task. The six possible transfer sheets in `materials.csv:61–66` end on day 25. The teacher's private notes cannot substitute for the student's own written clue. This breaks the brief's required-material test and `LESSON-DAY.md:108–113`. | List each student's retained day 25 transfer sheet, with the reflection still attached, in materials. Add the six possible source paths to `leans_on`, specifying one assigned version per student. Tell the teacher to have it ready in the private folder before class. Extend the six material rows through day 26. |
| d026.md:37 | SOFT | other | The four-part map card is referenced as something to use but has no separate material or print entry. All four elements are named immediately, so the teacher can carry the step without a separate card. | Say “Write title, legend, north arrow and scale bar on the question board as the four-part map card.” |
| d027.md:15,61 | SOFT | other | The exit requires students to write categories beside the names, close that panel and retain access to the reverse-side map. The generated slip has one answer line under part (a), followed by part (b). The folding directions leave the intended writing location ambiguous. | Have students write the three categories in name order on the front answer line. Specify that they fold that answer away before revealing part (b), retaining access to the map. Check the folded arrangement at print size. |
| d028.md:73,77 | SOFT | other | The home route says to omit the detour, then directs the parent to trace a detour. It is possible to distinguish the demonstration from the omitted independent exercise, but the page does not say so. | Change the Skip line to “Leave out the second, independent detour to the upper landing.” Keep the parent's demonstration. |
| d029.md:37–41 | FIRM | lost | `u03-1.md:141` requires the teacher to model testing a **population prediction** against a second layer. The teacher instead predicts reduced crop work and asks the population dots to test it, immediately explaining that those dots cannot identify work. No actual population prediction is made and tested before release. This loses the named model for the application day's independent reasoning. | Within the existing six minutes, cover the population row. Model a tentative prediction that the drier western window might support fewer residents through crop work. Reveal its two dots and the eastern window's eight. Explain that the observed difference fits the prediction but cannot establish the residents' occupations or prove the cause. Retain the separate warning about jobs. |
| d029.md:49,55,105–109 | SOFT | content | The instruction to withhold the change is undermined by the practice sheet and practice stem already naming the closure. This is the day-side manifestation of the section finding, counted there only. | Use the neutral sheet title and revised practice stem specified in the section report. Keep the final change covered until students record their predictions. |

Counts: 2 FIRM, 3 SOFT. The repeated day 29 practice-sheet issue is excluded from these counts.

| Day | FIRM | SOFT |
|---|---:|---:|
| 26 | 1 | 1 |
| 27 | 0 | 1 |
| 28 | 0 | 1 |
| 29 | 1 | 0 |

**Data fixes for the lead:**

- `materials.csv:61–66`, rows `transfer-1.md` through `transfer-6.md`, change `used_days` from `25` to `25 26`. Append “Retain the student's assigned version for the day 26 opening evidence link.” Keep one version per student.
- The day 29 model correction requires no change to `days.csv`, the exit key or the skill. The optional practice-stem and material-title changes are recorded in the section report.

**For the layer above:** None. The four `days.csv` goals and the section's independent-work requirements can be retained.

**Checked / not checked:**

- Both requested shape reports passed. The day-specific in-memory `check_day` and `new_day_gates` checks returned zero failures. Each day received the informational note about the section plan's `21`, which is its kit version.
- The full filtered `lesson.py check` could not complete because no writable temporary directory was available. `frame.py check world-geography-and-ancient-civilizations-ii` returned zero failures. Print fit and fold behavior were not physically tested.
- The teacher prose counts are 935, 905, 946 and 940 words. These exceed the older 750-word figure in `DEFAULTS.md:5`, but `scripts/lesson.py:602–606` applies the current kit 21 ceiling of 1,200 words to these pages. I did not count this as a fault.
- Checked cumulative reading with `lesson.words()`, including practice and exit stems, source sheets, map labels and reused evidence. The four days remain within the 400-word independent-reading limit when the stated read-aloud directions are followed. Home prose counts are 116, 92, 93 and 102 words, each within 170.
- Checked for hazardous materials, compulsory public disclosure, identity assumptions and treatment of religious material. These four geography days require no personal disclosure or ritual performance. This was not a separate unit-wide sensitivity read.

**Engine and timing verification**

| Day | Full-period arithmetic | Independent work and short path | Retrieval, Show and handoff |
|---|---|---|---|
| 26, sources | 9 + 9 + 8 + 13 + 5 + 6 = 50 | With coaching, 8 solo + 5 converted partner minutes = 13. Short path drops 5 and retains 13 solo. | Island retrieval at 33. Every marked map inspected and corrected at 49–51. Exit at 65, returned on day 27 at 31. |
| 27, explicit | 8 + 8 + 9 + 14 + 5 + 6 = 50 | With coaching, 9 + 5 = 14 solo. Short path gives 14 solo. Teach and Together total 17. | Pier coordinates at 33. All boards checked, rotated and retried at 45–47. Exit at 61, returned on day 28 at 31. |
| 28, sources | 8 + 10 + 7 + 14 + 5 + 6 = 50 | With coaching, 9 + 5 = 14 solo. Short path gives 14 solo. | Late-rain retrieval at 33. All thirty routes checked and repaired at 47–49. Exit at 63, returned on day 29 at 31. |
| 29, sources | 8 + 6 + 9 + 15 + 5 + 7 = 50 | With coaching, 10 + 5 = 15 solo. Short path gives 15 solo. | Land-use retrieval at 33. Each cluster and date checked at 47–49. Exit at 63, returned on day 30 at 31. |

- Day 26's opening allocates 1 + 2 + 1 + 5 = 9 minutes. The other openings allocate 1 + 5 + 2 = 8. Each five-minute coaching block includes the final minute for one explanation, with independent work named for classmates.
- Fifteen seated pairs work simultaneously. Two one-minute explanations and three minutes of checking or writing fit the five-minute partner allocation. Day 26 uses one estimate minute, two explanation minutes and two checking minutes.
- The exit allocations include distribution and reserve one minute for collection. The daily marking estimate is 30 × 20 seconds = 600 seconds, or 10 minutes. The preparation estimate is 7 + 2 = 9 minutes. These are proposed operating times, not measured classroom results.
- Each shorter route removes five minutes for a 45-minute day. The four home routes each total 35 minutes. No additional one-adult timing impossibility was established.

**Scored-question teaching and answer check**

| Item | Where taught | Where the answer was sought and result |
|---|---|---|
| `s03-X26` | `d026.md:37–43,47–51,61,89` teaches position, relief, profiles, river symbols, bar measurement and straight versus bent distances. `d001.md:39` previously models consecutive bars. | Checked the world locator, relief segments, population strip, road models, teacher talk, student prompts and `evidence-26.md:11–21`. The northern outlet is withheld in practice. The measured span is approximately 499 km, consistent with the key. The misplaced endpoint is reported above. |
| `s03-X27` | `d027.md:33,37–47,53,85` teaches category symbols, coordinate order, direction and description. `d002.md:37–39` teaches whole-degree estimation and adding relative location to text. | Checked both practice grids, the regional map, travel note, student prompts, the generated slip and `evidence-27.md:11–13`. The plotted Busan point reads approximately 35.1° N, 129.0° E, southeast of Seoul. [Busan's municipal port account](https://www.busan.go.kr/eng/bsport) corroborates the whole-degree location. The category answer is protected by the instructed sequence. |
| `s03-X28` | `d028.md:37–45,49,55` teaches barriers, workable loess, irrigation, erosion, floodplain risk, surplus, specialized work and coordinated decisions. | Checked the route table, soil account, overhead views, previous relief map, storage prompt and `evidence-28.md:11–13`. The new cross-section supplies evidence students must interpret. Its high-water line is above the fields. The source does not supply a completed answer about this village's work. |
| `s03-X29` | `d029.md:37–41,45–49,53–59,87` covers the regional factors, density, harbor and forestry vocabulary, work, access and human decisions. The missing population-prediction demonstration is reported above. | Checked the regional grid, rainfall and height layers, invented counts, market case, hiring prompt, teacher language and `evidence-29.md:11–16`. The Japanese profiles require new causal links. Their dots and site descriptions do not give the completed explanation. No hard answer giveaway was found. |

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-ii:26": {"courses/world-geography-and-ancient-civilizations-ii/u03-1/d026.md": "d3cbcfacadcb8149"}, "day:world-geography-and-ancient-civilizations-ii:27": {"courses/world-geography-and-ancient-civilizations-ii/u03-1/d027.md": "40b60657f9db1938"}, "day:world-geography-and-ancient-civilizations-ii:28": {"courses/world-geography-and-ancient-civilizations-ii/u03-1/d028.md": "c6a18e244aa31668"}, "day:world-geography-and-ancient-civilizations-ii:29": {"courses/world-geography-and-ancient-civilizations-ii/u03-1/d029.md": "f5ff6896b534b09a"}} -->
