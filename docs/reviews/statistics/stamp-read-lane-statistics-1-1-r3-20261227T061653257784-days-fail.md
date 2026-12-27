STATUS: FAIL  
Line: days statistics 1-4

I read days 1 through 4 in order, including the teacher, student, home and shorter paths, all corresponding practice and exit rows, the readiness rows, wrong answers, material records and repair routes. The daily mathematics and exit answers are sound. Three faults remain in the printing instructions, the independent-work allocation and the delivery of a promised error example. These need correction before the days advance to the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/statistics/u01-1/d001.md:22` | FIRM | content | The print line puts the practice and state record on the front of one sheet with Seed tray on its back, then explicitly calls the slip and family-note sheet the second sheet. The section plan at `u01-1.md:47` reserves the back of the **second** sheet for readiness. The two instructions contradict each other. | Number the slip and family-note sheet first. Number the practice and state-record sheet second, with Seed tray folded inward on its reverse. Preserve the minute 40 or minute 35 opening and private collection. |
| `courses/statistics/u01-1/d003.md:50,78` | FIRM | engine | The many-miss branch expressly makes the first five minutes of On your own a teacher-led repair with everyone. That leaves **17 − 5 = 12** independent minutes on the full path, below the 13-minute I3 floor in `DEFAULTS.md:6`. On the short path it leaves **13 − 5 = 8**, below even the 11-minute minimum for a 45-minute explicit block in `LESSON-DAY.md:181`. The small-group exception cannot cover a whole-class lesson. | Keep the five-minute chart return in its assigned slot. Give every student a written cue to mask the nonmatte covers, reconstruct the denominator and independently correct or verify the bars. Confer with a rotating small group while everyone else works. When many missed, provide the common cue in their folders and check the independent corrections. Preserve 17 and 13 minutes of independent work respectively, including the individual chart task. |
| `courses/statistics/u01-1/d004.md:38-46` | FIRM | lost | Section plan `u01-1.md:79` names day 4 as the day to show why averaging 3/4 and 1/16 gives the misleading 40.625%, while combining counts gives 4/20. `UNIT-PLAN.md:254-256` requires the specified wrong example beside the right one on its named day. The day models a weight swap and repairs averaged rates generally, but never presents that comparison. The day 5 remedial example reaches only students who need the repair. | Within the seven minutes following the eight-minute window demonstration, use two minutes to contrast the two strips, the equally weighted 40.625% and the pooled 4/20 = 20%. Use the remaining five minutes for aligned state counts, the board scan and retry. Keep the original state task and independent kiln exit. Record the worked example in the item data. |
| `courses/statistics/u01-1/d001.md:68-71` | SOFT | ladder | The home instructions explain mode and frequency but leave the parent to infer why a numerical code is categorical and mass is quantitative. That distinction is part of X1. The parent has the P1-2 answer available. | Add “A number can name a group. Subtracting two codes tells us nothing, but subtracting two measurements can tell us how much they differ.” |
| `courses/statistics/u01-1/d002.md:54` | SOFT | handoff | The section plan at `u01-1.md:136` calls for trading captions. The day revisits the axis break and revises an explanation without explicitly exchanging the captions students just wrote. | Begin Partners with “Trade your chart captions. Point out whether your partner named the same total for both bars.” Keep the existing axis challenge and individual revision. |
| `courses/statistics/u01-1/d003.md:36-40` | SOFT | other | On the no-miss path the notebook group verifies the same four-entry total through much of the eight minutes before the fresh retry. The task is named, but there is little additional work once both sums are checked. | Have secure students use their notebook table to write one joint share, one marginal share and one conditional share, then explain which totals changed. Keep the tag retry independent. |
| `courses/statistics/u01-1/d003.md:44-46` | SOFT | engine | The board check follows the direction to model P3-3 after attempts. The text does not establish clearly whether all students’ original attempts are inspected before the model is revealed. A teacher move and retry are present. | Put the existing board scan immediately after the first attempt and before the teacher models P3-3. Remask if needed, retry, then show the worked boundary. |
| `courses/statistics/u01-1/d004.md:40-46` | SOFT | content | P4-3 explicitly asks for the two within-state comparisons. P4-4 asks students to use pooled rates to revise a swap prediction, leaving the original pooled direction less explicit than the day 4 goal. The exit independently checks the full comparison. | Before revising the prediction, direct students to write which mode has the higher original pooled long-trip rate and compare that direction with both state results. |

Counts: 3 FIRM, 5 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 1 | 1 | 1 |
| 2 | 0 | 1 |
| 3 | 1 | 2 |
| 4 | 1 | 1 |
| Total | 3 | 5 |

Data fixes for the lead:

- Add `items.csv` row `s01-P4-5` for the promised worked example, with `stretch=1`, `unit=1.1`, `day=4`, `check=example`, `n=5`, `code=CUR-ST.1`, `part=1b`, `judged=teacher`, `skill=stat-categorical-data`. Stem “Invented for practice. One batch has 3 successes in 4 trials. Another has 1 success in 16 trials. Compare the equal average of their rates with the success rate across all trials.” Answer “The equal average is 40.625%. The combined rate is 4/20 = 20%. The second batch contributes four times as many trials.” Put the two calculations and the weight explanation in `steps`, the correct explanation and equal-weight error in `samples`, and reference the row in Together.
- Add the associated `wrongs.csv` row with `item_id=s01-P4-5`, `shown=40.625% pooled`, `compute=(75+6.25)/2`, `value=40.625`, `error=C`, `note=Gives equal weight to batches of four and sixteen trials.`
- Keep the existing `days.csv`, `handbacks.csv`, readiness and exit rows unchanged. The repairs preserve the goals, evidence and assigned minutes.

For the layer above: The shorter-period opening conflict is recorded once in the section report. No further change requested.

Checked / not checked:

- **Engine and minutes.** The course shape is explicit. All four days have a retrieval task, a closed-list `Show: boards` with a teacher response, individual exit evidence and Tomorrow instructions. The ordinary small-group branches name work for everyone else. Day 1 appropriately uses the initial boards because no previous exit exists. The day 3 whole-class repair exception is counted above.

| Day | Full path in minutes | Short path in minutes | Home |
|---|---|---|---:|
| 1 | 4 + 5 + 8 + 13 + 20 = 50 | 4 + 8 + 13 + 20 = 45 | 37 |
| 2 | 6 + 6 + 9 + 15 + 5 + 9 = 50 | 6 + 6 + 9 + 15 + 9 = 45 | 35 |
| 3 | 5 + 5 + 13 + 17 + 5 + 5 = 50 | 5 + 5 + 13 + 13 + 4 + 5 = 45 | 35 |
| 4 | 6 + 15 + 15 + 5 + 9 = 50 | 6 + 15 + 15 + 9 = 45 | 35 |

- **One adult.** Fifteen simultaneous pairs take two minutes for one minute each way. The five-minute partner blocks leave three minutes for individual revision, and the shortened day 3 exchange leaves two. Ordinary preparation is 4 + 3 + 2 = 9 minutes. Marking is 30 × 20 seconds = 10 minutes, with another 30 × 10 seconds = 5 minutes for day 1 readiness screening.
- **Closing and returns.** Day 1 allocates 7 + 1 + 2 + 10 = 20 minutes, including final readiness collection. Days 2, 3 and 4 reserve their last minute for collection and equipment count, leaving eight, four and eight minutes respectively for the work and concurrent scan. The board checks are simultaneous written responses. No requirement to hear thirty individual oral answers was found.
- **Handbacks.** X1 reaches day 2 Warm-up. R1 through R4 reach day 3 Warm-up and Teach, with the planned 2 + 3 + 3 + 2 minute sequence. X2 reaches day 3 independent practice. X3 errors A and B reach separate day 4 slots. X4 reaches the day 5 opening and five-minute error C group at `courses/statistics/u01-2/d005.md:36,50`.
- **Reading load.** Using `lesson.words()` and expanded item stems, the student pages contain 96, 78, 172 and 97 words. Conservative totals including the applicable data records, current exit, readiness and previous returned prompts are 300, 191, 423 and 302 before subtracting aloud portions. All are within the course cap of 450. The section's tighter target of fewer than 300 solo words depends especially on delivering the specified day 3 read-alouds. Teacher prose totals are 748, 550, 750 and 595 words. Day 3 has no spare teacher-prose allowance, so revise in place.
- **Content and safety.** Checked state-only aggregation, survey exclusions and uncertainty, descriptive interpretation, confidentiality, seated issue, dry equipment, clear cords, alternative paper paths and direct provision of the family note to adult students. The four state-specific long rates, both pooled rates and the hypothetical swapped rate agree with the [published statewide records](https://www2.census.gov/programs-surveys/acs/summary_file/2023/table-based-SF/data/1YRData/acsdt1y2023-b08134.dat). The original pooled rates are approximately 52.94% solo and 58.75% carpool. The hypothetical carpool rate is approximately 55.82%.
- **Mechanical checks.** Both verbose day-shape commands reported zero off-engine days or plans. The filtered `lesson.py check` stopped because no writable temporary directory was available. The fallback frame check returned zero failures. Direct `check_day`, `new_day_gates` and `check_piece` calls returned no failures. Day 1 through day 3 each produced an informational note about the plan's kit number 21.
- **Not checked.** Rendered page fit, actual classroom pacing and a separate blind solve of the complete unit key.

**Question-by-question teaching and answer exposure**

| Item | Where taught or previously established | Where the answer was sought and result |
|---|---|---|
| `s01-R1` | Prior Algebra I two-way tables, last used in Geometry grade 10, identified in `frame.md:34` and `s01.md:50-52`. This is an entry diagnostic. | Checked `readiness.md:14-24`, day 1 practice, state sheet, family note and teacher directions through `d001.md:56`. Seed counts are supplied, with no completed grid or margins exposed. |
| `s01-R2` | Same prerequisite, joint relative frequency. Day 1 reviews frequency and its reference group at `d001.md:46`. | Checked the seed narrative, R1 and the day 1 worked fraction. Students must construct the all-seeds denominator and choose the sprouted-pea cell. No printed answer. |
| `s01-R3` | Same prerequisite, marginal relative frequency, explicitly identified at `s01.md:50`. | Checked the seed narrative, first two prompts and earlier examples. The sprouted margin must be obtained from the student's own table. No supplied fraction. |
| `s01-R4` | Same prerequisite, conditional relative frequency. The day 1 population and eligible-group work at `d001.md:42-48` reinforces the reference-group distinction. | Checked the folded check, preceding questions and family example. No supplied pea denominator or within-pea fraction. The day 3 repair occurs afterward. |
| `s01-X1` | `d001.md:46,48,52` teaches label versus measurement, eligible totals, tallying and relative frequency. P1-2 through P1-4 practice those moves. | Checked the teacher model, P1-1 through P1-4, `states.md`, the note and exit stem. No finish classification or glazed count-and-share answer is supplied. |
| `s01-X2` | `d002.md:36,40,44-50,54` teaches the restricted base, visit counts, percent conversion, equal scales, zero and separate category bars. Day 1 supplies the tally and share method. | Checked `visits.md`, all three practice tasks, the returned tile cue, teacher model and exit stem. Students must recover the remaining matte count and construct their own bars. No matching answer supplied. |
| `s01-X3` | `d003.md:36,40,44-50,54` teaches intersections, margins, conditional bases, cumulative segment boundaries and correction of the strip. | Checked the returned seed and chart prompts, tag grid, notebook audit, state grid, modeled California strip, all five practice prompts and the reel stem. The reel fractions and 60%/40% division are not exposed. |
| `s01-X4` | `d003.md:44,50` introduces pooling and group weights. `d004.md:40-50` develops aligned counts, local and pooled comparisons, fixed-rate weight changes and revision of predictions. | Checked the returned reel task, state records, teacher demonstration, P4-1 through P4-4 and kiln stem. Neither the kiln reversal nor its explanation is supplied. The missing error C example is a separate plan-delivery fault. |

The readiness items intentionally diagnose earlier learning. Their day 3 repair is not treated as advance teaching for the day 1 diagnostic. None of the eight checks above presents a copyable answer to its own question. No external factual conclusion in this report rests solely on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:statistics:1": {"courses/statistics/u01-1/d001.md": "2ac271ae8a51cd96"}, "day:statistics:2": {"courses/statistics/u01-1/d002.md": "173189dc91862201"}, "day:statistics:3": {"courses/statistics/u01-1/d003.md": "f4590f1339a36d04"}, "day:statistics:4": {"courses/statistics/u01-1/d004.md": "b4ae8e061f748a1c"}} -->
