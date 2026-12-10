STATUS: PASS
Line: unit physical-education-grades-k-to-2 13

Lead read of unit 13, Dance to the beat (days 136 to 147), read in full through plan_facts.py against the frame row and the lines that name the unit, the scope section, course checks and shorter path, all 12 days.csv rows, the g1-dance-moves and g1-dance-ideas rows and one hop each way, the three named SHAPE codes, the PE approach, lens, STANDARD and UNIT-PLAN fields. I opened the three earlier contributor reports first. Every FIRM they fixed in s13.md still stands fixed: the water break, the one-exchange conduct scale with a solo route, the reachable-tap alternative to the heels, paper scarves from day 137, the day 144 two-dance join, the high and low prompt, and the taught slide. As found, the authored unit plan has no FIRM. The two faults that failed the earlier reads are in generated field 2 lines, not in s13.md. One says the review code ~SHAPE.S3.2.5 is "begun here". The other says "the frame names no model", although cue-words should be carried. They come from frame.md line 27 calling every `~` code "begun" and from the frame's cue-words row reading "Every later unit". Neither can be fixed in s13.md, so both are listed for the layer above. The s13.md prose already names unit 10 as owner and teaches the cue-word card through day 143.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s13.md:61 | SOFT | Day 136 exit | The exit can be met at one steady tempo, while the day also moves to a fast and a slow beat. | Let the fresh pulse change speed once during the step-and-clap phrase. |
| s13.md:109 | SOFT | Source credit | The La Raspa credit names the institute hosting the PDF. An earlier read reports the title page names Mexico City's federal education authority as issuer (not reopened here). | Confirm the issuer on the title page and credit it, keeping the link. |
| s13.md:87 | SOFT | Check timing | One minute to scan five children's repeated two-source patterns at once is tight. It fits 3 x 3 = 9 of 16 minutes, but leaves no retry inside the visit. | Let a child who needs a repeat take it in the 7 spare focus minutes. |

Counts: 0 FIRM, 3 SOFT.

For the layer above:
1. frame.md:27, replace "A row's `~` codes are begun in that unit and named in What students learn with their owner." with "A `~` code on a day is begun there or used again in a new setting after its owner (scope-and-sequence.md line 18); What students learn names its owner." scripts/unit_skeleton.py (about line 1770) then labels a `~` code whose owner unit is earlier "used again in a new setting; owned in unit N", so field 2 renders ~SHAPE.S3.2.5 as "review, owned in unit 10" and not "begun here".
2. frame.md Models carried, cue-words row, last cell: replace "Every later unit (model_in of every motor row); goes on to grade 3" with "Units 2 to 22, every later unit (model_in of every motor row); goes on to grade 3". The renderer's unit_nums drops text in parentheses and cannot read "Every later unit", so unit 13's field 2 now says "the frame names no model".
3. frame.md:242, replace "it sits before the year-end check so the check samples it" with "it sits before the year-end check, which carries its dance record unscored", to match frame.md:271, the scope's course-check note and day 148.
For the layers below: none.

Checked:
- Day list: all 12 rows match days.csv word for word. Section 13.1 covers 136 to 147. Kinds are 4/4/1/2/1. Grade 1 school days 112 to 134, band 272 to 294, weeks 23 to 27.
- Codes per day, check items on 145 and 146 owned by 13.1, ~S3.2.5 as a single practice conduct mark (day 142, or 144 on the short path) per the day 145 note, respond 147. Short path 138 and 142 fold into 140 and 144, as the scope says.
- Retrieval on 136 (k-locomotor-basics, k-in-place, dance da-g1-elements) with an unscored baseline. Year-end 148 and 149 carry the dance record unscored. Handoff to unit 21 days 219 and 224 is confirmed in days.csv.
- Skill arc: teacher-watched first tries on 136, 137, 139 and 141. Changing tempo, level and leader follow, then three dances in a row on 143. The cue card goes away on 143, before the check.
- Items: one ask each, fresh drum phrases, look-fors with meeting and missing samples, and each kind matches its verb. Nine teaching-day exits.
- Time: teaching day 3+4+16+4+3 = 30. Check day 3 groups x 3 = 9 of 16 focus minutes, 15 children a day. Respond day 30.
- Safety: arm's length plus scarf, scarves below the face, hard floor, wet day, shade and water, dry land, partners without touching or gender roles, injury, private marks, no body talk. Cultural rules: named by place, no costume, sensitivity read before naming, swap condition.
- APPROACH fields (standards in own words, cues, setting ladder, outcomes, low-equipment and wet-weather versions, family note in English and Spanish). The course has no DEFAULTS.md, and the plan makes no claim that it does. Origins: Seven Jumps from Denmark and the Netherlands, La Raspa from Mexico, both with sources.
- unitplan.py check: PASS s13.md, and no u13 section lines.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none.
unitplan.py check: 0 failures on s13.md. Result after fixes: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:13": {"docs/courses/physical-education-grades-k-to-2/s13.md": "62a2590625a4935c"}} -->
