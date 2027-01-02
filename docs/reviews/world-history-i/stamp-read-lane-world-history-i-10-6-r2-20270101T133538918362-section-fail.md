STATUS: FAIL  
Line: section world-history-i 10.6

I read the complete section plan, all seven non-day pieces, the unit plan, the applicable course rules and ledger rows, and the earlier materials supporting the assessment. The public-history inquiry preserves student choice, independent evidence and private sharing. The section needs corrections before Claude’s final read. The principal problems are insufficient writing space for a scored reflection, response sheets that do not separate their independent tasks, and a missing course-wide timeline return.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `account.md:10-24` | FIRM | content | `s10-P153-4` explicitly directs students to use the reflection lines. Line 24 supplies four three-underscore blanks on one line for the route, learning, strength and weakness. The last three require explanations. `lesson.py:1276-1285,1314-1319` preserves those short blanks. The separate-paper direction on line 16 covers the account, not the reflection. This breaks lessons.txt 72 and the scored reflection requirement in `s10.md:148`. | Replace lines 22-24 with a separate, numbered reflection area. Give the revision and each explanatory response at least two full-width writing lines. Alternatively direct students explicitly to a separate numbered sheet for all four responses and change `s10-P153-4` accordingly. Keep the private audience choice separate from the collected reflection. |
| `repair-1.md:24`, `repair-2.md:18`, `repair-3.md:26`, `repair-4.md:18` | FIRM | content | `u10-6.md:249,256` requires the independent retry to remain hidden until students turn the sheet over. All four pieces merely introduce it with an ordinary second-level heading. The blank-piece renderer at `lesson.py:3725-3730` inserts no page break there. In particular, the short fourth sheet places the depot task immediately below its guided practice. Copying the generated sheet double-sided cannot reliably produce the specified separation. | Insert an explicit print page break before the independent heading in every variant. Keep all guided work on the front and the retry and year review on the back. Direct all written responses to notebooks or provide adequate writing space. Verify the two faces when printing is available. |
| `u10-6.md:235-257` | FIRM | lost | `scope-and-sequence.md:9` requires the parallel timeline begun on day 5 to receive an addition at every unit close. The section closes unit 10 without one. The earlier English and American timeline work on 138, 139 and planned 145 supplies material for this return. The eight-minute year review explicitly selects units 1 to 9 and never updates the timeline. | Within the final eight independent minutes on 155, give two minutes to add a dated unit 10 development to the appropriate lane and connect it to another lane. Keep six minutes for the earlier development, evidence and rival explanation. Name the retained timeline in field 5, day 155 and its materials. Do not open it during the assessment. |
| `u10-6.md:21-87` | SOFT | content | Field 3 repeats abbreviated versions of the assessment questions alongside the unit’s full versions and the actual CSV stems. Some abbreviated directions omit explicit demands, particularly the placement of the Articles in A4 and the two named settings in A2. `UNIT-PLAN.md:250-253` places the complete assessment in the unit plan. | Retain the item ownership, reservation and scoring notes. Refer to the exact CSV stems for printing and remove the competing abbreviated quotations. |
| `opener.md:14-18` | SOFT | safety | The opener gives general conduct protections but lacks the advance warning and pause option for execution, enslavement and coerced labor in the assessment sources. Day 155 supplies part of this protection after the assessment. | Add an advance content note before the assessment instructions, including permission to pause or write later, no expectation of speaking for a people, and immediate intervention after a slur. |
| `panels.md:10-38` | SOFT | content | The source attributions are identifiable, but the student-facing panels lack the individual rights lines specified for social studies primary-source pieces in `LESSON-DAY.md:441-444`. The blanket credit does not distinguish original summaries from public-domain quotations. | Add short rights lines for the summaries and the original constitutional quotations. Recount the final panel and prompt reading together, preserving the 450-word ceiling. |
| `u10-6.md:143-145`, `opener.md:16` | SOFT | one-adult | The plan specifies 45 seconds **per speaker**. The opener says 45 seconds each after naming three pairs, which can be read as 45 seconds per pair. The days use the correct calculation. | Write “Hear three pairs in succession, 45 seconds per speaker, 4½ minutes altogether.” |
| `u10-6.md:29-31`, `panels.md:12` | SOFT | content | The blank sequence consists of six very short blanks. The plan permits labeled notebook answers, but the actual A1 stem says to order events on S1. A student attempting to put complete event names on the printed blanks has insufficient room. | State on S1 that students may number the positions and write the corresponding events on their answer paper, or provide a sufficiently large sequence layout. |

**Counts:** 3 FIRM, 5 SOFT.

**Data fixes for the lead:**

- `items.csv`, `s10-P153-4`, if the separate-sheet solution is used, replace the stem with “On a separate sheet with your folder number, record how you shared the account, what a reader can learn, one strength and one remaining weakness. Attach the reflection to your account.” Retain the existing four look-fors.
- `items.csv`, `s10-P155-6`, add the timeline instruction before the existing inquiry retrieval. Add the dated entry and appropriate lane connection to its answer and look-fors. Preserve the development, evidence and competing explanation.
- `materials.csv`, add the retained parallel timeline for day 155, one per student, kept in the numbered folder and closed before the exit. Identify the same material in the day header.
- `errors.csv`, unit 10, letter L, change `if_many` to specify the first five minutes of Groups across all four groups on 155, as already required by `handbacks.csv` and the section plan. The present row says the writing group only.

**For the layer above:** None. The timing and content corrections can be made within the existing unit goals and allocations.

**For the layers below:** Carry the corrected reflection and response-sheet directions into the days. Restore the timeline return on 155. Resolve the K and I repair records and the private priority assignment described in the days report.

**Checked / not checked:**

- Read `lessons.txt` first, then the specified section, pieces, days, complete unit plan, course defaults, applicable frame and scope lines, engine and lesson rules, and relevant CSV records. Checked the bank, private records, feedback form, earlier source sheets and writing organizers.
- Both verbose `dayshape.py` reports completed. Neither named section 10.6 or its assigned days. Their reported faults belong to earlier sections.
- `lesson.py check` stopped with `FileNotFoundError` because the sandbox supplied no usable temporary directory. `frame.py check world-history-i` returned zero failures. Direct read-only calls to `check_piece` and `new_piece_gates` returned no findings for the seven pieces.
- Confirmed the source-panel count with `lesson.words()`. The panels contain 223 words and the 21 sitting prompts contain 168, totaling 391 before labels. The assessment allocation is 13 + 13 + 10 + 9 + 5 = 50 minutes. Its 21 prompts produce 20 points because A2e and A2f share one point. The three portfolio products add 6 + 6 + 5 = 17 points.
- Checked the public accounts against [Mount Vernon’s convention account](https://www.mountvernon.org/george-washington/constitutional-convention/convention-president), [the National Archives account](https://www.archives.gov/founding-docs/constitution/how-did-it-happen), [the Convention Journal in Farrand](https://staging.oll.libertyfund.org/titles/farrand-the-records-of-the-federal-convention-of-1787-vol-1/read) and [Yates’s May 25 notes](https://federaldeskbook.com/farrand/yates-1.html). The distinction between initial attendance and the ballot is supported. The linked Library of Congress volume did not open directly in the web tool.
- Checked the reserved evidence against the [English Bill of Rights](https://avalon.law.yale.edu/17th_century/england.asp), [Catherine’s Instruction](https://sourcebooks.web.fordham.edu/mod/18catherine.asp), [Hartley’s account of the commission](https://www.encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/legislative-commission-1767-1768), [Locke’s Second Treatise](https://www.gutenberg.org/files/7370/7370-h/7370-h.htm), [the Constitution](https://www.archives.gov/founding-docs/constitution-transcript) and [the Bill of Rights](https://www.archives.gov/founding-docs/bill-of-rights-transcript). The distinction between consultative participation and binding authority is supported. The commission’s exclusion of privately held serfs is corroborated by the [University of Oregon historical chronology](https://pages.uoregon.edu/kimball/sac.1682.1796.htm).
- The Mohegan biography remains recorded as `browser check` in `sources.csv`. The earlier teacher note correctly withholds the unverified leadership dispute. I did not independently recheck every background source or complete a separate sensitivity read.
- The assessment teaching and answer-exposure audit follows. References to days 145, 149 and 150 are to their available plans and pieces where completed day pages were absent.

| Scored question | Where taught | Where the answer was checked |
|---|---|---|
| A1, event order | `d138.md:44-46`, `d139.md:42` | S1 has an empty sequence. Earlier completed timelines are withdrawn. |
| A1b, two causes | `d138.md:40-44` | S1 gives neither the revenue dispute nor the other war cause. |
| A1c, transfer, change and continuity | `d139.md:42-44,56-64` | Neither the S1 clauses nor the stem supplies the historical explanation. |
| A1d, taxes | `d139.md:44,56` | S1 reserves different clauses. The grant answer is absent. |
| A1e, application | `d139.md:44-56`, `d141.md:42` | S1 supplies the rule for application. Students must supply and judge a possible action. |
| A2, Mandate | `d140.md:42-56` | S2 contains no Mandate answer. |
| A2b, Louis XIV | `d140.md:42,56`, `sources-140.md:24` | S2 does not supply Louis’s justification. |
| A2c, Peter and Catherine | `d141.md:44-58`, `sources-141.md:18-20` | S2 supplies fresh evidence about Catherine. The comparison and Peter’s earlier reforms must come from learning. |
| A2d, English limits | `d141.md:44-58`, `sources-141.md:22-30` | S1 supplies a later legal example, without the development from Magna Carta. |
| A2e, deliberation and participants | `d142.md:44-52`, `sources-142.md:16-30` | S2 supplies one exclusion. The two-system judgment remains independent. |
| A2f, accountability | `d141.md:54`, `d142.md:40-52` | S2 supplies Catherine’s argument, without Parliament’s contrasting leverage or the explanation of the difference. |
| A3, origins | `d143.md:44-60`, `sources-143.md:10` | S3 does not list the origins. |
| A3b, ideals | `d143.md:44-60`, `sources-143.md:10-14` | S3 does not list the four ideals. |
| A3c, thinkers | `sources-143.md:12-14`, `sources-144.md:10`, `d144.md:42,60` | S3 supplies majority reasoning only. The three challenges remain to be explained. |
| A3d, caption | `d143.md:44-60`, `d144.md:42-60` | S3 deliberately supplies the new caption and evidence. No revision is printed. |
| A3e, inclusion | `sources-144.md:14-18`, `d144.md:42-60` | The caption names the disputed claim. The selected writer’s evidence is absent. |
| A4, dated sequence | `u10-4.md:64` | S4 omits the dates. No completed chronology is supplied. |
| A4b, inheritance | `u10-4.md:64-66` | S4 does not identify the requested inheritance. |
| A4c, federal feature | `u10-4.md:64-66`, `sources-145.md:16-20` | S4 supplies constitutional evidence without an explanation of the distinctive feature. |
| A4d, provision | `u10-4.md:64-66`, `sources-145.md:16-20` | S4 supplies the unfamiliar wording and glosses. Students must interpret it. |
| A4e, exclusion | `u10-4.md:65-66`, `sources-145.md:22-24` | S4 supplies the historical count and qualifications. The political consequence still requires explanation. |
| W, Wb, Wc | `d146.md:50-60`, `d147.md:50-54`, `d148.md:49-53`, `u10-5.md:182-186`, `organizer.md:10-25` | Checked the organizer, feedback form, selected-source format and sealed submission instructions. The scoring samples are teacher material. |
| X | `u10-5.md:161-165,182-186`, `explanation.md:10-28` | The five summaries supply evidence. The explanation, evaluation and closing judgment must be composed by the student. |
| P | `d151.md:38-60`, `d152.md:40-62`, `d153.md:46-60` | Checked both bank options, account sheet, practice items and feedback form. No completed decision is supplied to students. The reflection-space fault stands. |

- Day 154 itself was outside the assigned day read and absent. I checked its plan, pieces and assessment rows without claiming a completed day-page read. Rendered print pages, classroom performance and actual marking speed remain untested. Anticipated errors are the plan’s memory-based predictions. No verdict rests on an unverified historical recollection.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-i:10.6": {"courses/world-history-i/u10-6/account.md": "b267df0998106f38", "courses/world-history-i/u10-6/opener.md": "e3d6b2bcdad7370b", "courses/world-history-i/u10-6/panels.md": "6e04d2a281d47b5a", "courses/world-history-i/u10-6/repair-1.md": "324c0c38f64ff1bf", "courses/world-history-i/u10-6/repair-2.md": "8f02bf7b7488f5a1", "courses/world-history-i/u10-6/repair-3.md": "c6568585a16210d9", "courses/world-history-i/u10-6/repair-4.md": "d7a00782870711ec", "docs/courses/world-history-i/u10-6.md": "ae441171f1b3dad3"}} -->
