STATUS: FAIL
Line: unit english-language-development-grades-3-to-5 16

I read Unit 16 in full with its rendered facts, the frame, scope and sequence, day rows, progression handoffs, three named standards and ELD planning guidance. The 16-day sequence fits the schedule and the day list matches the ledger word for word. As found, the read failed on ownership, keys, assessment directions and the respond day. Nine faults were fixed in the plan. The rendered plan still assigns grade 5 standards to Unit 16.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s16.md:9 (rendered field 2) | FIRM | Standards ownership | Both SC Argue codes render as “owned and assessed in this unit on its unmarked days.” The grade 4 progression carries both. Frame rows 16 and 19 place ownership in grade 5, Unit 19. Field 5 also flags SI Narrate as lacking a local assessment although Unit 12 owns its assessment. | Fix the shared ownership lookup as specified under “For the layer above.” The authored plan already gives the correct owners. |
| s16.md:37 | FIRM | Retrieval key | The teacher may use the actual code log, but the key requires taps to win. A class whose flashes carried more messages would be marked wrong. | Score the comparison in the supplied log and label five taps against three flashes as the rehearsal example only. |
| s16.md:111 | FIRM | Day 297 key | “Ours stayed dry longer” identifies neither model. The key substitutes the waxed feather without giving pupils that result. | Give the time each feather stayed dry in the spray test and keep the audience-revision prompt. |
| s16.md:112 | FIRM | Day 298 key | The sample cites equal pulls. Pupils receive only slip counts and cannot tell whether both pads had equal opportunities to slip. | Give each pad ten pulls of the same strength before presenting the two counts. |
| s16.md:61 and 63 | FIRM | Individual evidence | For item 1 the look-for asks the teacher to hear each interpretation, but pupils share it with partners. The two 18-minute teacher blocks are fully allocated to the 30 item 2 talks. Partner talk on day 300 also starts after pupils record their answers. | Include a neutral partner turn before writing. Collect each child's independent interpretation on slip 1 and judge that slip. Keep the teacher turns for item 2. |
| s16.md:11 and 13 | FIRM | Teaching model | The day 289 routine asks pupils to take apart “because.” When the host record is unavailable, the model they are to take apart contains no such clause. | Give the two bills equal conditions and model the evidence followed by a “This shows ... because ...” sentence that links bill shape to feeding. |
| s16.md:38 and 40 | FIRM | Recount key | The look-for requires the result, but the passing example stops when the team counts. It never reports what either bill lifted. | End the passing recount with five pieces for the narrow bill and one for the wide bill. |
| s16.md:97 and 103 | FIRM | Fresh exit data | The day 289 exit uses the same six-against-two comparison as the planned snout example. UNIT-PLAN.md rule 4 requires fresh numbers for this case. | Use thirteen against eight from fifteen equal-pressure trials per jaw model and update the passing answer. |
| s16.md:130 | FIRM | SI review | The scope assigns review forms to day 302. “If review is needed” lets the class skip the ordered recount entirely. | Give both partners a recount turn during the two-minute setup, using “after that” and “finally.” |
| s16.md:130 | FIRM | Respond-day materials | The six-minute independent retry calls for a fresh record. A class using the supplied paper records has already used every one by day 302. | Reserve the paper-seed comparison at line 132 for the retry and supply its look-for and two anchors. |
| s16.md:105 | SOFT | Day 291 exit | The steps already appear in telling order. A student can repeat the sequence with little selection. | Present the same observations as unordered lab notes for the student to recount. |
| s16.md:107 | SOFT | Day 293 exit | The unrelated date sentence makes the target line easy to select without locating the link inside it. | Replace the date with another relevant observation and ask pupils to mark the words linking the claim to its count. |

Counts: 10 FIRM, 2 SOFT.

For the layer above: In scripts/unit_skeleton.py, use the ELD grade's progression markers and the frame's owning unit when rendering ownership. In Unit 16 label both SC Argue modes “carried in grade 4, owned and assessed in grade 5 Unit 19.” Limit the field 5 missing-assessment list to codes owned by the current unit, so SI Narrate, assessed in Unit 12 and retrieved on day 291, drops out. Keep the existing checks on days 300 and 301. Re-render with plan_facts.py and re-read Unit 16.

For the layers below: none.

## Late leans

- (c) The just-in-time teaching for g4-sc-argue and science:s4-structures-function is in place on day 287. ELD starts in week 26, before the host skill in week 27. The bill record defines structure and function and supplies the measurements students need to argue from day one.

Checked:

- All 16 displayed day rows matched days.csv exactly. Section 16.1 owns all three check items. Retrieval falls on 288 and 291, the assessment on 300 and 301, and response on 302. The year-end check on 303 and 304 samples Units 12 to 15 and carries the Unit 16 record unscored.
- Checked the science records, the grade 3 and grade 5 handoffs, the Unit 12 recount, both modes, all three entry points and scaffold withdrawal. The last frames come off after days 291, 297 and 299 for levels 5 and 6, 3 and 4, and 1 and 2 respectively. Levels 1 and 2 keep their word bank.
- Solved all 13 teaching exits and the three plant assessment items against the pupil text and teacher anchors. Checked each unit field against APPROACH.md, including accommodations, the private marking sheet, home languages, the bilingual family note and safeguards around eyesight, hearing and personal accounts. Actual host-class results are identified as sources to check.
- For 30 children, day 300 takes 2 + 6 + 3 + 18 + 1 = 30 minutes. Day 301 takes 3 + 3 + 18 + 5 + 1 = 30. Each oral block holds 15 turns of 72 seconds. On 302, 2 + (4 × 5) + 6 + 2 = 30. Marking 30 slips at 30 seconds each takes 15 minutes after class per check day.
- unitplan.py check returned `PASS docs/courses/english-language-development-grades-3-to-5/s16.md` and no Unit 16 section-file lines. The separate plan_facts.py re-render reproduced the ownership fault after the last edit.

Not checked: section plans, days, items.

The read found 10 FIRM. Fixed in the unit plan and re-checked:

1. Field 4 keys the code claim to the actual log.
2. The day 297 feather slip supplies the missing evidence.
3. The day 298 pad slip establishes equal trial conditions.
4. Field 5 schedules partner talk and identifies each student's slip as the evidence for item 1.
5. Field 2 gives the sentence routine a complete model for the paper-only route.
6. Field 4's passing recount gives both results.
7. The day 289 exit uses a fresh comparison and matching key.
8. Field 7 schedules the review recount for every student.
9. Field 7 supplies the unused retry record and anchors.

unitplan.py check: 0 failures on s16.md. Result after fixes: FAIL. The generated ownership statement still conflicts with the frame and progression.

<!-- read-hashes {"unit:english-language-development-grades-3-to-5:16": {"docs/courses/english-language-development-grades-3-to-5/s16.md": "49b84c9f1a1811ff"}} -->
