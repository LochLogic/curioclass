STATUS: PASS
Line: unit physical-education-grades-k-to-2 21

Lead read of unit 21 (Dance sequences, days 219 to 225). First I read the three contributor reports. Their FIRMs in the authored plan (safety, retrieval, assessment, exits, response, sources, family note, the day 220 exit and the item 2 scoring) were fixed in earlier passes and stay fixed. Their remaining FIRMs were all in the generated facts view: the reversed ownership of S1.2.15, the "frame names no model" line and the missing unit on the three-minute label. The fresh render now gets ownership right ("owned and assessed in unit 13"). The other two remain generator notes, not faults in the unit. I then read the whole plan with its facts against frame row 21, the scope section, days.csv rows 218 to 228, the progression rows and the three named codes. As found, the plan has no FIRM. The day list matches days.csv word for word. The skill arc runs from a teacher-watched solo try (219) through changed formations, facing and pace (221, 222) to partner teaching (223), and the card is withdrawn before the check. Both day 224 items use new cases and include look-fors and Meets/Miss samples. The timing fits 30 children. The Paw Paw Patch source line checks out against the live record.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s21.md:40 | SOFT | Item 1 prompt | “Give me your own short dance” does not say three moves or start and end shapes. This is defensible as cue recall, but a teacher may read it as underspecified. | Add after the prompt: “(The child recalls the card's cue; do not restate it.)” |
| s21.md:89 with 30 | SOFT | Day 219 minutes | Day 219 puts unit 20's response and two dance retrievals inside 3 minutes of instant activity. | Say the dance retrieval doubles as the 4-minute warm-up on day 219. |
| s21.md:79 | SOFT | Check timing | About 10 seconds for a start shape, three moves, an end shape and cue recall is tight. The visit still fits: 5 x 28 s = 140 s of the 180 s visit, and 3 + 4 + 18 + 5 = 30 minutes. | Let the 40-second slack absorb longer turns. Say so in one clause. |
| s21.md:96 (rendered field 2) | SOFT (generator note) | Carried model | The facts view says “the frame names no model for this unit.” Frame line 217 makes cue-words apply to every later unit, and both rows carry cue-words. Field 3 of the plan names it correctly. | scripts/unit_skeleton.py should resolve the frame's “Every later unit” cue-words entry. |
| rendered field 5 | SOFT (generator note) | Time label | “three minutes” is shown without “per group of five.” | Render “3 minutes per group of five, 18 for six groups.” |
| s21.md:52 | SOFT | Exit | The day 222 exit asks for a “new scarf phrase,” but the practice shape gives feedback on one shape at a time. The change in setting is light. | None needed. |

Counts: 0 FIRM, 6 SOFT.

For the layer above: frame.md:250, in the row 21 Ends clause, change “knowledge task shown while moving and said in one sentence, one movement and one scarf movement” to “knowledge task shown while moving and said in one sentence, one traveling move, one in-place move and one scarf movement”. This matches the same row's outcome, the scope (“S2.2.4 ... asked in traveling, in place and with an object”) and days.csv day 224. It is not blocking. Generator: the two facts-view notes above (scripts/unit_skeleton.py, scripts/plan_facts.py).
For the layers below: none.

Checked:
- Day list: all 7 rows match days.csv word for word. Section 21.1 covers 219 to 225 with kinds 3/1/1/1/1. School days 438 to 450 and weeks 24 to 26 match the scope. The shorter path keeps all seven days, as the scope says.
- Codes per day, ~S1.2.15 owned in grade 1 unit 13 (frame row 21, progression row 23), S2.2.4 in all three parts, S3.2.2 conduct (“Encourage and cheer on classmates”) from practice.
- Retrieval on 219 (unit 20 response, g1-dance-moves, g1-dance-ideas) and 220 (g1-move-words) matches days.csv. No readiness check is placed. Handoffs go to g3-dance-steps, g3-safe-movement and g3-key-parts. The unscored carry to the year-end check on 226 and 227, with response on 228, is correct.
- Skill arc and cue withdrawal (card away from the last try on 222). The baseline on 219 is repeated in item 1.
- Five exits, five closure pairs, and both items with look-fors, Meets/Miss and error letters A to E. Response on day 225 is 5 + 20 + 5 = 30.
- Timing: teaching day 3 + 4 + 18 + 2 + 3 = 30, at least 15 minutes moving (STANDARD.md 116: at least half the lesson at moderate to vigorous activity). Check day 30, response day 30.
- Safety: spacing, lanes, no touching, teacher-set partners with no gender roles, wet weather, hard floor, small room, heat and water, injury and medical needs, private feedback, paper-scarf path. APPROACH unit fields 2, 5, 7, 8, 9 (English and Spanish) and 10 are present.
- Sources: the Paw Paw Patch record (kodalycollection.org id 949) checked live. The Kodály Center at the University of Redlands lists it as Anglo-American, Midwest, double line, with a copyright notice. The plan's claims match. The Kinderpolka sheet was accepted from the contributor reads and not refetched.
- unitplan.py check: PASS docs/courses/physical-education-grades-k-to-2/s21.md. No u21 section-file lines.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s21.md. Result after fixes: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:21": {"docs/courses/physical-education-grades-k-to-2/s21.md": "68cf3cde289d281e"}} -->
