STATUS: FAIL
Line: days biology 26-29

I read days 26 to 29 in order, including their teacher and student pages, home versions, practice and exit rows, supporting pieces and handoffs. The four days have the planned engines, valid retrieval and response checks, and credible independent work. All four scored exits have instructional support and a distinct case. Two FIRM findings remain. Day 27 does not secure the student response explicitly promised for error C, and the day 29 home instructions expose the practice counts. Both can be repaired without changing the goals or reducing assessment demand.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/biology/u03-1/d027.md:54-56` | FIRM | handoff | `u03-1.md:39` requires each student to show light separately on the setup sketch during the first five-minute C repair. `errors.csv:17` requires distinct matter and energy arrows. The teacher demonstrates the distinction, but P27-3 and its check require only the setup and identification of the changed condition. A student who still thinks light supplies carbon can satisfy both. | Keep the one-minute cue and four-minute independent sketch. Require each student to add and label a carbon-bearing input arrow and a separate energy arrow on the lit setup. Check both, including the corrected C responses. Update P27-3 and its look-fors as specified below. |
| `courses/biology/u03-1/d029.md:71,78` | FIRM | key | The home instruction says to cover the **Count** column. `leaf.md:24-30` has separate **Count** and **Reveal** columns. Following the day literally covers the response blanks and leaves the answers 8 and 4 visible for P29-2. This contradicts the piece's instruction and breaks `LESSON-DAY.md:217` and kit 21 rule 11. | Replace the instruction with “Keep the Reveal column on your own copy. Show your student only the molecule and Count columns. Reveal each answer after the student shows the count and grouping.” Use the two oxygen rows for P29-2. |
| `courses/biology/u03-1/d026.md:84-85` | SOFT | handoff | The classroom explicitly produces a dated first seedling model at line 61. The home route asks for a carbon loop and energy line, then says to save the first model without explicitly directing the student to make that seedling model. Day 28 needs the drawing for revision. | In the second ten-minute home Trace slot, have the student date a seedling drawing and trace reserve matter into growth or air alongside the energy line. Save that drawing with the grid. |
| `courses/biology/u03-1/d027.md:44` | SOFT | engine | The Launch scans every response and gives a many-miss branch. It does not say how the teacher clears an isolated incorrect stop decision before handling. The general safety directions and paper alternative remain available. | Have a student who misses the stop point individually mark the interruption and show the safe restart before handling. Use paper until that check succeeds. |
| `courses/biology/u03-1/d028.md:50-58,129-137` | SOFT | ladder | P28-4 asks students to trace each kind of sugar atom. The word box names the elements and demonstrates water notation, but the explicit glucose composition appears on day 29. The earlier glucose knowledge and line 95's symbol support make the work possible, though the home route is less secure. | In Together and the home word box, recall that glucose contains carbon, hydrogen and oxygen. Supply the reactant formulas without identifying the source of each atom for students. Leave the complete net equation and inventory for day 29. |
| `courses/biology/u03-1/d028.md:56-58` | SOFT | engine | Students receiving the full five-minute L intervention have ten explicitly independent minutes left. That is 10 ÷ 50 = 20%, five percentage points below the explicit engine's 25% share. The investigation run still meets its floor, and `ENGINES.md:81` treats a difference within five points as SOFT. | Within the five-minute repair, model the unstable display for two minutes and give students three minutes to mark and explain a fresh stop independently. Preserve the ten-minute model revision. |

Counts: 2 FIRM, 4 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 26 | 0 | 1 |
| 27 | 1 | 1 |
| 28 | 0 | 2 |
| 29 | 1 | 0 |

Data fixes for the lead:

- `data/plans/biology/items.csv:169`, `s03-P27-3`. The day 27 goal is “Set matched light and dark cohorts and record initial mass and conditions.” The section plan additionally requires students to “show light separately on the setup sketch.” Preserve the goal and add the promised repair evidence.
  - `stem` = “Use your comparison log to sketch the setup. Mark the one condition you vary. On the lit group, draw separate arrows for the incoming source of carbon and the incoming source of energy.”
  - `answer` and `steps` = “Show the separate starting sample and the two continuing groups with equal water, age, temperature and timing. Only light varies. Carbon dioxide supplies carbon. A separate light arrow supplies energy.”
  - `samples` = “I drew a separate starting group and matched the two continuing groups except for light. My lit group has a carbon dioxide arrow for matter and a light arrow for energy. | I used light as the source of carbon.”
  - Retain the existing item id, day, skill, code and comparison task. Retain the existing extra-variable wrong answer and add a `wrongs.csv` row for `s03-P27-3` with `shown` = “Light supplies the carbon.”, `error` = `C`, blank compute and value, and `note` = “Check the matter and energy arrows separately.”
- Day 29 requires a prose correction only.

For the layer above: none.

Checked / not checked:

- **Engine and timing.** The section-plan parts, headings, minutes and Show lines match all four day files. The investigation runs from day 26 through the explicit explanation on day 28. Day 29 uses explicit fluency.

| Day | Full-day arithmetic | Short path | Home | Independent work checked |
|---|---|---|---:|---|
| 26 | 10 + 5 + 5 + 20 + 7 + 3 = 50 | 45, omit Together | 40 | Two five-minute independent attempts after the two models |
| 27 | 5 + 5 + 15 + 15 + 5 + 5 = 50 | 45, paper Groups shortened to 10 | 40 | 4 + 4 + 5 = 13 individual minutes |
| 28 | 5 + 8 + 9 + 15 + 5 + 5 + 3 = 50 | 45, omit Partners | 35 | 10 to 15, depending on the L repair |
| 29 | 5 + 8 + 9 + 18 + 5 + 5 = 50 | 45, omit Partners | 38 | At least 13 after the five-minute repair |

- **I1 and I2.** Day 26 retrieves observation versus cause and scans every input jot at lines 39-49. Day 27 retrieves the fair test and scans the procedure stop at lines 36-44. Day 28 retrieves causal evidence and checks every gas-arrow board at lines 36-48. Day 29 retrieves observation versus inference and checks every count before revealing the answer at lines 35-49.
- **I3 and I4.** The conservative investigation total is 10 + 13 + 10 = 33 independent minutes across 150 minutes, above the 30-minute run floor. Each day ends with an individual exit before any cleanup. Day 25's returns and readiness results reach day 26. C and D have successive slots on day 27, with the C defect above. L reaches day 28. Day 28's gas and energy errors reach day 29. Day 29's A and C reach `u03-2/d030.md:26,36,56-58`. The subunit repair is allocated at `u03-3.md:88`. Its day file was unavailable when checked.
- **One adult.** The class of 30 uses supplied records. The equipped alternative allows ten one-minute balance turns within ten minutes, including transitions. Five sinks × six students = 30 students, with six × 45 seconds = 270 seconds per sink in the five-minute cleanup. The 45-minute route removes the rotation. Marking is 30 × 20 seconds = 600 seconds per day. These are planned timings, without a classroom trial.
- **Reading load.** Used `lesson.py`'s `words()` on student frames, linked stems, exits and relevant pieces. The generated student-page counts are 247, 169, 241 and 140. The four exit stems add 34, 60, 45 and 50 respectively. Accounting for the prescribed whole-class readings and separate paper records, I found no demonstrated breach of the section's 260-word independent-reading allowance or the course's 450-word cap.
- **Exit-by-exit teaching and disclosure check.**

| Exit | Where the required reasoning is taught | Where I looked for the answer |
|---|---|---|
| `s03-X26` | `d026.md:41,49,59-61,118-120` establishes whole-plant dry mass, water, conservation, photosynthesis, respiration, reserves and energy transfer. | Checked the two short losses, readiness sheet, leaf frame, seed record, board directions and teacher model. The rooting-cutting case with opposite dry-mass signs under shared fresh gain is withheld. |
| `s03-X27` | `d026.md:65`, `d027.md:40-50,56-60` and `cohorts.md:15-27` teach matching, dated dry readings, exceptions and separate groups. | Checked the grids, procedure, practice log, tray evidence and `return.md:13-15`. The replacement supplies measurements after the decision. It does not supply a completed treatment log or decide what to do with the original tray. |
| `s03-X28` | `d026.md:49` and `d028.md:40-58,121-133` teach the two gas directions, unchanged comparison, energy storage and limits of gas measurements. | Checked the steady-light leaf, blank, word box, revision and home prompts. The lamp pulses and screen interruption are new. |
| `s03-X29` | `d028.md:50-52,129-133` and `d029.md:39-55,110-126` teach molecule groups, subscripts, ratios, matter arrows, stored energy and the partial inventory. | Checked the garden leaf, green stem, count window, selected audit and home prompts. The complete aquatic-cell equation is withheld. Each side has 6 carbon, 12 hydrogen and 18 oxygen atoms. The home disclosure finding concerns P29-2, not X29. |

- **Sources and safety.** Checked the [carbon-cycle explanation](https://science.nasa.gov/earth/earth-observatory/the-carbon-cycle/), [bean dry-matter study](https://hrcak.srce.hr/file/49504) and [school science safety guidance](https://www.nsta.org/nstas-official-positions/safety-and-school-science-instruction). The pages use invented records, avoid personal disclosure, and provide a contact-free route. Expected student errors remain memory-based predictions.
- **Mechanical checks.** Neither verbose day-shape report names days 26-29 or section 3.1. Other biology pages have findings outside this read. The frame check passed. The standard lesson check could not obtain a temporary print directory. The nonprinting course-range check reported zero failures in all four days and eight pieces. The wider nonprinting rerun had returned all four days with zero failures but had not finished at the reporting cutoff. Print fit and physical folding remain unverified.
- No files changed. No git commands, previous reports or prohibited folders were used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:biology:26": {"courses/biology/u03-1/d026.md": "e6dda6250a2043f6"}, "day:biology:27": {"courses/biology/u03-1/d027.md": "452484f4823c8640"}, "day:biology:28": {"courses/biology/u03-1/d028.md": "1677b78ea0ba4e47"}, "day:biology:29": {"courses/biology/u03-1/d029.md": "ee228213e8452ad4"}} -->
