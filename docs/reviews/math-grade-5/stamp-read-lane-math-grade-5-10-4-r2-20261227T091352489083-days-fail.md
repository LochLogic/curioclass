STATUS: FAIL  
Line: days math-grade-5 146-149

I read all four days in order, including their teacher, student, home, shorter-period and handoff instructions. I checked the preceding teaching and saved assessment papers against the new questions. The ordinary-day engine structures are present, and the mathematical answers checked are sound. The unfinished numerical assessment, the cart assessment's internal timing and the response assignment need correction. The shorter-period practice transfer is counted once in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d147.md:56–58,74; d148.md:81 | FIRM | key | Day 147 reads frame practice aloud after the numerical work is closed, but day 148 explicitly allows unfinished numerical work to continue. The back supplies `(8,7)` and the dimensions 11 and 4, which are the last two answers to P1b and P1c. A student still owing those numerical items can hear their answers before completing them. This breaks u10-4.md:22,26 and the same-question answer rule in AGENTS.md:110–112. Covering the sheet alone does not prevent hearing the prompt. | Before revealing or reading the back, identify anyone with unfinished numerical work. Keep those students beyond sight and hearing of the frame prompt, or defer the prompt for everyone until all numerical work is complete. Give affected students their full four private frame minutes afterward. Apply the same protection to the board-only path. |
| d148.md:31,43,74,79 | FIRM | timing | C2 is allotted ten minutes, including on the short path. The page promises seven independent plotting minutes and three independent explanation minutes. That is already 7 + 3 = 10. The required opening and closing half minutes bring it to 11 before reading both prompts, covering the data and unfolding the question. The optional finishing window disappears on the short path. | Within the ten-minute C2 allocation, specify 30 seconds to open, 30 seconds to read the first prompt, 5½ minutes to graph, 30 seconds to cover the data and reveal and read the second prompt, 2½ minutes to explain, and 30 seconds to file. Mirror the workable split at home. Preserve all three points and both coordinate meanings. |
| d149.md:28,36,40–44 | FIRM | handoff | Day 148:55 instructs the teacher to choose the first unresolved need **after revision**. Day 149 fixes the question number before class, confirms it before revision, collects the revised papers and immediately begins the previously assigned repair. It provides no decision point for a child who has resolved that error or whose next need is now first. This loses the receiving decision promised by d148.md:55,89 and the first-unresolved-need rule in u10-4.md:50. | Make the prewritten number provisional. During the eight revision minutes, have students flag the changed step and have the teacher confirm or redirect the provisional assignment against the marked component. Use the opening of the repair block to communicate the final number privately. Route students with no remaining need to the secure case. |
| d146.md:34,56 | SOFT | timing | The six-minute makeup for day 145's ticket is shorter than its original eight-minute allocation. Day 145:66 suggests five minutes for plotting and two for explaining, plus two half-minute transitions. The makeup gives no corresponding abbreviated split. | Use the full eight supervised minutes before class for a missed ticket, or specify a workable makeup split that preserves the three fractional plots and relationship explanation. Remove the conflicting six-minute alternative. |
| d147.md:84–88 | SOFT | other | The home guide asks the parent to provide written hints on Pattern graph, but its generated question section contains neither P1a–P1d nor F1. The parent has no supplied numerical key or explanation of the distinction between scored and feedback-only components in that view. | Name the Pattern graph sheet explicitly in the home print directions and supply the parent with the numerical key and feedback-only frame guidance through the existing assessment key or linked parent reference. |
| d148.md:51–55 | SOFT | key | The marking direction says to show short point answers without identifying precisely which answers may appear. The next day's revision still includes the constructed points and D. The unit plan authorizes short-answer comparison, so this is a clarity issue. | Specify the permitted comparison display and retain the original independent marks separately. Keep the distance explanation and contextual interpretation out of the display. |
| d149.md:84–95 | SOFT | other | The parent is told to work through a contrast and give the matching notebook task, but the home block provides neither the question-to-practice mapping nor the relevant practice references. Its generated question section includes the recall and exit items only. | Add the mapping from questions 1–5 to P149-2, 6–7 to P149-3, 8 to P149-4, 9–11 to P149-5, 12 to P149-6 and 13 to P149-9 followed by P149-7. Name P149-8 for secure students and identify the corresponding contrast. |

**Counts:** 3 FIRM, 4 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 146 | 0 | 1 |
| 147 | 1 | 1 |
| 148 | 1 | 1 |
| 149 | 1 | 1 |

**Data fixes for the lead:** None additional to the section report. The proposed day fixes preserve the existing item stems, keys, standard codes and main part totals.

**For the layer above:** Resolve the short-period practice transfer identified in the section report. No change to the mathematical goals or scored assessment requirements is needed.

**Checked / not checked:**

- **Mechanical checks.** Both `dayshape.py report` runs returned zero relevant findings. The normal `lesson.py check` stopped at the sandbox's missing writable temporary directory. With rendering disabled, the filtered rerun reported zero failures for each day, and `lesson_course.py math-grade-5 146 149` independently returned zero failures across the four days and nine pieces. `frame.py check math-grade-5` returned zero failures.
- **Engine and time arithmetic.** The following totals include the named parts in their published order. The internal exceptions are reported above.

| Day | Full path | Short path | Engine evidence |
|---|---|---|---|
| 146 | 6 + 10 + 9 + 23 + 7 + 5 = 60 | 6 + 6 + 5 + 23 + 5 = 45 | Decimal retrieval at 32, boards and retry at 46–48, independent revision and graph work at 52–58, exit and handoff at 66,98. |
| 147 | 5 + 8 + 7 + 29 + 6 + 5 = 60 | 5 + 5 + 5 + 5 + 16 + 4 + 5 = 45 | Missing-side retrieval at 34, boards and retry at 44–48, tank group and independent work at 52–58, exit and handoff at 66,102. |
| 148 | 5 + 6 + 22 + 16 + 6 + 5 = 60 | 2 + 6 + 22 + 10 + 5 = 45 | Check engine exemption from retrieval, Show and a separate exit applies under ENGINES.md:107. Independent work, collection and response handoff are present at 35–57,89. |
| 149 | 5 + 8 + 10 + 6 + 21 + 10 = 60 | 5 + 8 + 10 + 12 + 10 = 45 | Retrieval and scanned mark at 34, revision at 40, groups at 44–54, parallel application at 62–66, individual exit and record at 70–76,111. |

- **One adult.** Days 146 and 147 use 15 simultaneous pairs. Day 146 budgets 1 + 2 + 2 + 2 = 7 minutes. Day 147 budgets 1 + 2 + 2 + 1 = 6. Day 149's optional exchange budgets 2 + 2 + 2 = 6. The named independent tasks allow the teacher to meet a selected group. Marking arithmetic is consistent: 30 × 18 seconds = 9 minutes, 30 × 30 seconds = 15 minutes, and 30 × 3 minutes = 90 minutes. Day 148 explicitly budgets the additional 90 minutes for saved records.
- **Reading load.** Using `lesson.words()`, the four student pages contain 143, 155, 82 and 188 words respectively. I also checked the relevant sheets, returned prompts and assigned menu lines. Day 149 requires one assigned response, not all 13. I found no required independent reading path demonstrably above 350 words. The current kit's teacher-prose ceiling differs from the older DEFAULTS wording, as implemented in `lesson.py:602–606`.
- **Safety and access.** The tasks use supplied measurements, ordinary paper, pencil marks, folders and classroom displays. No outdoor observation, personal financial disclosure, hazardous movement or required cutting by children was found. Enlarged ruling and student-directed marking are provided.
- **Question-by-question teaching and answer search.** The table identifies the teaching lines and the material inspected for an answer to the same question. Earlier-day filenames refer to the corresponding grade 5 course pages.

| Question | Where taught | Where the answer was sought and result |
|---|---|---|
| E146 | d146:38–48,54–58 | Shadow readings, student frame, tank grid and exit stem. The shadow example uses different readings. The tank grid is unmarked. |
| P1a | d143:35–37; d144:35–37 | Pattern graph front and preceding rectangle work. Starts and rules are supplied as required. The back poses the unfinished-work problem above. |
| P1b | d143:37,43; d145:36–38 | Pattern graph front, back and spoken frame prompt. Two corresponding pairs are disclosed on the unfinished path. |
| P1c | d145:36–44,50–56 | Practice grids and Pattern graph. The grid is blank. The back supplies two locations if numerical completion is delayed. |
| P1d | d144:35–37,47; d145:44,48 | Pattern graph and frame prompt. Earlier work teaches preservation of a total with different values. No complete explanation is printed on the front. |
| F1(a) | d147:38–48 | Rectangle models and frame prompt. The student must apply the dimension order and units. Feedback only. |
| F1(b) | d147:38–46,54 | Perimeter models and frame prompt. The earlier perimeter is 28, and the new calculation concerns 30. Feedback only. |
| E147 | d071:54–60; d141:35–37; d147:34,40–52 | Rectangle grid, practice drawings, Pattern graph and exit stem. Neither the equal-dimension example nor its missing widths appear in practice. |
| C1a | d135:35–45; d136:37–45; d137:35–47 | Axes and points, prior returned papers and directions. Blank ruling supports the requested construction. No worked assessment construction appears. |
| C1b | d135:35–39; d136:39,55; d138:35 | Axes and points and the marking directions. Both parallel conditions are supplied, while students must derive D and its distances. |
| C2a | d145:50–56; d146:38–58 | Cart readings, blank grid and preceding check sheet. The observations are givens. The graph is unmarked. |
| C2b | d146:42–48,58 | Cart readings and the folded question. The data are covered and the child's graph remains available for interpretation. |
| E149.1 | d136:37–39; d149:46 | Coordinate contrast and menu. The practice pair differs from `(12,5)`. |
| E149.2 | d135:35–45; d149:46 | Numbered scrap edges, returned axes and menu. Supports are cleared before construction. |
| E149.3 | d135:35,49; d137:35–41; d149:46 | Scale contrast and menu. No completed six-space scale is supplied. |
| E149.4 | d135:39; d149:46,62 | Practice cell, menu and Crossing grid. The grid has no answer mark. |
| E149.5 | d136:45; d137:41; d149:46 | Boundary-point contrast and menu. Practice uses zero rise, while the question requires zero horizontal travel. |
| E149.6 | d138:43; d141:35–43; d149:48,62 | Category contrast, practice claim and menu. The earlier reversal concerns different categories. No completed counterexample is supplied at exit. |
| E149.7 | d139:35–43; d141:37; d149:48 | Parallel-pair contrast and menu. The inclusive definition is taught, and the new question requires applying it to a square. |
| E149.8 | d142:36–44; d149:48 | Triangle groups, strip contrast and menu. The new numerical side case requires both classifications and their justification. |
| E149.9 | d143:35–37; d145:36–38; d149:50 | Pattern rows and menu. No middle pair from the exit rows is supplied. |
| E149.10 | d143:35; d144:37; d149:50 | Starting-term contrast and menu. The decreasing rule is new. |
| E149.11 | d143:43; d144:43; d145:48; d149:50 | Gap examples and menu. The new rule increments require students to determine the change. |
| E149.12 | d146:42–48; d149:52,62 | Shadow picture, strip task and menu. Neither practice context supplies the printing interpretation. |
| E149.13 | d064:55–71; d136:53; d149:54,64 | Two products, the tens contrast, independent row and menu. The new product is 21,164, with a tens row of 20,350. Neither is supplied during practice. |

- **Saved records.** H1Q diagram and reasoning trace to d138:35–43, d139:35–43, d140:35–43 and d141:35–43. H1T classification and inheritance trace to d142:36–44 and the earlier hierarchy teaching. Their saved sheets, M1 records and revision instructions were checked against the unit plan. These are reused performances, not fresh questions on day 148.
- **Handoffs.** Checked day 145's outgoing instructions and the returns through day 149 against handbacks.csv:170–180. The lesson checker correctly notes that days 150, 154 and 156 are unwritten. Their intended uses agree with the available course rows, but their receiving pages cannot yet be verified.
- **Limits.** No rendered-page inspection or classroom trial was performed. The linked [lesson 12](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-12/preparation.html) and [lesson 13](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-13/preparation.html) preparation pages were opened. The mathematical judgments use the supplied tasks and direct calculations. No independent outside claim rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-5:146": {"courses/math-grade-5/u10-4/d146.md": "31585ad1ebd75d89"}, "day:math-grade-5:147": {"courses/math-grade-5/u10-4/d147.md": "496cbf50f380dc52"}, "day:math-grade-5:148": {"courses/math-grade-5/u10-4/d148.md": "48c3d748ab0d2f21"}, "day:math-grade-5:149": {"courses/math-grade-5/u10-4/d149.md": "8b1a1baed7dc08e7"}} -->
