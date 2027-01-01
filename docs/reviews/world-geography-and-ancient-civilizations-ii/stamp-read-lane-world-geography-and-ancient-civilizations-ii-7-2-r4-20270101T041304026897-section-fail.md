STATUS: FAIL
Line: section world-geography-and-ancient-civilizations-ii 7.2

## Reader: clock (its own verdict: fail)

I read the section plan and all 13 non-day pieces against the unit plan, course rules, relevant CSV rows and available day instructions. I walked the full and shortened schedules for one teacher and 30 students, including repairs, makeup work, dictation, paper handling and marking. The teaching-day schedules balance. The day 85 assessment packet lacks the printed questions and response spaces required to run the assessment as planned. That is the one FIRM finding.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `atlas.md:7-39`, `documents.md:7-47`, `u07-2.md:195-196` | FIRM | lost | Day 85 requires two preprinted sheets with questions and response spaces beside their sources. Neither piece contains any of the 18 assessment item references. Only the three city clock answers have printed spaces. No `d085.md` or other student assessment page exists in the checkout. The teacher cannot point to the promised printed cues. Items 1, 2, 3 and the claim alone occupy 7 + 6 + 14 + 6 = 33 minutes without their specified response areas. All 45 independent minutes are allocated, with no time to construct replacement forms. `materials.csv:218` explicitly requires both sheets with student questions. | Complete the two large duplex masters. Place the existing item references and numbered response spaces for 1 and 2 beside P and Q, and those for 3, 4a, 4b and the claim beside R, S and T. Preserve the existing city table. Verify the assembled four sides at 12 points before issue. |
| `u07-2.md:151`, `work-83.md:17-27` | SOFT | timing | The reset check allows 90 seconds for 30 students, exactly 3 seconds each. This fits a visible mark. Reading a written explanation instead would require at least 30 × 5 = 150 seconds. The blank under “Reset problem” leaves the intended display ambiguous. | Direct each student to underline the lost reading in the navigation account and show that mark. Leave the explanation for the correction minute. |
| `u07-2.md:217`, `transfer.md:31-39` | SOFT | one-adult | Day 86 gives exactly 30 × 10 = 300 seconds to inspect originals, give private cues, record piles and return papers. Longer responses such as the ferry-chart explanation leave little room for movement or writing feedback. A brief coded cue at each desk could fit. | Specify that students leave the closed response at the desk edge, the teacher checks one designated link, marks a short private cue and ticks the record there, and a row monitor reveals the final checks. |
| `u07-2.md:210`, `flaps-86.md:7`, `materials.csv:219` | SOFT | other | The three-minute stack-cutting allowance depends on a stack cutter. The available day instructions name it, but the materials ledger omits it. Cutting 30 banks individually would allow only 180 ÷ 30 = 6 seconds per bank. | Add the adult-operated stack cutter and paper covers to the existing Folded transfer materials entry. Keep the three-minute allowance for stack cutting. |

Counts: 1 FIRM, 3 SOFT.

**Data fixes for the lead:** In `materials.csv`, row `Folded transfer`, made_day `86`, append to `note` the sentence “Provide one adult-operated stack cutter and paper covers for the question banks, route tables and separate checks.” Keep the other fields unchanged.

**For the layer above:** none.

**For the layers below:** Day 85 needs its teacher and student pages, including the completed assessment print arrangement. Day 83 should specify the single visible reset mark. Day 86 should specify the desk-side cue and recording procedure. These are the same findings counted above.

**Checked / not checked:**

- Checked all five planned days, the available day instructions, the assessment record and the relevant materials and hand-back rows.
- Days 82 and 83 total 8 + 9 + 5 + 18 + 5 + 5 = 50 minutes. Day 84 totals 7 + 6 + 9 + 18 + 5 + 5 = 50. Each reaches 45 by dropping the five-minute share.
- Day 82's opening balances at 60 + 40 + 180 + 20 + 30 + 30 + 90 + 30 = 480 seconds, counting both first scans separately.
- Day 86's three group rounds fit exactly at 30 + 30 + 3 × (60 + 60 + 160) = 900 seconds. Its paper-dictation alternative fits the seven-minute revision block at 300 + 30 + 90 = 420 seconds.
- Checked widespread and smaller-group repairs, simultaneous written routes, held errors, makeup arrangements and independent work during teacher checks. The course names no once-a-week route. Both assessment and response days retain 50 minutes.
- Checked daily marking allowances of 20, 15 and 15 minutes. Day 85 marking totals 30 × (55 × 15 + 255) = 32,400 seconds, or nine hours.
- Ran `dayshape.py shape`. Mechanical gates, question quality and other hand-off findings were assigned to the other readers.
- No live classroom trial or rendered print inspection. Timing judgments use the brief's allowances and the written schedules. No outside factual claims or memory-based evidence were needed for this assignment.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: questions (its own verdict: fail)

I read the section plan, all twelve non-day pieces, the unit plan and the relevant course records. I independently worked through all 168 question rows for days 82 to 86, including alternate repairs and home questions. Four FIRM findings remain. The section needs corrections to answer exposure, scoring requirements and the interpretation of survey evidence before Claude’s final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `items.csv:814`, `case-82.md:17`, `u07-2.md:25` | FIRM | key | **s07-X82.** The plan requires students to infer a reason from the shipping testimony. The key awards the Greenwich component for either statement printed on the slip, with the economic explanation explicitly optional. A student can copy the testimony without explaining why existing use favored Greenwich. This breaks the inference requirement and lessons.txt lines 54 and 69. | Keep the testimony. Require one supported connection between existing use and the advantage of choosing Greenwich, such as avoiding chart changes, reducing conversions or retaining a familiar reference. Accept equivalent practical reasons without requiring monetary savings. |
| `items.csv:902,941`, `d084.md:115-117`, `work-84.md:19-21` | FIRM | key | **s07-P84-13 and s07-P84-5.** The first question asks which city reads 18:20. The next question on the same student page says “Recover Tower’s reading from Lake.” The student can identify Lake from that instruction without comparing the offsets. This breaks lessons.txt lines 54 and 63. | Change P84-5 to “Recover Tower’s reading from the 18:20 clock. Show each hour step.” Keep Lake’s identity in the teacher key and withhold confirmation until students have answered P84-13. |
| `items.csv:907-908`, `opener.md:53-63`, `u07-2.md:215` | FIRM | key | **s07-P86-2 and s07-P86-3.** The map prompt asks for one assigned correction, but its required answer includes both the track’s destination and the meadow’s crop. A student correctly repairing the compass or scale need supply neither. The settlement prompt permits a harvest or residents claim, while its required answer demands both a crop link and a population qualification. Both keys require unasked content, contrary to lessons.txt line 82. | For P86-2 require only the assigned map correction and its supporting clue. For P86-3 require a plausible effect on the selected outcome and a reason the pump cannot guarantee it. Move the other outcomes and illustrative answers outside the required criteria. Keep the separate concentration row. |
| `items.csv:1011`, `opener.md:104` | FIRM | content | **s07-P86-64.** “Only night vendors report wanting a later market close” identifies who expressed support. It does not establish that only night vendors answered. Day vendors could have answered against the proposal. Both the key and the displayed check assert that they were unheard. The required conclusion exceeds the evidence, contrary to lessons.txt lines 73 and 94. | Change the opening to “Only night vendors answered a second survey. They favored closing the market later.” Retain the comparison and missing-voices questions. The existing key then follows from the evidence. |
| `items.csv:894`, `work-83.md:15-17` | SOFT | key | **s07-P83-6.** The positive sample gives the argument but omits the two required source logs. The 1759 completion date is the watch’s date. Neither museum account supplies a publication date. | Add two model log entries identifying the museum, undated account, visitor audience and respective purposes of describing the watch and explaining navigation. Keep the argument. |
| `items.csv:944`, `boards-86.md:15` | SOFT | key | **s07-P86-14.** “Classify both” is ambiguous when the check names three roles. The instruction to introduce a new star also leaves the existing capital symbol unexplained. | Say “Correct the claim about the dot. Move the star within the same border. Name the roles of the dot, the star and the enclosed territory.” |

Counts: 4 FIRM, 2 SOFT.

**Data fixes for the lead:** In `data/plans/world-geography-and-ancient-civilizations-ii/items.csv`, revise `steps` for `s07-X82`, `s07-P86-2` and `s07-P86-3` as specified above. Revise `stem` for `s07-P84-5`, `s07-P86-64` and `s07-P86-14`. Complete `answer` and the positive `samples` entry for `s07-P83-6`. Synchronize affected answers and samples and advance changed item versions. No change to `days.csv`, `parts.csv` or `wrongs.csv` is needed.

**For the layer above:** none.

**For the layers below:** Day 84 must use the neutral P84-5 wording on both classroom and home routes. Day 86 must apply the corrected map and settlement criteria and the revised survey premise. These are manifestations of the findings above, counted once.

**Checked / not checked:**

- Checked 126 practice rows, 24 exit rows and 18 assessment rows. Traced teaching, available answers, alternate cases, affirmative samples and wrong-answer rows. Read the embedded SVG code, including the rotated grids, river outlets, scale bars, clock diagrams and assessment maps.
- Checked the historical evidence against the [1884 conference proceedings](https://www.gutenberg.org/cache/epub/17759/pg17759-images.html), [French mapping history](https://geodesie.ign.fr/quelle-est-la-difference-entre-le-meridien-de-greenwich-et-le-meridien-de-paris), [Greenwich observatory history](https://www.rmg.co.uk/stories/time/what-prime-meridian-why-it-greenwich), [Harrison watch record](https://www.rmg.co.uk/collections/objects/rmgc-object-79142) and [Maskelyne lunar-distance account](https://www.rmg.co.uk/collections/objects/rmgc-object-379043).
- Checked [longitude](https://www.rmg.co.uk/stories/time/what-longitude), [international reference time](https://www.bipm.org/en/time-metrology), [civil boundaries](https://www.nist.gov/pml/time-and-frequency-division/local-time-faqs), [date-line crossings](https://www.timeanddate.com/time/dateline.html) and [Pacific navigation](https://hokulea.com/polynesian-wayfinding/). Independently calculated all six dated city readings with the installed time-zone database. The exact [2025b release archive](https://data.iana.org/time-zones/releases/tzdata2025b.tar.gz) was not extracted.
- Checked the regional claims against [European physical geography](https://education.nationalgeographic.org/resource/europe-physical-geography/), [seasonal sunlight](https://spaceplace.nasa.gov/seasons/en/), [mountain agriculture](https://www.eea.europa.eu/en/analysis/publications/92-9157-202-0/page315.html), [Rhine outlets](https://www.iksr.org/en/topics/rhine/sub-basins/delta-rhine/estuary), and indexed passages from the [2021 Danube plan](https://www.icpdr.org/sites/default/files/nodes/documents/ic231_drbmp_update_2021_final_clean.pdf#page=7) and [2024 Rhine freight report](https://inland-navigation-market.org/wp-content/uploads/2024/10/CCNR_annual_report_EN_2024_WEB.pdf#page=32).
- The selected [climate](https://doi.org/10.6084/m9.figshare.21789074.v2) and [population](https://ec.europa.eu/eurostat/cache/interactive-publications/regions/2025/vis/regl-animation/pop_5000m.csv) values agree with the unit plan and source records. I did not independently extract the underlying geographic datasets.
- No day 85 lesson file was present. Its questions were checked against the assessment pieces, item records and plan directions. Mechanical checks, minutes and handoffs were outside this reader’s assignment. No finding rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all 13 non-day pieces, the unit plan and the relevant course rules and data. I traced the promises through the four written day pages and the adjoining days 81 and 87. Three FIRM findings remain. The response plan loses a promised repair, gives conflicting instructions when widespread errors overlap, and leaves some students without a second repair after transfer. The section needs another fix round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u07-2.md:85`, `opener.md:45-77` | FIRM | lost | The section explicitly carries section 7.1 field 4 into day 86. `u07-1.md:50,59` promises a detour and its cost for error Q, and `errors.csv:159` explicitly directs assessment misses to Groups on 86. The response table has no Q row. The lowercase q on `opener.md:126` tests longitude. Neither identifying the ridge nor matching the crop layer repairs the claim that mountains prevent all travel. | Add an error Q row under Maps or Settlement. Give an invented ridge with a pass, have students trace a longer route and identify its cost, then change the available pass for the retry. Supply the covered check and a matching fresh transfer and follow-up for this priority. Carry the row into the day 86 directions and home choices. |
| `u07-2.md:215-216`, `opener.md:22` | FIRM | handoff | `s07.md:130` requires a widespread assessment miss to be repaired together during the fifteen Groups minutes. The section also requires students with held E84 errors to remain on their depot row for all three rounds. Suppose the same 12 of 30 students reverse an offset on E84 and misread a map key on the assessment. Both exceed one third. The depot instruction occupies all three rounds for those students. Parallel written routes cannot give those same students a separate map repair at the same time. The subsequent independent revision is outside the promised Groups slot. | Add an explicit overlap branch. When the same students have a widespread assessment miss and a held offset miss, assign separate timed contrast, correction and changed-clue work for each within Groups. For example, give each need its own five-minute sequence and use the remaining five minutes for checks and another held need. Specify which existing three-round instruction this replaces. Make the opener and day page agree. |
| `u07-2.md:217`, `opener.md:106-130` | FIRM | handoff | The brief and `lessons.txt` rule 44 require a second place for a student who misses the repair too. Each E86 letter has one matching follow-up during the final five minutes. A student who misses that follow-up checks and files it, with the need recorded. There is no further assigned attempt. `d087.md:33,53` offers a hillside and mill-site repair, which cannot pick up a persistent clock reset, reversed date crossing or mistaken international time reference. | Within the existing final five minutes, provide a checked second attempt for each unresolved letter. For example, reserve one minute for the revision record, two for the first follow-up, thirty seconds for its check, one minute for a changed clue and thirty seconds for its check and filing. Add the changed clues and checks to the covered table. Preserve day 87's planned opening. |
| `u07-2.md:25,85,89` | SOFT | content | The E82 reserve excludes a district bend from teaching, while the error D row directs the teacher to move a district boundary on 82. The written workshop instead combines two neighboring strips, which preserves the reserved example. The plan gives the next writer conflicting guidance about which boundary moves. | Replace the day 82 move with “Combine two neighboring ideal strips into one civil zone. Keep the meridians fixed.” Save the bent district for E82 and the rail-yard example for day 83. |
| `u07-2.md:27,33,73`, `items.csv:815-816,844` | SOFT | other | The quoted E83, E84 and E86j prompts differ from their item rows. The item rows name Log and Relay and shorten the clock-choice question. The demands remain substantially equivalent. | Copy the three current `stem` cells into the section plan, retaining the separate stimulus descriptions and answer guidance. |

Counts: 3 FIRM, 2 SOFT

Data fixes for the lead:

- Add `s07-P86-76` in `items.csv` for the Q contrast and changed-pass retry, with an error Q row in `wrongs.csv`. Add `s07-X86v` for the fresh route-and-cost transfer and `s07-P86-77` for its follow-up. Assign MA.7.T4a.3 and the region part. Add the corresponding Q wrong answers.
- Append `s07-X86v` to day 86's `shows` cell in `days.csv` and the existing day 86 to 86 Exit ticket row in `handbacks.csv:157`. Keep the five-minute handback.
- Add the second-attempt practice rows for transfer letters a through v, with their matching wrong-answer letters and checks. Use fresh IDs beginning at `s07-P86-78`. Keep them unscored.
- Retain `errors.csv:159`. Its promised repair is the missing work.

For the layer above: none. The unit plan's assessment response allocation and the existing error register support the repairs.

For the layers below:

- `d082.md:37,39`, `d083.md:37` and `d084.md:37` replace the section's teacher-supplied claims with student-generated claims and partner exchanges. Restore the planned Valley 1 contrast and the two true and one false claim routines from `u07-2.md:127,150,173`. Supply their item rows and checks. Day 82 also omits the specifically planned Fleming example.
- `d086.md:10,15,25,55` reports one new printed item against the section's two. It also prepares individual prompt and check strips for double misses, while `u07-2.md:210,216`, `opener.md:79-90` and `materials.csv:219` specify separately covered displays assigned by folder number. Set `new_print: 2` for the fold and assigned question. Use the promised covered displays, including the home version.
- `d086.md:39,55` first assigns unresolved day 83 comparisons to clock rows, then defers **any** day 83 recheck to revision. Limit that deferral to students who also have held day 84 errors, as `u07-2.md:215-216` requires.
- The later day 85 writer must retain the five-minute Share handback of E84 without teaching, the separate owed-slip sitting, both assessment sheets and their return on 86.

Checked / not checked:

- Checked all 168 section item rows, the exit and assessment wrong-answer routes, handbacks, material use, named routines, assessment record, home paths and calendar cuts.
- Both requested `dayshape.py report` checks passed with zero engine mismatches.
- `lesson.py check` stopped because the sandbox had no usable temporary directory. The course frame check passed with zero failures. Direct nonprinting lesson checks on all 17 section files returned five NOTEs and zero failures.
- Day 85 has no written page yet. `scripts/codex_lane.py:2506-2507` explicitly leaves that Check day to the later CHECKS job. Its plan, assessment stimuli and data were checked.
- No rendered-page checks, independent factual research or separate timing and question-quality reviews. Findings rest on the repository text and data, with none based on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-geography-and-ancient-civilizations-ii:7.2": {"courses/world-geography-and-ancient-civilizations-ii/u07-2/atlas.md": "818c741dc71a2e1a", "courses/world-geography-and-ancient-civilizations-ii/u07-2/boards-82.md": "1fff8e297b058185", "courses/world-geography-and-ancient-civilizations-ii/u07-2/boards-86.md": "693bd0e5bf1dd82f", "courses/world-geography-and-ancient-civilizations-ii/u07-2/case-82.md": "568b572512694ade", "courses/world-geography-and-ancient-civilizations-ii/u07-2/case-83.md": "25e330bc1d0a7bce", "courses/world-geography-and-ancient-civilizations-ii/u07-2/case-84.md": "d13aab7701ba0d40", "courses/world-geography-and-ancient-civilizations-ii/u07-2/documents.md": "981e756e850b59df", "courses/world-geography-and-ancient-civilizations-ii/u07-2/flaps-86.md": "e539a7574934d966", "courses/world-geography-and-ancient-civilizations-ii/u07-2/opener.md": "c1d9957a2971b22b", "courses/world-geography-and-ancient-civilizations-ii/u07-2/transfer.md": "b6a5b53cd769eb09", "courses/world-geography-and-ancient-civilizations-ii/u07-2/work-82.md": "6e738a139060c727", "courses/world-geography-and-ancient-civilizations-ii/u07-2/work-83.md": "516101343c2759f5", "courses/world-geography-and-ancient-civilizations-ii/u07-2/work-84.md": "01cb9f7ebe1cbf4e", "docs/courses/world-geography-and-ancient-civilizations-ii/u07-2.md": "c596a3cfd4446fc5"}} -->
