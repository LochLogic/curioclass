STATUS: FAIL
Line: days science-grade-8 117-121

Read all five days in order, including their teacher, student and home versions, and checked their referenced items and materials. The classroom sequence retrieves earlier learning, includes genuine all-student checks, provides substantial individual work and protects the two-sheet assessment. The home instructions omit indispensable teaching materials, and day 119 takes required comparison time from students receiving sampling help. The three section-level faults also affect delivery and are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d117.md:78-89`, `d118.md:75-86`, `d119.md:78-89`, `d120.md:67-78` | FIRM | lost | The generated home guides tell parents to print the student page and ticket. Day 117 never establishes the mixed-by-usual parental pair or teaches how to construct the square at home. Day 118 needs the separate graph, sample records and readings. Day 119 needs the Sales notice and agency texts. Most decisively, day 120 allocates 10 + 10 + 10 = 30 minutes to drafts whose prompts are absent from both the generated home questions and its named student opening page. I checked the generated home text in memory. This breaks the same-goal requirement in `LESSON-DAY.md:250-255` and the requirement that the work can run from the supplied materials. | Add explicit home print and reuse instructions for every required piece. On 117 specify the parental bars and demonstrate how to combine the headings before independent work. On 118 identify the graph and readings and mark the predicted and observed shares. On 119 name the Sales notice and readings before asking about the writer. On 120 explicitly require Three private records, A scarce crop and Three readings, then identify the P3, P1 and P2 prompts in release order. Keep all answers out of the child's view. |
| `d119.md:56-60` | FIRM | timing | `days.csv:120` reserves ten minutes to compare the supplied pages with the advertisement, identify bias and justify the stronger method. The selected group spends the first five of those ten minutes checking equal draws and tracing reproductive cells. Equal-draw repair is separate from comparing the advertisement and sources. The group has at most 10 − 5 = 5 minutes of dedicated comparison before the next five-minute crop task. The same loss occurs when Share is dropped. | Complete the sampling repair using the five-minute graph review at lines 34–36 or during the sampling feedback. Use all ten minutes at line 58 for the advertisement comparison. Confer with the selected group using the actual notice, agency passage and transmission evidence while the other students complete the same comparison independently. |
| `d118.md:49-51` | SOFT | engine | The explicit engine calls for students to show each answer before proceeding. The text asks for both predictions before results and then checks both boards. The individual inspection and repair are present, but the sequencing could leave the second prediction committed before the first misconception is addressed. | State the order for each round separately. Predict, show every board, respond to mistakes, sample, compare, then change the parent. |
| `d119.md:70-72,99-101` | SOFT | handoff | Tomorrow promises the comparisons and crop discussion but does not name the F and J signs that the next teacher should look for. The marking paragraph mentions only the counterexample. The following day's Warm-up does contain both signs, so this is not an additional lost repair. | Name the fixed-count claim and reliance on an official seal in Tomorrow. Direct the teacher to flag both while sorting X119 and the sampling comparisons. |
| `d120.md:51` and `readings-118.md:10-26` | SOFT | other | Students may cite a reading by number, but the three readings have headings and no numbers. The sources remain identifiable by title. | Number the three headings 1, 2 and 3, or permit citation by the printed heading throughout. |
| `d121.md:32-38`, `u05-3.md:194` | SOFT | engine | The day separates the first sheet into two fourteen-minute Check parts. The section plan lists one 28-minute Check part. The split agrees with `days.csv` and the unit's item allocations, and changes no assessment time. | Split the section plan line into the same two fourteen-minute headings, keeping distribution inside the opening minute and retaining the five-minute first response. |

Counts: 2 FIRM, 4 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 117 | 1 | 0 |
| 118 | 0 | 1 |
| 119 | 1 | 1 |
| 120 | 0 | 1 |
| 121 | 0 | 1 |

The shared home-material fault is counted once on day 117, where it begins, and requires correction through day 120.

Data fixes for the lead: none for the day-level FIRMs. Retain `handbacks.csv:296-312` and the assessed item requirements.

For the layer above: The section report identifies the repair collision, missing group comparison and combined reading excess. No additional unit-plan change is needed.

Checked / not checked:

- **Mechanical checks.** Both requested day-shape reports had no in-scope findings. The ordinary filtered `lesson.py check` stopped because the read-only sandbox had no usable temporary directory. With rendering disabled, the filtered run reported zero failures on all five days, and the scoped `lesson_course.py science-grade-8 117 121` check reported zero failures across five days and 13 pieces. The repository-wide non-rendering retry had not finished at the reporting cutoff. `frame.py check science-grade-8` returned zero failures. Printed page and ticket fit remain unverified.
- **Engine and time audit.** The following are scheduled minutes. Set-up, handing out, collection and transitions must remain within the stated intervals.

| Day | Parts and arithmetic | Invariants and teacher moves |
|---|---|---|
| 117 | 7 + 9 + 14 + 10 + 5 + 5 = 50. Groups use 2 planning + 8 trials + 2 posting + 2 storage = 14. Six tables work simultaneously. Share uses 3 × 1 + 2 = 5. | Retrieval at 36–38. Jot and inspect every sketch at 42–46. Restore a single contribution on a miss. Individual work and C repair at 58–60. X117 at 68, hand-off at 101. |
| 118 | 7 + 8 + 10 + 15 + 5 + 5 = 50. Sampling allows eight minutes before two minutes of storage. Partners use two one-minute turns within five. | Retrieval at 35–37. Explicit explanation begins with class data at 41. Boards, inspection and repair at 47–51. Fifteen minutes of individual graph and source work at 55–57. X118 at 65, hand-off at 98. |
| 119 | 7 + 8 + 10 + 15 + 5 + 5 = 50. Eight sampling minutes plus two for storage. Three concurrent table roles beyond the two drawers. Share uses 3 × 1 + 2 = 5. | Retrieval at 34–36. Jot, inspect every route and repair at 40–46. Individual work at 58–60, subject to the timing finding. X119 at 68, hand-off at 101. |
| 120 | 5 + 5 + 5 + 30 + 5 = 50. Partners use 2 × 1 + 2 writing + 1 storage = 5. Three drafts take 3 × 10 = 30. Exit takes 4 + 1 = 5. | Retrieval at 35. Jot, inspect every consequence and repair at 41–43. Individual drafts at 51–53. X120 at 57, delayed hand-off at 90. The repair collision is recorded above. |
| 121 | 14 + 14 + 5 + 12 + 5 = 50. Assessment work totals 40 minutes and response totals ten. | Check-day exemption applies. Independent work, collection between sheets, no extra exit and private priority tag at 32–56. Tomorrow at 84 sends repairs to day 122. |

- The four teaching days schedule 10 + 15 + 15 + 30 = 70 individual minutes in 200, or 35%. The investigation run clears its 20% floor, and the explicit day schedules 15 minutes against its 13-minute floor. The assessment does not require a Warm-up, `Show:` or separate exit.
- Marking arithmetic agrees with the unit allocation. Thirty tickets at 16 seconds take eight minutes. Thirty draft comments or assessment tags at 30 seconds take 15 minutes. The later M1 and M2 marking windows use 15 students at one minute per night.

**Exit and assessment question audit**

| Question | Where taught | Where checked for a supplied answer and result |
|---|---|---|
| X117 | `d117.md:38,44-54,58-60` teaches ordered paths, chromosome contributions, the square and simple dominance. | Checked the cattle family drawings, draw mat, tally, fallback counts, spot example and teacher talk. The crested siblings require a new diagram and square. Dd and dd are both possible. No same-question answer found. |
| X118 | `d117.md:38,52-58` and `d118.md:35-43,49-55` teach pooling, fractions, predicted shares and sampling variation. | Checked the graph, six-table fallback, samples, feedback strips and source pages. The fin batches are new. The observed share is 6/16 = 3/8, above 1/4. No supplied answer found. |
| X119 | `d117.md:44-54`, `d118.md:49-57` and `d119.md:42-60` teach transmission, parent choice and checking a claim against evidence. | Checked both sampler rounds, the advertisement, three readings, teacher explanations and notice prompts. The pollen cross is new. Both parents can contribute l, making ll possible and defeating the guarantee. No supplied answer found. |
| X120 | `d117.md:38,44-54`, `d118.md:37-51` and `d119.md:50-54` teach independent choices, pairing probabilities and variation from expectation. | Checked returned comparisons, the proposal, all draft prompts and the earlier feedback strips. No worked Pp by Pp cross appears. The correct distribution is 1/4 PP, 1/2 Pp and 1/4 pp. The correction follows independent work. |
| P3 | `d118.md:49-61`, `d119.md:42-60` and `d120.md:35-47` teach selection, direct changes, reproductive routes, evidence limits and access. | Checked all three agency readings, the advertisement, proposal and teacher prompts. The readings are the explicitly authorized evidence. They do not supply a complete nursery synthesis. The draft is retained for later revision. |
| P1 | `d114.md:42-50`, `d115.md:39-57` and `d116.md:36,42-54` teach the chromosome-protein link, consequences, unchanged function and untested conditions. | Checked the earlier examples and day 120 source and draft sequence. The pond animal's three specific outcomes are new. No model answer appears on the released sheet. |
| P2 | `d112.md:39,45,53,61`, `d113.md:36,50-56` and `d116.md:46-48` teach cell jobs, selective exchange and dependencies. | Checked the earlier cell materials and all released draft text. The free-passage treatment and resulting failure chain are new. The wall's support function does not replace selective exchange. |
| M1 | `d114.md:42-50`, `d115.md:41-55` and `d116.md:36,48-54` teach the causal model, comparisons, helpful and harmful effects, and evidence limits. | Checked the day 121 instructions, first sheet, M2 text and previous drafts. The force record is new. Q exceeds the usual 10 N, S falls below it, and T matches it. The gene location remains for the student to supply. |
| M2 | `d112.md:39,45,53,61`, `d113.md:36,50-56` and `d116.md:46-48` teach both whole cells, protein production, exchange, food production and use. | Checked M1, both sheet masters and the closed-draft instructions. No worked answer gives the paired treatment forecast. The leaf loses food production while the animal retains incoming food. |
| M3 | `d117.md:38,44-58` and `d118.md:37-51` teach chromosome paths, backward inference, probabilities and sample size. | Checked previous crosses, the curled-tail inference, sampling strips, first-sheet collection and second-sheet text. The moth evidence is new. Both RR and Rr offspring require an Rr hidden parent, with probabilities 1/2, 1/2 and 0. The key preserves consistent follow-through credit. |

- **Hand-offs.** Verified the day 116 sibling questions, successive exit returns and sampling comparisons through day 120. Confirmed the day 123 mutation comment, day 124 covering score and cell commenting, and day 125 technology commenting. Day 122's plan and repair strips exist, but its day file is absent. Days 128 and 129 also lack day files. Their scheduled returns and revisions were checked against the plans and `handbacks.csv`, without treating unwritten receiving pages as failures of these five days.
- **Safety and access.** Checked the coin controls, substitution of cards, paper alternatives, private records, supplied cases, accessibility provisions and absence arrangements. No personal family, health or financial disclosure is required. The separate supervised absence arrangements still depend on the school providing the specified supervision.
- **Limits.** These are independent desk checks. Classroom timings, actual print pagination and student performance were not observed. The error forecasts are from memory as marked in the curriculum. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:science-grade-8:117": {"courses/science-grade-8/u05-3/d117.md": "1289f204665c1aac"}, "day:science-grade-8:118": {"courses/science-grade-8/u05-3/d118.md": "2b8845cff9b92915"}, "day:science-grade-8:119": {"courses/science-grade-8/u05-3/d119.md": "a73b702c44000f2b"}, "day:science-grade-8:120": {"courses/science-grade-8/u05-3/d120.md": "89a659a849f815ec"}, "day:science-grade-8:121": {"courses/science-grade-8/u05-3/d121.md": "0d30cb0d9ab6d195"}} -->
