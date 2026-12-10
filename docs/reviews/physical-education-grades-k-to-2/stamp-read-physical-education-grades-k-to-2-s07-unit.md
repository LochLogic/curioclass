STATUS: FAIL
Line: unit physical-education-grades-k-to-2 7

I read the stored and rendered unit 7 plan against the kindergarten frame, scope, day ledger, progression, four named indicator paraphrases, and the shared and PE planning guidance. As found, the day list was accurate, but the plan was a starter with no usable teaching sequence or assessment. Seven findings are fixed in s07.md. One FIRM remains in the facts supplied to every reader of the plan. The renderer calls two established unit 1 outcomes new to unit 7. Locations below refer to the original file except where labeled “rendered after fixes.”

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s07.md:15–16 (rendered after fixes) | FIRM | Standard ownership | The rendered entries for ~SHAPE.S3.2.3 and ~SHAPE.S1.2.2 say each is begun here and owned later. The frame's unit 1 row and the kindergarten progression assign them to k-share-space and k-jump-land in unit 1. | Make the shared facts renderer label a previously owned indicator as review. Unit 7 samples space-sharing in scarf practice and a landing in an animal jump. The stored plan now says so, but the generated entries still contradict it. |
| s07.md:10–17 | FIRM | Skill sequence | The title repeats the unit number. Prompts to the writer occupy the place of the frame's question, first watched movement, cue practice, withdrawal and independent routine. | Name the unit Moving and feeling. Model the day 71 animal walk and jump, watch the baseline, change the scarf tempo on day 73, use partner space on day 74 and withdraw the card on day 75 for the movement story. |
| s07.md:21–33 | FIRM | Handoff and retrieval | No prompts or repairs are provided for days 71 and 73. The field omits day 76 even though its retrieves cell names k-class-chances. The grade 1 handoff is blank. | Place each prompt and response on its ledger day, identify the preceding year-end check and trace k-express-feel to unit 14 day 154. |
| s07.md:42–46 | FIRM | End-of-unit evidence | All three item cells are blank. A teacher has no task, answer or observable distinction for the day 79 check, and no guide for the practice conduct mark. | Supply one expressive activity/feeling prompt, one two-benefit prompt and one fixed-spot animal jump. Give each a private teacher guide, contrasting samples and accessible response modes. Carry one space-sharing mark from practice. |
| s07.md:48 | FIRM | Teaching-day evidence | The eight teaching days have no goal map. There is no way to tell what evidence of the daily goals to gather before the check. | Add all eight goal verbs, exit kinds, fresh exit tasks and distinct practice tasks, including the anonymous wall contribution on day 77 and landing watch on day 78. |
| s07.md:54–62 | FIRM | Marking and response | The only error is a placeholder. The plan gives no way to mark 30 children or turn their marks into practice on the separate respond day. | Link five observable errors to repairs. Use six 3-minute visits on day 79, then six review stations and an individual retry on day 80. |
| s07.md:66,74–76 | FIRM | Safety, access and sources | The day notes require a soft floor. The plan leaves a wet-day teacher with no hard-floor alternative and no guidance for an injured child or a deferred landing observation. The source and sensitivity fields are blank. | Specify feet-down practice on hard floors, a later soft-surface landing watch, space and equipment checks, the nurse/family plan, reset roles, private feeling choices and the sources for these controls. |
| s07.md:70 | FIRM | Family access | A writer prompt occupies the entire field. Neither language provides the short home activity required by the PE approach. | Give families a clear-space animal-walk break in English and Spanish with a feeling chosen by the child. |

Counts: 8 FIRM, 0 SOFT.

For the layer above: The frame, scope, days.csv and progression already agree. In the shared facts rendered by plan_facts.py, replace “begun here; the full expectation is owned and assessed later” for these two unit 7 entries with “review from unit 1.” Use the earlier owner to distinguish review from preparation for a later owner. Re-render unit 7 and confirm both entries before another contributor read.

For the layers below: none.

Checked:

- Compared all ten day-list rows word for word with days.csv. Section 7.1 spans days 71 to 80, with two Understanding, five Fluency, one Application, one Check and one Respond. All ten rows place k-express-feel. Day 79 alone carries the unit assessment flag. The K year-end window precedes unit 7.
- Checked the three retrieval days, the shorter path, the handoff to g1-together-favorites, and the four codes against their standard paraphrases. The plan teaches the owned outcomes before scoring them. There is no course DEFAULTS.md.
- The ledger goal calls for “skill task, soft landing in an animal jump; knowledge prompts: one activity and one feeling; two ways moving helps me feel well.” The frame's unit 7 row also calls for “shares space with words in the scarf dance.” The three items belong to 7.1. Conduct comes from practice. The child's own unscored day 71 landing supplies the comparison.
- Checked the timing for 30 children. Five individual turns at 30 seconds plus a 30-second change make 3 minutes. Six visits take 18 minutes. The remaining 12 cover opening, warm-up, extra response time and closure. Day 80 separately uses 5 + 18 + 4 + 3 = 30 minutes. Timing is a plan estimate.
- Checked setup without equipment, dry and wet surfaces, partner spacing and swing clearance, heat and water breaks, medical restrictions, body talk, emotional privacy and school counselor access. The scarf dance is an original classroom improvisation with no cultural attribution. The unit is on dry land.
- Initial unitplan.py output for s07.md reported TODO(writer) at rendered lines 26, 27, 28, 29 and 32, followed at 33 by “... and 18 more TODO(writer) lines.” It flagged the Spanish note at 101, printed FAIL for s07.md (7), and separately flagged the missing Goal map under exit-kind. After fixes it printed `PASS docs/courses/physical-education-grades-k-to-2/s07.md`. Neither run named a unit 7 section file.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Title and field 2 now teach the question, motor cues and independent routine on the assigned days.
2. Fields 3 and 4 now place the handoffs, retrieval prompts and immediate repairs.
3. Field 5 now gives the three day 79 items, their criteria, accessible responses and the conduct observation.
4. Field 5 now maps all eight teaching-day exits to their goals.
5. Fields 6 and 7 now connect marks to repairs and fit the two days into separate 30-minute budgets.
6. Fields 8 and 10 now specify supplies, safe alternatives, sensitivity controls and sources.
7. Field 9 now gives the home activity in English and Spanish.

unitplan.py check: 0 failures on s07.md. Result after fixes: FAIL. The incorrect generated ownership statement remains.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:7": {"docs/courses/physical-education-grades-k-to-2/s07.md": "242b216d79f2399f"}} -->
