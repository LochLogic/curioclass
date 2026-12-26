STATUS: FAIL
Line: days career-pathways-grades-9-to-12 13-20

I read days 13 through 20 in full, in order, with their assigned materials, item rows, response routes and section-plan blocks. The standard schedules total 45 minutes. The retrieval, showing, independent work and exit structures are present. Two day-level FIRMs remain. The day 14 readiness retry supplies its own successful response, and day 18 omits a required safeguard from the teacher page. The section-level faults affecting these days are counted in the section report only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d018.md:57,71-79 | FIRM | safety | Scope-and-sequence.md:151-155 includes military work among the sensitive sub-clusters and requires each to retain health's steps and a same-cluster swap. Day 18 addresses the alternative and recruiting restrictions but omits the disclosure response from its teacher page. The home block also lacks the instruction against handling a disclosure alone. Day 19 carries both. | Add the disclosure instructions used on day 19 to day 18's Other rooms and At home blocks. Retain the military-specific instructions, private alternatives and prohibition on recruitment. |
| d014.md:58, retry.md:18, items.csv:891 | FIRM | key | The unit plan at s02.md:41 requires a fresh try on the missed reading. `s02-P14-4` gives the complete sentence “District median hourly pay for aides in 2025 was $16” and asks students to record its limits. Repeating the supplied sentence satisfies every element of the successful sample. The student can copy the answer to this same retry without distinguishing a median from a starting offer. | Keep the district, year, occupation, statistic and wage. Present them as a labeled record. Ask whether the record establishes a particular new aide's starting pay and require the supported claim and its limits. Credit the bounded median statement and rejection of the individual starting-pay inference. Update the retry key and the day 14 verification cue. |
| d013.md:36,80-81 | SOFT | ladder | The home prompt asks which duty identifies Sam after reading the selected district duties. Outside Digital Technology, neither duty necessarily describes user support. The classroom version asks for retrieval from memory and permits an independent answer, so the skill remains available. | Ask the learner to recall one of Sam's earlier support duties before reading the two new district duties. Then identify the new workers by their own tasks. |
| d014.md:43-47, items.csv:877 | SOFT | engine | The single showing asks every student for a source column. Several first briefs, including entrepreneurship and teaching, supply prose or a rule instead of a column. The key's broader acceptance of a relevant heading helps, but the stated student response does not fit every version. | Ask for the task and the first source heading, rule or data entry to check. Give one non-column example in the teacher key and apply the same change to the section's showing instruction. |
| d014.md:47, d015.md:45, d016.md:48, d017.md:48, d018.md:47, d019.md:49 | SOFT | timing | Each reserves one minute to read 30 individual jots and correct a common miss. At 60 ÷ 30 = 2 seconds per student, that leaves no separate time for writing, movement or a second scan if the teacher takes two seconds per response. Simultaneous visible marks could work, so this does not establish an unavoidable overrun. | Have students mark the printed source or a short response box during the demonstration, then hold the mark visible together. Scan by rows and reserve the remaining part of the minute for the second signal. Keep the check before independent release. |
| d015.md:43,51, field-13.md:16, d016.md:54 | SOFT | ladder | The sampling example teaches who was excluded. Students also practice neutral questions, but the teaching does not illustrate how wording can exclude negative responses. Day 16's survey exit depends on that distinction. | During the survey model, contrast an unrelated leading prompt with a neutral one that allows favorable and unfavorable answers. Keep the booth wording and the actual repair reserved for the exit. |
| d017.md:56,84-87, field-65.md:16 | SOFT | content | The classroom directions settle the simultaneous-call tie by processing the hall first and explicitly place the calls. The home directions omit both details. A learner can infer a feasible assignment, but a literal nearest-first choice at the library leaves the other worker nine minutes from the hall against an eight-minute limit. | Add the two call locations and hall-first tie rule to the common field brief or the home directions. Preserve the learner's responsibility for assigning crews and testing both times. |
| d020.md:17,28,44, materials.csv:57-64 | SOFT | other | The theater draft is needed for the independent showing. The file is linked and the print line describes its reveal, but the room's field-model material is scheduled for days 13, 22 and 31 only. | Add day 20 to the existing field-model material's `used_days` and name the retained model in the day 20 room materials. |

Counts: 2 FIRM, 6 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 13 | 0 | 1 |
| 14 | 1 | 2 |
| 15 | 0 | 1 |
| 16 | 0 | 0 |
| 17 | 0 | 1 |
| 18 | 1 | 0 |
| 19 | 0 | 0 |
| 20 | 0 | 1 |
| **Total** | **2** | **6** |

The repeated one-minute showing concern is counted once on day 14, where it starts.

**Data fixes for the lead**

- `items.csv`, `s02-P14-4`, line 891. Replace the stem with “District wage record. Aides, 2025. Median hourly pay $16. Does this establish what a new aide will earn? Explain what the record does establish.” Set `answer` and the successful sample to “No. The district median for aides was $16 per hour in 2025. The record does not establish an individual starting offer.” Update `steps` to require both distinctions. Retain error A and the existing wrong response in `wrongs.csv`.
- `items.csv`, `s02-P14-2`, line 877. Replace “first source column” with “first source heading, rule or data entry.” Expand the successful sample to accept an applicable rule on a prose brief.
- `materials.csv`, `field model`. Change `used_days` from `13 22 31` to `13 20 22 31`.
- Retain the existing `handbacks.csv` allocations. No additional repair minutes are requested.
- Preserve the item IDs and raise affected versions.

**For the layer above:** none. The section-level findings are recorded in the first report.

**Checked / not checked**

- `dayshape.py shape` confirmed the 45-minute block, explicit-day independent floor of 11 minutes, project daily floor of five minutes and project run floor of 20%. The assigned schedules also meet the stricter nine-minute project default on their ordinary paths.
- Both verbose shape reports completed. The combined report found 18 teaching days and 75 plans, with zero off their engines. `python -X utf8 scripts/frame.py check career-pathways-grades-9-to-12` reported zero failures.
- The filtered `lesson.py check` did not finish. It exited with `FileNotFoundError: No usable temporary directory found` in the read-only sandbox. No section-specific FAIL was printed before the exception.
- Checked all eight day headers, referenced paths, item references, part orders, minutes and planned showing types. All referenced files exist. The ordinary schedules agree with the section-plan blocks.

| Day | Classroom arithmetic | Home minutes | Engine evidence |
|---|---|---:|---|
| 13 | 8 + 6 + 6 + 11 + 5 + 9 = 45 | 37 | Retrieval 36-40, boards and response 52, independent work and previous exit group 56-58, exit and return 66-68,96. |
| 14 | 1 + 2 + 10 + 13 + 5 + 14 = 45 | 40 | Retrieval 39, jot and response 47, readiness and independent work 51-74, exit and return 82-84,111. |
| 15 | 5 + 2 + 25 + 5 + 8 = 45 | 36 | Retrieval 37-39, jot and response 45, independent work and previous exit group 49-59, exit and return 67-69,96. |
| 16 | 5 + 3 + 18 + 5 + 14 = 45 | 34 | Retrieval 38-40, jot and response 48, independent work and previous exit group 52-62, exit and return 70-72,99. |
| 17 | 5 + 3 + 18 + 5 + 14 = 45 | 34 | Retrieval 38-40, jot and response 48, independent work and previous exit group 52-62, exit and return 70-72,99. |
| 18 | 5 + 5 + 21 + 5 + 9 = 45 | 34 | Retrieval 37-39, jot and response 47, independent work and previous exit group 51-59, exit and return 67-69,96. |
| 19 | 5 + 5 + 21 + 5 + 9 = 45 | 34 | Retrieval 37-39, jot and response 49, independent work and previous exit group 53-61, exit and return 69-71,98. |
| 20 | 5 + 4 + 22 + 5 + 9 = 45 | 38 | Retrieval 36-38, jot and response 44, independent revision and previous exit group 48-52, exit and return 60-62,90. |

- The Education alternative fits when used in place of the ordinary schedule. Day 14 uses 1 + 2 + 10 + 5 + 5 + 15 + 2 + 5 = 45 minutes. Day 15 uses 5 + 2 + 30 + 3 + 5 = 45. Ten simultaneous trios provide 30 individual teaching turns across the two days. Each turn contains 2 + 6 + 5 + 2 = 15 minutes. The four-minute employer calculation fits inside the first five-minute application interval on day 15. The concurrent fallback preserves a full 15-minute teaching turn.
- Ordinary partner work fits through simultaneous exchanges, with 120 + 45 + 45 + 90 = 300 seconds. The equipment paths retain separate five-minute cleanup and five-minute collection periods. Unequipped paths explicitly reallocate cleanup time. The shorter course path keeps this entire block.
- Marking arithmetic agrees with the declared budgets. Day 13 uses 30 × 70 seconds = 35 minutes. Days 14-19 use 30 × 60 seconds = 30 minutes. Day 20 uses 30 × 20 seconds = 10 minutes. Actual classroom reading and marking speeds were not measured.

**Exit and check trace**

| Items inspected | Teaching and practice located | Answer exposure and key check |
|---|---|---|
| Day 13, `s01-B3`, `s02-X1` | Unit 1 map introduction and day 13 lines 36-40 teach task grouping. Lines 44-58 teach route, duration, pay, geography and date comparisons. | The freight placement is held for grade 9. The seven-week and 19-week cabinet jobs are absent from the comparison examples. Seven fits the 11-week window and 19 does not. |
| Day 14, `s02-P14-3` through `P14-6`, `s02-X3` through `X16` | Lines 43-68, the studio table, map and the 14 first-slot briefs teach the selected operation, field constraint and route. | Checked the four retry rows and orders 001-014 separately. The wage retry is the copyable response above. The exit orders introduce new conditions. The slot-1 teaching checks use separate private presenter keys. |
| Day 15, `s02-P15-3` through `P15-9`, `s02-X17` through `X32` | Lines 43-59 teach the evidence-to-action frame, record checking, bias, stock and labor accounting. The second-slot briefs and teaching strip supply the individual cases. | Orders 015-030 are distinct from their practice records. Four packs cost $116, labor is $52.50 and the $168.50 total fits. Opening and final teaching slips use different prompts. The second-job key wording issue is recorded above. |
| Day 16, `s02-P16-3`, `P16-4`, `s02-X33` through `X48` | Lines 44-58 teach adaptation, the failed trial, changed condition and retest. The assigned third-slot briefs supply the field-specific operation. | Checked orders 031-046, including the same-load bracket response, the survey wording, the changed graph scale and the two replacement cases. The bracket retest preserves the original load. The practice fallback does not give the answer to the sliding-foot problem. |
| Day 17, `s02-P17-3`, `P17-4`, `s02-X49` through `X64` | Lines 44-58 teach separating ideas, combining two, measuring the constraint and retaining the trial. Line 46 teaches sampling without replacement. | Checked orders 047-062. The design verdicts require new conditions. The house benchmark is $71,101 and the adjusted estimate is $71,100, a $1 difference. The ecology apparatus fault is counted in the section report. The twist fallback stays covered through the independent sketch. |
| Day 18, `s02-P18-3`, `s02-X65` through `X80` | Lines 43-59 teach conditions, strategies, comparable opportunities and observable effects. | Checked orders 063-078 separately, including both permit-desk substitutes. Each comparison uses equal opportunities and asks for the method best meeting its stated goal. No worked verdict gives the identical result. |
| Day 19, `s02-P19-3` through `P19-9`, `s02-X81` through `X100` | Lines 43-61 teach dated evidence, keyboard escape, shorter procedures, percent change, role limits and the selected replacement calculations. | Checked orders 079-098, the six replacement orders, the dated source pairs and the three replacement program calculations. Practice and exit evidence are separate. The two perspectives are distinguishable from the invented preferences. |
| Day 20, `s02-X2` and revised P1-P3 evidence | Lines 42-52 teach a calendar revision, responding to a written comment, rating work, revisiting goals and supporting the next step. The revision sheet supplies the evidence fields. | The delayed grant seat is withheld until the exit. The key accepts a supported decision to retain an unaffected step. The revised originals remain available for the designated performance assessment. |

- Checked handoffs from day 12 through day 20 against the named receiving parts and `handbacks.csv`. Day 20 carries the marked notice to day 22 or day 31 on the shorter path. The receiving day pages beyond day 20 were outside this read.
- Checked paper-only restrictions, seated cutting and loading, counted equipment, privacy, adult leave-out choice, alternate tasks and disclosure instructions. No judgment of rendered drawing quality was made.
- The daily verdict uses direct file evidence and arithmetic. No day-level FIRM rests on memory. No files were changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:career-pathways-grades-9-to-12:13": {"courses/career-pathways-grades-9-to-12/u02-1/d013.md": "c8e6361cbf41849e"}, "day:career-pathways-grades-9-to-12:14": {"courses/career-pathways-grades-9-to-12/u02-1/d014.md": "1e287eba7f75429c"}, "day:career-pathways-grades-9-to-12:15": {"courses/career-pathways-grades-9-to-12/u02-1/d015.md": "9b92d19b8817134e"}, "day:career-pathways-grades-9-to-12:16": {"courses/career-pathways-grades-9-to-12/u02-1/d016.md": "7a3b15dd46362b4b"}, "day:career-pathways-grades-9-to-12:17": {"courses/career-pathways-grades-9-to-12/u02-1/d017.md": "56ee69bd495a99e2"}, "day:career-pathways-grades-9-to-12:18": {"courses/career-pathways-grades-9-to-12/u02-1/d018.md": "d77962d5d4230101"}, "day:career-pathways-grades-9-to-12:19": {"courses/career-pathways-grades-9-to-12/u02-1/d019.md": "044d5df5c4378337"}, "day:career-pathways-grades-9-to-12:20": {"courses/career-pathways-grades-9-to-12/u02-1/d020.md": "9f35670c5e0c4a81"}} -->
