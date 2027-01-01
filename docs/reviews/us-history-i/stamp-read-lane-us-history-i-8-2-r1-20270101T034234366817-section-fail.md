STATUS: FAIL
Line: section us-history-i 8.2

## Reader: clock (its own verdict: fail)

I read the complete section plan, all 13 supporting pieces, the unit plan, the applicable course rules and the relevant ledger rows. The four planned days each total 50 minutes. Removing Partners gives 45 minutes. The principal problem is the amount of work available to students outside the teacher's repair group. The section needs a revision before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u08-2.md:68,126 | FIRM | one-adult | On days 129 and 132, the teacher has 300 seconds of coaching while peers have substantially less work. Even including the additional directions on d129:59, a fast reader can reread the two credits and wage entries in 60 seconds, make four audience/date annotations at 15 seconds each and verify three figures at 15 seconds each. That totals 165 seconds, leaving 135 uncovered. On d132:59, allow 60 seconds to find the passages, 40 to trace two dates, 20 to mark a retrospective account and 40 to verify two dates. That totals 160 seconds, leaving 140 uncovered. Neither day releases those students to the next task until the five minutes finish. Both versions retain this interval. | Give peers the first two minutes for the existing annotations. On 129, use the next three to write and check which comparisons the two sources permit and which they cannot support. On 132, use three minutes to distinguish the date of a law, the date of a later account and the decision each documents. Put the directions on the student pages and allow early finishers to begin their charts. |
| u08-2.md:49,53 | SOFT | timing | The no-copy route requires individual transcription without allocating time for it. The day 130 source sheet alone has approximately 229 words, including its headings and model. At an illustrative 25 words per minute, copying the entire sheet takes over nine minutes. The day pages instead rely on reusable sets. | Specify reusable individual source sets as the normal no-printer route. For a board-only room, identify the short entries students actually transcribe and the minutes in which they do it. Include the sets and covered case displays in the materials ledger. |
| u08-2.md:88 | SOFT | one-adult | Previewing three organization headings alone cannot occupy a five-minute repair. The day page supplies more substantial work with the three records, making the classroom route feasible. | Carry d130:60's maker, purpose and date annotations into the section plan's description of those five minutes. |

**Counts:** 1 FIRM, 2 SOFT.

**Data fixes for the lead:** Add a `materials.csv` row for `Section 8.2 alternative paper set`, made day 129, used days `129 130 131 132`, kept in the teacher file, per room, unscored. Specify thirty reusable credited sets, numbered answer leaves and covered case-and-question displays, including the three day 130 options.

**For the layer above:** none.

**For the layers below:** Carry the peer-work correction into days 129 and 132. The days report separately identifies the opening scans, continuing repair and ticket distribution problems.

**Checked / not checked:**

- Checked the 50-minute and 45-minute schedules, repair allocations, preparation, marking, materials and one-adult feasibility.
- Checked the course shape with `python -X utf8 scripts/dayshape.py shape --course us-history-i`. The course meets daily. There is no once-a-week version.
- Left mechanical reports, historical verification, question quality and independent hand-off review to the other readers as instructed.
- Timing estimates beyond the brief's specified rates are my own, untested classroom estimates. No outside source or prior review informed the verdict.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all 13 non-day pieces, the unit plan, the relevant course rules and the associated data rows. I independently solved the questions and checked the historical evidence against the cited sources. The section needs revision before Claude's final read. Two research and evidence tasks lack information students are expected to use, the amendment check supplies its own answer, and the organization exit has inconsistent scoring requirements.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/us-history-i/u08-2.md:23`, `key.md:15` | FIRM | key | E130 requires a reason to seek another voice. Neither the planned question nor `items.csv:1040` asks why. The printed key requires only a relevant missing voice. A student who identifies a suitable missing perspective can satisfy the question and fail the plan's criterion. This breaks kit lesson 57. | Add “Why would that person's experience help you test your claim?” to E130 and its printed stem. Require a reason connected to the evidence's limits in both keys, with an example for each option. |
| `sources-130.md:34` | FIRM | content | C3 asks students to check which projects Terrell attributes to national officers. The supplied summary names no officers and attributes no specific project to them. The [1898 address, pages 2 to 4](https://www.lva.virginia.gov/collections/educator-resources/oc-api/uploads/1644612630942_terrell-speech-transcription.pdf) distinguishes national association plans, branch work and individual efforts. Students cannot recover those distinctions from this sentence. This breaks the investigation requirement at `u08-2.md:88` and kit lesson 5. | Supply separate attributed details from the speech, such as the national association's planned mothers' meetings and the Tuskegee branch's educational work. Ask which activity Terrell attributes to the national association and which to a branch. Keep the reserved Alabama business passage off this sheet. |
| `u08-2.md:105-106`, `sources-131.md:14` | FIRM | key | The formal sequence is modeled before students mark who proposed the amendment. The timeline explicitly identifies Congress as the proposer. `s08-P131-4` requires precisely that identification. The teacher also reads the answer aloud immediately beforehand at `d131.md:49-53`. This breaks kit lessons 1 and 29. | Retain the historical timeline for instruction. Give a separate, fresh scenario with an advocate, a congressional vote and a state vote described by their actions. Ask which action formally sends a proposed amendment to the states and why. Mark that action on the new record. |
| `sources-131.md:22-29` | FIRM | content | The chart requires a speaker and argument on both sides. The support paragraph lists organizers and tactics without giving a supporting argument. The resistance paragraph gives an argument about local control but supplies no particular opponent's words or identifiable speaker. Students are asked to attribute arguments the page does not supply. `u08-2.md:107` expressly requires an argument on each side. | Add attributed, short paraphrases on both sides. Use a documented suffrage argument about direct political representation and a documented opponent's defense of local control. For example, use the [1869 founding account](https://case.edu/ech/articles/a/american-womens-suffrage-assn) and [National Park Service opposition history](https://www.nps.gov/articles/anti-suffragism-in-the-united-states.htm). Keep the family-influence case reserved for E131. |
| `sources-132.md:12-20` | FIRM | content | The sheet directs students to give a date and barrier for each record. The Virginia paragraph gives no date. The Native voting paragraph says barriers continued without identifying a mechanism. The Chinese naturalization paragraph supplies only 1943, the date of the eligibility change, while leaving the earlier restriction undated. This defeats the three-mechanism task at `u08-2.md:126` and the source-date comparison at line 127. | Supply the documented 1920 Hampton registration example, a dated state exclusion after 1924, and the 1882 naturalization restriction with its 1943 change. Identify each source's date separately from the event date. Use [Library of Virginia](https://uncommonwealth.lva.virginia.gov/blog/2020/09/16/really-and-truly-a-citizen-virginia-women-register-to-vote-in-1920/), [Election Assistance Commission, pages 3 to 4](https://www.eac.gov/sites/default/files/2021-11/Voting_Access_for_Native_Americans-Case_Studies_%26_Best_Practices.pdf), [Chinese Exclusion Act, section 14](https://www.archives.gov/milestone-documents/chinese-exclusion-act) and [1943 diplomatic record](https://history.state.gov/historicaldocuments/frus1943China/d700). |
| `sources-130.md:22-26` | SOFT | content | The Shaw letter summary establishes her individual advocacy. Its connection to the temperance union rests largely on the sheet heading. The [Library of Congress account](https://blogs.loc.gov/manuscripts/2023/08/temperance-and-suffrage-movement-collections-connections/) supplies the useful missing connection through the union's franchise department. | Identify the letter as written on the national union's franchise department stationery. Keep the distinction between one advocate's method and agreement across local unions. |
| `key.md:15` | SOFT | key | “Willard persuades readers” can imply a demonstrated effect on readers. The [Willard archive study, page 17](https://franceswillardhouse.org/files/uploads/hst391-project-2-finished_-_printer.pdf) documents the appeal and her argument. It supplies no measure of its reception. | Write “Willard tries to persuade temperance readers that women would exercise the vote wisely.” Use the same wording in the example answer. |
| `sources-129.md:14` | SOFT | content | The model asks the teacher to underline the same duty in both accounts at `d129.md:47`. Only the notice explicitly names evening duty. The trainee's summary mentions lost study time without naming its cause. | Write “A trainee says evening duty helped her learn a skill but reduced her study time.” |

Counts: 5 FIRM, 3 SOFT.

Data fixes for the lead:

- `items.csv`, `s08-X130`, update `stem`, `steps`, `answer` and `samples` to require and exemplify a reason for seeking the missing voice. Mirror the scoring change in `wrongs.csv:1131`.
- `items.csv`, `s08-P130-5`, include the corrected C3 attribution task and a supported example for that source choice. Keep national and branch activities distinct.
- `items.csv`, `s08-P131-4`, replace the direct timeline lookup with the new formal-action scenario and its reasoning criterion. Update `wrongs.csv:1202`.
- `items.csv`, `s08-P131-5`, include the two actual arguments and their sources in the example answer.
- `items.csv`, `s08-P132-5`, supply a dated example and three identifiable mechanisms in the sample. Update `wrongs.csv:1208` to match.
- Use existing `sources.csv` rows U8-24, U8-12, U8-99, U8-15, U8-82, U8-30 and U8-31 for the added evidence. Extend U8-12's `days` to include 131 and its selection description to include the founding argument if used there.

For the layer above: none.

For the layers below: The day 131 authority check and argument chart, day 132 barrier investigation and day 130 research and exit must use the corrected pieces. Additional day-specific findings follow.

Checked / not checked:

- Checked all source sheets, six case sheets, the investigation, opener and private key. No drawings or figure-dependent questions occur.
- Verified the wage amounts against [The Survey, April 19, 1913](https://www.gutenberg.org/files/71519/71519-h/71519-h.htm), occupational exclusion against [Terrell's address](https://www.lva.virginia.gov/collections/educator-resources/oc-api/uploads/1644612630942_terrell-speech-transcription.pdf), and the exit accounts against [Lemlich](https://trianglefire.ilr.cornell.edu/primary/testimonials/ootss_ClaraLemlich.html) and [Webber](https://www.kansashistory.gov/p/the-diary-of-anna-webber/13225).
- Checked the organization evidence against the [National Archives](https://www.archives.gov/education/lessons/woman-suffrage), [delegated invitation](https://www.gutenberg.org/cache/epub/28039/pg28039-images.html), [club minutes and publication notice](https://womansera.digitalscholarship.emory.edu/volume-3-number-3/), and [Black women's organizing history](https://www.nps.gov/articles/african-american-women-and-the-nineteenth-amendment.htm).
- U8-25's linked transcription returned an error during verification. The [Library of Congress original](https://tile.loc.gov/storage-services/service/rbc/rbpe/rbpe16/rbpe160/16000300/16000300.pdf#page=2) independently confirms the representation grievance.
- Verified the voting and citizenship distinctions against the [Nineteenth Amendment](https://www.archives.gov/milestone-documents/19th-amendment), [1924 statute](https://www.govinfo.gov/content/pkg/STATUTE-43/pdf/STATUTE-43-Pg253.pdf), [citizenship history](https://www.bia.gov/faqs/are-american-indians-and-alaska-natives-citizens-united-states) and [tribal enrollment guidance](https://www.bia.gov/guide/tracing-american-indian-and-alaska-native-aian-ancestry).
- No finding rests solely on memory. Mechanical checks, timing and handoffs were outside this reader's assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all 13 non-day pieces, the unit plan, the relevant course rules and ledger rows, and the incoming and outgoing plans. The section preserves the four main goals, the organization research sequence and the assessment revision sequence. It is not ready for final reading. The largest gaps concern continuing misses, the promised evidence for identifying voting barriers and the identification of collected research papers.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u08-2.md:35–45, 85–90, 104–109, 123–128 | FIRM | handoff | `lessons.txt:40` requires a second opportunity on a named day with its own minutes when the first repair fails. The plan supplies first repairs for D and M on 130, E on 131 and J and G on 132. Neither the plan nor `handbacks.csv:263–265,279–287` supplies a continuing-miss case for any of those five letters. The later unit assessment response is conditional on a different assessment. | Add a continuing-miss table like `u08-1.md:48–58`. Reserve two minutes after the first repair for each assigned student, with distinct parallel cases for earlier employment, unequal entry, representation, women opponents and formal amendment authority. Name the receiving part, what work it replaces, the check and the short and home routes. Carry each into the receiving day, items and handbacks. |
| u08-2.md:35, 45, 128 | FIRM | handoff | The general instruction sends a widespread miss to the next warm-up. For F from E132, `handbacks.csv:266,274`, `u08-3.md:34,57–60` and `d132.md:102` reserve the opening for the return and separate Jim Crow retrieval, with the five-minute voting repair in independent work. A teacher following line 35 would use the wrong slot. | State the E132 exception explicitly. Return the slip in minute one of 133, preserve the Jim Crow retrieval and use the first five solo minutes for F, including when many miss. Include the new rejection reason for a continuing miss. |
| sources-132.md:16,20 | FIRM | lost | `u08-2.md:126,139` promises a documented state exclusion after 1924 and identification of its mechanism. The federal chronology says only that state barriers continued. The student cannot identify the particular state rule from that record. `items.csv:1104` repeats the general result without supplying the missing mechanism. | Add one credited, dated example of an actual post-1924 state exclusion from the checked voting-access material, with the state, affected group and operative restriction. Carry that example into the practice look-for and the day’s directions. Keep the reserved registration case separate. |
| investigation.md:10–26 | FIRM | handoff | `lessons.txt:43` requires a paper changing hands to carry its owner's number. This sheet goes through collection, individual feedback, revision and scoring under `s08.md:65`. It has group and question fields but no student identifier. `d130.md:64,74` numbers continuations and the exit, without numbering the study or separate claim leaf. The blank-piece renderer at `scripts/lesson.py:3722–3728` adds no name line. | Add a folder-number field to the study. Direct each writer to put that number on the study, claim leaf and every continuation before collection. Keep the numbered papers together through the return and revision. |
| u08-2.md:23; key.md:15 | FIRM | key | The plan expressly credits a reason to seek another voice. `items.csv:1040` asks for a view still needed, and its required steps and the section key credit naming a relevant voice. Neither requires explaining why that voice is needed. A teacher following the plan and a teacher following the printed key can mark the same response differently. | Add “Why would that view help test your claim?” to E130 and require a reason tied to the evidence's reach in the item steps and section key. Give a short example for each of the three options. |
| opener.md:12 | SOFT | handoff | The general small-group instruction omits the explicit day 131 exception in `u08-2.md:35,107`. The day supplies the exception, but the opener can misdirect someone preparing the groups. | Add that on 131 the representation group meets in the warm-up when the readiness group needs the ten solo minutes. |
| sources-129.md:12; sources.csv:615,622–623,625 | SOFT | other | The survey uses Addams on 129, but the matching chapter X source row omits 129. The Lemlich, Webber and Blackwell rows say `teach` although the plan and pieces reserve those selections for exits. The actual pieces keep them separate. | Add 129 to the applicable Addams source row after confirming the selected passage. Set the three exit-only rows to `exit`. |

**Counts:** 5 FIRM, 2 SOFT.

**Data fixes for the lead:**

- `handbacks.csv` needs continuing-miss rows for the repairs originating in `s08-P130-2`, `s08-P130-3`, `s08-P131-2`, `s08-P132-2` and `s08-P132-3`. Record each actual receiving day, part, two-minute allocation and error letter after the repair schedule is settled. Add the corresponding fresh practice rows to `items.csv` and `wrongs.csv`.
- `errors.csv:152`, error F, should include the E132 handoff to day 133's first five solo minutes in addition to the readiness directions.
- `items.csv:1040`, `s08-X130`, needs the reason for seeking another voice in the stem, required steps and matching samples. Update `wrongs.csv:1131` accordingly.
- `items.csv:1104`, `s08-P132-5`, needs the documented state mechanism in its answer, required steps and samples. Update `wrongs.csv:1208` accordingly.
- `sources.csv:615` should include day 129 if that is the Addams selection used. Set `use=exit` on U8-10, U8-11 and U8-13.

**For the layer above:** None. The unit plan permits repairs and teaching evidence that can meet these requirements.

**For the layers below:** Restore the incoming day 128 second try, the missing planned questions and supports, the research paper and home feedback handoffs, the alternative-room route, the day 85 text review and the complete repair routing identified in the days report.

**Checked / not checked:**

- Checked the plan's four day blocks, all pieces, assessment ownership, readiness, error letters, research feedback and later revision commitments against the relevant upper layers and CSV rows.
- Checked the day 133 and 137–139 receiving plans. Their day files do not yet exist in this checkout.
- Both requested day-shape reports contained no finding for section 8.2 or days 129–132. The reported exceptions were in unit 5.
- The full `lesson.py check` stopped because the sandbox had no usable temporary directory. The scoped `lesson_course.py us-history-i 129 132` check with print rendering disabled reported zero failures. `frame.py check us-history-i` reported zero failures.
- Outside historical verification, independent blind solving, timing feasibility and rendered-page inspection were outside this reader's assignment. No finding rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:us-history-i:8.2": {"courses/us-history-i/u08-2/case-129.md": "9c0c847b4fe3ff9c", "courses/us-history-i/u08-2/case-130-1.md": "f2d6599c95a06d56", "courses/us-history-i/u08-2/case-130-2.md": "f5d5a737197f448e", "courses/us-history-i/u08-2/case-130-3.md": "2876d697a68a18bf", "courses/us-history-i/u08-2/case-131.md": "43c8a2c33d2122c6", "courses/us-history-i/u08-2/case-132.md": "aa3fe07b65fcf7ca", "courses/us-history-i/u08-2/investigation.md": "1d8e25916782a152", "courses/us-history-i/u08-2/key.md": "1de81d885d43851c", "courses/us-history-i/u08-2/opener.md": "ef1de5b9c0d92b63", "courses/us-history-i/u08-2/sources-129.md": "24c3d534c9071225", "courses/us-history-i/u08-2/sources-130.md": "ea8dc9a50f249bed", "courses/us-history-i/u08-2/sources-131.md": "b9c7088373efcdca", "courses/us-history-i/u08-2/sources-132.md": "b5383b1038ca71fc", "docs/courses/us-history-i/u08-2.md": "b4b84849985589db"}} -->
