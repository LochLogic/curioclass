STATUS: FAIL
Line: days us-history-i 14-19

I read all six days in order, the complete section and unit plans, all nine supporting pieces, the applicable course rules and data, and the earlier teaching and later hand-offs relevant to these checks. The lessons have substantial source work and generally sound teaching sequences. They are not ready for Claude's final read. Two checks supply the chronological order being tested, the campaign locator contains a geographic error, and several promised repairs need correction. The mechanical checks found no failure on these six days.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d018.md:96, items.csv:144 | FIRM | key | `s01-E6` asks students to order Lexington and Concord, Saratoga, Valley Forge and Yorktown. The stem prints them in precisely the correct order. The first scored component is order. This breaks AGENTS.md:110-115 even though students must independently explain the other components. | Supply the events in mixed order, retaining every explanation and contribution requirement. Change the stem as specified below. |
| d019.md:57-59, response.md:55, items.csv:118 | FIRM | key | `s02-R5` asks for presidential order while supplying Washington, Adams and Jefferson in that order. A student can copy this component without recalling it. The same problem originates in s02.md:47. | Print Jefferson, Washington and Adams in the question. Keep the current key and governing-problem requirement. |
| d014.md:40-46, sources-14.md:16-24 | FIRM | content | The north-up locator places Albany south of Concord and Lexington. Its stated purpose is relative position. Albany is about 42.67° N, Concord 42.46° N and Lexington 42.45° N. This is a factual map error under the picture rule. See the Census Bureau's [New York coordinates](https://tigerweb.geo.census.gov/tigerwebmain/Files/bas25/tigerweb_bas25_cousub_2023_acs23_ny.html) and [Massachusetts coordinates](https://tigerweb.geo.census.gov/tigerwebmain/Files/acs26/tigerweb_acs26_cousub_2025_acs25_ma.html). | Move Albany above the Concord and Lexington line, keeping it below Saratoga and west of both Massachusetts towns. Preserve the separate 30-mile inset. |
| d014.md:32,54 | FIRM | handoff | d013.md:98-100 promises a three-minute redo using the merchant's five circumstances and a two-minute question from the conflicting crate counts followed by revision. `handbacks.csv:65` explicitly requires the five circumstances and mismatch. Day 14 underlines the cue but directs the repair group only to the intended reader and a gap in the commented judgment. Its eligibility also omits students who gave an incomplete use without trusting a heading. | In the existing five minutes include everyone missing either link. Spend three minutes marking maker, date, place, audience and purpose on X13 and qualifying its use. Spend two minutes questioning the conflicting counts and revising from the judgment comment. Keep the winter annotation for everyone else. |
| d015.md:36,70 | FIRM | handoff | The makeup procedure postpones X14 until independent work, yet the opening explicitly reads aloud the sentence explaining why Saratoga mattered to France. This supplies the answer to X14(b) before the makeup. Silent reading at another table does not withhold an audible answer. Section plan line 82 requires the original minutes before showing repairs. | Give outstanding X14 slips during the five-minute opening repair. Run the repair silently on private returned copies, with the teacher pointing to the relevant evidence. Collect makeups before discussing French interest aloud. The existing two-minute retrieval and five-minute repair still total seven minutes. |
| d016.md:56 | FIRM | handoff | `handbacks.csv:67` requires a many-miss repair of the military result linked to continuing harm in the other record. The day only repairs the sovereignty misconception. A student who identifies the surrender but cannot explain the continuing food loss has no specified repair for that named requirement. | In the existing five minutes, use two minutes to identify the surrender parties, two to connect destroyed food and orchards to continuing family needs, and one to correct the conclusion while preserving sovereignty. Include students missing either part of X15. |
| d019.md:14,32,40-47 | FIRM | handoff | d017.md:92 and d018.md:32 defer X17 error M to day 19. The receiving page assigns groups from assessment gaps alone, then sends students with no assessment gap to Questions. A student whose only gap was X17's quotation-count error misses the promised Sources repair. The Sources directions also require the day 17 ticket, which `materials.csv:84` ends on day 18 and today's materials omit. | Carry the X17 flag into grouping, including students with an otherwise complete assessment. Put the returned ticket in day 19 folders. Have affected students trace repeated quotations to their maker and explain why another quotation from that maker is not independent support. Preserve the separate assigned correction. |
| d018.md:94, items.csv:162 | SOFT | content | Task 5 asks for the Declaration's case through four principles. The key separately scores reasons for separation, which s01.md:88 asks for explicitly. The shorter stem makes that expectation less clear. | Explicitly ask for the conclusion and reasons for separation before connecting the four principles and testing the petition. |
| d018.md:40 | SOFT | timing | Task 8 has three minutes for distributing individually matched registers, reading six notices, selecting two records, applying five checks and collecting everything. At two seconds per packet, distribution takes 60 seconds. The 54 notice words take about 22 seconds at 150 words per minute. That leaves 98 seconds before collection. Linked phrases may fit, but the margin is very small. | Put each covered packet in its student's folder before the sitting and keep it closed until Task 8. Read the six notices during the four-minute setup. Preserve the full three-minute response window and the concealed register. |
| d019.md:13,32 | SOFT | other | The header names day 9 while the lesson and section plan line 195 name day 8. Both days actually address the distinction, so the retrieval itself survives. | Change `look_back` to `day 8, a restriction or a revenue measure`. |
| d019.md:55, key.md:85-89, items.csv:139 | SOFT | key | The Questions branch explicitly requests a reason. The meeting sample gives a worthwhile inquiry but leaves its reason implicit. The sample does not demonstrate both demands. | Add a sentence explaining that exemptions could change access even when historians agree on the opening date. Update the answer and meeting sample together. |

**Counts: 7 FIRM, 4 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 14 | 2 | 0 |
| 15 | 1 | 0 |
| 16 | 1 | 0 |
| 17 | 0 | 0 |
| 18 | 1 | 2 |
| 19 | 2 | 2 |

### Data fixes for the lead

In `data/plans/us-history-i/items.csv`, preserve the item IDs, codes, component scores and existing correct chronology.

- `s01-E6`, `stem` → `Order Yorktown, Valley Forge, Lexington and Concord, and Saratoga. Describe each event’s significance. Connect Washington and Greene to the war and identify one other participant’s contribution.`
- `s02-R5`, `stem` → `Put Jefferson, Washington and Adams in presidential order. Name one problem the new government had to solve after independence.`
- `s01-E5`, `stem` → `Explain the Declaration’s conclusion and reasons for independence. Show how equality, liberty, natural rights and the rule of law connect. Use the Fairfield petition to test whether a declared principle became an achieved right.`
- `s01-P19-4`, `answer` and the meeting portion of `samples` → `How did the exemptions change who could afford to travel? Exemptions could change access even if historians agree about when the road opened.` Keep the existing miss.

In `data/plans/us-history-i/materials.csv`, change the `day 17 ticket` row's `used_days` to `17 18 19`. Add to its note that the returned ticket stays in the individual folder for the day 19 Sources repair.

The existing X13, X15 and X17 handback requirements should stand. Restore their implementation on the days.

### For the layer above

- **s01.md:89.** Mix the four milestones in the Task 6 prompt as specified above. Retain the existing chronological answer and all three components. The [National Park Service chronology](https://www.nps.gov/inde/learn/historyculture/resources-americanrevolutionoverview.htm) and [Valley Forge history](https://www.nps.gov/vafo/learn/historyculture/valley-forge-history-and-significance.htm) confirm the order currently printed.
- **s02.md:47.** Mix the presidential names in readiness item 5. The [National Archives presidential record](https://www.archives.gov/research/census/presidents) confirms that the current stem supplies the answer.
- **u01-4.md:198.** Include the deferred X17 error M when assigning Sources, before routing students without assessment gaps to Questions. The day 17 and 18 pages expressly promise this repair.
- **sources-14.md:16-24.** Correct the locator as described in the day 14 finding. This is a held supporting piece and needs coordinated correction.

### Checked / not checked

- **Mechanical checks.** Both requested `dayshape.py report` commands ran. Neither named section 1.4 or days 14 through 19. Other sections produced findings. `frame.py check us-history-i` returned zero failures.
- **Sandbox limitation.** The original filtered `lesson.py check` stopped because no writable temporary directory was available. With browser printing disabled, all six day files reported zero failures. The scoped `lesson_course.py us-history-i 14 19` also returned zero failures across the six days and nine pieces. The repository-wide rerun had not finished when reported. Printed pagination and physical slip fit remain unverified.
- **Engines and minutes.** The sources days have actual retrieval, whole-class marks with teacher decisions, independent source work, optional partner checks and individual exits. The respective totals are `8+9+8+15+5+5`, `7+9+9+15+5+5`, `8+7+8+17+5+5` and `7+5+27+5+6`, each 50 minutes. Removing Partners leaves 45. The independent blocks meet the 13-minute floor. The check uses `4+46`. Respond uses `5+17+5+13+10`, with the optional five-minute comparison removable. Fifteen simultaneous pairs use two minutes for the two turns. Thirty slips at 16 seconds take eight minutes.
- **Reading and marking.** Used `lesson.words()` on student pages, additional sheets and expanded prompts. Checked the stated read-aloud exclusions. No demonstrated mandatory independent reading over 450 words. Day 18's 37 component marks in three minutes per student deserve classroom testing. The marking totals otherwise reconcile, including the three evenings of argument feedback.
- **Safety and access.** Checked the treatment of enslavement, political exclusion, destruction of towns and food, continuing Native governments, private choices, passing in discussion and alternatives to handwriting. No additional safety finding.
- **Receiving days.** Unit 2's section plans schedule argument and correction returns on day 20 and readiness follow-up on days 20, 21, 22, 24 and 29. Those receiving day pages are unwritten, so their actual execution could not be checked.

#### Exit and assessment evidence

| Item | Where the required work was taught | Where I checked for a supplied answer |
|---|---|---|
| X14(a) | d014.md:40,60, scale transfer | sources-14.md:26-32 and ticket. Practice uses one interval sequence. The two held paths are new. |
| X14(b) | d014.md:46-50, sources-14.md:35-42 | Reading filed at d014.md:64. Ordinary sitting passes. The day 15 makeup exposes the answer. |
| X15 | d015.md:40-56, d012.md:47-59 | sources-15.md:18-50, sources-12.md:34-40 and ticket. The August losses and surrender notice are held. |
| X16(a) | d015.md:60, d016.md:32-38 | sources-16.md:10-28. No courier register or statue in practice. |
| X16(b) | d016.md:42-62 | Worked example, campaign accounts and ranking. The question requires a new proposed test of influence. |
| X17(a) | d011.md:41-59, d012.md:41-59, d017.md:51-55 | sources-17.md:26-28 and the four argument sources. The new seats and continuing demand are withheld. |
| X17(b) | d004.md:40-54, d013.md:41-57, d017.md:49 | sources-4.md:19-23, revised appraisal and argument. The appraisal is previously taught. Its application to the new claim is independent. |
| E1 | d005.md:43-61, d006.md:33-45, d010.md:41-55 | Cause accounts and chain withdrawn before the sitting. No complete combined rank supplied. |
| E2 | d006.md:33-51, sources-6.md:18-34 | Booklet, grid and later insert. No supplied global explanation or named nation's result. |
| E3 | d007.md:41-61, d008.md:41-59 | grid.md:8-28 and booklet. The policy names and column labels leave the judgments open. |
| E4 | d007.md:61, d009.md:41-53 | sources-9.md:14-32 and assessment booklet. The earlier cards are unavailable at the sitting. |
| E5 | d011.md:41-59, d012.md:37-59 | petition.md:10-18 and Tasks 5, 7 and 8. The document supplies evidence. Students must infer achievement. |
| E6 | d014.md:40-56, d015.md:40-56, d016.md:42-52 | Booklet stem supplies chronological order. Effects and contributions remain independent. |
| E7 | d002.md:52-60, d013.md:41-57 | Petition heading, excerpts, glosses and earlier Task 5. The use and limitation require independent reasoning. |
| E8 | d002.md:52-60, d003.md:34-44, d004.md:36-56, d013.md:51-57 | sources-4.md:36-50, d017.md:49 and d018.md:40. The permitted packet conceals checks and selection rationales. |
| E9 | d002.md:54-66, d013.md:49 | sources-17.md:12-14 and returned drafts. The student's own revised question and recurrence explanation are scored. |
| E10 | d002.md:48-66 | sources-2.md:19-38 and sources-17.md:16. The historians' passages supply evidence for the comparison. |
| E11 | d003.md:48-60 | sources-3.md:26-40 and sources-17.md:18. No completed comparison for the student's questions. |
| E12 | d003.md:48-60, d013.md:49-57 | Question trail, source judgment and sources-17.md:20. Revision is explicitly permitted. |
| E13 | d003.md:54-60, d004.md:46-56 | Archive choices, prior source plan and sources-17.md:22. No supplied justification for the student's question. |
| E14 | d004.md:40-54, d013.md:49-57 | Expert appraisal and sources-17.md:24. The student must justify credibility for a chosen use. |
| P19-1 | d010.md:41-55, d019.md:42 | Returned chronology and response.md:14. No completed explanation of the new suspension vote. |
| P19-2 | d001.md:41-55, d012.md:37-43, d019.md:43 | Returned demand and response.md:16. Distinguishing attendance from voting is the requested interpretation. |
| P19-3 | d003.md:34-44, d004.md:32-36, d019.md:44 | Returned source work and response.md:18. No independent inspection supplied. |
| P19-4 | d003.md:48-60, d013.md:55-57, d019.md:45 | Returned inquiry and response.md:20. The toll evidence is new. The sample needs its reason. |
| R1 | Grade 8 progression `ss8-articles-convention`, social-studies.csv:187 | Concealed reverse and group directions. No answer supplied. |
| R2 | Grade 8 `ss8-ratification-debate`, line 188 | Concealed reverse and returned work. No answer supplied. |
| R3 | Grade 8 `ss8-press-freedom` and `ss8-news-literacy`, lines 206-207 | Concealed reverse and source repair. The legal protection distinction remains unprompted. |
| R4 | Grade 8 `ss8-courts-review`, line 191 | Concealed reverse and group directions. No judicial-review definition supplied. |
| R5 | Grade 5 `ss5-first-presidents`, line 111 | Concealed reverse supplies the presidential order. The governing problem remains independent. |

#### Outside source checks

- The [Saratoga account](https://www.nps.gov/articles/saratoga-the-tide-turns-on-the-frontier-teaching-with-historic-places.htm) supports the approximate 30-mile position north of Albany and the diplomatic significance. The [French alliance record](https://www.archives.gov/milestone-documents/treaty-of-alliance-with-france) confirms February 1778.
- The [Southern Campaign chronology](https://www.nps.gov/articles/000/southern-campaign-of-the-american-revolution-junior-ranger-program.htm), [Yorktown siege history](https://www.nps.gov/york/learn/historyculture/history-of-the-siege.htm) and [Valley Forge history](https://www.nps.gov/vafo/learn/historyculture/valley-forge-history-and-significance.htm) support Greene's campaign, the 800-yard first trench, the surrender procession and the later display of training at Monmouth.
- The [Oneida Indian Nation account](https://www.oneidaindiannation.com/the-oriskany-battle-of-oneida-hanyery-and-mohawk-joseph-brant), [Onondaga timeline](https://www.onondaganation.org/history/timeline/), [Onondaga treaty history](https://www.onondaganation.org/government/the-canandaigua-treaty-of-1794/), [Seneca Nation history](https://sni.org/culture/history/) and [Cornplanter's recorded address](https://www.binghamton.edu/programs/public-archaeology-facility/projects/chemung-battlefield/historical-perspectives.html) support the differing commitments, destruction, recollection and community continuity.
- [The American Yawp](https://www.americanyawp.com/text/05-the-american-revolution/) and the [National Park Service account of Black military service](https://www.nps.gov/common/uploads/teachers/lessonplans/African%20Americans%20in%20the%20Revolution.pdf) support the participant material.
- Checked the [Declaration](https://www.archives.gov/founding-docs/declaration-transcript), [Wheatley's poem](https://poets.org/poem/right-honourable-william-earl-dartmouth), [Revere appraisal](https://www.nga.gov/stories/articles/paul-revere-artist-american-revolution) and [Fairfield petition](https://www.fairfieldhistory.org/wp-content/uploads/2022/09/Petition_1779.pdf). The petition's date and two excerpts match the supplied document.
- Checked the readiness background against the [Articles of Confederation](https://www.archives.gov/milestone-documents/articles-of-confederation), [Bill of Rights](https://www.archives.gov/founding-docs/bill-of-rights-transcript), [Marbury historical introduction](https://www.archives.gov/milestone-documents/marbury-v-madison) and presidential record linked above.

The timing estimates are my judgments, untested with students. No historical finding rests solely on memory. Earlier teaching was checked against the repository pages and progression rows. I did not independently reopen every historical reference used in the preceding sections.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:us-history-i:14": {"courses/us-history-i/u01-4/d014.md": "cbe61947790c6369"}, "day:us-history-i:15": {"courses/us-history-i/u01-4/d015.md": "4cde095e3d9a5a40"}, "day:us-history-i:16": {"courses/us-history-i/u01-4/d016.md": "e63e2c06f8c16af2"}, "day:us-history-i:17": {"courses/us-history-i/u01-4/d017.md": "751c30b2d2cb122e"}, "day:us-history-i:18": {"courses/us-history-i/u01-4/d018.md": "364783319e011b25"}, "day:us-history-i:19": {"courses/us-history-i/u01-4/d019.md": "b07dc3508bed4d50"}} -->
