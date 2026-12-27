STATUS: FAIL  
Line: days math-grade-5 146-149

I read days 146, 147, 148 and 149 in order, including their teacher, student, home and shorter-period instructions. I checked each against its section block, goals, items, wrong answers, handbacks, materials and preceding teaching. Both application days have substantive retrieval, guided checks and independent work. The check and response days preserve their distinct engines. Two hard faults remain, one affecting assessment independence for unfinished cart graphs and one affecting the recorded evidence for day 149.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d148.md:43-45,76,109` | FIRM | content | `u10-4.md:32` and `cart.md:7` require plotting to finish before the second prompt is revealed. The teacher page schedules a common reveal after 5½ plotting minutes, then permits unfinished work on either sheet in the six-minute finishing window. A student still plotting can consequently hear or see `(3,12)`, one of the three answers to C2a, before completing that graph. The student page itself says to finish plotting first. | Require the teacher to verify completion before revealing or reading C2b. Give unfinished graphers the finishing or access window with the lower prompt folded under. Release the question privately to finishers or wait for everyone. Withhold the spoken prompt from unfinished graphers. Preserve each student's 2½ explanation minutes, supplying separate access time on the short path. Apply the same completion condition at home. |
| `days.csv:150`, `d149.md:40,62-76` | FIRM | content | The recorded goal is “Use unit evidence to reteach one identified gap, revise an explanation and check the changed reasoning.” Its `shows` cell assigns the first clause solely to `s10-M1`, a day 142 multiplication assessment, even though day 149 retains its earlier score and uses it only for error L. Kit 21 `voice.txt:12` says `shows` names only this day's items. The trace falsely identifies an earlier multiplication product as the evidence for the entire unit response. | Remove M1 from the day 149 goal trace. Record reteaching as a teacher action with `none`. Tie revision to the fresh explanation items that actually ask for reasoning, and retain all thirteen assigned exits for the final check. Keep M1 in the materials, ledger and conference instructions. Exact CSV wording is below. |
| `d146.md:34,56` | SOFT | timing | An owed Reading strips ticket receives six minutes, while `d145.md:66` gives the original task five plotting minutes, two explanation minutes and two half-minute paper transitions, totaling eight. The reduced makeup allowance is unexplained. The preceding section permits a shorter makeup, so this does not establish impossibility. | Give the owed ticket eight supervised minutes before class where its answers could be revealed. If completed during plotting, reserve eight of the ten minutes and let the student finish the shadow points in the subsequent nine-minute block. |
| `d147.md:94-104` | SOFT | engine | The short path has five minutes of modeling and five of Together, totaling ten minutes against the 45-minute explicit range of 11 to 16 in LESSON-DAY.md:180. The shortfall is 1/45, or 2.2 percentage points. ENGINES.md:81,155-156 treats this share discrepancy as SOFT. | Identify the first minute of guided area tracing as the conclusion of Together. Keep the five-minute tank-to-area repair intact, with the remaining four minutes comprising one tracing minute and three independent retry minutes. Mirror the part boundary in the section's short-path description. |
| `d147.md:89`, `patterns.md:11` | SOFT | other | The home block directs the parent to give written hints on the Pattern graph but names none of its four numerical items or the frame item. The home generator supplies answers for referenced items and automatically includes end items only on a Check day (`lesson.py:2539-2544`). This Application day therefore leaves the parent without the corresponding feedback guide in that view. | Give the parent a direct instruction to consult the private Pattern graph key before writing feedback. Identify starts, matching positions, scale, relationship and reason as the numerical checks. Keep frame practice unscored. |
| `d149.md:91-95` | SOFT | other | The home block asks the parent to choose a matching contrast and notebook task without mapping the selected question number to the printed practice headings. The teacher page has the mapping, but the separately generated parent view does not carry it. | Add a compact mapping in the home block. Use Coordinates for 1-5, Parallel sides for 6-7, Triangles for 8, Patterns for 9-11, Measurements for 12 and Tens practice for 13. Retain Another claim for secure students. |
| `d149.md:14-16`, `days.csv:150` | SOFT | other | The header uses `exit: master`, while the CSV says `half`. The actual directions are workable because the master is displayed and students use half sheets, except for question 4. The two fields describe different aspects of delivery without explaining the distinction. | Keep the master suppression of generated slips. State explicitly in the print line that the half sheet is the response paper for the displayed master, with Crossing grid replacing it for question 4. |

Counts: 2 FIRM, 5 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 146 | 0 | 1 |
| 147 | 0 | 2 |
| 148 | 1 | 0 |
| 149 | 1 | 2 |
| **Total** | **2** | **5** |

Data fixes for the lead: Replace only `data/plans/math-grade-5/days.csv` day 149's `shows` cell with the following, retaining its other columns.

```text
Use unit evidence to reteach one identified gap = none; revise an explanation = s10-X149e s10-X149g s10-X149h s10-X149k; check the changed reasoning = s10-X149a s10-X149b s10-X149c s10-X149d s10-X149e s10-X149f s10-X149g s10-X149h s10-X149i s10-X149j s10-X149k s10-X149l s10-X149m
```

The revision itself is visible in the notebook and returned work. The named explanation exits provide fresh evidence of the revised reasoning. Keep the original M1 assessment and score unchanged.

For the layer above: The day 149 short-period perimeter return needs the source-map reconciliation recorded in the section report. No change to the unit goals, assessment questions, standards or numerical keys is needed.

Checked / not checked:

- **Mechanical checks.** Both requested verbose engine reports returned no line naming these four days or their section. The full filtered lesson check stopped for lack of a writable temporary directory. The scoped lesson fallback with printing disabled reported zero failures. Frame and Kit 21 checks also passed. The lesson notes concern unwritten receiving days 150, 154 and 156. Their CSV obligations were checked, but receiving pages could not be verified.
- **Engine substance.** Day 146 retrieves decimal comparison and the prior graph at lines 32-34, scans every plotted answer and retries at 46-48, names the day 145 group at 54-56 and closes with E146 and its handoff at 66-98. Day 147 retrieves missing dimensions at 32-34, checks every outline and dot at 44-48, takes the day 146 group at 52 and closes with E147 at 68-112. Day 148 uses the Check exception to I1, I2 and the separate exit under ENGINES.md:107. Day 149 retrieves and scans at 34-36, assigns by evidence at 40-54, gives independent revision and application at 40 and 62-66, then collects one response from everyone at 70-76.
- **One-adult timing.** The stated full and shortened schedules sum as follows. This is a paper audit, not a classroom trial.

| Day | Full schedule | Short schedule | Independent work and logistics |
|---|---|---|---|
| 146 | 6 + 10 + 9 + 23 + 7 + 5 = 60 | 6 + 6 + 5 + 23 + 5 = 45 | The solo block contains 4 revision, 10 plotting/repair and 9 comparison minutes. With a five-minute teacher model, 18 remain for individual revision, retry and comparison. Fifteen simultaneous pairs use 1 + 2 + 2 + 2 = 7 minutes. |
| 147 | 5 + 8 + 7 + 29 + 6 + 5 = 60 | 5 + 5 + 5 + 5 + 16 + 4 + 5 = 45 | The 29-minute block holds 5 area, 4 comparison, 16 numerical and 4 contextual minutes. Even after teacher-led tracing, the independent floor is met. Fifteen simultaneous pairs use 1 + 2 + 2 + 1 = 6 minutes. |
| 148 | 5 + 6 + 22 + 16 + 6 + 5 = 60 | 2 + 6 + 22 + 10 + 5 = 45 | C2 permits ½ + ½ + 5½ + ½ + 2½ + ½ = 10 minutes. This fits the ordinary route. The outstanding concern is the reveal for unfinished plots. |
| 149 | 5 + 8 + 10 + 6 + 21 + 10 = 60 | 5 + 8 + 10 + 12 + 10 = 45 | Even the multiplication group has 8 + 16 = 24 independent minutes on the full route and 8 + 10 = 18 on the short route. The optional exchange uses 2 + 1 + 1 + 2 = 6 minutes concurrently. |

- **Marking and returns.** Thirty exits at 18 seconds each take nine minutes. Day 146 adds 30 × 30 seconds = 15 minutes for M1. Day 147 adds 30 × 3 = 90 minutes for P1. Day 148 allows 30 × 3 = 90 minutes for new work and 30 × 3 × 1 = 90 for saved records. Day 149 adds 30 × 3 = 90 minutes for revised checks. The totals of 24, 99, 180 and 99 agree with the headers. The heavier marking is disclosed. H1Q, H1T, M1, P1, F1, C1 and C2 retain their separate revision and scoring arrangements.
- **Reading load.** Used `lesson.words()` on the student frames, referenced questions and supplied pieces. Student pages alone count 143, 155, 82 and 199 words. Day 146 remains below 350 even with Triangle groups, Reading strips, the earlier slip, Shadow readings and grids added, excluding the current read-aloud exit. Day 147's page plus Pattern graph, the returned tank materials, Two products and practice and exit grids totals 336 before excluding aloud prompts. Day 148's page plus Pattern graph, Axes and points, Cart readings and Rectangle grid totals 321 before read-aloud exclusions. Day 149 displays one assigned practice route and one assigned exit, so an individual does not read all 182 menu words or every practice route. No established student-cap failure. Kit 21's teacher ceiling is 24 × 60 = 1,440 words. All four teacher pages fit. The 47-minute home check fits the assessment exception in LESSON-DAY.md:257-260.
- **Assessment teaching and answer exposure.** Checked each question against its preceding teaching, the same-day teacher and student text, the matching item rows, printed pieces, retained work and reveal instructions. The following table records the teaching evidence and result. Earlier day references are to the same course.

| Question | Teaching evidence | Answer exposure and content check |
|---|---|---|
| E146 | `d146.md:38-48,54-58` | Shadow readings teach two scales and contextual interpretation. Tank grid supplies axes only. Neither the lower tank observation nor its interpretation is modeled. |
| P1a | `d143.md:35-37`, `d144.md:35-37` | Starts and increasing and decreasing rules are taught. The two new lists are absent from the earlier models. |
| P1b | `d143.md:37,43`, `d145.md:36-38` | Corresponding positions and order are taught. The four required pairs must be formed. |
| P1c | `d145.md:36-44,50-56` | Axis assignments, scales and plotting are taught. Pattern graph provides unmarked ruling. |
| P1d | `d144.md:35-47`, `d145.md:48` | Equal transfers and changing gaps are taught. The front does not disclose the invariant sum of 15. The back is withheld during the initial attempt. |
| F1(a) | `d147.md:38-48` | The drawing-to-point relationship is taught with different dimensions. Students interpret `(8,7)` with units. Feedback only. |
| F1(b) | `d147.md:40,46,54` | Opposite sides and the perimeter calculation are taught using perimeter 28. The new 30-centimeter decision requires calculation. Feedback only. |
| E147 | `d071.md:34`, `d147.md:34,40,48-52`, `d141.md:37` | Missing sides, dimension order and square attributes are taught. Area 36 and the square case are reserved. The grid is blank. |
| C1a | `d135.md:35-51`, `d136.md:37-45`, `d137.md:35-49` | Shared zero, regular intervals, coordinate order, boundary points and fractional locations are taught. The three assessment locations are not preplotted. |
| C1b | `d135.md:31,39`, `d136.md:37-39,53-55` | Parallel lines, guide intersections and distances from the opposite axes are taught. Neither D nor its two distances appears as an answer on the sheet. |
| C2a | `d145.md:50-56`, `d146.md:40-58` | Contextual scales and plotting are taught. The cart graph is blank. The subsequent question can expose one unfinished point under the fixed reveal schedule, as reported above. |
| C2b | `d146.md:42,48,58` | Reading both quantities and units is taught. With the data covered as directed, the student must interpret the named point from the graph. |
| E149.1 | `d136.md:37-39`, `d149.md:46` | Different ordered pair. No route for `(12,5)` is supplied. |
| E149.2 | `d135.md:35-49`, `d149.md:46` | Axis construction follows a repair of misplaced origins. Students must construct their own axes. |
| E149.3 | `d135.md:35,45-51`, `d137.md:35`, `d145.md:50` | Equal spacing and non-unit scales are taught. Neither internal label is supplied. |
| E149.4 | `d135.md:39`, `d149.md:46,62` | The repair distinguishes a crossing from a cell at another location. Crossing grid has no marked answer. |
| E149.5 | `d136.md:45`, `d137.md:41`, `d149.md:46` | Zero movement is taught. The repair uses a horizontal-axis case and the exit requires a vertical-axis explanation. |
| E149.6 | `d138.md:43`, `d141.md:37,43,49`, `d149.md:48,62` | Rhombus attributes and counterexamples are taught. The day's rectangle and parallelogram contrasts do not supply the requested labeled rhombus. |
| E149.7 | `d139.md:35-37`, `d149.md:48` | Inclusive trapezoid membership is taught. The repair uses a slanted figure. Students must apply the rule to a square. |
| E149.8 | `d142.md:36-44`, `d149.md:48` | Inclusive side classification is taught with strips. The numerical triangle is a fresh application. |
| E149.9 | `d143.md:35-43`, `d145.md:36-38`, `d149.md:50` | Matching table positions is taught. The new middle pair is not printed together. |
| E149.10 | `d143.md:35`, `d144.md:37`, `d149.md:50` | Recording starts and applying subtraction are taught. The repair uses a different increasing rule. |
| E149.11 | `d144.md:43`, `d145.md:48`, `d149.md:50` | The change in a lead is taught through unequal additions. The new increments require a fresh reason. |
| E149.12 | `d146.md:42-48`, `d149.md:52,62` | The student transfers a measurement interpretation to hours and printed pages. No same-case sentence is supplied. |
| E149.13 | `d062.md:34,58`, `d136.md:53`, `d149.md:54,64` | Standard multiplication and tens-row value are taught with different factors. The required product and tens row are absent from the practice examples. |

- **Saved evidence.** H1Qa is taught at `d138.md:35-43`, `d139.md:35-37` and `d141.md:37`. H1Qb draws on `d140.md:35-49` and `d141.md:43`. H1Ta and H1Tb draw on `d142.md:36-48`. M1 draws on `d062.md:34,58` and `d136.md:31,53`. I checked the saved sheets, revision directions and scoring handoffs for contradictions. This was not a replacement blind key read of those earlier sections.
- **Limits.** No classroom trial, rendered-page review or independent prevalence study was performed. The cited base lessons were checked online. The anticipated error frequencies remain memory-based, as the plans disclose. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-5:146": {"courses/math-grade-5/u10-4/d146.md": "31585ad1ebd75d89"}, "day:math-grade-5:147": {"courses/math-grade-5/u10-4/d147.md": "060dd49614182507"}, "day:math-grade-5:148": {"courses/math-grade-5/u10-4/d148.md": "c99aa271f1812b3a"}, "day:math-grade-5:149": {"courses/math-grade-5/u10-4/d149.md": "49729b689fd83bc6"}} -->
