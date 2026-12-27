STATUS: FAIL
Line: section science-grade-8 6.4

I read the complete section plan, all eight pieces, the six day pages, the unit plan, the relevant course rules and ledger rows, and the five original population-study handouts. The selection model, numerical projections and retained assessment are substantially sound. The section needs a timing decision on day 145 and a repair allocation correction before the final read. The original finch evidence also establishes a correction for the unit plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u06-4.md:85-93 | FIRM | timing | `days.csv:146`, `s06.md:223` and `scope-and-sequence.md:73` reserve 35 minutes for real population evidence and 15 for the tray. The plan explicitly delivers 7 + 7 + 10 + 5 = 29 minutes of real evidence, or 24 on the short path. The two returns and invented four-minute exit consume the missing six. Keeping all requirements takes 35 + 15 + 2 + 4 = 56 minutes, or 51 after dropping Share. | Refer the incompatible allocation upward. Preserve both returns, the complete tray procedure and the independent exit. Have the lead settle the real-evidence reservation before synchronizing this block and day 145. |
| u06-4.md:53,192,215 | FIRM | handoff | `s06.md:160,165` requires the 20/100 versus 30/150 repair on day 149, with the whole class when many share error I. The plan assigns that contrast only to yesterday's exit group, selected from X148, whose recorded error is J. Everyone else checks personal plots. The next Warm-up uses the striped record instead. There is no branch delivering the named contrast to everyone when needed. | On day 149 use the first five minutes of On your own for everyone to complete P149-5 independently when many confuse count and share. Have the teacher check the two denominators with the priority group. Otherwise retain the small-group contrast and independent plot checks. Preserve the five private P2 minutes. |
| u06-4.md:24,39 | SOFT | content | The quoted P2 and X149 prompts differ from `items.csv:939,921`. The live P2 explicitly requests fractions, labeled graphs at every generation and the three causal links. X149 explicitly requests all three shares. | Replace the two quotations with their complete current item stems, retaining the existing keys and estimates. |
| u06-4.md:63,215 | SOFT | timing | The general instruction reserves five minutes for repair in every Warm-up. Day 150 has five minutes total, including the one-minute return and a separate mean retrieval. Even allowing one minute for the mean leaves 5 - 1 - 1 = 3 minutes for the comparison. The additional five-minute support period makes a repair possible. | State the day 150 exception explicitly. Allocate one minute for the cue, one for the mean and three for the comparison, continuing the denominator repair during the first five minutes of On your own. |
| u06-4.md:233,245 | SOFT | other | The plan still describes the crest surveys as planned only and the five source records as awaiting verification. The preceding piece exists, and source rows 145A through 145E record verification. | Name the existing Crest snapshots and the checked study records. Retain the fallback directions for a missing or unreadable copy. |
| striped.md:17 | SOFT | other | The sheet tells students to keep it beside their slip, although day 149 prints it on the reverse. | Replace the direction with “Turn the slip over to check the counts and totals as you work.” |

**Counts:** 2 FIRM, 4 SOFT.

**Data fixes for the lead:** In `materials.csv:307`, change the `used_days` cell for `Striped counts sheet` from `149` to `149 150`. The returned graph is required by P150-2. Leave source row 145C and the finch counts unchanged.

**For the layer above:**

- `s06.md:195` gives 4/44 for the 1976 finch band. Change it to **4/38**. The original dry-season histogram on page 14 gives 0 + 5 + 5 + 8 + 6 + 4 + 4 + 0 + 3 + 2 + 0 + 1 = 38. Page 9 independently agrees. The 1978 denominator is 15. The section and source ledger have the supported values.
- `scope-and-sequence.md:73`, `days.csv:146` and the corresponding unit day list need a decision on day 145. The feasible full-period breakdown is 29 minutes of real evidence, 15 of tray work, two of returns and four of independent transfer. If 35 real-evidence minutes must remain, provide six additional minutes elsewhere in the calendar. The section cannot supply them inside 50.
- `s06.md:172` says marking stays at 15 minutes daily. Record the justified exceptions already calculated in the section. Day 145 needs 30 × 30 seconds for M2 plus 30 × 20 seconds for tickets = 25 minutes. Day 150 needs 30 × 40 seconds for comments plus 30 × 20 seconds for tickets = 30 minutes. Preserve the promised feedback and scoring.

**For the layers below:** Day 145 inherits the allocation conflict. Day 149 inherits the missing whole-class denominator repair. Day 146 exposes the exact fractions students are asked to reconstruct. See the days report.

**Checked / not checked:**

- Read the required engine, lesson, unit-plan, course and repository rules. Checked both investigation runs, the explicit explain days, materials, handbacks, practice rows, judged items, error letters, source map and relevant ledger entries.
- Both verbose day-shape reports completed with no finding naming this section or its six days.
- The full lesson check stopped at `lesson.py:4209` because the read-only sandbox had no usable temporary directory. `frame.py check science-grade-8` returned zero failures. Direct in-memory lesson checks returned no failures on all six days and eight pieces. Printed pagination and slip fit remain unverified.
- Checked the [OpenSciEd unit and standards](https://openscied.org/instructional-materials/8-6-natural-selection-common-ancestry/) and [school science safety guidance](https://www.nsta.org/nstas-official-positions/safety-and-school-science-instruction). Inspected the archived lesson 7 cliff swallow, moth, finch, stickleback and mustard handouts, including their graphs and attribution lines, in :codex-file-citation{path="S:/CurioClass-sources/openscied-ms/unit-8.6-natural-selection-common-ancestry/full-unit/OpenSciEd Unit 8.6.zip" purpose="source"}. The study summaries are supported at their stated precision. The individual underlying research papers were not independently reopened.
- Checked lesson order against :codex-file-citation{path="S:/CurioClass-sources/openscied-ms/unit-8.6-natural-selection-common-ancestry/storyline/storyline.pdf" purpose="source"}. Checked factual content of the supplied SVGs, without judging drawing quality.
- Error forecasts are identified in the curriculum as from memory. No factual finding here depends on an unverified recollection. Classroom timing and costs remain estimates.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:science-grade-8:6.4": {"courses/science-grade-8/u06-4/conditions.md": "32f2e1c992cb491f", "courses/science-grade-8/u06-4/island.md": "8a5668a13226a923", "courses/science-grade-8/u06-4/loops.md": "675f82133b628d49", "courses/science-grade-8/u06-4/opener.md": "938a994e0b0aae83", "courses/science-grade-8/u06-4/root.md": "9499f5243142691a", "courses/science-grade-8/u06-4/runs.md": "f40daf074179b07b", "courses/science-grade-8/u06-4/striped.md": "dc79a185f372b31b", "courses/science-grade-8/u06-4/studies.md": "1e596960500a231f", "docs/courses/science-grade-8/u06-4.md": "56af605a0398e1af"}} -->
