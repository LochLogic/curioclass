STATUS: FAIL
Line: section civics-government-and-civic-life 7.2

## Reader: clock (its own verdict: fail)

I read the complete section plan, opener, both source sheets, both exit sheets, unit plan and relevant course rules and data. The ordinary 50-minute and shortened 45-minute schedules add up. The day 104 repair allocation leaves students outside the teacher's group with too little new work for five minutes. The section needs a small scheduling change before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u07-2.md:89`, `work-104.md:12-20`, `d104.md:49-55` | FIRM | one-adult | During the five-minute charter repair, everyone else dates the accounts. Both accounts have the same check date and neither has a supplied publication date. The day already directs pairs to log both accounts before this block. Even allowing 60 seconds to reread the date notes, 30 seconds each for three date entries and 30 seconds to distinguish the dates gives 180 seconds of work in 300. A student who completed the pair log has at least 120 seconds unassigned. This occurs with one to ten students needing repair, on both classroom lengths. It breaks `lessons.txt` points 25 and 59. | Direct students outside the repair group to complete the date column, flag missing publication dates, then begin the Article 3 paragraph and the separate Squaxin Island cooperation entry immediately. Students receiving repair start those tasks in minute six. Make that sequence explicit in the section plan and day 104. |
| `u07-2.md:47`, `opener.md:14` | SOFT | timing | Five supervised minutes are available for unfinished slips, but the plan does not say when the teacher marks and files those late slips before the opening return. One late slip needs another 20 seconds of marking. Ten need 200 seconds. The existing ten-minute marking allowance covers 30 slips in total, provided those seconds are moved to the morning. | Schedule the supervised sitting to end before the opening by 20 seconds per outstanding slip, plus filing time. State that these minutes transfer from the previous afternoon's marking allowance. |
| `u07-2.md:47,56-57,79-80` | SOFT | timing | The three preparation minutes after copying must accommodate 30 private returns and distribution of the readings. At four seconds per preordered folder, filing consumes 120 seconds, leaving 60 seconds for distribution. This is possible with organized folders but leaves little room for sorting. | Specify that slips stay in folder-number order within the marking piles, folders are arranged by row, and readings are placed at desks during the same preparation pass. |

Counts: 1 FIRM, 2 SOFT

Data fixes for the lead: none. The existing `s07-P104-5` task supplies the additional work within the current minutes.

For the layer above: none

For the layers below: The day 104 repair allocation needs the same correction as the section finding. Both days also need the scribe scheduling correction described in the days report.

Checked / not checked:

- Checked all five section pieces, including the embedded locator, against the classroom tasks and relevant materials rows.
- Checked the 50-minute and 45-minute allocations, preparation, marking, private returns and repair branches for 30 students with one adult.
- Checked the course shape with `python -B -X utf8 scripts/dayshape.py shape --course civics-government-and-civic-life`. The independent-work floor is 13 minutes.
- The course meets five days a week. No once-a-week route applies. The shorter school-year route retains both days.
- Mechanical reports, independent question review, source verification and the broader hand-off review were excluded by the assigned division of work. No external sources or memory were used. Timing estimates are untested.
- No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, opener, both work sheets, both exit sheets, the embedded map, the unit plan and the relevant course and data records. Two source problems need correction before the final read. The Nisqually election comparison attributes more to the public council page than it says, and the treaty account overstates what the sources establish about confinement.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| work-103.md:20-24, u07-2.md:65, items.csv:1097 | FIRM | content | The [Nisqually constitution](https://www.nisqually-nsn.gov/Nisqually-Tribal-Council/constitution-and-bylaws), Article III sections 1, 2 and 6, identifies the General Council as the governing body and gives it the election power. The [Tribal Council page](https://www.nisqually-nsn.gov/Nisqually-Tribal-Council) identifies the General Council's membership and describes an elected seven-member council drawn from it. It does not independently name the electors. The sheet supplies that additional claim under the second source's heading, the plan requires two voting verbs, and P103-6 calls the elected council the governing body. This defeats the question about what each record actually contributes. | Replace line 22 with “Enrolled members ages 18 and older form the General Council. The elected seven-member Tribal Council comes from that group.” Compare the constitutional voting verb with the membership description. Ask students to identify the electors and then establish who belongs to that electorate. Correct P103-6 and the corresponding teacher and home directions. |
| u07-2.md:87, d104.md:37 | FIRM | content | “Confined the nations to small reservations” turns a government requirement into a claim about where the communities actually lived. [Treaty Article 2](https://goia.wa.gov/resources/treaties/treaty-medicine-creek-1854) records the required relocation. The [Puyallup Tribe's history](https://www.puyalluptribe-nsn.gov/about-our-tribe/) describes displacement, inadequate reservations and continued residence both on and off the reservation. The stronger claim contradicts that account. | Use “US officials pressed the nations to give up land and required them to move to small reservations. People were forced from their lands. The Puyallup Tribe describes continued life both on and off its reservation.” Preserve the distinction between the treaty terms and evidence of actual experience. |

Counts: 2 FIRM, 0 SOFT

Data fixes for the lead: In `items.csv`, s07-P103-6, replace the answer, necessary steps and passing sample with “The constitution gives the General Council the vote. The council page identifies its members as enrolled members age 18 or older.” Update `wrongs.csv` s07-P103-6's correction accordingly. Retain the existing item ID. The existing source rows U7-5, U7-33, U7-4 and U7-6 support these corrections.

For the layer above: none. The unit plan at `s07.md:207,277-278` requires accurate treatment of displacement, present government and attribution. Both corrections preserve those requirements.

For the layers below: Carry the election-source correction into `d103.md:45-49,61,78` and the displacement correction into `d104.md:37`. The separate practice-question findings are in the days report.

Checked / not checked:

- Read the two section exits against `s07.md:244-245` and the corresponding item and wrong-answer rows. The directory and fisheries display are distinct from the instructional cases.
- Inspected the embedded Census map directly. Its three requested labels and relative positions support the location task. The [Census Bureau map description](https://www.census.gov/geographies/reference-maps/2000/geo/aian-wallmaps-2000.html) confirms its historical geographic purpose.
- Checked the government summaries against [Nisqually Judicial Services](https://www.nisqually-nsn.gov/tribal-services/Judicial-Services), [Puyallup government services](https://www.puyalluptribe-nsn.gov/tribal-government/) and [Squaxin Island government](https://squaxinisland.org/government/).
- Checked the historical framing against [Treaty Time at Nisqually](https://ospi.k12.wa.us/sites/default/files/2023-10/treatytimeatnisqually.pdf#page=1), [unit 1C's negotiation account](https://ospi.k12.wa.us/sites/default/files/2023-08/4-medicine-creek-treaty-student-instructions_go-combined.pdf#page=7) and [Leschi's history](https://www.historylink.org/File/5145). The two curriculum PDFs were available through indexed text. Their complete original files remain a browser check.
- No finding rests solely on memory. The plan's predicted errors are expressly marked as memory-derived.
- Mechanical checks, timing and handoffs were excluded by the assigned reader scope.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

Read the full section plan, all five supporting pieces, the unit plan, relevant course rules and CSV rows, and the receiving lessons. The section preserves the government comparison, treaty evidence, assessment reserve and classroom repair sequence. Two promises remain unresolved, including an additional scoring requirement on E103.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u07-2.md:26`; `items.csv:1037` | FIRM | key | `s07.md:244` asks students to distinguish the councils' functions and sources of authority. The section replaces that question and explicitly requires an additional explanation about what elections establish. The item's steps make that explanation necessary for full credit. A student supplying both complete entries with correctly distinguished sources could meet the unit's stated requirements and lose credit under the section key. | Restore the unit's directory question. Keep the explanation about elections as a way to demonstrate the distinction, accepting complete entries that establish it through their contrasting accounts of authority. Retain both governmental functions, constitutional authority, preexisting sovereignty and state authorization. |
| `u07-2.md:117`; `opener.md:10-14` | FIRM | lost | The plan explicitly promises an alternate official locator on paper. `materials.csv:306`, `sources.csv:327` and `work-103.md:10-14` identify only the Census detail used for the primary task. The ordered description provides access to that same locator. Spare copies do not identify an alternate. | Supply a second usable official locator with its source record and paper preparation instructions. Name the backup in the opener and the day 103 materials. |
| `work-104.md:28`; `items.csv:1100` | SOFT | other | The repair sheet asks separately what the constitution organizes. The corresponding practice stem only asks students to trace the sources. Its key does cover the election rule, so the intended distinction survives. | Put both directions in `s07-P104-3` and reference that row on the repair sheet so the two versions stay together. |

Counts: 2 FIRM, 1 SOFT

Data fixes for the lead:

- `items.csv`, `s07-X103`, `stem` → `E103 sheet. How should directory entries for the two elected bodies distinguish their functions and sources of authority?`
- `items.csv`, `s07-X103`, `steps` → `Needed for has it: Identify both elected councils and their work, Puyallup oversight of government operations or services and town street sweeping. Distinguish the Tribe's prior sovereignty exercised under its constitution from the town's authority under state law. Accept equivalent supported wording within the entries or separately. Charge a repeated error once. | Extra, never required: Elections choose members and do not establish a common source of authority.` Raise `version` from 1 to 2.
- Add the alternate locator to `sources.csv` and `materials.csv` once the actual selection is verified. Use day 103, one per student, with the location and access instructions for the backup.
- For the optional wording fix, change `s07-P104-3` to `Trace the charter and election rule to their sources. What does the Tribe's constitution organize?` Raise its version to 2.

For the layer above: none.

For the layers below:

- Days 103 and 104 omit the promised two source turns at home. Day 104 also loses the Nisqually fishing-code example on that path.
- `d105.md:73-80` receives E104 at home without the promised error Y repair. Restore the receiving instructions described in the days report.

Checked / not checked:

- Checked section promises against both days, preceding and receiving pages, relevant materials, item stems and keys, error letters, paper returns, and the day 111 evidence requirement.
- Checked the embedded locator and the reservation of the separate [Squaxin Island Tribe government passage](https://squaxinisland.org/government/). Its print permission remains explicitly pending in `sources.csv:297`; the assessment instructions already require withholding it.
- Both dayshape reports returned zero with no finding for this section. The full filtered lesson check ended in a traceback. The read-only, nonprinting `lesson_course.py` check reported zero failures across both days and all five pieces. The frame check reported zero failures.
- Outside factual verification, independent question solving, print rendering and minute feasibility were outside this reader's assignment. No findings rest on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:civics-government-and-civic-life:7.2": {"courses/civics-government-and-civic-life/u07-2/e103.md": "cc0b52c9fc472a88", "courses/civics-government-and-civic-life/u07-2/e104.md": "4f1085cc6c4d91ce", "courses/civics-government-and-civic-life/u07-2/opener.md": "63911b751ece0753", "courses/civics-government-and-civic-life/u07-2/work-103.md": "1b1569782f774bef", "courses/civics-government-and-civic-life/u07-2/work-104.md": "82bb06e9a4086fe4", "docs/courses/civics-government-and-civic-life/u07-2.md": "f4d93aed5d5a6b67"}} -->
