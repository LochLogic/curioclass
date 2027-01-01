STATUS: FAIL
Line: days biology 141-145

## Reader: clock (its own verdict: fail)

I read all five day files in order, including the teacher, student, home, short, alternative-room and marking instructions. I traced each action for the teacher and students through both classroom schedules. One additional FIRM stands on day 142. The day 142 repair, day 143 marking and day 145 short-opening faults are counted only in the section report, where they originate.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/biology/u10-1/d142.md:36,44` | FIRM | one-adult | Two separate 150-second scans leave fast students without sufficient work. During the first, `s10-P142-2` asks for one update from 50 fish. Ten seconds to find five, ten to add and subtract, and ten to identify the base leave 120 seconds uncovered. During the second, students have already spent 60 seconds writing the unit. Crossing out residents and checking the annual label can take another 30 seconds, leaving 120 seconds again. The teacher needs the full 30 × 5 seconds to read the written responses. The first gap occurs on both schedules. The second occurs on the full schedule. | During the park scan, have students write the starting count, gain, removal and close in a labeled row, then calculate and explain the effect of taking four fish before calculating the percentage. During the full Launch scan, have students build a second units row for monthly use, convert it to annual use and explain which units cancel. Display both checks during the existing correction periods. Keep the short Together paper-planning task. |
| `courses/biology/u10-1/d141.md:13-14,25,47,65`, `strips.md:11-27` | SOFT | other | Model strips exist as a piece and appear in the preparation and teaching instructions, but the materials line omits them. The strip sheet directs students to place strips on a blank page, while the day supplies no new copies and later tells students to draw them. Drawing makes the lesson runnable, but the teacher must reconcile those directions before the eight-minute independent task. | Add “Model strips, reusable display” to the materials line. In preparation, display the four labels. Tell students to draw the four separate strips on a loose notebook leaf before testing their arrows. Identify this as the classroom alternative to movable strips. |
| `courses/biology/u10-1/d141.md:25` | SOFT | timing | Three preparation minutes cover staging folders, readiness leaves, strip labels, the electronic note and transferring 30 model packets. That is at most 180 ÷ 30 = 6 seconds per student, even before the shared staging. An intact, already ordered packet makes this possible, but searching for or assembling any packets would exceed the allowance. | Specify that the day 140 numbered packets and readiness leaves are already in matching order. Allow five minutes for the 30 transfers and staging, raising day 141 `prep_min` to 12 in the day and section plan if the transfer remains teacher work. |
| `courses/biology/u10-1/d143.md:51,88` | SOFT | timing | On the short path, 45 seconds cover verifying three closes and correcting references. A ten-student individual correction branch costs at least 10 × 3 = 30 seconds for a single visible reference mark each. That leaves 15 seconds to confirm all three closes. It can work if the closes are displayed together and corrections are limited to pointing. | Display the three completed closes together after attempts. Have everyone compare them for 15 seconds, then use 30 seconds for one class reference demonstration or ten brief individual points. Carry any further explanation into the already scheduled individual checks. |
| `courses/biology/u10-1/d144.md:58-68`, `d145.md:53-65` | SOFT | timing | Both days put the portfolio logging instruction under Clean-up while directing students to perform it in the last rotation. The index requires five entries. Even five seconds per entry is 25 seconds, in addition to saving and switching. A learner editing last could easily discover the requirement only after the file has closed. | Move the instruction into On your own. Reserve the final 60 seconds of the last turn for recording the five fields, confirming the saved location and closing the work. Retain the full exit and clean-up minutes. |

Counts: 1 FIRM, 4 SOFT. Repeated findings are counted once, on the first affected day.

| Day | FIRM | SOFT |
|---|---:|---:|
| 141 | 0 | 2 |
| 142 | 1 | 0 |
| 143 | 0 | 1 |
| 144 | 0 | 1 |
| 145 | 0 | 0 |
| **Total** | **1** | **4** |

Data fixes for the lead:

- Add `s10-P142-8` to `items.csv`, stretch `10`, unit `10.1`, day `142`, check `practice`, n `8`, code `HS-ESS3-3`, judged `teacher`, skill `bio-biodiversity-simulation`. Stem: “Write the start, gain, removal and close for the fish update. Suppose the four fish were removed before the 10 percent gain. What base would the calculation use, and how would the modeled close change?” Answer: “The original row gives 50 + 5 − 4 = 51. Removing four first leaves a base of 46, so the modeled close is 50.6, which is 0.4 lower.” Steps: “Needed for has it: Identify the changed base and compare the two calculated closes. Treat the decimal as a model output.”
- Add `s10-P142-9` with the same metadata and n `9`. Stem: “A group of 100 residents uses 0.01 metric tons per resident per month. Write the units calculation for one month and one year. Explain which units cancel.” Answer: “Residents cancel against per resident. The group uses one metric ton per month. Multiplying by 12 months per year gives 12 metric tons per year.” Steps: “Needed for has it: Show the cancellation of residents and months and retain the correct time unit in each result.”
- Add `wrongs.csv` rows for `s10-P142-8` with shown “The percentage still uses 50 after the removal.”, error `x`, note “Use the stock present when growth is calculated.”, and `s10-P142-9` with shown “The annual total is one metric ton per year.”, error `x`, note “Convert the monthly flow using twelve months per year.”
- In `materials.csv:214`, append to the Ocean folder note “Include a blank half sheet each day. On day 141 draw the four Model strips from the reusable display on a loose leaf.” In `days.csv:142`, append `Model strips (reusable display)` to `supplies`, and add the matching `materials.csv` row with material `Model strips`, made_day `141`, used_days `141`, kept_in `covered board`, per `room`, note `Display four labels for students to draw individually on loose leaves.`, scored `no`.

For the layer above: none beyond the changes already identified in the section report. Preserve the existing 50-minute unit allocations.

Checked / not checked:

- **Day 141:** Checked the 480-second hook, 600-second readiness response, 300-second combined test, 900-second model block, optional 300-second Share, 300-second closing block and 120-second clean-up. Dropping Share leaves 45 minutes. The home sequence totals 38 minutes.
- **Day 142:** Checked the return, two written scans, both supply-repair branches, three 480-second rotations, exit and collection. The scheduled totals are 50 and 45 minutes. The independent-work gaps are listed above and in the section report. The home sequence totals 36 minutes.
- **Day 143:** Checked the five-minute repair, formula demonstration, notebook calculations, three 480-second rotations, boundary retry, final saving interval and three 50-second exit turns. The short cuts remove three Launch minutes and two Together minutes. The home sequence totals 36 minutes.
- **Day 144:** Checked the reference repair, plot, two evidence scans, one-minute indexing period and three 420-second turns. The shorter schedule removes the header preview and four Together minutes. The home sequence totals 37 minutes.
- **Day 145:** Checked the census, dot scan, B and C routes, three 600-second rotations and continuing B repair. Ten written retry checks require at least 50 seconds of the assigned third minute. The full classroom schedule fits. The short schedule overruns as recorded in the section report. The home sequence totals 39 minutes.
- Checked the supplied paper fallback, replacement editing requirements, numbered returns, ten reusable Quota grids, procedure displays, station safety and individual portfolio records. No once-a-week schedule is specified.
- No mechanical checks assigned to the other readers were run. No classroom trial, live spreadsheet timing or rendered-page inspection was performed. Student completion estimates are untested judgment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read all five days in order and independently answered the 29 practice questions used during these days and all five exits. I also checked the spoken questions, home versions, repair tasks, source prompts and portfolio evidence against their keys and prior teaching. The numerical simulation results agree with the rules. Four FIRM findings remain, concerning the description of observed whale deaths, the interpretation of the cod record, an answer disclosed in a question and an unasked exit requirement.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/biology/u10-1/d141.md:37` | FIRM | content | The teacher asks students to compare “strike and rope deaths.” `causes.md:13-16` and source B10-3 report vessel strikes and entanglements. The [NOAA Fisheries annual cause table](https://www.fisheries.noaa.gov/national/marine-life-distress/2017-2026-north-atlantic-right-whale-unusual-mortality-event) does not classify every recorded entanglement death by material. Calling the four and one deaths specifically rope deaths adds an unsupported attribution. This breaks `lessons.txt:94`. | Say “Compare documented vessel-strike and entanglement deaths across the two years.” Introduce rope contact separately as a possible mechanism in the invented model, with its uncertain link marked. |
| `courses/biology/u10-1/d144.md:48,123` and `data/plans/biology/items.csv:1055` | FIRM | key | The second question in `s10-P144-6` asks “What can neither column tell you about the number of fish?” Its wording supplies the scored conclusion that neither column gives the individual count. A student can repeat that conclusion without interpreting either unit. Withholding the explanatory paragraph does not remove the disclosure in the stem. This breaks `lessons.txt:66` and departs from the neutral question specified in `u10-1.md:173`. | Keep the first question. Replace the second with “Which column, if either, gives a count of individual fish? Explain using the units in the headings.” Require the distinction between mass and count in the explanation. Keep feedback after both answers on the classroom and home paths. |
| `courses/biology/u10-1/d144.md:42` | FIRM | content | The teacher narrows the inquiry to “peak growth years.” The [2025 assessment, page 5](https://waves-vagues.dfo-mpo.gc.ca/library-bibliotheque/41302710.pdf) describes a period of increased spawning biomass, especially during 2010 to 2016. It does not establish the student's two shared years as the peak growth interval. Indeed, the [2017 update, Appendix Table 2](https://waves-vagues.dfo-mpo.gc.ca/library-bibliotheque/40626271.pdf) gives survey indices of 343,525, 447,581 and 481,298 metric tons in 2014, 2015 and 2016. The preceding annual increase was 104,056, compared with 33,717 over the supplied interval. This breaks `lessons.txt:94` and the one-interval instruction in `u10-1.md:172`. | Replace “narrow the question to peak growth years” with “narrow the question to the interval for which both records have observations.” Let students identify the years. Keep the longer spawning-stock history distinct from the two survey observations. |
| `data/plans/biology/items.csv:999` and `wrongs.csv:1061` | FIRM | key | `s10-X144` asks for one justified assumption change. Under “Needed for has it” the key also places the statement that a fit alone cannot establish cause. The passing sample itself justifies lower recruitment using the opposing trends without discussing proof. A student giving that complete answer could therefore lose credit under the written requirements. This breaks `lessons.txt:82` and exceeds the exit specified in `s10.md:95` and `u10-1.md:43`. | Set `steps` to “Needed for has it: Give a plausible change tied to the discrepancy. \| Extra, never required: A fit alone cannot establish cause.” Keep error B for an explicit unsupported claim of proof. Do not require a volunteered statement about proof for full credit. |
| `data/plans/biology/items.csv:1019` | SOFT | key | `s10-P141-4` asks how food supply and injuries will be measured. The passing sample names both outcomes and an equal interval, but leaves the actual measurements implicit. The intended comparison is understandable, though the sample could better demonstrate the complete response expected under `lessons.txt:71`. | End the passing sample with “For each fleet, record metric tons of food delivered and the number of documented injuries over the same interval.” Retain alternative defensible measurements. |

**Counts:** 4 FIRM, 1 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 141 | 1 | 1 |
| 142 | 0 | 0 |
| 143 | 0 | 0 |
| 144 | 3 | 0 |
| 145 | 0 | 0 |
| **Total** | **4** | **1** |

**Data fixes for the lead:**
- `items.csv`, `s10-P144-6`, `stem` = “Which series estimates relative fish mass at sea? Which column, if either, gives a count of individual fish? Explain using the units in the headings.”
- `items.csv`, `s10-P144-6`, `steps` = “Needed for has it: Identify the survey and use the mass units to explain why neither column counts individual fish.” Mirror that criterion in `wrongs.csv`, `s10-P144-6`, `note`. Add the units explanation to the passing answer and sample.
- `items.csv`, `s10-X144`, `steps` = `Needed for has it: Give a plausible change tied to the discrepancy. | Extra, never required: A fit alone cannot establish cause.`
- `wrongs.csv`, `s10-X144`, `note` = “Give a plausible change tied to the discrepancy. Flag an explicit claim that agreement proves the rule. Do not require a separate statement about proof.”
- `items.csv`, `s10-P141-4`, `answer` and passing `samples` entry, add the two measurements specified in the SOFT finding.

**For the layer above:** none. The existing unit goals and assessment demands can be preserved.

**Checked / not checked:**
- **Day 141.** Checked `s10-P141-1` through `-6`, `s09-R1` as returned work, the arrow and partner challenges, home questions and `s10-X141`. Verified 80 and 180 water units, 119 versus 84, the colony decline and the five-metric-ton delivery gap. Checked prior teaching in `d060.md:42-44`, `d099.md:60`, `d133.md:41` and the day's modeling at lines 63-73.
- **Day 142.** Checked `s10-P142-1` through `-6`, boundary questions, home questions and `s10-X142`. Verified 51 fish, 19 usable crates, annual dock demands of 10 and 14 metric tons, a pooled shortfall of one, the changed crossing classification and annual lake demand of four. The prerequisite percentage, criterion and unit work is present in `d060.md:36`, `d126.md:35-43` and `d142.md:40-54`.
- **Day 143.** Checked `s10-P143-1` through `-5`, the extra nesting prediction, home questions and `s10-X143`. Independently calculated original closes of 66, 57 and 53, first-quota revision closes of 67, 58 and 54, and middle-quota revision closes of 66, 59 and 55. The exit gives 62 and 64.2 metric tons. Lines 41-45 teach the formula components without supplying that combined exit calculation.
- **Day 144.** Checked `s10-P144-1` through `-6`, the Cod record inquiry, home questions, both renewal versions and `s10-X144`. Verified the outlier at three trips and nine metric tons, the changed reference from 54 to 55, fixed closes of 51 and 55 and conditional closes of 44 and 54. Checked the earlier concentration and graph work in `u09-2/plots.md:11` and `d128.md:41,53-59,97`. The substitute-record defect is counted in the section report.
- **Day 145.** Checked `s10-P145-1` through `-6`, both comparison boxes, the prediction grid, home questions and `s10-X145`. Recalculated all five fleet scenarios and both closure comparisons. The baseline, cap, price, use and yield trials respectively cost 84, 70, 60, 63 and 42 credits. The exit correctly permits qualified predictions about supply and species exposure. The separate `s10-P145-7` follow-up is counted in the section report.
- Checked the student-facing titles, prompts, support frames, visible tables, prior examples, release instructions and teacher-only answers. The home view's parent answer guidance was distinguished from the student's own page.
- No additional factual conclusions rest on memory. No mechanical checks, timing review, handoff audit, rendered-page inspection or live spreadsheet execution was performed under this reader's narrowed assignment.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 141–145 in order, including their teacher, student, home and shorter versions, and traced their promises through day 140 and the receiving day 146. All five exit stems match the section plan and item ledger. The daily returns have matching one-minute openings. The continuing richness repair does not reach its receiving lesson, and an additional classroom prediction lacks its promised data row. The repeated-start repair is counted once in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d145.md:94, u10-2/d146.md:53–61 | FIRM | handoff | Day 145 promises continuing D misses a two-minute census retry on both schedules, replacing the second protection sketch. `u10-1.md:67` and `key-resource.md:26–30` supply the exact procedure and `s10-P145-7`. Day 146 gives the initial assigned box, then directs all predictors through protection diagrams and predictions. It never assigns the census, replaces the second sketch or checks the retry. Its only explicit use of Resource checks is the failed-source alternative at line 73. | In day 146 On your own and `u10-2.md:84`, assign continuing D misses the census prompt from Resource checks in place of the second sketch on both schedules. Give 60 seconds to answer, 50 to check ten boards and ten to confirm two versus four species. Keep six minutes for remaining predictions. Include the same conditional substitution in the home edit block. |
| d143.md:41 | FIRM | lost | `u10-1.md:143` promises a one-minute prediction with another entrant. The day asks it and supplies the answer, but `items.csv:1027` covers only the original three entrants. No row covers the extra entrant. `LESSON-DAY.md:54–57,291–294` requires every student question to have a keyed row. | Add `s10-P143-6` for the extra entrant. Use its reference at Launch and on the student page. Keep the original fence question separate and continue dropping only this extra example on the short path. |
| d141.md:25,45–49 | SOFT | handoff | `u10-1.md:95` says to supply the resident comparison if the original readiness leaf is missing. The day names Water use findings and the two totals but does not tell the teacher to use that available backup. | After the return direction, tell the teacher to display the resident quantities from Water use findings privately for anyone missing the original leaf, keeping the original readiness marks. |
| d143.md:63,71 | SOFT | handoff | The alternative-room direction explicitly replaces eight-minute practice turns. The separate 50-second individual exit edit is left to the opener's general replacement rule, although the exit requires both a saved tab and hand checks. | State that a failed exit tab receives its own supervised 50-second blank-tab replacement before feedback. Match the saved result to the original numbered hand checks. |
| d144.md:99, d145.md:96 | SOFT | handoff | Both Tomorrow lines specify the correct return and revision days, but omit the one-minute allocation per entry that `handbacks.csv:220–221` reserves at day 152 Warm-up. The receiving section plan gives five minutes for all advice without naming the individual minute allocations. | State on both sending pages that the student reads this entry's written cue for one minute in day 152 Warm-up. Preserve the combined five-minute return schedule when writing day 152. Count this repeated omission once. |

Counts: 2 FIRM, 3 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 141 | 0 | 1 |
| 142 | 0 | 0 |
| 143 | 1 | 1 |
| 144 | 0 | 1 |
| 145 | 1 | 0 |

The shared portfolio-return wording finding is counted on day 144. The continuing D handoff is counted on day 145, with its correction belonging on the receiving day 146.

**Data fixes for the lead:**

- Add `items.csv` row `s10-P143-6`, stretch 10, unit 10.1, day 143, practice 6, code HS-ESS3-3, teacher judged, skill `bio-biodiversity-simulation`. Stem `One more pair enters the fenced area after the three arrivals. How many pairs now seek spaces, and how many spaces fill?` Answer `Sixteen pairs seek nine spaces. All nine fill.` Require the changed seeker count and unchanged capacity. Add a corresponding `wrongs.csv` row with `Ten spaces fill because another pair entered.`, error `x`, and the cue `Compare the number seeking spaces with the fixed nine-space limit.`
- Retain `s10-P145-7` and its existing wrong-answer row. Its supplied prompt already supports the promised day 146 retry.
- No changes to the existing exit-return dates or minutes.

**For the layer above:** The continuing error A retry is specified in the section report. No further change to the day goals or exit requirements is needed.

**Checked / not checked:**

- Checked day 140's separate readiness findings and ten-minute return after the hook, including the retained unscored Mill work.
- Checked the five exit returns against `handbacks.csv:225–229` and the receiving Warm-ups on days 142–146.
- Checked the E, A, B, C and D repair routes, including the dock comparison, boundary retry, changed reference, closure tests, independent field comparison and receiving protection lesson.
- Checked the day 144 and 145 portfolio records, their feedback and revision arrangements, and the seven-point resource component of item `s10-E5`. The later written day pages were unavailable.
- Checked the five home exits, named materials, alternative-room directions, short-path cuts, plan and day part sequences, `Show:` locations and declared preparation and marking figures.
- Both day-shape reports were clear for days 141–145. The biology frame check passed. The filtered lesson check exited 1 overall with no matching section lines.
- No files changed. No rendered pages, classroom trials, independent timing audit or blind key solve were undertaken.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:biology:141": {"courses/biology/u10-1/d141.md": "d1688b081e816fd7"}, "day:biology:142": {"courses/biology/u10-1/d142.md": "e466a6ffad2d0851"}, "day:biology:143": {"courses/biology/u10-1/d143.md": "2621a457397b05e6"}, "day:biology:144": {"courses/biology/u10-1/d144.md": "6f45e4197881180f"}, "day:biology:145": {"courses/biology/u10-1/d145.md": "ceab8594c70c409f"}} -->
