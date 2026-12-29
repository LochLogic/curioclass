STATUS: FAIL
Line: section civics-government-and-civic-life 4.3

## Reader: clock (its own verdict: fail)

I read the full section plan, opener, three source sheets and three exit cards against the unit plan, course timing rules and relevant ledger rows. The day 60 opening exceeds five minutes even with the papers placed in advance. The ten-minute combined repair can run with one adult if the written finance work and the direct survey instruction are staggered. The section needs a timing fix before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u04-3.md:78,134` and `d060.md:31-33` | FIRM | timing | Day 60 gives 120 seconds to the returned slip and 120 to the survey retrieval. That leaves 60 seconds for the petition. Even a single visible mark for each signer answer costs 30 × 3 = 90 seconds. The opening already needs 330 seconds before petition writing or transitions. The day also requires reading every written rate and base inside the retrieval. That alone costs 30 × 5 = 150 seconds against 120, before students calculate. Cutting Partners leaves this opening unchanged. | Keep 120 seconds for the return, 60 for the petition prompt and response, and 120 for calculating and recording the survey answer. Scan the petition marks during the calculation, allowing 90 seconds plus 30 for movement. Start Together with 180 seconds to read the 30 survey responses and flag errors while students locate and annotate the Census headings. Use the remaining 420 seconds for the model, denominator mark, inspection and correction. Put the same split in both files. |
| `u04-3.md:74` and `exit-58.md:7`, `exit-59.md:7`, `exit-60.md:7` | SOFT | other | The opening distribution instruction leaves the new slips face down. Each slip has material on both faces, and the exit cards expressly wait until the exit. The day pages already use a workable later distribution. | Specify that only the source sheets go down the rows at their stated release times. Keep the paired slips in covered row stacks until the first 30 seconds of the exit. |
| `u04-3.md:140` | SOFT | one-adult | The finance corrections and direct survey coaching share ten minutes. With ten finance writers, checking three written evidence limits costs at least 10 × 3 × 5 = 150 seconds of the second 300 seconds. The sequence leaves little room for writing the board claims and giving direct feedback if both groups need help. | Put the three claims on the board before the repair. In each five-minute half, teach the survey group first, give it a written try, then check the finance group's corresponding work. Reserve the last 150 seconds of the second half for the finance evidence checks while survey writers revise. |

Counts: 1 FIRM, 2 SOFT

Data fixes for the lead: none. The day 60 fix retains the two-minute hand-back in `handbacks.csv:93` and the ten-minute Together block in `days.csv:61`.

For the layer above: none. The unit's two-minute retrieval and ten-minute repair can both stay.

For the layers below: Days 58 and 59 need a longer interval for reading the written opening responses. Day 59 needs work during the receipt-base inspection. Day 60 shares the opening fault counted above.

Checked / not checked:

- Checked the 50-minute and 45-minute routes for 30 students, the separate home route, the source and exit pieces, the relevant materials and return records, and the course's shorter-year provision.
- Checked the repair branches for a few students and for more than a third of the class. The ten-minute repair leaves 15 minutes of individual source work, above the 13-minute floor.
- Checked the course shape with `dayshape.py shape`. Mechanical gates, question quality, source verification and the independent hand-off review belong to the other readers under the narrowed brief.
- Timing estimates are walkthrough estimates using the supplied inspection rates. No classroom trial or outside source was used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the full section plan, all seven accompanying pieces, the unit plan and the relevant course and data records. The three exit cards support fresh questions with defensible answers. The section needs revision before final read because two independent tasks supply answers, the repair strip discloses its judgments, and one Census claim exceeds its cited source.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u04-3.md:135-136`, `sources-60.md:28`, `d060.md:45,53,79-80` | FIRM | key | The model supplies both younger-group rates, direction and 8.4-point increase. P60-2 then requires that identical comparison independently, including at home. Its first comparison can be reproduced without doing the calculation. This breaks `lessons.txt:43`. | Model percentage points and relative change using separate invented published rates, such as 40% and 46%. Retain both Census age bands for independent comparison. Change the home model likewise. |
| `sources-58.md:17-21,31`, `u04-3.md:95-96`, `d058.md:49,76` | FIRM | key | The independent instruction asks students to restore the condition in a neutral news sentence. The reporter has already written that sentence, “Ames says weekly service depends on trial results.” A student can copy it verbatim. This breaks `lessons.txt:37,41`. | Keep the reporter's account and change the task to require a comparison the account does not supply. Ask students to identify the coalition's unwarranted certainty and explain how the candidate's condition changes what voters can conclude. Require both records in the answer. Update the day and home directions. |
| `sources-60.md:34`, `d060.md:49`, `items.csv:562` | FIRM | key | P60-5 tells students to strike unsupported claims about a bargain, changed votes or all residents. Those are exactly the three claims supplied, and the teacher direction says to strike each. The keyed decision is disclosed before students distinguish supported from unsupported claims. This breaks `lessons.txt:49`. | Add a supported statement, such as “Six visitors liked the headline.” Ask which claims the strip supports and which it cannot establish. Require a reason for each rejection. Remove the direction to strike every claim and synchronize the key. |
| `sources-60.md:22`, `sources.csv:159` | FIRM | content | The sheet attributes the distinction between survey estimates and official counts to 60M. The cited [Census survey guide](https://www.census.gov/topics/public-sector/voting/about.html) describes survey questions and classification but does not state that comparison. The claim is true, but the assigned source does not establish it, contrary to `lessons.txt:70`. | Cite the Census Bureau's [November 2020 election report, page 2](https://www.census.gov/content/dam/Census/library/publications/2022/demo/p20-585.pdf#page=2) alongside 60M. Retain the survey-question explanation under 60M and identify the rounding caution as a mathematical note. |
| `sources-58.md:17-29`, `u04-3.md:74,96` | SOFT | key | The purpose labels already supply the answers for the purpose column. The classroom direction requires supporting features, but the printed organizer does not request those features. | Retain the required source labels. Change the column to “Audience, stated purpose and words supporting that purpose.” Include this evidence requirement in P58-1's key. |

Counts: 4 FIRM, 1 SOFT

Data fixes for the lead:

- `items.csv`, `s04-P58-1`: Add the two-record explanation of the omitted condition to `stem`, `answer`, `steps` and the complete sample. Require a textual feature supporting each purpose.
- `items.csv`, `s04-P60-5`: Replace the final instruction with “Which claims does the record support? Cross out the others and explain what evidence is missing.” Retain the bases and shares. Update `answer`, `steps` and `samples` to accept the visitor statement and reject the other three claims with reasons.
- `wrongs.csv`, `s04-P60-5`: Replace “Strike all three claims” in `note` with “Keep the statement about six visitors. Reject the bargain, changed-vote and all-resident claims because the record supplies no such evidence.”
- `ledger.csv`, section `u04-3`, day 60: Add the invented model of 40% and 46% as a separate model case.
- `sources.csv`: Add `60C`, public record, *Voting and Registration in the Election of November 2020*, US Census Bureau, January 2022, P20-585 page 2, [report](https://www.census.gov/content/dam/Census/library/publications/2022/demo/p20-585.pdf#page=2), public domain, day 60, background, explaining the difference between survey estimates and official reports.

For the layer above: none. `s04.md:198` requires teaching a Census age row and distinguishing percentage points from percent change. It does not require giving away either independent two-year comparison.

For the layers below: Apply the four shared corrections to the corresponding day and home directions. Separate day-level findings follow.

Checked / not checked:

- Checked the plan's questions, source sheets, opener, exit-card backs, relevant ledger entries, assessment reservations and answer requirements.
- Verified the campaign definitions against the Federal Election Commission's [contribution guidance](https://www.fec.gov/help-candidates-and-committees/candidate-taking-receipts/types-contributions/), [receipts guidance](https://www.fec.gov/help-candidates-and-committees/candidate-taking-receipts/) and [disbursement guidance](https://www.fec.gov/help-candidates-and-committees/making-disbursements/).
- Verified the Census release dates and Table 2 listings for [2016](https://www.census.gov/data/tables/time-series/demo/voting-and-registration/p20-580.html) and [2020](https://www.census.gov/data/tables/time-series/demo/voting-and-registration/p20-585.html). The [2016 workbook](https://www2.census.gov/programs-surveys/cps/tables/p20/580/table02_1.xlsx) and [2020 workbook](https://www2.census.gov/programs-surveys/cps/tables/p20/585/table02_1.xlsx) were inaccessible through the web tool. Browser check remains for the original cells. All four printed rates agree arithmetically with the supplied counts.
- The anticipated student errors are marked from memory in the plans. No independent finding rests on memory.
- No illustrations or drawing code occur in these pieces. The tables were checked directly.
- Mechanical checks, timing and handoffs were excluded by the assigned division of work.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, its opener, three source sheets and three exit cards against the unit plan, course requirements, relevant CSV rows and adjoining lessons. The three exits agree with their item rows, and the section preserves the assessment materials for day 62. Five FIRM findings remain in the promises connecting the plans, pieces and lessons.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u04-3.md:74 | FIRM | handoff | The plan distributes slips in the opening minute and leaves them face down. Each `exit-58.md` through `exit-60.md`:7 puts the unseen evidence on the reverse and requires release only at the exit. Either face exposes part of the check. The same opening instruction conflicts with day 60's concealed source sheet at `d060.md:33-37`. | Keep both faces of all slips hidden until the exit. Distribute them in its first half minute. Distribute source sheets 58 and 59 during the opening and sheet 60 at the start of Together, after retrieval. |
| u04-3.md:9,115-116,134 | FIRM | ladder | Line 9 promises to check grade 7 percent knowledge before using it. Day 59 requires three percentages. Its Together check identifies entries in the denominator, and its first explicit percent retrieval occurs on day 60. | Add an individual percent calculation to day 59's July model before releasing students to calculate August shares. Inspect the calculation and repair division or conversion errors. Keep day 60's separate survey retrieval. |
| u04-3.md:95-97,115-116 | FIRM | lost | `s04.md:196-197` assigns the teacher a comparison of the recycling records and a demonstration of news placement. It assigns pairs a comparison of authorship, purpose, evidence and omitted conditions. The section reduces the day 58 pair comparison to attribution and moves day 59's placement comparison entirely into independent work. Day 58 models the marking routine only on the litter request (`d058.md:37`). | Restore a teacher demonstration of one stated detail and inference across the recycling records. Have pairs compare the four named features using their completed work. On day 59 have the teacher point out the lead and lower notice before students evaluate possible effects. Preserve the essential comparisons individually when Partners is dropped. |
| u04-3.md:11,116,136 | FIRM | lost | `frame.md:162` requires the election information forms to be sourced for who paid and what each wants. The section promises to record unknowns explicitly. Day 59's editor layout and day 60's survey selections receive no payer determination. Identifying a publisher or a contribution category does not supply that determination. | Add a short payer and purpose notation to the layout and survey records. Require an explicit unknown when the record identifies no payer. Include that distinction in the corresponding practice prompts and look-fors. |
| sources-58.md:31-35, sources-59.md:43, sources-60.md:26-28 | FIRM | lost | `LESSON-DAY.md:54-56` requires every student question to have an item row. The sheets ask about placement, a trial record, filing corrections, the meaning of a registered base and verification against the original. `items.csv:520-523,561` does not ask all these questions. Some appear only in sample answers. The daily key is generated from those rows. | Expand the existing practice stems and their look-fors to cover the printed questions. Make the same wording appear on the source sheets, in the lesson directions and in the generated key. |
| u04-3.md:148 | SOFT | other | The plan calls sections 1.4, 1.5 and 2.4 planned only. Written pages now exist, including the sourcing routine at `d010.md:35`, concession at `d012.md:38` and attribution at `d028.md:43`. The lessons still rebuild these moves. | Replace the outdated status sentence with the actual earlier day references. Retain the reminders to reconstruct the moves. |

Counts: 5 FIRM, 1 SOFT

Data fixes for the lead:

- `items.csv`, `s04-P59-4` — add calculation of the July gift's percentage of receipts, with 25% and the receipt denominator in the look-fors.
- `s04-P58-1` — include restoring the condition, explaining placement, identifying a trial check and tracing the reporter's information.
- `s04-P59-1` — include the filing period, where to check amendments, and the editor's purpose and payer if known.
- `s04-P60-4` — include what a registered-voter denominator measures.
- `s04-P60-2` — include the source verification step and the survey's purpose and payer if known.
- Update the corresponding answers, steps, samples and versions. Retain the existing IDs. The existing handback rows already include these IDs.

For the layer above: `scope-and-sequence.md:132-135` folds day 57 into day 56 on the approximately 150-day calendar. `s04.md:195-196` and the preceding section's pages give no combined route specifying where X57 is administered. Supply that route in the unit and preceding section, preserving the evidence needed for day 58's return and L/M repair.

For the layers below: The receiving pages omit earlier supervised retries, leave later retries without named appointments, lose parts of the finance correction and omit promised supports. See the days report.

Checked / not checked:

- Checked all seven pieces, the section plan, the full unit plan, relevant course rules, ledger rows, assessment ownership and adjacent handoffs.
- Both `dayshape.py` reports flagged only day 151, outside this read. `frame.py check` reported zero failures.
- The filtered `lesson.py check` reported zero failures for all seven pieces. The repository-wide process was still running after it reported these files. Print rendering was disabled for the read-only sandbox.
- This was the assigned promises read. Independent fact verification, blind solving and detailed classroom timing belong to the other reads. No outside factual claims or memory-based findings were used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:civics-government-and-civic-life:4.3": {"courses/civics-government-and-civic-life/u04-3/exit-58.md": "254ff7dc82e75bcd", "courses/civics-government-and-civic-life/u04-3/exit-59.md": "95fc6349dee4807a", "courses/civics-government-and-civic-life/u04-3/exit-60.md": "29478008e4591df4", "courses/civics-government-and-civic-life/u04-3/opener.md": "53204fcaf3ed6edd", "courses/civics-government-and-civic-life/u04-3/sources-58.md": "351dcc2f6b054436", "courses/civics-government-and-civic-life/u04-3/sources-59.md": "98463ee75cb9989a", "courses/civics-government-and-civic-life/u04-3/sources-60.md": "b851e361dfbb6c9b", "docs/courses/civics-government-and-civic-life/u04-3.md": "e194aa39257a9190"}} -->
