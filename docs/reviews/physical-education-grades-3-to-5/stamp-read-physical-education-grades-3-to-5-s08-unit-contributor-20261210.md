STATUS: FAIL
Line: unit physical-education-grades-3-to-5 8

I read the full Dance steps plan with its rendered facts, the eight day rows, the frame, scope and sequence, the linked progression rows, the three named indicators and the PE planning requirements. The read found four hard faults. Three were fixed in the unit. One remains in the rendered facts, which still contradict the frame about the model Unit 8 carries.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s08.md:6 (rendered field 2), frame.md:268 | FIRM | Model | The generated field says the frame names no model. The frame lists Unit 8 under the later uses of cue-words. The authored plan also names that model. | Have the shared lookup include Unit 8 from the frame's “Used again here” cell and render cue-words. |
| s08.md:71 and s08.md:81 | FIRM | Time | The teaching schedule uses 5 + 4 + 19 + 3 + 4 = 35 minutes. The response uses 5 + 20 + 5 + 5 = 35. Both exceed a 25-minute period by ten minutes. Only the check had a short schedule. | Budget 5/2/14/2/2 minutes for teaching and 2/2/14/2/5 for response. Keep the opening retrievals, retry and private sheet time. |
| s08.md:54 | FIRM | Goal | Day 78's practice asks for a difference in formation or step. Its scope goal requires children to spot how both differ before changing a phrase's direction. | Have groups show the formation difference and the step difference in practice. Keep the direction change as the single exit task. |
| s08.md:69 | FIRM | Check evidence | A child using a communication aid could compose the comparison during practice, before the two performances that item 2 asks the child to compare. | Set up the aid during practice. Have the child compose the answer after both dances, with private response time through closure. |
| s08.md:10 | SOFT | Teaching cue | Day 76 checks the beat of the stamp. The practice directions leave the teacher to locate a four-count excerpt. | Give the four actions from part 2 of the cited Alunelul teaching guide, conditional on the selected version. Fixed on the line already edited for the model. |
| s08.md:28 | SOFT | Retrieval | The grade 2 prompt supplies a beat, but the look-for would also accept three linked moves performed off the beat. | Add “to the beat” to the look-for and include an off-beat retry. |

Counts: 4 FIRM, 2 SOFT.

For the layer above: Fix the shared plan-facts lookup so the rendered “Carried” field for Unit 8 reads “cue-words” from frame.md:268. The frame and progression already agree. Re-render before the next read.
For the layers below: none.

Checked:

- All six displayed columns matched days.csv word for word on days 73 to 80. Section 8.1 owns all eight days and each assessment item. Both retrievals and the baseline fall on day 73, the check on 79 and the response on 80. The grade 3 year-end check and response precede this unit.
- The grade 2 three-move sequence leads into four-count phrases. Day 126 retrieves them for traveling chains, and day 146 retrieves them for the grade 4 dances. The grade 4 work returns on days 215 and 217. Dance class supplies the movement elements. PE teaches the motor skill. The unit begins two motor indicators and reviews partner kindness.
- The teacher watches first tries, partners practice with a timing cue, and the card goes away on day 78. I checked every unit-plan exit, the private comparison, both phrase samples, the conduct samples, the baseline timing scale and the response for each error.
- For 30 children, six turns of five cover both dances, one conduct observation and the comparison per child. The full check takes 5 + 24 + 3 + 3 = 35 minutes. The short check takes 1 + 2 + 18 + 2 + 2 = 25. Children respond in parallel during each short turn.
- Checked floor and field spacing, the no-contact turn, weather, water breaks, the empty-room version, medical restrictions, accessible response modes, private feedback and both family notes. The two cultural choices still require the frame's sensitivity check. The Smithsonian-hosted Hallum and Glass guide supports the formation options and its eight-step circle-version turn. The Education Bureau guide gives the second dance's practice counts. The Romanian institutional PDF could not be opened in this read and remains a browser check.
- unitplan.py reported PASS for s08.md before and after the edits. It reported no Unit 8 section-file failures. After the edits, plan_facts.py still printed “the frame names no model for this unit.”

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:

1. Field 8 now fits teaching and response into 25 to 30 minutes.
2. Field 5 now practices both differences on day 78. Day 79 still asks for one.
3. Field 7 now keeps the communication aid available and collects the comparison after the performances.

Field 2 names the frame's cue-words model explicitly. The contradictory generated line remains open.

unitplan.py check: 0 failures on s08.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:physical-education-grades-3-to-5:8": {"docs/courses/physical-education-grades-3-to-5/s08.md": "c8be9cb7d55c6901"}} -->
