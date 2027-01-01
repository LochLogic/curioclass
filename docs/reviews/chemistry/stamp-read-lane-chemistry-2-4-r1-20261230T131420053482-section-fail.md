STATUS: FAIL
Line: section chemistry 2.4

## Reader: clock (its own verdict: fail)

I read the section plan and all 17 supporting pieces, using the four day pages to reconstruct the work of one teacher and 30 students. The standard schedules each total 50 minutes. Day 31 leaves students with only a late correction without assigned work for a substantial part of revision. Its shortened classroom version also loses protected repair time. The section needs a timing fix before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/chemistry/u02-4.md:189, courses/chemistry/u02-4/d031.md:56-60 | FIRM | one-adult | A student whose only miss is nuclear contact on E29 has no correction to make during the six assessment turns or the mobility turn. The new solids case is assigned to students with no flags or those who finish every flag early. This student still has an outstanding flag. That leaves 6 × 120 + 60 = 780 seconds without assigned work before the compression turn, including the teacher's five-minute conference. The same gap survives the shortened classroom path. | Assign the solids case during every revision interval for which a student has no correction. Have students pause it for their assigned corrections and resume afterward. Display the case from the start, provide the check after an attempt and retain the final evidence minute. |
| courses/chemistry/u02-4/opener.md:11,22, docs/courses/chemistry/u02-4.md:113-114 | SOFT | one-adult | The oral circuit uses 30 × (45 + 15) = 1,800 seconds of 1,800. The opener puts the teacher behind each speaker but keeps the notes at the teacher desk. The day page allows recording and turning within the 15 seconds, making a mobile record feasible. There is no separate travel allowance on either classroom path. | Carry the confidential roster sheet under an opaque cover. Reserve ten seconds for brief notation and five to reach the next chair within each turn. Secure the sheets at the teacher desk after the circuit. |
| docs/courses/chemistry/u02-4.md:190, courses/chemistry/u02-4/d031.md:64-66 | SOFT | timing | The parallel-case desk round takes 30 × 10 = 300 seconds of the 300 allotted for reasons. It can fit if the target relationship is already marked when the teacher arrives and walking is included in each turn. Neither condition is explicit. | Require a visible target mark during the three claim minutes. Use a fixed aisle route with seven seconds to inspect and mark and three to move per student. Keep both correction minutes. |
| docs/courses/chemistry/u02-4.md:81, courses/chemistry/u02-4/contrasts.md:20 | SOFT | other | The F repair calls for the grade 7 manufacturing sequence. The contrast gives an instruction to trace a change but supplies no sequence. The existing Resource cards are listed for days 18, 19 and 26 only. A pair working without the teacher must reconstruct the example before using its repair time. | Put the retained Resource cards in the assigned folders before day 31. Name the ethylene-to-polyethylene sequence on the contrast and use it during the existing rebuilding interval. |

Counts: 1 FIRM, 3 SOFT

Data fixes for the lead:

- `data/plans/chemistry/materials.csv:54`, `resource cards`: change `used_days` from `18 19 26` to `18 19 26 31`.
- `data/plans/chemistry/days.csv:32`, day 31: append `resource cards` to `supplies`. Add the same material and `courses/chemistry/u02-1/process.md` dependency to the day page.
- `data/plans/chemistry/materials.csv:71`, `lamp model`: add the individual tracing scrap to the note to match `d028.md:15` and `loop.md:29`.

For the layer above:

- `docs/courses/chemistry/scope-and-sequence.md:267-273,282` folds day 29 into day 28 while retaining source comparison and explainer revision. Even dropping Share, the protected opening, oral rotation, exit and collection take 5 + 30 + 8 + 2 = 45 minutes. The 15-minute revision alone brings that to 60 minutes before source comparison. The written communication feedback also requires 30 × 120 seconds = 60 teacher minutes after the completed packets arrive. Remove this fold from the shortened calendar and revise its savings total, or designate another feasible consolidation. Preserve the two separate meetings through feedback and revision.

For the layers below:

- **FIRM**, `courses/chemistry/u02-4/d031.md:91`. The 45-minute route drops the second view outright. It leaves 5 + 5 + 15 + 10 + 10 = 45 minutes, with only five of the ten repair minutes protected by `s02.md:112` and `u02-4.md:72,188`. The section permits replacing the exchange with five more minutes of repair. Remove the 45-minute option and reserve the full 50-minute sitting. Keep the exchange optional within the ten repair minutes.
- **SOFT**, `courses/chemistry/u02-4/d031.md:58-60`. Ten students needing the late H correction cannot each receive an entire 20-second visit after that correction begins. That would require 200 seconds against the last 120 seconds. Split the visit explicitly, checking earlier work first and reserving at least five seconds per affected student for the completed H correction. Ten final looks take 50 seconds.

Checked / not checked:

- Reconstructed the full classroom paths, shortened paths, home versions, extension, makeup arrangements and no-print preparation. No once-a-week chemistry path is specified.
- Checked the individual oral rotation, scans, repair branches, returns, simultaneous student work, desk checks and readiness collection. The day 28 and 29 classroom cuts each retain 45 minutes of work.
- Recalculated marking for 30 students at 70, 20, 160 and 25 minutes respectively. Verified that the named day-page dependencies exist.
- Read the course shape and relevant timing rules. Mechanical gates, question quality and general handoff review were left to the other readers as assigned.
- Paper-only activities presented no evident handling hazard. No outside sources were needed for this timing review. The timing judgments are arithmetic and planning estimates, without classroom trials or memory-derived findings.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all sixteen non-day pieces and the four day pages for question context. I solved and checked all 36 item rows, including the assessment, home questions, challenges and retry cases. The section needs revision before Claude’s final read. The day 31 challenge exceeds the unit’s structure boundary and its key overstates what a current measurement establishes. One retry also repeats an earlier question whose corrected answer students retain.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/chemistry/u02-4.md:189,211`; `data/plans/chemistry/items.csv:294` | FIRM | ladder | `s02-C31` asks students to draw possible particle structures for R and S from melting and conduction observations. No candidate structures accompany the question. Unit plan `s02.md:22` specifies “Supplied structures only.” The section itself says “No independent structure prediction” at line 9. Day 23 taught interpretation of supplied structures, and day 25 taught charge motion. Neither supplied the two structures this challenge requires students to generate. | Supply two unassigned particle diagrams with the challenge, one alternating positive and negative ions and one extended network of neutral atoms with localized bonds. Ask students to assign the diagrams to R and S, annotate possible charge motion before and after melting, and explain what each observation leaves open. Keep the assignments and movement annotations off the supplied diagrams. Update the section plan, opener and day 31 directions together. |
| `courses/chemistry/u02-4/opener.md:57`; `data/plans/chemistry/items.csv:294` | FIRM | key | The `s02-C31` check says “No current in the solid shows only that no charge can travel there.” Absence of measured current does not establish absence of charge motion. The section’s own T2a explanation at `u02-4.md:47` distinguishes local electron mobility from a continuous conducting path. The challenge also specifies no applied influence or measurement sensitivity. The key exceeds the evidence and excludes a scientifically sound qualification. See [Current and Resistance, University of Florida](https://www.phys.ufl.edu/~avery/course/2049/textbook/HRW_v10_ch26.pdf#page=5). | State that both solids were tested under the same nonzero applied electrical influence. Replace the quoted sentence with “Neither solid showed detectable current through the sample under these conditions. That alone cannot identify its structure or rule out local charge motion.” Accept explanations that distinguish charge mobility from a continuous path. |
| `courses/chemistry/u02-4/opener.md:61,71`; `data/plans/chemistry/items.csv:289` | FIRM | key | Retry G asks for force arrows on two facing negative patches across a slit. `s02-P27-1` at `items.csv:229` already asked for those arrows on two facing negative tabs across a gap. Day 28 repeats the arrangement in `loop.md:19` and explicitly keeps the corrected inset in notebooks at `d028.md:44`. Students can reproduce the complete retained answer. This breaks the fresh-retry requirement in `handbacks.csv:68` and lessons 46 and 61. | Replace G with a changed inference task. “A negative patch is above another charged patch. The lower patch pushes the upper one upward. Mark the lower patch’s sign and draw the force on it from the upper patch.” Accept a negative sign and a downward force arrow. Change the opener, item row and wrong-answer row together. |
| `courses/chemistry/u02-4/loop.md:22–27` | SOFT | key | For `s02-P28-4`, “The first lamp lights” identifies the diagram position before students connect the mechanism sentence to the drawing and count. The intended cross-representation reading still takes place, so this falls under the picture-reading allowance. | Delete “The first lamp lights.” Retain the mechanism sentence, the contrasting broken-loop sentence and the numerical table. Students then identify the corresponding drawing themselves. |
| `courses/chemistry/u02-4/contrasts.md:23`; `data/plans/chemistry/items.csv:282` | SOFT | content | `s02-P31-2` asks about equal bulk behavior. Its example uses 4 and 5 ohms, which are different measurements but the same pass classification. The intended qualitative comparison is defensible, although a careful student could object that the measured behaviors differ. | Ask whether meeting the same performance requirement necessarily implies identical structures. Retain the flat-contact example and accept another supported counterexample. |

**Counts: 3 FIRM, 2 SOFT.**

**Data fixes for the lead:**

- `items.csv`, `s02-C31`, row 294. Retain the melting and conduction observations. Specify matched nonzero applied electrical influence. Replace the independent structure-generation instruction with “Assign the two supplied structures to R and S. Annotate how charge could move in each state. Explain which observations support each assignment and what remains uncertain.” Update `answer`, `steps` and the meeting sample to require supported assignments and qualified conclusions about measured current.
- `ledger.csv`, row 1773. Record the two unassigned supplied structures in the existing R and S case description.
- `items.csv`, `s02-F31-G`, row 289. Replace `stem`, `answer`, `steps` and `samples` with the vertical sign-inference case above. Require both the negative sign and downward arrow.
- `wrongs.csv`, `s02-F31-G`, row 320. Replace the shown error with “The lower patch is positive because opposite charges push apart.” Retain G.
- `items.csv`, `s02-P31-2`, row 282. For the SOFT clarification, replace the opening sentence with “Challenge the claim that meeting the same performance requirement always requires identical structures.”

**For the layer above:** none. The unit’s supplied-structure boundary and assessment allocations can stand.

**For the layers below:** Align `d031.md:56` with the corrected `s02-C31` task. Display the two unassigned structures alongside the prompt and have students annotate them. Keep the answer concealed until checking. No additional day-only question fault found.

**Checked / not checked:**

- Checked all 36 item rows, associated wrong answers, printed questions, oral prompts, home variants, displayed examples, earlier teaching, retained work and available answer space in the source markup.
- Checked the actual drawing code for the lamp, three-material packet, tensile and fixed-site panels, both assessment sheets and all four response panels.
- Independently solved the transfer items. The six temperature brackets, conservative uncertainty envelopes, contact thresholds and numerical comparisons agree with the supplied records. The retained investigation and communication prompts support the assessment bundles.
- Traced teaching for the transfer reasoning to days 19, 22 to 27 and 29. Verified the earlier water and rock instruction, including condensation energy release in grade 6 `u03-3/d066.md:52`.
- Checked the relevant source and ledger rows. External corroboration included [solid structures and molten ionic conduction](https://ch301.cm.utexas.edu/imfs/solids/solid-props-all.php), [polymer crosslinks and chain movement](https://ocw.mit.edu/courses/3-014-materials-laboratory-fall-2006/2f38f39cbcfa3cb79a08be8565790cb9_a1_rubbrelastcty.pdf#page=3), [evaporation conditions](https://van.physics.illinois.edu/ask/listing/1471), [receptor binding](https://www.nigms.nih.gov/biobeat/2023/10/how-do-medicines-work), [water-cycle energy and gravity](https://www.usgs.gov/water-science-school/water-cycle) and [sedimentary rock formation](https://www.nps.gov/subjects/geology/sedimentary.htm). I did not independently reopen every external reference. The Virginia plastics reference was inaccessible through the web tool. The anticipated misconception register rests on memory as labeled in the unit. The numerical practice cases are constructed.
- Mechanical gates, timing, engine compliance and general handoffs were left to the other readers as directed. No rendered pages or earlier reviews were opened. No files were changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: promises (its own verdict: fail)

I read the section plan and all 17 non-day pieces, traced their promises through days 27–31, the unit plans and course records, and checked the receiving section's plan and opener. Section 2.4 is not ready for the final read. The main faults concern feedback before assessment, the supplied-structure limit, repair instructions and the shorter calendar. The ordinary day 32 handoff is covered by the receiving opener.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u02-4.md:72,141` and `opener.md:13` | FIRM | handoff | `lessons.txt:89` requires collected work back before the student is scored on the same skill again. E29 tests charge mobility and compression. Its D and H feedback is withheld until day 31, although T2a scores both relationships on day 30. `wrongs.csv:173–174,180–181` confirms the overlap. | Give students a private opportunity to check and correct both relationships on day 29 after their original answers are locked. Preserve the original responses for marking and retain the day 31 individual follow-up. Put the earlier return and its protected minutes in the plan, opener, day page and handback ledger. Keep day 30 free of feedback. |
| `u02-4.md:9,189,211` and `opener.md:53–57` | FIRM | content | `s02.md:22` specifies supplied structures only. The section itself excludes independent structure prediction. Nevertheless, `s02-C31` asks students to invent possible structures for R and S. The only structures offered are in the concealed answer. This is the assigned revision work for every student without flags. | Supply unassigned particle diagrams of a fixed-site charged solid and a connected neutral solid. Ask students to match, annotate and defend possible assignments using all three observations, explaining what remains uncertain. Update the challenge, key, display and section directions together. |
| `u02-4.md:72,76–85` and `contrasts.md:13–23` | FIRM | handoff | The plan promises a written contrast for every outstanding letter, including secondary misses. `lessons.txt:50` requires a visible first and next task per letter. The sheet gives broad categories instead. In particular, the Contact row never addresses G, and Materials provides no manufacturing sequence for F. The earlier Resource cards stop at day 26 in `materials.csv:54`. A pair working away from the teacher cannot follow those promised repairs from its assigned line. | Give A–J separate labeled directions and a check for each. Include a facing-charge comparison for G, the earlier manufacturing sequence for F, and the scale and matched vapor evidence needed for C and B. Identify the corresponding returned record or reproduce the necessary evidence on the sheet. Retain separate revision turns for secondary errors. |
| `u02-4.md:95,105,111–117,136–142` | FIRM | lost | `scope-and-sequence.md:267,273,282` promises a shorter calendar that folds day 29 into day 28 while retaining the source comparison and revision. No such route is supplied. Even dropping Share leaves 3 + 2 + 5 + 25 + 8 + 2 = 45 minutes on day 28. Adding the required 15-minute revision reaches 60 before the source comparison or E29. Written packet feedback is scheduled between the two meetings. | Identify the fold as unavailable pending the higher-layer correction below. Retain both meetings, the written feedback interval, both exits and the clean model. Do not present the existing 45-minute versions as fulfilling this calendar option. |
| `u02-4.md:136–140` | FIRM | lost | `s02.md:240` assigns five opening minutes to reopening the question board. The section assigns all five to E28 and metal retrieval, reopening the board only during Teach. The section therefore loses the specified opening routine even on its full path. | Reopen the saved board at the start of Warm-up. Use its material-function question to conduct the three-minute chain correction and two-minute metal retrieval. Keep the subsequent source comparison and revision blocks intact. |
| `u02-4.md:47` and `two.md:19–29` | FIRM | content | `s02.md:63` promises supplied diagrams identifying the electrical interactions holding particles and matrix together and resisting close approach. Sheet two provides a generic attraction and repulsion legend, with no indication of the corresponding regions in the composite. The section explicitly leaves all interaction arrows to students, changing the supplied information. | Add a separate labeled reference inset identifying a metal–matrix interface and two approaching outer regions. Preserve the unworked P and Q diagrams and require students to apply the reference to both states. |
| `u02-4.md:111–112` and `loop.md:16–29` | SOFT | handoff | `s02.md:51` calls for the previously taught conductor in the fallback rehearsal. The lamp example supplies the sentence, drawing and count, but the conducting segment is implicit. | Label a conducting wire segment and use it in the missed-link rehearsal. Keep the assessed copper explanation private. |
| `u02-4.md:203` and `model.md:13–21` | SOFT | handoff | The plan asks the teacher to check the public anchor answer for evidence, mechanism and limit. The clean model has explicit spaces for arrangement, motion and function, while its evidence limit appears only in the directions. The public explanation and assessment reference are easy to conflate. | Name the public anchor answer separately on the board and check all three features there. Keep the student assessment reference free of worked examples. |

Counts: 6 FIRM, 2 SOFT

**Data fixes for the lead**

- `items.csv:294`, `s02-C31` — Replace the independent structure-generation instruction with “Use the two supplied particle diagrams. Match a possible structure to each solid. Annotate each diagram to explain the solid and melted results. What does each observation leave open?” Retain the existing introductory observations. Align `answer`, `steps` and `samples` with the supplied diagrams.
- `handbacks.csv:61`, `s02-X29` — Preserve the day 31 follow-up and add the earlier day 29 return with its actual protected part and minutes once the section schedule is corrected.
- `materials.csv:54`, `resource cards` — If the existing manufacturing sequence is reused for F, change `used_days` from `18 19 26` to `18 19 26 31` and add `resource cards` to `days.csv:32` supplies. Reproducing the sequence directly on Repair contrasts avoids that additional sheet.

**For the layer above**

- `scope-and-sequence.md:273,282` — Remove the day 29 into day 28 fold or replace it with a feasible consolidation elsewhere. The required feedback sequence in `s02.md:63,65,239–240` needs separate opportunities to produce, receive feedback and revise. Removing this fold alone changes the advertised reduction to nine meetings, 450 minutes saved, 151 meetings and 7,550 minutes. Restoring the ten-meeting option requires another supported fold.

**For the layers below**

- `d028.md:91` and `d029.md:36` — The section promises the E contrast on day 28 at `u02-4.md:80`. The day 28 page flags the error for marking, with the explicit correction first appearing on day 29. Include the length-versus-recovery contrast during the day 28 packet work without using the reserved tensile example.
- `d029.md:80–86` — The home route names Coin watch or a log but uses an interval between two observations of the alcohol edge. That particular observation comes from Coin sequence (`u02-1/coins.md:19–25`). Add Coin sequence to the home materials or use an observation actually available on the chosen record.
- `d030.md:82,86` and `u02-1/record.md:16` — The access exception correctly establishes a denominator of 39, but both final totaling instructions say 40 without qualification. Carry the exception through the final total and record sheet.
- `d031.md:91` — At 45 minutes the page drops the entire second view, leaving five repair minutes. `u02-4.md:72,188` protects ten and explicitly requires an uninterrupted 50-minute response. Preserve the full response or specify a separate continuation for the missing five minutes.
- `d032.md` and `d033.md` are unwritten. Carry forward the existing commitments in `u03-1/opener.md:11,15` and `handbacks.csv:68–70`, including the front retry, separate drawing cues and both cycle repairs.

**Checked / not checked**

- Checked every section piece, the four day blocks, preceding exit and speaking preparation, retained investigation, assessment transfers, handbacks, lettered repairs, retries, readiness, home routes and calendar alternatives.
- Checked the relevant course CSV rows, item wording and identifiers, material use dates, engine requirements and upper-layer commitments.
- Both requested `dayshape.py report` runs returned no finding for section 2.4. `frame.py check chemistry` returned zero failures.
- The full `lesson.py check` stopped because the sandbox has no usable temporary directory. The rendering-disabled `lesson_course.py chemistry 28 31` check returned zero failures across all four days and 17 pieces. The equivalent full-repository retry had not finished when reporting. Printed page and slip fit remain unverified.
- The next section's opener confirms the three separate day 32 return minutes. Its day pages could not be checked.
- Detailed timing feasibility, independent question solving and rendered artwork were outside this reader's assignment. No external scientific claim was needed for these findings. The anticipated error list is marked from memory in the curriculum itself.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:chemistry:2.4": {"courses/chemistry/u02-4/contrasts.md": "725c53c2f9cbc2ec", "courses/chemistry/u02-4/cues.md": "be8d2672b31557c3", "courses/chemistry/u02-4/key-notes.md": "6471be37595087fe", "courses/chemistry/u02-4/loop.md": "6b0a8e0e5d38b55b", "courses/chemistry/u02-4/model.md": "6132e94366edfc91", "courses/chemistry/u02-4/one.md": "d259e1b52ad2f899", "courses/chemistry/u02-4/opener.md": "a4604a3133c07e31", "courses/chemistry/u02-4/packet.md": "8d69622c6e2ba3a8", "courses/chemistry/u02-4/panel-28.md": "5a52d8a93f398556", "courses/chemistry/u02-4/panel-29.md": "7856b154d36b2835", "courses/chemistry/u02-4/parallel-1.md": "faf74376f91d51b1", "courses/chemistry/u02-4/parallel-2.md": "2442a0ce7b4afac9", "courses/chemistry/u02-4/parallel-3.md": "87b9274ee1784ad7", "courses/chemistry/u02-4/parallel-4.md": "7cffef75a9331351", "courses/chemistry/u02-4/readiness.md": "b0c5b954cdc8bc87", "courses/chemistry/u02-4/reading.md": "77297f4b6376d975", "courses/chemistry/u02-4/two.md": "fe909a252d67f802", "docs/courses/chemistry/u02-4.md": "cf428ef323ee71e5"}} -->
