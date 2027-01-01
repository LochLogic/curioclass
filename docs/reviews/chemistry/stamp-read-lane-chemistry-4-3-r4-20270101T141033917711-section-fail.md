STATUS: FAIL
Line: section chemistry 4.3

## Reader: clock (its own verdict: fail)

I read the section plan, all eight supporting pieces, the unit plan, the applicable course rules and the relevant ledger rows. I walked the practical, paper, shortened, stopped-trial and individual routes for one adult. The section needs another round before the final read. The principal problems are unoccupied students during the practical work and insufficient or conflicting work during the response lesson.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u04-3.md:107,115 | FIRM | one-adult | In each five-minute wave, weighing, mixing and reweighing take 180 seconds. The teacher then spends 120 seconds opening bags and securing waste. The recorder posts readings, but the two readers and mixer in each active team have no assigned work for those 120 seconds. That leaves at least 3 × 3 = 9 students without a task in wave one. The independent ammonia work belongs to the waiting teams. | Give the active readers and mixer a two-minute hands-off assignment during opening. Have them independently reconstruct both readings orally, calculate the signed change, compare it with their prediction and identify a flag or repeat condition. Keep the watcher on safety duty and the recorder on posting. Carry this into the opener and day 49. |
| u04-3.md:195; feedback.md:17–20,31–32 | FIRM | one-adult | The ten-minute independent repair is too long for several of its assigned strips. C asks for sorting eight marks, making two groups and sorting back. Even allowing 5 seconds per mark for each of three passes gives 8 × 5 × 3 = 120 seconds, leaving 480 seconds. B and D have similarly short single cases. J explicitly takes 180 + 120 = 300 seconds when assigned separately, yet the same work is supposed to occupy 600 seconds in the ordinary group. The teacher is committed elsewhere throughout. | Give each short independent route a second changed case, a reverse check and a worked comparison released after both attempts. Allocate five minutes per case. Keep the separate E51 J route to its existing single five-minute case. Print the additional work on Feedback strips and add the corresponding practice rows. |
| u04-3.md:195; feedback.md:26–27 | FIRM | timing | H and I each prescribe five two-minute tasks. That is 5 × 120 = 600 seconds before the worked comparison. The plan requires the comparison after attempts, and d053.md:41 reserves 30 seconds for it. The route takes 630 seconds in 600, including on the shortened day. | Keep the first three tasks at 120 seconds each. Give 105 seconds each to reversal and error analysis, then 30 seconds for comparison. Update both strips and the day directions. |
| u04-3.md:197; puzzle.md:21–23 | FIRM | one-adult | Puzzle line two gives 600 seconds after the solution for two inverse conversions, comparison with the starting mass and a rounding annotation. A student whose numbers agree has no discrepancy to trace. Even allowing 90 seconds per conversion, 60 to compare and 90 to annotate gives 330 seconds, leaving 270. The teacher's 30 × 20 = 600 seconds of visits occupy that entire interval. | Add a second independently checkable rounded molecule count to this route. Have students recover its implied mass, compare the two rounding effects and annotate which precision supports the original mass. Give that work the remaining interval. Update the puzzle and its practice key together. |
| u04-3.md:105,113,115 | SOFT | safety | Thirty students remain in the laboratory although only fifteen handle equipment in a wave. The [secondary laboratory layout guidance](https://www.acs.org/education/policies/middle-and-high-school-chemistry/classroom-and-lab-facilities/lab-layout.html) cites a recommended maximum of 24 students per classroom. The existing supervision fallback is useful, but the head count alone does not establish adequate supervision. | Include room occupancy, sight lines, separation of waiting teams and access to every active tray in the pre-release decision. Use Six starts when those conditions cannot be met. |
| u04-3.md:137–138 | SOFT | timing | The shorter calendar relies on fitting the saved three-view comparison into the ammonia discussion and the additional chart check into existing visits. The two board rounds take 300 seconds, leaving 180 seconds for the complete closing comparison. The independent visits have 300 ÷ 30 = 10 seconds each. Both are tight. | Specify that students trace the three saved views while answering the two ammonia questions. Put the flagged feature immediately beside the underlined comparison and use one tick for a resolved gap. |

Counts: 4 FIRM, 2 SOFT.

Data fixes for the lead: Add the further independent repair cases to `items.csv` under section 4.3, day 53, practice, with matching `wrongs.csv` rows. Extend `s04-P53-7` and its answer to include the additional rounding comparison. Keep the existing five-minute separate J and ten-minute primary repair allocations in `handbacks.csv`.

For the layer above: none. The unit's response allocation can accommodate the repairs if the written work is redesigned within its existing minutes.

For the layers below: Carry the day 49 active-team assignment into `d049.md:54–60` and the opener. Carry the day 53 repair and puzzle changes into `d053.md:41–48,56`. The days report identifies additional faults originating on the day pages.

Checked / not checked:

- Checked the complete section plan, opener, Trial grid, Six starts, Trial graph and bag model, Ammonia grid, Closed apparatus report, Feedback strips and Separation puzzle.
- Checked the 50-minute and 45-minute schedules, the calendar fold, the individual and home routes, equipment sharing, printing, washing and repair branches.
- Checked the relevant materials and handback records, including retained work from sections 4.1 and 4.2.
- Consulted the [secondary laboratory conduct guidance](https://institute.acs.org/acs-center/lab-safety/education-training/high-school-labs/student-lab-code-of-conduct.html) and laboratory layout guidance. Local stock sheets, room conditions and an actual timed trial remain unverified.
- Timing estimates are my own, untested. No outside factual finding rests on memory.
- Mechanical checks, question quality and general handoff review were excluded by the assigned division of work. The read-only course shape command ran successfully.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all eight supporting pieces, the unit plan and the relevant course records. The assessment mathematics checks out. One FIRM stands in the feedback sheet because two adjacent repair questions supply each other's answers. The section needs a correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/chemistry/u04-3/feedback.md:18-19` | FIRM | key | In `s04-P53-6`, B asks students to count the atoms in two NH₃ groups. C immediately supplies two N and six H. Conversely, B supplies the number and identity of the groups C asks students to construct. Both appear in the same displayed strip, and the home sheet has both. This breaks `lessons.txt` rules 1 and 38. | Change C to “Sort three N and nine H marks. Regroup into NH₃. Sort back by letter.” Expect three intact NH₃ groups and recovery of three N and nine H. Keep B unchanged. |
| `docs/courses/chemistry/u04-3.md:42` | SOFT | key | T3's fourth criterion names both intermediate mole amounts as required. The prompt asks for both inferred starting masses, and `s04.md:62` and `items.csv:387` award the point for those masses. A valid direct calculation uses 12.09 × 48.6/80.6 and 12.09 × 32/80.6. The general equivalence instruction at line 19 mitigates the ambiguity. | State explicitly that either the mole calculation or equivalent equation-derived mass proportions earn the point for 7.29 g Mg and 4.80 g O₂. |
| `docs/courses/chemistry/u04-3.md:11,21` | SOFT | content | The check-object inference is scientifically defensible and recorded in `ledger.csv:698-699`. The unit's measurement reference C4S4 addresses buoyancy, however, and supplies no explanation of instrument drift. The current wording appropriately treats drift as a possibility. | Add a teacher reference for drift and comparison standards. Preserve the distinction between evidence of a possible shift and proof of its cause. |

Counts: 1 FIRM, 2 SOFT

**Data fixes for the lead**

- `items.csv`, `s04-P53-6`, `answer` and the positive portion of `samples`. Replace the C sentence with “C. Three NH₃ groups sort back to 3 N and 9 H.” Preserve the remaining letters and the existing scoring requirements.
- `sources.csv`. Add `C4S10`, teacher reference, [NIST, Drift, section 2.4.5.3](https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc453.htm), rights `paraphrase only`, difficulty `Teacher background`, days `49 50 51 53`, use `background`. Record that repeated observations of stable references can reveal changes in instrument response. Retain the classroom example as an invented illustration.
- Add day 49 to the `days` cells of C4S6, C4S8 and C4S9 for the ammonia mass and coefficient work.

**For the layer above:** none.

**For the layers below:** Day 50 gives the conversion portion of its independent explanation immediately before students answer it. See the days report. The day 53 reciprocal repair answers are counted here only.

**Checked / not checked**

- Checked every section question, assessment criterion, repair alternative, supplied numerical record and relevant item and error row.
- Verified the mole constant against [BIPM](https://www.bipm.org/en/si-base-units/mole), rounded masses against [CIAAW](https://ciaaw.org/abridged-atomic-weights.htm), the bag products against [ACS](https://www.acs.org/middleschoolchemistry/lessonplans/chapter6/lesson2.html), and magnesium oxidation against [Rutgers](https://www.chem.rutgers.edu/cldf-demos/1016-cldf-demo-burning-magnesium?highlight=WyJidXJuaW5nIiwib2YiLCJtZyIsInJpYmJvbiJd).
- Checked [mole conversions](https://openstax.org/books/chemistry-2e/pages/3-1-formula-mass-and-the-mole-concept), [balancing](https://openstax.org/books/chemistry-2e/pages/4-1-writing-and-balancing-chemical-equations), [reaction proportions](https://openstax.org/books/chemistry-2e/pages/4-3-reaction-stoichiometry), [measurement uncertainty](https://openstax.org/books/chemistry-2e/pages/1-5-measurement-uncertainty-accuracy-and-precision), [air buoyancy](https://www.nist.gov/system/files/documents/2019/05/13/sop-2-applying-air-buoyancy-20190506.pdf) and [secondary laboratory safety guidance](https://www.acs.org/content/dam/acsorg/about/governance/committees/chemicalsafety/publications/acs-secondary-safety-guidelines.pdf).
- The anticipated misconceptions are from memory as identified by the unit plan. Supplied experimental records are invented for practice. No local stock sheets or physical trials were verified.
- Mechanical checks, timing and hand-offs were outside this reader's assignment.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all eight pieces, the unit plan and the relevant course records. The section carries the investigation, assessment and regular ticket returns through to revision. Two promises remain unresolved. A student assigned a separate E51 repair can lose the second attempt, and the return ledger does not explicitly record the final return of the scored assessment.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/chemistry/u04-3.md:64,195,197` | FIRM | handoff | Line 64 reserves a fresh retry after a repeated miss. A student with E51 error J and a different blocking draft error gets five minutes on J after the other repair. If J persists, the one assigned puzzle follows the draft error. For example, a student assigned B receives puzzle 1, which never tests converting coefficients into masses. The separate J calculation and its reversal on `feedback.md:13,32` are the same case. Neither `d053.md:48,56` nor `handbacks.csv:123` supplies another J attempt. This breaks the second-try requirement in `lessons.txt`, point 44. | Reserve the first two independent minutes for a fresh J calculation when the separate written J repair fails. Give a new amount and its molar mass, check the resulting mass, then use the remaining three solving minutes and ten checking minutes for the assigned puzzle. Specify the same route on the short and home versions. Add the retry item, key and handback instructions. |
| `docs/courses/chemistry/u04-3.md:198` | SOFT | handoff | The plan explicitly returns both assessment attempts before day 54. `handbacks.csv:114` records the unscored return on day 53. Rows 115–116 record the puzzle and reflection going to day 54 and refer to the scored folder, but neither names the original and revised T1–T4 as returned work. The teacher instructions do preserve the return at `d053.md:89`. | Add the original and revised T1–T4 to the day 53 to 54 return record, with zero check minutes and private distribution before the sitting. |

Counts: 1 FIRM, 1 SOFT

Data fixes for the lead:
- Add `s04-P53-9` to `items.csv`, day 53, practice, HS-PS1-7, `chem-conservation-mole`. Use a fresh ammonia amount, for example “For 3.5 mol NH₃ at 17 g/mol, show the product in grams with units.” Key `3.5 mol × 17 g/mol = 59.5 g`. Add the corresponding J example to `wrongs.csv`, “3.5 mol means 3.5 g.”
- Extend `handbacks.csv:123` to name the fresh two-minute retry in On your own if the separate repair fails. Preserve the alternative ten-minute route in row 113.
- Add a `handbacks.csv` row with `from_day=53`, `to_day=54`, `what=original and revised reaction drafts s04-T1 s04-T2 s04-T3 s04-T4`, `where=opening`, `minutes=0`, blank `error`, and the note “Return both attempts and the final score privately before the sitting. Keep the folder closed during both course checks.”

For the layer above: none

For the layers below: Day 49 loses part of the promised waiting-wave check. Day 50 loses a planned discussion question. Day 52 omits the folded-calendar return. Day 53's home route lacks the worked checks it directs the adult to use. The separate E51 retry is counted above only.

Checked / not checked:
- Traced the unit goals, section parts, questions, sheets, models, repair letters, assessment criteria, return records and alternate routes.
- Both verbose day-shape reports had no finding for section 4.3.
- The full lesson check stopped because the sandbox had no usable temporary directory. `frame.py check chemistry` returned zero failures. The nonprinting lesson checks returned no failures on the eight pieces.
- The narrowed assignment covered promises between pages. Independent timing, blind solving and external factual verification were outside this read. No finding relies on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:chemistry:4.3": {"courses/chemistry/u04-3/ammonia.md": "67621c3c66b84a0b", "courses/chemistry/u04-3/feedback.md": "12e7e65dd51b63e9", "courses/chemistry/u04-3/grid.md": "26129b0a55d2f48b", "courses/chemistry/u04-3/model.md": "a02060de5e9edc2d", "courses/chemistry/u04-3/opener.md": "49f6b51f8fa069dc", "courses/chemistry/u04-3/puzzle.md": "c43af8a91cc57aaa", "courses/chemistry/u04-3/report.md": "8ac00f4b42092aec", "courses/chemistry/u04-3/starts.md": "5454c585ee51b417", "docs/courses/chemistry/u04-3.md": "6e46007c874cbb3d"}} -->
