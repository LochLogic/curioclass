STATUS: FAIL
Line: section chemistry 2.4

## Reader: clock (its own verdict: fail)

I read the section plan, all 16 supporting pieces, the four day pages and the relevant unit, course and ledger records. I walked the full, shortened, home and no-print paths for one teacher and 30 students, including returns, repairs, preparation and marking. The ordinary classroom blocks total 50 minutes, and both 45-minute teaching paths preserve the exits. Three FIRM findings remain. The marking budgets on days 28 and 30 underestimate the required checks, and day 31 leaves the teacher no time to provide the offered dictation during revision. The shorter calendar also needs a decision at the layer above.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/chemistry/u02-4.md:95,104-105`; `courses/chemistry/u02-4/d028.md:91` | FIRM | timing | E28 receives 20 seconds per student, including the cue. The item requires consistency across two labeled structures, two measured extensions and two explanatory sentences (`items.csv:151`). Even allowing only three seconds per diagram mark and numerical entry and five per written explanation gives 2 × 3 + 2 × 3 + 2 × 5 = 22 seconds. Thirty tickets therefore need at least 660 seconds, exceeding the allotted 600 before turning the slips, sorting or writing cues. | Allow 40 seconds per E28 ticket, including the turn, feature check, sorting and cue. Set day 28 `mark_min` to 65, comprising 45 minutes for packets and 20 for tickets. Update the section's general sorting direction, day header and Tomorrow paragraph. Keep E29's separate allocation. |
| `docs/courses/chemistry/u02-4.md:153-154`; `courses/chemistry/u02-4/d030.md:80-86`; `two.md:31-41` | FIRM | timing | The 100-minute marking plan allows 11 seconds per R2 material and 21 seconds per transfer part. R2 needs at least 3 seconds for a diagram mark, 5 for its written link and 6 for the two numerical entries, or 14 seconds per material. T2b alone requires checking six numerical results and four written relationships, at least 6 × 3 + 4 × 5 = 38 seconds before checking the limits. Keeping every other allowance unchanged gives at least 200 + 3 × (14 − 11) + (38 − 21) = 226 seconds per student, or 113 minutes for thirty. Unit field 7 allows only 90. | Reserve 150 teacher minutes between days 30 and 31. Allocate 50 seconds for R1, 70 for R2, 80 for T1 and 100 for T2 per student. Within T2 allow 30 seconds for annotations, 50 for the recommendation and table, and 20 for cues, scores and routing. Update the section, opener, day header and Tomorrow paragraph together. Preserve every scored relationship. |
| `docs/courses/chemistry/u02-4.md:189-190,211`; `courses/chemistry/u02-4/d031.md:54-66,95` | FIRM | one-adult | The offered dictation has no available adult during revision. The teacher's five-minute conference plus 30 × 20 seconds of individual checks consumes all 900 seconds. Students likewise use 6 × 120 + 3 × 60 = 900 seconds. Even one student needing dictated corrections requires additional teacher time. The following five-minute reason-writing interval is also committed to 30 × 10-second desk checks. Dropping the second view cannot release those minutes because line 91 reserves them for repair. | Give students needing dictation an explicit accessible planning path during the scheduled revision and parallel case, followed by a separate supervised transcription session before marking and the day 32 return. Reserve 15 minutes for corrections and 10 for the parallel case per student needing that support, with the student's original independent marks retained. State how dictated readiness work is completed without revealing answers. Alternatively provide a separately timed individual response sitting with the same tasks and checks. |
| `docs/courses/chemistry/u02-4.md:113-114`; `courses/chemistry/u02-4/d028.md:46-52` | SOFT | timing | The oral rotation has exactly 30 × 60 = 1,800 seconds. The day includes turning to the next student within the 15-second notation allowance, but the section gives all 15 seconds to notation and says there are no transitions. It can work with the staged seating and very brief notes. | Specify 45 seconds speaking, 10 seconds recording the essential words and 5 seconds moving to the next place or showing the next speaker the question. Use the same split in the opener and section. |
| `docs/courses/chemistry/u02-4.md:190`; `courses/chemistry/u02-4/d031.md:64-66` | SOFT | timing | Thirty desk checks at ten seconds each consume all 300 seconds of reason writing. The check can fit if students already have the target claim visible and the ten seconds include movement. Neither condition is explicit. | Have everyone underline the target claim by the end of minute three. Specify five seconds to read, two to mark and three to move in seating order. Use the later marking pass for the complete explanation. |
| `courses/chemistry/u02-4/opener.md:15`; `d031.md:14-15,41`; `data/plans/chemistry/materials.csv:77` | SOFT | other | The opener gives pairs contrast cards, the materials ledger specifies an individual folder copy, and the print line supplies a display for notebook copying. The display route is runnable within the 90-second comparison, but the teacher cannot tell which supply arrangement to prepare. | Use one displayed Repair contrasts master and individual notebook copies throughout. Name the copied line as the pair's working record and change the materials row accordingly. |
| `courses/chemistry/u02-4/d030.md:13-16,52`; `courses/chemistry/u02-1/record.md:14-18` | SOFT | other | The six-column assessment record exists and the print line names it, but there is no corresponding `materials.csv` entry for the retained unit record. The private notes and communication packet rows do not describe this scoring sheet. | Add a room-level row for the retained unit record, naming `u02-1/record.md`, its six End columns and its private storage. Include it in the day 30 materials list. |

Counts: 3 FIRM, 4 SOFT.

**Data fixes for the lead**

- In `data/plans/chemistry/materials.csv:77`, retain `repair contrasts` and days 31, change `kept_in` to `class file`, `per` to `room`, and `note` to `contrasts.md. Display one master. Each student copies the assigned line into the model notebook before rebuilding.`
- Add `unit 2 assessment record,17,17 18 19 20 21 22 23 24 25 26 27 28 29 30,private file,room,"u02-1/record.md. Retain daily evidence and enter six End scores privately on day 30.",no` to `materials.csv`. Add `unit 2 assessment record` to day 30's `supplies` in `days.csv`.
- No changes to the scored items, exit prompts or handback durations are needed for these findings.

**For the layer above**

- `docs/courses/chemistry/s02.md:112` allows 90 minutes for marking day 30. Replace that allowance with 150 minutes, with the component breakdown above. The current section's own stated arithmetic already requires 100 minutes.
- `docs/courses/chemistry/scope-and-sequence.md:267,273,282` folds day 29 into day 28 on the shorter calendar. The shortened day 28 already uses 5 minutes opening, 30 for individual oral collection and packet writing, 8 for independent evidence and 2 for collection, totaling 45. Adding the unit's 10-minute source comparison and 15-minute revision makes 70 minutes even before the anchor explanation. More importantly, `s02.md:63,65,239-240` requires written feedback on the completed packet before revision. One teacher cannot hear the 30 speakers and mark their completed packets during the same rotation. Retain day 29 as a separate meeting on this calendar and revise the saving to nine meetings, 450 minutes, 151 meetings and 7,550 minutes unless another feasible fold is identified upstream.

**For the layers below**

- Day 28 needs the revised marking allowance and explicit oral transition split.
- Day 29's full and 45-minute classroom paths fit. Keep its separate source comparison and feedback-based revision.
- Day 30 needs the revised marking allocation and retained scoring-record entry.
- Day 31 needs the dictation arrangement, desk-check timing and consistent contrast-master preparation.

**Checked / not checked**

- Checked every timed block for days 28 through 31, including the 45-minute teaching paths, day 29 extension, protected assessment and response periods, home versions, no-print preparation, small and widespread misses, separate makeups, and the three-minute day 32 return allocation.
- Checked supporting pages against the relevant materials, items, wrongs, parts, handbacks and day rows. The section uses paper and existing records throughout. No unsafe practical activity was identified.
- Ran `python -X utf8 scripts/dayshape.py shape --course chemistry`. The course specifies 50-minute blocks. No once-a-week path is specified.
- Mechanical reports, question validity and substantive handoff review were left to the other readers as directed. No rendered pages or classroom trials were inspected.
- Timing estimates use the brief's stated minimum checking times and the repository's allocations. No outside sources or memory-derived factual claims were needed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all 17 non-day pieces, the four day pages for question context, the unit plan and the relevant curriculum and data rows. I solved all 35 item rows for days 28 to 31, including the ten retry questions, and checked the classroom and home versions against their keys and earlier teaching. Two FIRM findings remain. The lamp explainer gives away the requested match, and two compression questions require an unstated detail for full credit. The section needs a fix round before Claude’s final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/chemistry/u02-4/loop.md:16-29 | FIRM | key | **s02-P28-4.** The question asks which drawing matches the mechanism sentence and which count goes with it. Line 22 explicitly identifies the first lamp as lit, explains the complete loop and identifies the broken lamp as dark. The table immediately supplies the matching count. A student can select the first drawing and 1 without interpreting the circuit. This breaks `lessons.txt:43,47`. | Retain the two drawings and observation table. Replace line 22 with “Charge can flow through the lamp when it has a complete route through the source and back.” Remove the statements identifying which pictured lamp lights. Keep the worked correspondence for the teacher’s check after students commit. |
| docs/courses/chemistry/u02-4.md:34,47 and data/plans/chemistry/items.csv:152,157 | FIRM | key | **s02-X29 and s02-E5.** Both keys require resistance before nuclear contact. Neither question asks students to locate the nuclei when resistance begins. A student can correctly explain that repulsion between approaching electron regions resists compression without explicitly discussing nuclear contact. Both `steps` cells place that additional detail under required evidence. This breaks `lessons.txt:62,70`. The unit’s compression mechanism and error H must remain. | Add “Where are the nuclei when resistance begins?” to both questions. Keep the existing mechanism and accept words or a labeled drawing showing separated nuclei. Mirror the revised stems in the section plan. |
| courses/chemistry/u02-4/contrasts.md:23 and data/plans/chemistry/items.csv:282 | SOFT | key | **s02-P31-2.** The claim concerns equal bulk behavior. Its example establishes equal pass decisions, although the flat resistances are 4 and 5 ohms. A student could reasonably distinguish identical measurements from satisfying the same requirement. | Ask “Challenge the claim that meeting the same performance limit always requires identical structures. Use evidence from your returned work.” Keep the two flat readings and different particle shapes in the example. |
| data/plans/chemistry/items.csv:280 | SOFT | key | **s02-P29-4.** The sample gives general relationships and directions to the marker. It never demonstrates the requested use of a matched pressure pair and its temperature or a particular drop record. The necessary evidence is available to students. | Give a complete fallback sample using the Red comparison, the oil mark still visible at 420 seconds and Cedar’s 3 versus Pine’s 9 kPa at 25 °C. Explain the surface and mixture limits and keep the anonymous liquids distinct from the class samples. Accept other supported records. |
| courses/chemistry/u02-4/two.md:15 and docs/courses/chemistry/u02-4.md:49 | SOFT | key | **s02-E6.** The camera sentence points directly to the visual evidence in the follow-up key. The student still has to connect contact images with resistance over multiple bends, so the whole credited relationship is not supplied. | Replace the final sentence of line 15 with “A camera and a resistance meter are available.” Let students decide what to observe and how to compare the records. |
| courses/chemistry/u02-4/packet.md:59-60 | SOFT | other | **s02-P28.** The paragraph instructions immediately follow the last table row. A read-only Markdown conversion placed the instructions in the first cell of an additional row. They remain readable but can be mistaken for another structure entry. | Insert a blank line before “Write one paragraph per comparison in your notebook.” |

Counts: 2 FIRM, 4 SOFT.

Data fixes for the lead:

- `items.csv`, `s02-X29`, `stem` — retain the existing text and append “Where are the nuclei when resistance begins?”
- `items.csv`, `s02-E5`, `stem` — retain the existing text and append “Where are the nuclei when resistance begins?”
- For both rows, retain error H and the existing compression criterion. Explicitly accept equivalent labeled drawings in `steps`.
- `items.csv`, `s02-P31-2`, `stem` — use the performance-limit wording above.
- `items.csv`, `s02-P29-4`, `samples` — replace the positive sample with a worked evidence-based response as described above. Preserve the existing wrong example.

For the layer above: none. The unit plan supports the tested mechanisms, the retained presentation and the assessment’s intended evidence.

For the layers below: keep the revised lamp explanation and compression prompts consistent throughout the classroom and home versions. Keep the day 28 spoken revision as the student’s own prepared communication record. No additional interview is needed.

Checked / not checked:

- Checked every item’s answer, preceding exposure, teaching basis, required evidence and wrong-answer interpretation. Checked the alternate reading, independent response panels, extension, retry master, retained records and home prompts.
- Checked the drawing code, including circuit continuity, charge orientations, crosslinks, intact molecular groups and contact gaps. Recomputed the melting brackets, uncertainty envelopes, resistance comparisons and design decisions.
- Located the earlier instruction for the transfer questions and the grade 6 teaching of water movement, condensation energy release and rock formation. The readiness drawings have an earlier teaching basis.
- Checked relevant source rows and external evidence for [surface interactions](https://openstax.org/books/chemistry-2e/pages/10-2-properties-of-liquids), [mixture composition](https://openstax.org/books/chemistry-2e/pages/11-4-colligative-properties), [airflow and evaporation](https://van.physics.illinois.edu/ask/listing/1471), [short-range repulsion](https://openstax.org/books/chemistry-2e/pages/8-1-valence-bond-theory), [electrical charge](https://openstax.org/books/physics/pages/18-1-electrical-charges-conservation-of-charge-and-transfer-of-charge), [resistance](https://openstax.org/books/physics/pages/19-1-ohms-law), [polyethylene flexibility](https://msecore.northwestern.edu/331/331text.pdf#page=45), [polymer deformation](https://ocw.mit.edu/courses/3-014-materials-laboratory-fall-2006/2f38f39cbcfa3cb79a08be8565790cb9_a1_rubbrelastcty.pdf#page=2), [conductive composites](https://www.acsu.buffalo.edu/~ddlchung/Polymer-matrix%20composites%20for%20microelectronics.pdf#page=6), [condensation](https://www.usgs.gov/water-science-school/science/condensation-and-water-cycle) and [sedimentary rock formation](https://www.nps.gov/subjects/geology/sedimentary.htm).
- The [C2S23 geotechnical reference](https://ndl.ethernet.edu.et/bitstream/123456789/61799/1/1151.pdf) was inaccessible through the web tool. Browser check remains for that citation. The alternative [powder-flow review](https://grainflowresearch.mae.cornell.edu/miscellaneous_information/papers/IFPRI-powderflow-SAR30-08.pdf#page=8) supports treating particle packing as a competing explanation.
- The anticipated misconceptions are marked from memory in the unit plan. The numerical practice records are constructed examples. I did not independently reopen every background reference or verify classroom performance.
- Mechanical gates, timing and hand-off judgments were excluded by the question-reader assignment. No files were changed.

Fixed and re-checked: none (a contributor read; the lane’s fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the full section plan, all 17 non-day pieces, the unit plan, the relevant course rules and ledger rows, and the day pages needed to trace promises. The ordinary calendar preserves the investigation, spoken revision, written feedback, assessment and readiness handoffs. Three FIRM discrepancies remain. The shorter-year calendar also needs a decision at the layer above.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/chemistry/u02-4/contrasts.md:13-20` | FIRM | handoff | `u02-4.md:72,81-82,189` promises a written contrast for every outstanding letter, including the manufacturing sequence for F and corrected charge directions for G. The Materials line supplies no manufacturing sequence. The Contact line covers centers and mobility but gives no comparison of charge signs. Day 31 directs pairs outside the teacher's group to copy their assigned contrast (`d031.md:41`). A pair assigned G therefore gets a different task. The earlier Resource cards are listed only through day 26 in `materials.csv:54`. | Add separate written F and G contrasts. Give F the earlier ethylene-to-polyethylene sequence beside the wheat-to-flour comparison from `u02-1/process.md:13-27`. Give G a pair of facing like regions and a pair of opposite regions to label and predict motion. Retain the separate forty-second F and G revision turns and the existing day 32 retries. |
| `docs/courses/chemistry/u02-4.md:47` and `courses/chemistry/u02-4/two.md:19-29` | FIRM | lost | `s02.md:63` specifies supplied diagrams labeling the electrical attractions holding particles and matrix together and the repulsion resisting close approach. Sheet two supplies a generic arrow legend and a matrix symbol. Neither identifies where those interactions occur in the composite. The section plan explicitly leaves all interaction arrows to students, changing the supplied evidence for T2a. | Add a small labeled detail of a metal particle beside the matrix identifying the interacting regions and the two electrical interactions. Preserve the unmarked flat and bent paths. Require students to apply the supplied relationships to both designs and explain their consequences. Update the section's description of what the sheet supplies. |
| `docs/courses/chemistry/u02-4.md:153-154` and `courses/chemistry/u02-4/opener.md:13` | FIRM | timing | `s02.md:112` allocates 90 teacher minutes after day 30. The section and `d030.md:80-86` prescribe 100. The latter is internally consistent: 30 students × (30 + 50 + 60 + 60) seconds = 6,000 seconds = 100 minutes. The unit allows 5,400 seconds. A teacher following the unit loses ten minutes before the promised day 31 feedback. | Reconcile the marking allocation before release. If the unit's 90 minutes cover scoring and written transfer feedback alone, identify the additional ten minutes of record copying and routing separately in every affected instruction. Otherwise send the documented 100-minute requirement to the unit-plan owner. Preserve all six scores, cues and private returns. |
| `courses/chemistry/u02-4/cues.md:9` | SOFT | other | The printed title is “Feedback slip.” `materials.csv:74`, `d028.md:16,91` and `d029.md:60` call it “Private feedback slip.” The intended sheet is identifiable, but the print and return instructions use a different title. | Change the piece title to “Private feedback slip.” |

Counts: 3 FIRM, 1 SOFT.

Data fixes for the lead: none. The proposed F and G contrasts can be printed on the existing Repair contrasts sheet. No additional handback row is needed.

For the layer above:

- `docs/courses/chemistry/scope-and-sequence.md:267-273` folds day 29 into day 28 on the 150-meeting calendar. `s02.md:63,65,239-240` requires the completed communication packet to receive written feedback before independent revision. The normal route uses 30 minutes of individual oral collection, followed by 45 teacher minutes of packet feedback and eight student minutes of packet revision. Those successive commitments alone require 83 minutes, before source comparison or either daily exit. Neither the section plan nor the opener provides a folded route. Replace this fold with another eligible consolidation day or supply a revised calendar that preserves the feedback interval, source comparison, both portfolio revisions and independent evidence. Do not shorten the oral circuit or omit feedback.
- `docs/courses/chemistry/s02.md:112` needs the marking reconciliation described in finding 3 if the additional ten minutes cannot be distinguished from the unit's existing allowance.

For the layers below:

- Carry the corrected written contrasts into the day 31 pair directions and home route. Preserve the existing individual revision turns.
- Carry the resolved marking allocation into `d030.md:8-9,80-86`.
- Days 32 and 33 have no lesson files yet. Their writer must retain the return and retry specified in `handbacks.csv:68-70`, `d031.md:101` and `u03-1/opener.md:11,15`. The receiving opener already reserves the three separate return minutes and the two ten-minute cycle repairs. The absent day files do not count as section faults.

Checked / not checked:

- Checked the incoming day 27 ticket, conductor draft and speaking plan, day 25 investigation feedback, packet revision, unchanged oral record, assessment selection, private returns, lettered repairs, response panels and readiness handoffs.
- Matched all 35 relevant item rows to their day or piece, including all ten fresh retry prompts. Compared assessment and exit wording, numbers, sheet titles, materials, `used_days`, handbacks, home versions and shorter routes.
- Both requested `dayshape.py` reports found no section 2.4 fault. They reported 13 plan findings elsewhere. `frame.py check chemistry` returned zero failures.
- The filtered `lesson.py check` reported zero failures on all four days. The repository-wide run had not finished at reporting time. Direct execution of its day and piece checks returned zero failures across all 21 files. Print rendering was disabled to preserve read-only operation.
- This was the promises-between-pages read. Independent question solving, full minute feasibility and rendered artwork were outside this assignment. No outside source was needed for the findings. The anticipated misconceptions are marked as memory-derived in the unit and section plans. No finding relies on an external factual claim or my memory.
- No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:chemistry:2.4": {"courses/chemistry/u02-4/contrasts.md": "725c53c2f9cbc2ec", "courses/chemistry/u02-4/cues.md": "00a074756fbd03da", "courses/chemistry/u02-4/key-notes.md": "6471be37595087fe", "courses/chemistry/u02-4/loop.md": "6b0a8e0e5d38b55b", "courses/chemistry/u02-4/model.md": "23fd61dae68a7ce3", "courses/chemistry/u02-4/one.md": "951e638847ad4267", "courses/chemistry/u02-4/opener.md": "284e716681c539cd", "courses/chemistry/u02-4/packet.md": "8d69622c6e2ba3a8", "courses/chemistry/u02-4/panel-28.md": "5a52d8a93f398556", "courses/chemistry/u02-4/panel-29.md": "7856b154d36b2835", "courses/chemistry/u02-4/parallel-1.md": "faf74376f91d51b1", "courses/chemistry/u02-4/parallel-2.md": "2442a0ce7b4afac9", "courses/chemistry/u02-4/parallel-3.md": "87b9274ee1784ad7", "courses/chemistry/u02-4/parallel-4.md": "7cffef75a9331351", "courses/chemistry/u02-4/readiness.md": "b0c5b954cdc8bc87", "courses/chemistry/u02-4/reading.md": "77297f4b6376d975", "courses/chemistry/u02-4/two.md": "315d0dd623726c32", "docs/courses/chemistry/u02-4.md": "1897fc15a5505204"}} -->
