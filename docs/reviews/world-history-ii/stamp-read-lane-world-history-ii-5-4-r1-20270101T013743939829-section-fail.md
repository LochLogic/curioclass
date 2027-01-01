STATUS: FAIL
Line: section world-history-ii 5.4

## Reader: clock (its own verdict: fail)

I read `u05-4.md`, all 16 non-day pieces, the unit plan, the applicable course and lesson rules, and the relevant data rows. I traced the work of one teacher and 30 students through the full and shortened schedules. The regular day totals are correct. The section needs revisions to protect independent minutes on shortened days, retain required assessment and response time, provide sustained work during repairs, and make the E69 evidence fit its assigned paper.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u05-4.md:115,153,163-164,176,186-187,199,208-209` | FIRM | timing | The small-group route converts Partners to independent work when fewer than 13 solo minutes remain. Partners is also the first cut on all three days. At 45 minutes, following both instructions leaves days 68 and 69 with 13 − 5 = 8 solo minutes and day 70 with 16 − 5 = 11. The required floor is 13. | Put the shortened route explicitly in each plan block. On days 68 and 69 use the first five Teach minutes for the smaller group, and on day 70 use the first five Together minutes. Give everyone else the named comparison at their seats. Retain all 13, 13 and 16 independent minutes respectively. The day pages already describe this adjustment. |
| `u05-4.md:221,226-231,241,249-250` | FIRM | timing | The proposed cuts remove required time. Day 71 uses 5 + 8 + 10 + 11 + 11 = 45 minutes before collection. Dropping Share leaves zero seconds for collecting 60 sheets. Even collecting 30 paired sets at two seconds each takes another minute. Day 72 drops five of the 15 repair minutes required by `s05.md:177`, leaving 10. `scope-and-sequence.md:188` explicitly keeps assessment and respond days whole. | Preserve 50 minutes for both days on the shortened timetable. Identify the protected five-minute provision in the schedule. On day 71 let a late class omit only the reflection while retaining collection. On day 72 retain the second comparison and all 15 repair minutes. |
| `u05-4.md:163,186,251` | FIRM | one-adult | The five-minute group slots leave too little work for the other students. On 68 the Republican account is 20 words. Even allowing 30 seconds to read, 60 to locate the decision and 60 to trace the aid leaves 300 − 150 = 150 seconds. On 69 locating the labeled crossing, recording its coordinates and repeating the coast comparison similarly occupy about 150 seconds, leaving 150. On 72 marking one detail alone cannot occupy 300 seconds. The opener requires the remaining students to continue meaningful work. | On 68 require a written chain connecting the Republic’s decision, both sources of help and a limit of the account. On 69 require the coordinate entry, a written comparison of the two map scales and an explanation of what each view can establish. On 72 incorporate the day page’s two competing explanations and have students identify the detail that distinguishes them. Give these directions on the existing student pages. |
| `e69.md:8-22`, `u05-4.md:33,188` | FIRM | other | E69 cannot fit the specified half-slip reverse at the stated type size. The SVG alone is 330 CSS pixels high. At the standard 7.3-inch content width, the five text paragraphs require at least nine lines using the specified Georgia 12-point type. The minimum is 330 + 9 × 18.56 + 25.98 for the heading + 4 × 5.12 for paragraph spacing = 543.5 pixels, before the footer. A physical half-letter sheet is 528 pixels high, and the generated half-slip area is only 456 pixels (`scripts/lesson.py:1116,2321`). Students need both the map and the diary notes during the eight-minute exit. | Give E69 a full-sheet duplex exit with its question and writing space on the other face. Alternatively, redesign the evidence panel to fit the actual half-slip dimensions at 12 points, preserving legible coastlines, both accounts and all five labels. Update the copy, cutting and distribution directions accordingly. Verify the resulting print dimensions before release. |

Counts: 4 FIRM, 0 SOFT.

Data fixes for the lead:

- `materials.csv`, `E69` row 191 and `Half slips` row 212. If using the full-sheet solution, specify the full duplex sheet in the E69 row and remove 69 from the half-slip row’s `used_days`.
- `materials.csv`, `Numbered notebooks` row 214. Add `68 69 70 72` to `used_days`.
- `materials.csv`, `Timeline and folder` row 210. Add `72` to `used_days` and specify the numbered folder and pencil used for returned assessment work.
- `materials.csv`, `Coverable board and writing implement` row 213. Add `68 69 70 72` to `used_days` if the board-covering directions remain.

For the layer above:

- `scope-and-sequence.md:186-189` needs an explicit provision for the protected 50-minute assessment and response days on a 45-minute timetable.
- The approximately 154-day route folds day 67 into day 66. The present day 66 already uses 50 minutes, or 45 after dropping Partners. The protected day 67 freight work alone requires 4 + 2 + 2 = 8 minutes under `s05.md:105`, before the argument, feedback collection and E67. Even using the five minutes freed on day 66 leaves a three-minute deficit on the freight work alone. Retain day 67 separately until a timed combined route preserves the products needed on days 68, 70 and 71.

For the layers below:

- Days 68 to 70 need corrected scan and retry budgets.
- Day 68 needs explicit distribution and collection time in its opening.
- Day 72 needs a feasible opening and second-comparison schedule.
- Carry the section’s independent-work and E69 paper fixes into the corresponding day pages.

Checked / not checked:

- Checked full and shortened classroom schedules, repair branches, individual and simultaneous work, paper routes, preparation and marking allowances.
- Checked the 13-minute independent floor using `python -B -X utf8 scripts/dayshape.py shape --course world-history-ii`.
- Checked day 71 at the section-plan and supplied-piece level. No day 71 lesson file exists in this section.
- E69 dimensions were calculated from its markup, the lesson stylesheet and local font measurements. No rendered print test was performed.
- No once-a-week teaching path is specified. The course meets five days per week.
- Mechanical gates, historical-source verification, question quality and instructional handoffs were outside this reader’s assigned scope. No outside sources or memory-derived findings were used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the full section plan, all 16 non-day pieces, the unit plan, the relevant course rules and ledger rows, and the earlier teaching needed to check the questions. The section needs correction before its final read. The assessment key contains two chronology errors, several abbreviated questions omit scored requirements, and two historical explanations require information students have not received. The final response-day question also draws a conclusion at a broader geographic scale than its evidence permits.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `key-71.md:14`, `items.csv:446` | FIRM | content | 1. Item 1a dates Nicholas II's abdication to February 1917. `u05-1/sources-59.md:22,26` explicitly teaches March 2 under the Russian calendar. The February Revolution and the abdication date are different things. The [cited historical chronology](https://novaonline.nvcc.edu/eli/evans/HIS242/Remarks/1917CTE.html) confirms March 2/15. A student who remembers the taught date contradicts the key. | Replace “his February 1917 abdication” with “his abdication on March 2, 1917, during the February Revolution.” Accept March 15 when the student uses the Western calendar consistently. |
| `key-71.md:32`, `items.csv:455` | FIRM | content | 2. Item 4 says Italy invaded Ethiopia “despite limited sanctions.” The invasion began in October. The sanctions took effect on November 18. The key reverses the order of the aggression and the response that students must distinguish. See [Ristuccia, pp. 5 to 6](https://www.nuffield.ox.ac.uk/economics/history/paper14/14paper.pdf#page=5), source U5S61, and `sources-68.md:14`. | Replace that sentence with “Italy invaded Ethiopia in 1935. Subsequent sanctions omitted oil and failed to stop the conquest.” |
| `u05-4.md:51,57,63,71,79`, `fields-71.md:20-22,36-38,48-50,64-66`, `items.csv:447,450,454,458` | FIRM | key | 3. The compact assessment loses requirements that remain scored. Item 1b gives five empty entries without naming the five developments. Item 2b allows a price comparison alone although American unemployment is required. Item 3b asks only for three dated profiles, although `s05.md:76,190` scores repression and a persecuted group for each leader. Item 4c omits the witness limit required by `s05.md:64` and the key. The cells have no feature labels to recover those directions. Reading expanded directions “as needed” leaves the printed route incomplete. | Restore the four prompts specified below in both the compact copy and the ledger. Interleave them with their response fields. Preserve all component marks. |
| `u05-4.md:75,92,161`, `sources-68.md:12-14`, `packet-71.md:34-40`, `key-71.md:34` | FIRM | ladder | 4. Item 4a requires Ethiopia's League membership under `s05.md:78`. Neither the teaching account nor the extracts students receive establish that membership. Asking the League for assistance does not establish membership by itself. The [League membership register](https://treaties.un.org/Pages/DB.aspx?path=DB%2FLoNOnline%2FpageIntro_en.xml) records Ethiopia's admission in 1923. | Add “Ethiopia had joined the League in 1923” to the day 68 historical account and teach it with collective security. Keep the appeal extracts and the inference about the unmet promise reserved. |
| `u05-4.md:95,207`, `sources-70.md:18,26`, `key-71.md:40` | FIRM | ladder | 5. Item 4d scores the breach of Munich assurances and Britain's fulfillment of its commitment to Poland. The account supplies the concession, occupation and declaration dates. It never identifies the assurance or the British undertaking. A reader cannot establish either obligation from those dates. The [German expansion history](https://encyclopedia.ushmm.org/content/en/article/german-prewar-expansion) and [German-Soviet Pact history](https://encyclopedia.ushmm.org/content/en/article/german-soviet-pact), U5S70 and U5S41, establish them. | Teach that Hitler pledged peace in exchange for the Munich concession. In the later record add Britain's March 1939 commitment to defend Poland and explain its significance. Have students connect the pact's effect on Germany's risk to the invasion and distinguish the British commitment from the American position. |
| `u05-4.md:107-111`, `e72.md:12`, `key-72.md:12`, `items.csv:441` | FIRM | key | 6. E72 treats layoffs at one southern depot as disproving recovery in every district. Employment could have increased elsewhere in the southern district. The key also accepts any supported correction, although `s05.md:103` requires an economic mechanism or dated decision. A student can earn credit merely by contrasting the depots. | Give district-wide outcomes and a borrowing mechanism. Use “A town report credits cheaper loans with raising employment in every district. After rates fell, a northern firm borrowed to reopen. Total employment rose in the north district and fell in the south district.” Ask how cheaper credit could help and how far the figures support the report. Require the borrowing link, the contrary district result and a limit on causal certainty. |
| `e69.md:20-22`, `sources.csv:297-298` | SOFT | other | 7. The diary notes cite the pagination of copies still marked for browser checking. The checked alternate edition supports both summaries, but its pagination differs. The current references make the selections harder to locate. | Cite the checked [university edition, PDF page 18](https://edspace.american.edu/justinjacobs/wp-content/uploads/sites/986/2023/08/Excerpts-from-the-Diaries-of-Minnie-Vautrin-and-Tsen-Shui-fang.pdf#page=18) for Tsen and [PDF page 11](https://edspace.american.edu/justinjacobs/wp-content/uploads/sites/986/2023/08/Excerpts-from-the-Diaries-of-Minnie-Vautrin-and-Tsen-Shui-fang.pdf#page=11) for Vautrin. Keep the original pagination in the ledger notes. |

**Counts: 6 FIRM, 1 SOFT.**

**Data fixes for the lead**

In `data/plans/world-history-ii/items.csv`, synchronize `answer`, `steps` and the positive `samples` entry wherever a key changes.

- `s05-E1a` and `s05-E4` need the chronology corrections in findings 1 and 2.
- `s05-E1b.stem` should read “Date trade, union, art, Lenin's death and Stalin's rise. Explain change, continuity and memorial authority.”
- `s05-E2b.stem` should read “Contrast P1 jobs and prices with 1923 Germany. Distinguish inflation from deposit loss.”
- `s05-E3b.stem` should read “Rebut economic inevitability. Date each rise. Give conditions, enabling choice, repression, persecuted group and harm.”
- `s05-E4c.stem` should read “Explain dated Asian control, civilian harm, corroboration, witness limits and responses.”
- `s05-X72.stem` should read “Use E72. How could cheaper loans have helped? Correct the report's claim using the district evidence. Why is your correction stronger?” Update the answer, required steps, sample and practice description to match finding 6.
- Add the League membership register to `sources.csv` for day 68. Expand the teaching selections in U5S70 and U5S41 to identify the Munich assurance and British commitment. Update the E72 invented-case description in `ledger.csv`.

**For the layer above**

- `s05.md:128` says the day 69 exit locates four events. Its settled assessment direction at line 100 specifies five, as do the actual event tabs. Change “four events” to “five events.”
- `s05.md:100` attributes both danger and shelter-seeking to both witnesses. The reserved Tsen sentence establishes removal and return. Vautrin supplies the arrivals at the refuge. Change the sample to distinguish those observations and retain their shared evidence of danger. The [two diary selections](https://edspace.american.edu/justinjacobs/wp-content/uploads/sites/986/2023/08/Excerpts-from-the-Diaries-of-Minnie-Vautrin-and-Tsen-Shui-fang.pdf) support that narrower wording.

**For the layers below**

The daily question faults are listed in the days report. The day 68 and 70 teaching additions and the E72 redesign above also need to reach their corresponding day pages. They are counted here once.

**Checked / not checked**

- Checked the section's assessment questions, supplied evidence, response fields, keys, error rows, retained freight comparison and the earlier instruction supporting the assessment.
- Checked the historical claims against the cited ledger selections, including [Bernanke's 2004 lecture](https://www.federalreserve.gov/boarddocs/speeches/2004/200403022/default.htm), [2013 lecture](https://www.federalreserve.gov/newsevents/speech/bernanke20130325a.htm) and [Selassie's appeal](https://en.wikisource.org/wiki/Appeal_to_The_League_of_Nations).
- The [Rankin and Weise PDF](https://dc.etsu.edu/cgi/viewcontent.cgi?article=1012&context=etsu-oer) did not open in this read. The [naval conference account](https://history.state.gov/milestones/1921-1936/naval-conference) and [Kellogg-Briand Pact account](https://history.state.gov/milestones/1921-1936/kellogg) independently support the P3 claims. Exact textbook pagination remains unverified.
- Read the SVG code and response-field definitions. No visual-quality judgment or rendered-page check. No mechanical gates, timing review or hand-off review under the narrowed assignment. Day 71's assessment pieces were read, not a day 71 lesson page.
- No finding relies on historical recall alone. The proposed invented records are original review examples. The existing P5 reproduction hold remains unresolved.

**Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)**


## Reader: promises (its own verdict: fail)

I read the complete section plan, all 15 non-day pieces, the unit plan, the applicable course rules and the relevant ledger rows. I traced the promises through the four assigned days and the adjoining sections. The freight comparison and the assessment scoring record have a coherent route. The section is not ready for final reading because two returns depend on time outside the scheduled lessons, the assessment materials lose specified directions, and several promised supports do not reach the teacher or student.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u05-4.md:210,252`; `handbacks.csv:100,102` | FIRM | handoff | E70 and E72 depend entirely on supervised support before days 71 and 73. Both ledger rows allocate zero class minutes. `lessons.txt:107` requires the retry inside a named part of the next day. Each route needs 3 + 2 = 5 minutes, or 6 + 4 = 10 minutes for many. Day 71 already allocates 5 + 8 + 10 + 11 + 11 + 5 = 50 minutes. `u06-1.md:19,63` explicitly receives no outstanding paper. | Establish actual scheduled return and retry blocks before the assessment and inside the opening of day 73. Resolve the assessment allocation with the lead first. Update the sending instructions, receiving plans, half-slip instructions and both handback rows together. Preserve separate branches for the different errors. |
| `u05-4.md:115,135,219,248–251`; `opener.md:10–14` | FIRM | handoff | The plan promises parallel written contrasts, the corresponding earlier-section examples for other zeros, and a second application. The assessment marking instructions never direct the teacher to prepare those contrasts. `items.csv:544` explicitly asks students to choose between **two explanations in their cue**. The group rows on `d072.md:108–111` provide operations, without those explanations. The earlier sections' examples are absent from the opener and the day 72 materials. | Supply a teacher repair bank keyed to the component and error mappings in `s05.md:182–195`, including the earlier-section pairs. During the four marking blocks, direct the teacher to write the assigned contrast, a fresh recheck and any secondary cue on each numbered return. Name the bank in the opener and day 72 materials. Give omissions the relevant contrast without labeling the student with an error. |
| `u05-4.md:51,57,71,85–95`; `fields-71.md:12–70`; `items.csv:447,454,459` | FIRM | lost | The promised assessment directions do not survive the handoff to the print master. For example, 1b's five specified developments become unspecified “five dated entries.” The 3b stem asks for three profiles without naming the required conditions, enabling choices, repression, targets and effects. The 4d master has six rows of three unlabeled cells, without the promised distinct British and American columns and event gaps. `materials.csv:196` instructs the writer to interleave the item stems with this master. Those two sources together still omit the directions. | Restore the five 1b categories and the 3b profile requirements in the printed cues. Label the 4d event rows and separate policy columns, retaining both invasions, the pact explanation and the response changes. Keep the teacher's expanded directions beside the compact form and recount the complete two-sheet packet against `s05.md:51`. |
| `u05-4.md:25,42–49,51,99`; `sources.csv:299–301` | FIRM | handoff | The section reserves the Chamberlain and Carr selections for E70 and the Selassie extracts for P5. The source ledger classifies all three as `teach`. In contrast, the ledger correctly classifies both E69 witnesses as `exit`. A teacher selecting teaching sources by the recorded use could release the reserved evidence. | Set U5S9 and U5S10 to `exit`, and U5S11 to `reserved`. Record the P5 watch terms, keep its clearance hold and keep all three selections out of teaching. |
| `u05-4.md:25,141`; `sources-68.md:12–22`; `sources-69.md:20–24`; `sources-70.md:16–26` | FIRM | lost | The plan requires students to identify author, date and purpose before reading. Several teaching labels do not supply that information. “Mexican historical account and war history,” “Chinese archival nomination” and “Historical summaries” do not identify the makers and dates of the underlying accounts. The headings leave students unable to perform the promised sourcing routine on those records. | Identify the actual author or issuing institution, publication date or explicitly undated status, purpose and nature of each adaptation. Distinguish the date of the historical event from the date of the account. Use the checked source rows and identify original Curio Class synthesis where appropriate. |
| `u05-4.md:241,249–252`; `d072.md:78` | FIRM | lost | The section makes the second comparison the first cut and the day explicitly removes it for a 45-minute period. `scope-and-sequence.md:188` requires assessment and respond days to stay whole. `s05.md:177` allocates 15 repair minutes. Removing five leaves ten and loses the second comparison. | Keep all 15 repair minutes and both applications. State how the shorter calendar provides the full respond block. Refer the timetable decision upward if the school has only 45 minutes. Do not present the existing cut as a compliant shorter version. |
| `ledger.csv:819`; `sources-69.md:12–14`; `u05-4.md:184–186` | SOFT | other | The ledger describes locating a labeled crossing on both an inset and a wider outline. The printed crossing is on the wider map. Nanjing is the feature compared across the two panels. The actual day and section agree on the usable map task. | Correct the ledger description to say that students locate the crossing on the wider outline and compare Nanjing's position relative to the coast across scales. |
| `u05-4.md:107–109,133`; `key-72.md:16–18` | SOFT | handoff | The section lists X alone for E72. The key, `wrongs.csv:589–590` and day 72 also recognize T. The daily page supplies the initial T correction, so this omission does not itself remove the repair slot. | Add T to the E72 answer discussion and error table. Give the contrasting example of a general recovery claim beside continuing losses for one group. |

Counts: 6 FIRM, 2 SOFT

**Data fixes for the lead**

- `handbacks.csv:100,102` and `materials.csv:212` need the actual scheduled return arrangements. Replace the zero-minute entries and supervised-support-only notes after settling the receiving blocks. Do not enter five or ten minutes against an already full part.
- `sources.csv:299–301` needs the use changes specified above. Preserve the P5 rights hold and browser-check status.
- `items.csv:447` should name policy, union, culture, death and consolidation in the five-entry direction. `items.csv:454` should require each leader's condition, enabling choice, repression, persecuted group and effect, with the concluding rebuttal. `items.csv:459` should identify the separate British and American policy records. Update the affected item versions and all corresponding print cues.
- Add the component repair bank to `materials.csv`, made on day 71, used on days 71 and 72, one teacher copy, unscored. Record the preparation of the individual written contrasts in `handbacks.csv:101`.
- Correct `ledger.csv:819` through the ledger script as described above.

**For the layer above**

- `s05.md:47,171` requires the full 50-minute sitting and the next-day ten-minute repair for widespread misses. The approved course allocation leaves no such pre-assessment block for E70. Establish a scheduled solution that preserves every assessment component and the pre-assessment feedback. Coordinate the equivalent E72 solution with `u06-1.md:19,63,88`.
- `s05.md:128` says four mapped events, while `s05.md:100`, E69 and `items.csv:439` require five. Change the goal-map count to five. The same goal-map rows 128–129 describe practice with event slips that the detailed section reservations exclude. Describe the labeled-map and dated-chronology practice actually assigned, retaining the separate exit arrangements.
- `scope-and-sequence.md:188` requires whole assessment and respond days on the shorter calendar. Specify their scheduling provision without reducing the assessment or response allocation.

**For the layers below**

The days report lists the missing alternative-room instructions, home materials, classroom question, error-specific rechecks, supporting-question revision, sentence frame and sensitive-reading choice. The section-level findings above are counted once at their source.

**Checked / not checked**

- Checked the complete section plan and pieces against the unit plan, defaults, applicable frame and scope lines, day requirements, engine rules and relevant course CSV rows.
- Checked all 15 assessment item rows against the supplied teacher key, the individual evidence record and the assessment return list. The revised freight comparison is included in scoring and return.
- Both day-shape reports completed. No finding named section 5.4. Eight other section-plan days were flagged.
- The full lesson check initially stopped because the sandbox had no usable temporary directory. The rerun without browser printing reported zero failures for every assigned piece and day, with a nonzero repository-wide exit. The course-only check also reported zero failures. The frame check passed.
- Day 71 and day 73 files are unwritten. Their receiving plans were checked. Rendered print fit, independent question solving and the full classroom timing audit were outside this reader's assignment.
- This was a repository-based promise read. No outside factual claims were independently researched or based on memory. The section's predicted misconceptions remain labeled as memory-based predictions. The outstanding sensitivity study and P5 clearance remain release conditions.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-ii:5.4": {"courses/world-history-ii/u05-4/e68.md": "336ec7bf1a0f0be8", "courses/world-history-ii/u05-4/e69.md": "7e89ee492c604355", "courses/world-history-ii/u05-4/e70.md": "f5c9b52191138f5f", "courses/world-history-ii/u05-4/e72.md": "318d606a55873a00", "courses/world-history-ii/u05-4/fields-71.md": "b9ead8630ada37c5", "courses/world-history-ii/u05-4/key-68.md": "86a0248b18f27a39", "courses/world-history-ii/u05-4/key-69.md": "3769da6811564ad1", "courses/world-history-ii/u05-4/key-70.md": "5b87a395cd5ef758", "courses/world-history-ii/u05-4/key-71.md": "1b60dc4e1701ba6b", "courses/world-history-ii/u05-4/key-72.md": "0f74f19facebc676", "courses/world-history-ii/u05-4/opener.md": "44888d6edb65811a", "courses/world-history-ii/u05-4/packet-71.md": "62fcb2cd05e3863e", "courses/world-history-ii/u05-4/sources-68.md": "d94053f8a353c287", "courses/world-history-ii/u05-4/sources-69.md": "2096a4eb3b73256a", "courses/world-history-ii/u05-4/sources-70.md": "0b8d928eabda9f2e", "courses/world-history-ii/u05-4/sources-72.md": "456bec3f3d2cac2a", "docs/courses/world-history-ii/u05-4.md": "76668817238a6745"}} -->
