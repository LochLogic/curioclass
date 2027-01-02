STATUS: FAIL
Line: days civics-government-and-civic-life 100-102

## Reader: clock (its own verdict: fail)

I walked each day in order for one teacher and 30 students, including the smaller repair group, whole-class repair, private returns, paper distribution, independent work, exit collection and the shortened route. Each day totals 50 minutes, or 45 when Partners is removed. Three repeated operations exceed their assigned time on both routes. The independent-work gaps originating in the section plan are counted in the section report only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d100.md:31-33; d101.md:31-33; d102.md:31-33 | FIRM | timing | Each Warm-up assigns 60 seconds to scan 30 responses. The brief allows three seconds for a single mark and at least five for a written answer. Day 100 requires 60 seconds for distribution and the hook, 60 for writing, 90 for marks and 120 for correction, totaling 330 seconds. Day 101 requires 60 for returns, 60 for recall, 60 for writing, at least 150 to read the written bank tasks and 60 for modeling, totaling 390 seconds. Day 102 requires 60 for returns, 60 for the notice, 60 for writing, at least 90 for choices and 60 for feedback, totaling 330 seconds even before checking written reasoning. Each has 300 seconds. | Day 100 should use 60 seconds for distribution and the hook, 60 for writing, 90 for scanning and 90 for correction. Day 101 should use 60 for returns, 30 for recall, 45 for writing, 150 for reading and 15 for the concluding example. Day 102 should use 60 for returns, 30 for reading, 30 for writing, 150 to check the choice and marked condition, and 30 for feedback. Keep the private return in the first minute. |
| d100.md:45-49; d101.md:45-49; d102.md:45-49 | FIRM | timing | All three Together blocks explicitly allow two seconds per mark. The minimum allocation is 120 seconds for the turns or comparison, 30 for marking, 30 × 3 = 90 for scanning and 90 for feedback and the fresh mark. That is 330 seconds in a 300-second block, before any additional retry inspection. The problem remains when Partners is dropped. | Retain the two-minute comparison. Allow 20 seconds for one large, readily distinguishable mark, 90 for the first scan and 70 for correction. Within the 70 seconds, use 20 for a common cue, 20 for the fresh mark and 30 to rescan up to ten initial misses. On the many-miss branch give the model to everyone and have students check the retry against it. Make the day 102 reason visible as one coded mark with a defined meaning. |
| d100.md:57; d101.md:57; d102.md:57 | FIRM | one-adult | Each day says to visit all 30 desks **for ten seconds each** in the final five minutes. The inspections alone cost 30 × 10 = 300 seconds. Even one second for each of 29 moves makes 329 seconds. Day 102 additionally directs the teacher to prompt writers during the visits. The short route retains the same five minutes. | Begin the inspection one minute earlier. Allocate six minutes, with 30 × 10 = 300 seconds for inspection and 60 seconds for movement and brief prompts. Have students mark the relevant evidence before the teacher reaches them and continue their independent comparison or revision throughout. |
| d100.md:14-15,25; d101.md:14-15,25; d102.md:14-15,25; materials.csv:275,283-285 | SOFT | other | The daily print instructions produce one two-sided half slip, while all three materials rows direct separate distribution of the case and response slip. The return days are absent from those rows. The room board, private keys and the prepared class-state guide or legislative heading also lack matching materials entries for these days. The supplied sheets and generated keys permit the printed classroom path, but the inventory gives competing instructions about what the teacher handles. | Standardize on the daily two-sided slip, include the return days, and add the room supplies and prepared state references to the inventory. Identify the source and location of each prepared state reference in the affected day's materials line. |
| d100.md:65; d101.md:65; d102.md:65 | SOFT | timing | The opening 30 seconds of each exit include covering the board and charts, blanking the screen and getting slips to every row. Five row stacks at three seconds each leave 15 seconds for all display changes. This can work with prepared covers and seated row distribution, but there is little margin. | Prepare the covers and row stacks before class. Specify that students close materials simultaneously while the teacher clears the display for 15 seconds and distributes the five stacks for 15 seconds. Retain the 210 seconds for individual work and 60 for collection. |

Counts: 3 FIRM, 2 SOFT, counting each repeated pattern once.

| Day | FIRM affecting the day | SOFT affecting the day |
|---|---:|---:|
| 100 | 3 | 2 |
| 101 | 3 | 2 |
| 102 | 3 | 2 |

Data fixes for the lead:
- In `materials.csv:283-285`, set `used_days` respectively to `100 101`, `101 102` and `102 103`. Replace each note with "Print the case on the reverse of the half slip. Hold until the exit. Fold after marking and return privately in the next opening."
- Extend the existing `room board` row's `used_days` to include `100 101 102`. Add a room entry for the generated private answer keys on days 100 through 102 and room entries for the dated class-state school guide on day 100 and legislative heading on day 101.
- No change to `days.csv` or `handbacks.csv` is needed for the proposed timing corrections.

For the layer above: The section plan's independent-work gaps are reported above. No additional change to the unit plan or course minutes is needed.

Checked / not checked:
- Checked every timed part on all three 50-minute and 45-minute paths. The shortened path removes exactly 300 seconds of Partners and retains all the affected operations.
- Checked the repair branches with ten students receiving coaching and with more than ten receiving whole-class instruction. The five-minute repair itself can accommodate instruction and a final one-minute retry. The work for students outside the group needs the section-level corrections.
- Checked the one-minute private returns, five supervised makeup minutes before feedback, row distribution and collection, eight-minute preparation allowance and ten-minute marking allowance. Thirty slips at twenty seconds each consume all 600 marking seconds, including the cue and fold. Actual copying and marking speeds remain untested.
- Checked all three home schedules at 5 + 10 + 18 + 5 = 38 minutes. No once-a-week path is specified.
- Checked the available paper pieces and applicable materials rows. No unsafe operation or required personal disclosure identified.
- Ran the read-only course shape command. Mechanical checks were intentionally left to the other readers as directed. No outside sources or memory-derived findings were used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I solved all 18 practice items and three exits, including the additional spoken questions, corrections, partner tasks, extensions and home versions. I compared each response with its key and checked what students could already see or hear. All three exits have distinct situations. Several earlier questions can be answered by reproducing the model, and some keys require details the student was never asked to supply. The following counts exclude faults already counted in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d100.md:41,53,106` | FIRM | key | **s07-P100-4.** During Teach, students label the federal investigators, state highway officers and local patrols by level. During independent work, the same students add those three jobs to the grid. `work-100.md:14` also gives all three associations. The entire required answer at `items.csv:1077` is available. This breaks `lessons.txt:60,69` and the new enforcement row promised in `u07-1.md:78`. | Model the existing examples. Supply a different invented enforcement notice for independent work, with three offices identifiable through their jurisdictions. Require students to assign the new actions and cite a clue for each. |
| `d100.md:55,108` and `items.csv:1078` | FIRM | key | **s07-P100-5.** The question asks who can lower the minimum and asks for evidence. “Only the state board, because it alone sets the minimum” completely answers it. `steps` also requires the local office's authority to choose dates. `lessons.txt:82` prohibits an unasked requirement. | Ask separately “Who can lower the minimum? What can the local office change without lowering it? Mark the evidence for each.” Retain the two existing answer components and accept equivalent supported wording. |
| `d101.md:41,45,49,78` and `items.csv:1081` | FIRM | key | **s07-P101-2.** The requested response is one circle. The key's required steps additionally include Article II and the qualification about retained voter powers. A correct circle cannot show those additional requirements. In a Washington classroom the teacher has also just pointed out the requested body. | Model the identification with Massachusetts alone. Have students locate Washington's body independently before discussing its identity. Credit the correct circle alone, or explicitly request a second mark on the reservation and a reference. Match the home direction. |
| `d101.md:53,106` and `items.csv:1083` | FIRM | key | **s07-P101-4.** The prompt asks for a comparison. The passing sample names the two provisions and says each constrains lawmakers differently, without explaining a difference. A student can copy the two labels and add that empty sentence. This fails `lessons.txt:69,71` on what a passing sample demonstrates. | Require a short contrast. For example, Article I protects a person against deprivation without due process, while Article II preserves a way for voters to propose or decide laws. Credit other accurate descriptions of the distinction. |
| `d101.md:55,79,108` and `items.csv:1084` | FIRM | key | **s07-P101-5.** The independent and home prompts ask for lawmaking authority and the effect of one cited limit. The required steps add establishment by voters in 1889. A student who explains the legislature's Article II authority and the Article I constraint correctly can miss that unasked historical detail. The section's writing criteria at `u07-1.md:134` do not require a date. | Explicitly ask how and when the constitution was adopted in the first paragraph, using the separate adoption account promised at `u07-1.md:101`. Alternatively put the date after “Extra, never required” and retain the grant, cited limit and effect as required. |
| `d102.md:37–39,45,49,53,106` | FIRM | key | **s07-P102-4 and the guided sort.** The teacher supplies every placement before the sort, explicitly names school organization as reserved, explains both tests and identifies the people as possible holders. Students have already marked the conditions and sorted that exact school example before the independent question asks for all of it again. The passing response at `items.csv:1089` adds no new application. This breaks `lessons.txt:58,60`. | Model the reasoning with a different supported power. Leave the three guided placements unanswered until students commit. For independent work supply a fresh state activity with evidence addressing delegation and prohibition. Require both tests and the possible holders of the remaining power. Preserve the coinage exit. |
| `d102.md:77–80` and `work-102.md:10–18` | FIRM | ladder | **Home powers sort.** The parent is told to read the notes and sort the remaining examples. The notes give the reservation rule but omit the constitutional ban on state treaties. The first supplied text establishing that ban is on the withheld exit sheet, `e102.md:12`. The classroom supplies it orally at `d102.md:39`. Earlier treaty work teaches what a treaty is, without establishing this state prohibition. The home learner lacks the evidence needed to make the placement. | Give the home learner a short Article I, section 10 treaty extract before sorting, with the coinage text omitted. Supply the evidence for the other placements too. Ask the child to classify each before the parent reveals or explains the answers. |
| `d100.md:33,53` | SOFT | key | **s07-P100-3.** The repair repeats the state judge from the opening, although the national legislature gives the student a second case. The first mark supplies little fresh evidence of correction. | Replace the judge with a different state judicial officer deciding a new dispute. Keep the second office and the requirement to identify both branch and level. |

Counts: 7 FIRM, 1 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 100 | 2 | 1 |
| 101 | 3 | 0 |
| 102 | 2 | 0 |

Data fixes for the lead:

- `items.csv:1077`, `s07-P100-4`, replace the policing example and its `answer`, `steps` and passing `samples` response with the new notice's actual three assignments and evidence. Match `wrongs.csv:1105`.
- `items.csv:1078`, `s07-P100-5`, change `stem` to ask for both offices' authority and evidence. Retain the existing answer and corresponding wrong answer.
- `items.csv:1081`, `s07-P101-2`, change `steps` to “Needed for has it: The Washington legislature is circled. | Extra, never required: Article II, section 1 and the powers voters retain.” Match the passing sample.
- `items.csv:1083`, `s07-P101-4`, replace the generic final sentence in `answer`, `steps` and `samples` with the substantive contrast in the finding. Match `wrongs.csv:1112`.
- `items.csv:1084`, `s07-P101-5`, explicitly add the adoption question to `stem` if that evidence is required. Otherwise move the adoption date to optional evidence in `steps`. Coordinate with the state-version correction above.
- `items.csv:1089`, `s07-P102-4`, replace the previously solved school example with the new activity and match `answer`, `steps`, `samples` and `wrongs.csv:1118` to the evidence supplied.
- Keep the existing IDs and increment versions on changed items. The day 102 home repair can use `sources.csv` row `U7-9` without introducing a new source.

For the layer above: none. The section plan permits fresh independent examples and specifies the intended constitutional reasoning.

Checked / not checked:

- **Day 100.** Checked the bus hook, duty retrieval, branch placement, corrective sort, guide and grid, inspection and stop decisions, both independent routes, calendar exception, extension, home questions and E100. Earlier instruction includes `d031.md:39`, `d032.md:33–39` and `d036.md:49–51`.
- **E100.** `d100.md:37–45` teaches levels, distinct jobs and contributions to one service. The hospital report supplies events, leaving the three-level mapping and explained connection to the student. The board and practice papers close at line 65. No further finding.
- **Day 101.** Checked the returned grid, bank retrieval, source log, legislative identification, playground repair, constitutional comparison, two paragraphs, adoption date, extension, home questions and E101. `d042.md:35,45,71–72` establishes the earlier bank reasoning. The [National Archives decision](https://www.archives.gov/milestone-documents/mcculloch-v-maryland) supports the implied-means account.
- **E101.** `d101.md:37–45` teaches grant, means, limits and the state comparison. The proposed bureau and records law are fresh. The supplied matching limits and state-version problem are counted in the section report.
- **Day 102.** Checked the returned method, shipping conflict, reservation conditions, sort, bank repair, independent application, rail conflict and revision, extension, home questions and E102. `sources-33.md:23`, `d033.md:79` and `d042.md:81` support the priority rule. The [US Constitution](https://www.archives.gov/founding-docs/constitution-transcript) establishes the state treaty prohibition. [McCulloch](https://www.archives.gov/milestone-documents/mcculloch-v-maryland) expressly recognizes concurrent taxation.
- **E102.** `d102.md:37–41` teaches founding authority, reservation and prohibitions. The slip supplies the two fresh coinage provisions. Students must connect those provisions to the reservation test and explain the source of authority. The supplied provisions alone do not answer that entire question. No further finding.
- Checked all 21 item keys and associated wrong-answer rows, the reverse-side readings, teacher models, student-facing definitions and home directions. No finding relies on a remembered factual claim. No separate drawings required inspection beyond the printed diagrams and grids.
- Mechanical checks, timing and handoffs were left to the other readers as assigned. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 100 through 102 in order, checked their practice and exit references against the data, and followed the incoming and outgoing promises through days 99 and 103. I also checked the later reuse of the diagram and authority notes on days 108 and 111. The three classroom handbacks have matching one-minute returns and five-minute repair slots, including a final retry minute. Four additional FIRM findings originate on the day pages. Findings already charged to the section are not counted again.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d100.md, d101.md, d102.md:71-80 | FIRM | lost | All three home versions say to use “the reading” and a two-sided slip without naming the required reading or telling the parent to print the case on the reverse. The generated home print list supplies only the student page and ticket (`scripts/lesson.py:2572-2577`). The generated ticket contains the question from `items.csv`, not the separate case text. A parent following that list lacks the notices, constitutional evidence and exit situations needed to answer the questions. | In each Swap line name the reading by its printed title, respectively *Who can change a rule?*, *Find the authorizing verb* and *What remains?* Name the matching E100, E101 or E102 sheet and direct the parent to put it on the reverse of the ticket. Name any earlier sheet needed for correction. Keep the five-minute independent exit. |
| d101.md:73-80; d102.md:73-80 | FIRM | handoff | `s07.md:309` requires one child to complete the same corrections. Day 101 at home traces a contribution but never uses the playground notice to correct the authority or cooperation miss. Day 102 merely checks yesterday's slip and proceeds to shipping. Neither version supplies the named repair and retry promised by `u07-1.md:46,51-52` and the preceding Tomorrow. | In the existing 18-minute home solo block reserve five minutes when needed for the corresponding repair and retry, followed by 13 minutes for the independent task. On day 101 use the playground notice and earlier grid. On day 102 use the borrowing passage and authority chain. Give the parent the expected correction for each missing link. |
| d101.md:37-41; d102.md:37-39 | FIRM | lost | The section specifically directs the teacher to ask “What would make this method lawful?” on day 101 (`u07-1.md:134`) and ask what happens to a power the nation was never given on day 102 (`u07-1.md:122`, `s07.md:276`). Both day pages explain the answers without asking students to supply the reasoning. The later practice items ask different questions. | Before explaining the bank's authority, ask the planned lawful-method question and take a written reason linking a granted end to a lawful means. Before explaining reservation, ask the planned undelegated-power question and take a written next step checking state prohibitions. Give each question its practice row and expected answer. |
| d102.md:31-33 | FIRM | handoff | `u07-1.md:121` requires checking **all written choices for the condition that the federal rule is valid**. The day has the teacher scan the tag choices while students are still underlining the condition. A blue-tag choice can therefore pass the scan without the condition. The final minute states the condition to everyone but never checks who supplied it. | Have each student mark the controlling tag and underline the validity condition in the writing minute. Scan both marks in the next minute while students identify the conflicting state wording. Use the last minute for correction and a fresh mark where needed. |
| d100.md:14-15,33; materials.csv:71 | SOFT | handoff | “Bring back the day 32 diagram” can be read as requiring the original unit 3 sheet, whose recorded uses end on day 43. The fresh branch diagram promised by `u07-1.md:57,138` is already available on `work-100.md:12`, so the lesson can run without fetching the earlier paper. | Say “Use the blank branch diagram on *Who can change a rule?* to recall day 32.” Keep the original unit 3 sheet out of the materials list unless it is actually needed. |
| d100.md:14-15,25 | SOFT | handoff | The bilingual family note is named and sent, but the print line counts only the work sheet and slips. The usual family-notice route may supply it independently. | State whether the regular notice system distributes the bilingual note or whether the teacher should prepare one copy per family before day 100. |
| d101.md:37; ledger.csv:1052 | SOFT | handoff | The ledger calls for checking the writer and intended readers **before** reading the provision. The page models those details while reading. All four source-log fields are present, but the intended order is unclear. | Identify the maker, date, audience and purpose before reading the borrowing excerpt aloud. Then mark the authorizing verb. |
| d102.md:88,102-108; u07-1.md:142 | SOFT | lost | The operator sentence frame is present only on the teacher page. The planned grant frame is also absent from the student-facing support. `LESSON-DAY.md:207-213` calls for the frame beside its question. Students still have a usable independent prompt. | Print the operator frame beneath `s07-P102-5` and the grant frame beneath the relevant day 101 writing prompt. Keep both away during the exit. |

Counts: 4 FIRM, 4 SOFT. Repeated patterns are counted once at their first occurrence.

| Day | FIRM originating here | SOFT originating here | Additional repeated findings affecting this day |
|---|---:|---:|---|
| 100 | 1 | 2 | None |
| 101 | 2 | 1 | Missing home print directions |
| 102 | 1 | 1 | Missing home print directions, home repair and planned question |

Data fixes for the lead:
- Add a day 101 practice row for “What would make this method lawful?” Require a granted end, a suitable means and a constitutional limit. Associate the unsupported-usefulness response with error B.
- Add a day 102 practice row for “What happens to a power the nation was never given?” Require checking whether the Constitution prohibits the state from exercising it before treating it as reserved to states or people. Associate automatic state entitlement with error C.
- Make the repair prompts and expected responses available on the home path through the existing practice rows `s07-P101-3` and `s07-P102-3`, with corresponding student-page references.
- Apply the section report's materials corrections. No change to the three existing handback days or minutes.

For the layer above: none.

Checked / not checked:
- Checked all 18 practice rows, three exit rows, corresponding wrong-answer rows, six relevant registered error letters, materials, ledger entries and return rows. The three exit questions match the planned question wording in substance.
- Day 99 completes its corrections and stores the timeline and change chart. Day 100 retrieves branches and levels without reopening the earlier assessment.
- E100 returns on day 101, E101 on day 102 and E102 on day 103. Each receiving page assigns the first minute to the return and the first five minutes of On your own to the repair, including the final retry minute. The classroom tasks distinguish the actor and shared result for R/S, the founding and grant links for B/L, and the founding and reservation limits for C/L.
- All three days retain the planned 5/10/5/20/5/5 part sequence, the Together page mark, the individual exit and the Partners-first cut for 45 minutes. Day 103 retrieves the powers notes, day 108 retrieves the branch diagram and day 111 names the grant and powers sheets.
- The two `dayshape.py` reports found no fault on days 100-102. The full lesson check stopped at the sandbox's temporary-directory restriction. The scoped non-rendering check returned zero failures, with informational notes about kit number 21. `frame.py check` returned zero failures.
- No rendered print inspection, independent classroom timing trial or blind key solve was performed. No external or memory-derived factual claim is used in the verdict.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:civics-government-and-civic-life:100": {"courses/civics-government-and-civic-life/u07-1/d100.md": "7ad1cf3770478ff4"}, "day:civics-government-and-civic-life:101": {"courses/civics-government-and-civic-life/u07-1/d101.md": "45aa860986eb5050"}, "day:civics-government-and-civic-life:102": {"courses/civics-government-and-civic-life/u07-1/d102.md": "c0fc406470ca5b0d"}} -->
