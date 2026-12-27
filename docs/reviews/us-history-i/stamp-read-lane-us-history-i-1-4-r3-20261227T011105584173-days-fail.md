STATUS: FAIL  
Line: days us-history-i 14-19

I read days 14 through 19 in order, the complete section and unit plans, all nine section pieces, the applicable course rules and ledger rows, and the earlier teaching and later handoffs needed to judge these days. The four teaching days have recognizable sources lessons, the assessment preserves the unseen petition, and the readiness check remains separate. One FIRM stands on day 19. The Causes group depends on a chronology that the returned assessment does not supply. A student who most needs that repair can arrive with no evidence from which to make it. The days need a fix before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d019.md:14-17,26,40-42,101` | FIRM | lost | The Causes group must use the “returned chronology” to distinguish a camp from a battle and order dated actions. Unit plan `s01.md:199-200` requires a dated timeline. Section plan `u01-4.md:67,198` specifically requires the event-type repair. But `d018.md:110` and `items.csv:144` ask students to supply the order themselves. Neither the assessment booklet nor its grid provides the chronology, and Task 6 does not require dates. A student with a blank or incorrect Task 6 has no dependable chronology to consult. Day 19 supplies fallback readings for Sources and Questions, but none for Causes. | Return the saved day 14 and 15 campaign sheets to Causes students, including those with blank answers. List both sheets in materials and `leans_on`. In the first five minutes have students locate the four dated events, build the ordered line and label the encampment separately from the fighting. Use the second five minutes to add an action and its effect. Retain the fresh purchase-vote correction. |
| `d014.md:42,46-50` | SOFT | content | The day identifies Washington, but the day 14 goal in `days.csv:15` names Continental Army leaders in the plural. The Saratoga account names the opposing commander while leaving the American commander unnamed. Day 15 supplies Greene, so the unit's leadership coverage survives. | When locating the American position, identify Horatio Gates as the American commander at Saratoga. The [National Park Service Saratoga account](https://www.nps.gov/articles/saratoga-the-tide-turns-on-the-frontier-teaching-with-historic-places.htm) supports that identification. Keep the separate leadership and significance assessment unrehearsed. |
| `d015.md:32-36` | SOFT | engine | The first two minutes ask for an interacting cause, but the page does not explicitly require a visible answer from each student to that opening question. Everyone writes during the subsequent return or makeup, so retrieval is present in the block. | Add “Have everyone jot the right at issue and draw an arrow to the objection. Scan the arrows.” Use the existing notebook and two minutes. |
| `d018.md:40` | SOFT | timing | Task 8 has 180 seconds for distribution of 30 individual packets, selecting and defending three records, applying five checks, hearing six portfolio notices and collection. The six notices alone are 54 prose words. At an illustrative 120 words per minute that is 27 seconds. Even two seconds per packet and 15 seconds for collection leave 78 seconds for the response. Linked phrases and simultaneous distribution could save time, so this is a timing risk, not a demonstrated impossibility. | Put the individually covered packets in place during Set-up, prohibit opening them until Task 8 and read the portfolio notices during Set-up. At the three-minute signal, have everyone uncover only the raw register and write linked phrases. Preserve the approved task and all five checks. |
| `d018.md:66-68` | SOFT | timing | The marking estimate is 180 seconds per student for 37 separate component judgments, or 4.86 seconds per component before flagging errors and choosing a priority. The 14 meeting samples together contain approximately 525 words. At an illustrative 200 words per minute, reading equivalent-length submissions alone takes 157.5 seconds. Students may write much shorter answers, so the arithmetic establishes a risk rather than a certain overrun. | Budget a timed trial of five minutes per set, 150 minutes for 30 sets plus ten minutes for arguments. Record the actual time and retain every component judgment. Reconcile the estimate with the unit and section marking fields if the trial confirms the difference. |
| `d019.md:13,32` | SOFT | handoff | The header says day 9. The body and section plan `u01-4.md:195` say day 8. Day 8 teaches the distinction and day 9 retrieves it, so the underlying knowledge is available. | Change the header to `look_back: day 8, a restriction or a revenue measure`. |
| `d019.md:40,47` | SOFT | handoff | A student with day 17 error M and a different assessment gap spends the first five minutes in Sources and switches for the fresh detail. The second five-minute slot exists, but the page does not tell the receiving group to use it to repair the assessment misconception before checking the detail. This matters particularly when the optional comparison is dropped. | State that a switching student uses the second five minutes to repair the flagged assessment explanation on a fresh detail, using that group's written move. Have the pair check that repair during the following seven minutes. Keep the assessment branch as the individual correction. |
| `d019.md:55,73`; `response.md:12,20`; `key.md:85-89` | SOFT | key | The Questions branch explicitly requires a reason. The meeting sample gives a suitable inquiry but leaves the reason implicit. The printed look-for still requires a reason and permits equivalent answers. | Append “Exemptions could make the road affordable for some travelers while others still had to pay.” Carry that sentence into the answer and meeting sample for `s01-P19-4`. |

**Counts: 1 FIRM, 7 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 14 | 0 | 1 |
| 15 | 0 | 1 |
| 16 | 0 | 0 |
| 17 | 0 | 0 |
| 18 | 0 | 2 |
| 19 | 1 | 3 |

## Data fixes for the lead

- `materials.csv:66`, `Day 14 sources` — change `used_days` from `14 15 16 17` to `14 15 16 17 19`. Add a note to return the dated campaign locator to the day 19 Causes group.
- `materials.csv:67`, `Day 15 sources` — change `used_days` from `15 16 17` to `15 16 17 19`. Add a note to return the Yorktown account with the earlier locator.
- `sources.csv` — add day `19` to the `days` cells for `U1-31` and `U1-46` when implementing that repair. Also record the existing day 19 use of `U1-8`, `U1-9`, `U1-10`, `U1-40` and `U1-51`. Preserve the petition's first release on day 18.
- `items.csv:139`, `s01-P19-4` — proposed SOFT correction to `answer` and the meeting half of `samples`: “How did the exemptions change who could afford to travel? Exemptions could make the road affordable for some travelers while others still had to pay.” Keep the stem, error E and nonmeeting sample unchanged.

## For the layer above

No higher-layer change is needed to clear the FIRM. The existing unit plan already requires the dated timeline, and the saved campaign sheets can supply it.

The day 18 marking estimate warrants a trial against `s01.md:199` and `u01-4.md:172-173`. If the three-minute estimate fails, increase the recorded marking allowance without reducing the assessment.

## Checked / not checked

- **Mechanical checks.** Both requested `dayshape.py report` commands ran. Neither named section 1.4 or days 14 through 19. Findings elsewhere in the course were excluded.
- **Lesson check.** The requested filtered `lesson.py check` stopped with `FileNotFoundError: No usable temporary directory`. The fallback `frame.py check us-history-i` returned zero failures. The scoped `lesson_course.py us-history-i 14 19` rerun with browser printing disabled reported zero failures across six days and their pieces. Printed fit remains unchecked.
- **Engines and minutes.** The following sums include the named return, group and collection periods. The four sources days carry an every-student check with a teacher response before independent work.

| Day | Full path | Short path | Individual work and teacher check |
|---|---|---|---|
| 14 | 8 + 9 + 8 + 15 + 5 + 5 = 50 | 45 without Partners | Source repair or individual annotation for five minutes, then ten minutes of individual explanation. Every date checked at line 50. |
| 15 | 7 + 9 + 9 + 15 + 5 + 5 = 50 | 45 without Partners | Five minutes of differentiated work and ten minutes of writing. Every attribution checked at line 50. |
| 16 | 8 + 7 + 8 + 17 + 5 + 5 = 50 | 45 without Partners | Five minutes of repair or criterion selection and twelve minutes of individual ranking. Every effect checked at line 52. |
| 17 | 7 + 5 + 27 + 5 + 6 = 50 | 45 without Partners | Eight minutes of revision and nineteen minutes of argument work, including the targeted conference. Every attribution checked at line 45. |
| 18 | 4 + 46 = 50 | Full sitting retained | Check-day exceptions apply. The eight task allocations total 46 minutes. |
| 19 | 5 + 17 + 5 + 13 + 10 = 50 | 45 without extra comparison | Three minutes to select and read the individual branch, ten to correct it, then five readiness items at two minutes each. Every opening response scanned at line 36. |

- **One adult.** Fifteen concurrent pairs require two minutes for the two one-minute turns, leaving three minutes in each five-minute exchange. The teaching-day ticket sort is 30 × 16 seconds = 480 seconds, or eight minutes. The day 19 marking budget is 30 × 60 seconds + 30 × 36 seconds + 10 minutes = 58 minutes.
- **Reading load.** Checked expanded item text with `lesson.words()`, source-sheet text, slips, assigned response branches and the specified read-aloud exclusions. The six student-page counts are 66, 59, 51, 52, 405 and 157. The day 18 grid adds 38 words before read-aloud exclusions. No definite breach of the independent-reading cap was established. Individual portfolio drafts, feedback and handwritten registers vary in length.
- **Handoffs.** Checked the incoming day 13 judgment, readiness item 4 on days 14 and 16, exits through day 17, both returned assessment products, argument feedback and the five outgoing readiness repairs. The unit 2 plans receive the latter on days 20, 21, 22, 24 and 29. Those receiving day files have not yet been written, so their execution remains unverified.
- **Safety and access.** The pages prohibit reenactments, protect private archive choices and avoid personal disclosure. The day 15 warning precedes the food-destruction account. No factual contradiction was found in the schematic distances. Artwork quality and rendered appearance were outside this read.

### Exit and assessment evidence

The following checks distinguish the material used to teach the skill from answers available when the student responds.

| Item | Teaching evidence | Answer availability and judgment |
|---|---|---|
| X14a | `d014.md:40,62` | The three-span demonstration is different from the two- and four-span ticket. The map is filed at line 66. |
| X14b | `d014.md:46-50`; `sources-14.md:35,40` | Students learn the diplomatic link during the lesson. The reading is filed before the ticket, and the new paths supply no explanation of French interest. |
| X15 | `d015.md:40-56`; `sources-12.md:34-40` | The two held accounts appear together for the first time on the ticket. Neither supplies the inference connecting surrender to continuing harm. |
| X16a | `d015.md:60`; `d016.md:32-38` | Dating the address and separating commemoration from evidence prepare this choice. The courier and statue are new. |
| X16b | `d016.md:42-52,60-64` | The worked example traces a later effect. Students must identify missing evidence about a different person. |
| X17a | `d001.md:61`; `d011.md:45,55`; `d012.md:37-43`; `d017.md:51-55` | The new districts and continuing demand require a fresh qualification. The argument has been collected and sources are closed. |
| X17b | `d004.md:40-52`; `d013.md:49-57`; `d017.md:49` | The expert appraisal was practiced and revised. No completed appraisal is supplied on the ticket. |
| E1 | `d005.md:43-57`; `d006.md:43,55`; `d010.md:41-55` | Separate causes and comparative reasoning are taught. No completed five-force ranking is available during the sitting. |
| E2 | `d006.md:43-57`; `sources-6.md:18,29` | Rivalry, global setting and consequences are taught. Neither the booklet nor the grid supplies the consequences. |
| E3 | `d007.md:41-61`; `d008.md:41-57` | Both policy choices and limits on attributing a Native position are taught. The grid provides headings and the first policy name only. |
| E4 | `d007.md:61`; `d009.md:41-57`; `sources-9.md:14-32` | Organization, boycott, destruction and three distinct roles are taught. The task names the people but leaves their actions to the student. |
| E5 | `d011.md:41-59`; `d012.md:37-43` | The petition is withheld until Task 5. Its request supplies evidence for the student's inference about achievement. |
| E6 | `d014.md:40-58`; `d015.md:40-56`; `d016.md:42-64` | The four events appear in scrambled order. The maps and worked example are away. Students supply significance and contributions. |
| E7 | `d002.md:52-64`; `d013.md:41-57`; `d014.md:54-56` | The document identifies four circumstances. Students must infer purpose and explain a use and limit, which the gloss does not supply. |
| E8 | `d002.md:52-64`; `d003.md:42-64`; `d004.md:46-56`; `d013.md:49-55` | The saved question and raw details are authorized. `d017.md:49` hides checks and selection rationales. The judgment remains the student's. |
| E9 | `d002.md:60-66`; `d003.md:60` | The enduring question and recurrence are revised on day 17. No model question is supplied there. |
| E10 | `d002.md:52-66`; `sources-2.md:28-38` | The historians' actual positions are available for comparison. Their consequence for the student's question must be explained. |
| E11 | `d003.md:48-60,119-121` | Two supporting questions and their conceptual comparisons are practiced. The revision sheet supplies directions only. |
| E12 | `d003.md:54-60,123`; `d013.md:49-57`; `d014.md:56` | The original trail and later source judgment support revision. No completed new pair of questions is provided. |
| E13 | `d003.md:54,64`; `sources-3.md:41-44`; `d004.md:46-52` | The archive lists available kinds. Students justify contrasting uses themselves. |
| E14 | `d004.md:40-52`; `sources-4.md:19-23`; `d013.md:49` | The gallery's judgment is legitimate source material. The student's credibility decision for an intended use remains required. |
| P19-1 | `d010.md:41-55`; `d019.md:42` | The purchase vote is new. Its causal explanation is withheld. The missing chronology affects the preceding repair. |
| P19-2 | `d007.md:43-57`; `d012.md:37-43`; `d019.md:43` | The apprentice example is new. Distinguishing attendance from voting remains the student's inference. |
| P19-3 | `d003.md:42-44`; `d004.md:32-42`; `d019.md:44,105-109` | The auction records have a common origin. No independent inspection is suggested on the response page. |
| P19-4 | `d003.md:48-60`; `d013.md:55-57`; `d019.md:45,111` | The road and exemption record are new. The meeting sample needs the explicit reason identified above. |
| R1 | `s02.md:39-51`, prior `ss8-articles-convention` | Diagnostic of prior learning. No advance discussion of requisitions. |
| R2 | `s02.md:39-51`, prior `ss8-ratification-debate` | The voter's condition is concealed until the readiness check. |
| R3 | `s02.md:39-51`, prior `ss8-press-freedom` | The distinction between legal protection and truth is not supplied by the preceding correction. |
| R4 | `s02.md:39-52`, prior `ss8-courts-review` | No judicial-review example precedes the check. |
| R5 | `s02.md:39-52`, prior `ss5-first-presidents` | The names are deliberately scrambled. No presidential sequence appears in the response work. |

The readiness items diagnose earlier-grade knowledge. I checked their stated prerequisites and receiving plans, without conducting a separate review of the grade 5 and grade 8 courses.

### Outside sources checked

- The [National Park Service Saratoga history](https://www.nps.gov/articles/saratoga-the-tide-turns-on-the-frontier-teaching-with-historic-places.htm) supports the approximate 30-mile position and the diplomatic consequence. The [National Archives treaty record](https://www.archives.gov/milestone-documents/treaty-of-alliance-with-france) supports the February 1778 alliance.
- The [National Park Service southern campaign chronology](https://www.nps.gov/articles/000/southern-campaign-of-the-american-revolution-junior-ranger-program.htm), [Yorktown siege history](https://www.nps.gov/york/learn/historyculture/history-of-the-siege.htm) and [Valley Forge history](https://www.nps.gov/vafo/learn/historyculture/valley-forge-history-and-significance.htm) support Greene's sequence, the 800-yard first trench, the surrender account and the later Monmouth example.
- The [Oneida Indian Nation account](https://www.oneidaindiannation.org/the-oriskany-battle-of-oneida-hanyery-and-mohawk-joseph-brant), [Onondaga Nation timeline](https://www.onondaganation.org/history/timeline/), [Onondaga Nation treaty history](https://www.onondaganation.org/government/the-canandaigua-treaty-of-1794/), [Seneca Nation history](https://sni.org/culture/history/) and [Cornplanter's recorded address](https://www.binghamton.edu/programs/public-archaeology-facility/projects/chemung-battlefield/historical-perspectives.html) support the distinct commitments, destruction, continuing communities and later recollection.
- [The American Yawp](https://www.americanyawp.com/text/05-the-american-revolution/), the [National Park Service account of Black participants](https://www.nps.gov/common/uploads/teachers/lessonplans/African%20Americans%20in%20the%20Revolution.pdf) and [Framingham's Peter Salem biography](https://www.framinghamma.gov/3965/Peter-Salem) support the participant examples.
- The [Declaration transcription](https://www.archives.gov/founding-docs/declaration-transcript), [Wheatley poem](https://poets.org/poem/right-honourable-william-earl-dartmouth), [National Gallery appraisal](https://www.nga.gov/stories/articles/paul-revere-artist-american-revolution), [Pennsylvania constitution](https://avalon.law.yale.edu/18th_century/pa08.asp) and [Fairfield petition, page 2](https://www.fairfieldhistory.org/wp-content/uploads/2022/09/Petition_1779.pdf) support the relevant evidence and assessment excerpts.
- The National Archives records for the [Articles of Confederation](https://www.archives.gov/milestone-documents/articles-of-confederation), [Bill of Rights](https://www.archives.gov/founding-docs/bill-of-rights-transcript), [Marbury v. Madison](https://www.archives.gov/milestone-documents/marbury-v-madison) and [presidential terms](https://www.archives.gov/research/census/presidents) support the readiness keys.

**Memory and limits.** The illustrative reading and distribution rates are my estimates, untested in this classroom. The unit's anticipated misconceptions remain predictions from memory. I did not independently reopen every earlier-unit historical reference or conduct a separate blind key read. No historical FIRM rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:us-history-i:14": {"courses/us-history-i/u01-4/d014.md": "a96efdefed3f2bef"}, "day:us-history-i:15": {"courses/us-history-i/u01-4/d015.md": "2e93915e3aaa247b"}, "day:us-history-i:16": {"courses/us-history-i/u01-4/d016.md": "8c3155507da74cb5"}, "day:us-history-i:17": {"courses/us-history-i/u01-4/d017.md": "751c30b2d2cb122e"}, "day:us-history-i:18": {"courses/us-history-i/u01-4/d018.md": "70fa233694568fca"}, "day:us-history-i:19": {"courses/us-history-i/u01-4/d019.md": "e639c497734da2da"}} -->
