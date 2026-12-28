STATUS: FAIL
Line: section civics-government-and-civic-life 4.1

## Reader: clock (its own verdict: fail)

I read the section plan, all nine pieces, the three days, the unit plan and the relevant course rules and data. The section's investigation and partner arrangements can run with one adult and 30 students. The preparation allowance for day 53 falls two minutes short of the work its page requires. The section needs that correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u04-1.md:70,101 | FIRM | timing | The section allows eight preparation minutes on day 53. The required two-sided ticket needs a master combining the card and Exit box. `d053.md:25` allows 180 seconds for that master, 300 for copying and splitting, and 120 for private returns and the key. That is 600 seconds against 480 available. | Set day 53 `prep_min` to 10. Amend line 70 to allow eight minutes on days 52 and 54 and ten on day 53, including its three-minute master preparation. |
| u04-1.md:70 | SOFT | timing | The common opening routine directs the teacher to pass the sheets and slips in the opening minute. Day 53 uses its last opening minute for source distribution. All three days reserve 30 seconds at the exit for distributing the slips. Following both routines duplicates handling and leaves no safe face exposed on a two-sided slip. | Keep all slips with the teacher until the exit. Pass source sheets in the first minute on day 52, the last opening minute on day 53, and place them face down before class on day 54. |
| u04-1.md:72, opener.md:14 | SOFT | one-adult | The five-minute supervised makeup is explicitly before the opening. It therefore needs separate teacher availability. Taking it from the lesson would require 55 minutes on the full path or 50 on the short path. The plan does not identify the separate meeting arrangement. | Specify a supervised appointment in the classroom before the scheduled lesson, attended only by students owing work. Keep original slips available and complete marking before returning the relevant answers. State where the separate retry appointment falls. |

Counts: 1 FIRM, 2 SOFT

Data fixes for the lead: none.

For the layer above: none.

For the layers below: The individual scan deadlines in days 52–54 need correction. The day report gives the arithmetic and proposed allocations.

Checked / not checked:
- Checked all section pieces, source-sheet workspaces, the two-sided slip arrangements, the carried diagram, private returns, repair groups, preparation and marking allowances.
- Checked the 50-minute and 45-minute schedules and the home alternative. The shortened year retains these three days. The course has no once-a-week path.
- Used the repository's timing rules and the brief's per-student allowances. Estimates are untested. No outside factual claims or memory-derived evidence were needed.
- Mechanical checks, question validity and content alignment were assigned to the other readers. The read-only engine shape command confirmed the 13-minute independent-work floor.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all nine accompanying pieces, the unit plan, the relevant course rules and data rows, and the earlier instruction supporting the questions. Four FIRM findings concern what students can establish from their sources, answers supplied by the questions or preceding examples, and the scope of a judicial appointment question. The three invented exit cards preserve their intended new situations.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u04-1.md:92`, `sources-52.md:31,39`, `items.csv:513` | FIRM | ladder | P52-1 requires district voters choosing House members. The plan directs students to Article I and Amendment XVII. Article I establishes popular election of representatives and XVII establishes statewide Senate election. Neither establishes the House district rule. The supplied Clerk extract omits the House races. The student has a district blank without the evidence needed to fill it. This breaks the source-support rule in `AGENTS.md:107-109`. | Add a short, separately attributed House district explanation from [The House Explained](https://www.house.gov/the-house-explained). Include the Minnesota House district headings from the Clerk return as evidence to interpret. Name the additional source in the plan and on the sheet. Keep the district distinction in the key. |
| `sources-52.md:35`, `items.csv:531` | FIRM | key | P52-4 asks for the office while calling the person the “leading Senate candidate.” The sheet repeats “Leading Senate candidate” immediately beside the office blank. A student can supply the office without following the return to its heading, the move required by `u04-1.md:91`. This breaks `lessons.txt` points 38 and 55. | Change the stem to “Find the candidate with the most votes in the three-row table. Mark the candidate and the office.” Change the response line to “Leading candidate ___ Office ___.” Retain the authentic race heading as evidence. |
| `u04-1.md:23,130`, `sources-54.md:21`, `items.csv:515` | FIRM | content | The retrieval question asks about “a federal judge” without the Article III restriction imposed by section line 9. The sheet likewise makes an unrestricted statement about federal judicial nominations. The President and Senate answer does not apply to every federal judge. Federal magistrate and bankruptcy judges have different appointment procedures, documented in [Types of Federal Judges](https://www.uscourts.gov/about-federal-courts/types-federal-judges). A student giving a real exception to the question as printed lacks a matching key. | Ask “Who nominates an Article III federal judge, and whose consent is needed before appointment?” Change the sheet to “The Senate considers nominations for Article III judges and Cabinet secretaries.” Carry the qualification into the plan's retrieval and the home question. |
| `u04-1.md:131-132`, `sources-54.md:25-33`, `d054.md:43,49-53`, `items.csv:516,537` | FIRM | key | The guided case asks what happens to an acquitted judge. The teacher then says “The acquitted judge stays.” The independent question asks again what acquittal does to judicial service. Its other outcome is already stated on the sheet at line 19. Changing the vacancy to a district court supplies no new trial evidence to interpret. The acquittal answer in particular is the same answer just given, contrary to `lessons.txt` points 29 and 46. | Keep the guided acquittal example. Give the independent judge two fresh alternative trial records after House impeachment, for example 60 senators present with 39 voting to convict and 60 present with 40 voting to convict. Ask students to determine each outcome, explain the vote rule and show its effect on tenure. Keep both appointment paths and the secretary comparison. Key the first as acquittal and continued service, the second as conviction and removal. |

Counts: 4 FIRM, 0 SOFT

Data fixes for the lead:

- `sources.csv` add `52U`, reference, *The House Explained*, US House of Representatives, undated, [official page](https://www.house.gov/the-house-explained), `paraphrase only`, day `52`, use `teach`, with the district representation rule in `why`. The statutory basis is [2 USC § 2c](https://uscode.house.gov/us/usc/t2/s2c/).
- `sources.csv` extend `52H` to include the Minnesota House district detail. Extend `3S84` to day 54 for the Article III qualification.
- `items.csv` change the stems of `s04-P52-4` and `s04-P54-1` as specified above. Retain their IDs and substantive answers.
- `items.csv` change `s04-P54-2` to ask for the two appointment sequences, tenure rules and decisions on both supplied trial records. Require the two-thirds threshold, both results and their consequences in `steps`, `answer` and the complete sample. Update `wrongs.csv` for this item to include treating 39 of 60 as sufficient. Record the invented trial records in `ledger.csv`. Raise changed item versions.

For the layer above:

- `s04.md:34` should specify “an Article III federal judge” in the retrieval question. This retains the intended scope of `s04.md:42,148` and avoids the documented federal judicial exceptions. No change to the standard or goal is needed.

For the layers below:

- Day 53 gives the ballot-caster answer immediately before asking for it. Day 54's secretary key excludes a valid outcome after confirmation. Both are detailed in the days report.
- Apply the section findings to the corresponding classroom and home questions without counting them again.

Checked / not checked:

- Checked all three source sheets, all three exit cards, the opener, family note and record. Examined the actual table, strips, arrows, response labels and reverse-side instructions. There are no separate picture files in this section.
- Verified the Minnesota figures against the [House Clerk's 2024 election statistics](https://clerk.house.gov/member_info/electionInfo/2024/statistics2024.pdf), Minnesota detail and recapitulation, and the national and Maine results against the [National Archives electoral results](https://www.archives.gov/electoral-college/2024).
- Checked [Articles I to III](https://www.archives.gov/founding-docs/constitution-transcript), [Amendments XII, XVII and XXII](https://www.archives.gov/founding-docs/amendments-11-27), the [electoral process](https://www.archives.gov/electoral-college/about), [allocation](https://www.archives.gov/electoral-college/allocation), [primaries and caucuses](https://www.usa.gov/primaries-caucuses), [conventions](https://www.usa.gov/national-conventions) and [Senate nominations](https://www.senate.gov/about/powers-procedures/nominations.htm) against source rows `52C`, `52M`, `52P`, `53A`, `52V`, `52D` and `54N`.
- The plan identifies anticipated student errors as from memory. I did not treat them as observed frequencies. No factual finding above rests on memory.
- Mechanical checks, timing and handoffs were outside this reader's assignment. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the section plan, all nine pieces, the unit plan, the relevant course rules and ledger rows, and the receiving pages for the section's handoffs. The four exit prompts survive into the daily materials, and the assessment record agrees with the later assessment and response pages. Three promised source arrangements and part of the planned independent practice do not reach the supplied materials. The section needs a fix round before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u04-1.md:154`, `opener.md:10`, `sources-52.md:19-27` | FIRM | lost | `s04.md:125` requires election results from the state election office and the House Clerk. The section promises that comparison, but supplies the Clerk's detail and its own summary instead. `ledger.csv:1913` explicitly records the absence of the state return. The state source is accessible, so the unavailable-source fallback does not explain the omission. | Add a dated Minnesota election-office return alongside the Clerk's figures. Identify both makers and distinguish agreement between publications from independent verification of the underlying count. Retain the Clerk detail-versus-summary exercise as a separate illustration. |
| `u04-1.md:154`, `opener.md:10` | FIRM | lost | `frame.md:162`, `days.csv:53` and `s04.md:146` require the latest state or local election in a year without a federal election. The plan leaves this as a production task. The opener gives only the dated federal comparison, and no supplied teacher direction implements the off-year case. | Give the opener and day 52 an off-year instruction to obtain the latest official state or local return, label its jurisdiction and date, and use it for the direct-election comparison. Retain the dated federal evidence for presidential selection. Specify the fallback if the local return cannot be obtained. |
| `u04-1.md:154`, `sources-53.md:19-29` | FIRM | lost | `s04.md:124` names Amendment XXIII among the glossed selections for days 52-54. `ledger.csv:540` likewise names it. The written source sheets and `sources.csv:143` stop at XII, XVII and XXII. No page explains the District's participation in the electoral count. | Add a short, attributed XXIII selection to source sheet 53 and use it when explaining the appointed-elector total. Explain that the District appoints presidential electors under the amendment. Update the source and written ledger records. |
| `sources-52.md:43`, `sources-53.md:31-41`, `u04-1.md:112,138` | FIRM | lost | `LESSON-DAY.md:54-56,291-294` requires a row for every question students answer. The state-return question and both contingent-choice traces exceed the corresponding practice stems in `items.csv:513-514,534`. The promised explanation of why repeated congressional terms have no constitutional number cap appears as a statement on the sheet and in the key, with no direction asking students to explain it. | Expand the day 52 practice to include what the Minnesota return establishes. Add a day 53 practice row for both contingent choices. Expand the term practice to ask students to distinguish a term length from a limit on repeated terms and identify the words governing exactly 24 months. Put matching prompts on the sheets and day pages, with matching feedback criteria. |
| `u04-1.md:142`, `ledger.csv:516-521` | SOFT | handoff | The section calls the earlier branch diagram and appointment cases “planned only.” The actual day 36 and day 40 materials are present, and the section's day pages explicitly retrieve them. The instruction to supply the steps afresh still makes the lessons usable. | Identify the existing day 32 diagram, its day 36 revision and the day 40 nomination and trial cases. Keep the reconstruction option for missing work. |

Counts: 4 FIRM, 1 SOFT.

**Data fixes for the lead:**

- `sources.csv` — Add a day 52 state-election-office record containing the actual title, date, URL, attribution, rights, use and verification status. Preserve `52H` as the separate federal record. Record the off-year source when selected.
- `sources.csv:143` — Extend `52M` to include Amendment XXIII (1961), its District-elector provision and day 53 use.
- `ledger.csv` — Record the state-return comparison and XXIII as written when supplied, reconciling planned rows 540 and 542 with written rows 1913 and 1919 through the ledger workflow.
- `items.csv:513-514` — Extend `s04-P52-1` and `s04-P53-1` as specified above, updating their answers, steps, samples and versions. Add a day 53 practice row for the two fallback routes, with its corresponding `wrongs.csv` entry and in-class feedback entry in `handbacks.csv:87`.
- `days.csv:54` — Replace the `The Electoral College = none` portion of `shows` with `The Electoral College = s04-E1`. The assessment explicitly requires that procedure. Preserve the existing term trace. Keep `s04-X53a` as an Exit box practice row under `data/plans/README.md:30-32`.

**For the layer above:** None. The unit's source requirements can be met without changing its goals or assessment.

**For the layers below:** Days 52-54 need named second attempts. Day 52 loses the printed sentence frame. Day 53 has conflicting preparation allowances, an incorrect outgoing repair direction, an incomplete no-copier route and a missing extension. See the days report.

**Checked / not checked:**

- Checked the section's three day blocks, carried materials, practice, four exit prompts, six error letters, family note and component record against the unit plan and relevant CSV rows.
- Verified the three selected Senate figures against the [Minnesota election-office return](https://electionresults.sos.mn.gov/Results/Index?ErsElectionId=170&electionDate=11%2F05%2F2024+00%3A00%3A00&officeInElectionIdList=-1&officeInElectionIdList=33593&scenario=USSenate) and the [House Clerk's 2024 statistics](https://clerk.house.gov/member_info/electionInfo/2024/statistics2024.pdf). The online state table labels itself unofficial. Preserve that qualification or obtain the certified record through the [Minnesota results office](https://www.sos.mn.gov/elections-voting/election-results/2024/2024-general-election-results/).
- Verified the omitted provision in the [National Archives transcript of Amendment XXIII](https://www.archives.gov/founding-docs/amendments-11-27).
- Both verbose shape reports ran. The only reported plan exception was day 151, outside this section. The frame check returned zero failures.
- The original lesson check could not obtain a writable temporary directory. The printing-disabled rerun reported zero failures for all nine pieces and three days. Printed fit remains unchecked.
- This was the promises-between-pages read. Independent timing and question-quality reviews belong to the other readers. No finding rests on memory. The anticipated misconceptions are identified as memory-based in the supplied plan.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:civics-government-and-civic-life:4.1": {"courses/civics-government-and-civic-life/u04-1/exit-52.md": "6020fb6e8f435396", "courses/civics-government-and-civic-life/u04-1/exit-53.md": "fe2af7ba611fd1e7", "courses/civics-government-and-civic-life/u04-1/exit-54.md": "c6c1b02c0f4a3170", "courses/civics-government-and-civic-life/u04-1/family.md": "5cd73866784f3a56", "courses/civics-government-and-civic-life/u04-1/opener.md": "7fa924c70b8acf1e", "courses/civics-government-and-civic-life/u04-1/record.md": "f4ca96398d444588", "courses/civics-government-and-civic-life/u04-1/sources-52.md": "ad91474b4cce366b", "courses/civics-government-and-civic-life/u04-1/sources-53.md": "47fff819e0ae143c", "courses/civics-government-and-civic-life/u04-1/sources-54.md": "2fa9360e2710d9b6", "docs/courses/civics-government-and-civic-life/u04-1.md": "743d466dc22b89fe"}} -->
