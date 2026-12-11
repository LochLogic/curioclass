STATUS: PASS
Line: unit physical-education-grades-6-to-8 2

Lead read of Unit 2, Fitness parts and the warm-up (days 14 to 24, section 2.1). I read the whole plan and its rendered facts against the frame row and the lines that name unit 2, the scope's unit 2 section and "How the band runs", the days.csv rows for days 14 to 24, the progression rows g6-fitness-parts, g6-stretch-types and g6-skill-fitness-technique (plus g5-fitt and g6-rules-safe, one hop), the four named indicators, and the PE APPROACH, lens, STANDARD and UNIT-PLAN guidance. I also read the two earlier contributor reports. All the FIRMs they fixed in the plan still hold. The ones they left open are faults in the generated facts view (field 4 puts four retrievals on day 24, field 5 applies the 8-minute budget to all items, field 2 labels S3.8.7 "whole standard", field 8 says "none named"). Those are generator notes, not faults in this plan. I found one new FIRM: the plan's surface rule contradicted the frame's Required access line. I fixed it. Verdict after the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:92 | FIRM | Safety control vs layer above | The plan required a "yielding" surface and sent all four drills off any "dry hard floor". The frame (Required access) and every days.csv note name a gym floor, carpet tiles or dry grass as the right surface. A gym floor is a hard floor, so a teacher in a gym could read the plan as forbidding the drills there. That contradicts the frame and can stall days 16 to 23. | Name the frame's surfaces ("a gym floor, carpet tiles or dry grass, as the frame names"). Keep the grounded-warm-up fallback for "concrete, asphalt or another unyielding floor". Fixed. |
| s02.md:24 | SOFT | Timing | Day 15 runs the FITT and pulse retrieval inside a 6-minute instant activity (U6). The scope's pattern gives about 8 minutes. | Say day 15's instant activity runs 8 minutes, with the focus at 22. |
| s02.md:35 | SOFT | Cue given away | Item 1a's "one foot in each box" supplies part of the cue that 1c then asks for (contributor SOFT, still open). | Ask 1c before giving 1a's directions. |
| s02.md:42 | SOFT | Day cell | Item 6's Day cell says 23, but the observation is on day 22. | Write "22, close on 23". |
| s02.md:90 | SOFT | Supplies | The frame's $5 tape cost is not shown to the teacher. | Add "about $5 of tape, or existing floor lines". |
| s02.md:41 | SOFT | Cue in stem | Item 5's stem ("your breathing has eased") points toward the static answer. | Drop the breathing clause and keep "last round has ended". |

Counts: 1 FIRM, 5 SOFT.

For the layer above: data/plans/physical-education-grades-6-to-8/days.csv, day 23, codes: replace `SHAPE.S3.8.7` with `~SHAPE.S3.8.7`. The frame and scope call the conduct here a "S3.8.7 review" (owned by unit 1), and the scope's rule writes a review with `~` on the day it is recorded. Generator (scripts/unit_skeleton.py / plan_facts.py), not a unit fault: build field 4's retrieval rows from the `retrieves` cells only (day 15 g5-fitt, day 22 g6-rules-safe), so there are no day 24 entries; label field 5's 8 minutes as the knowledge task only; show `~` or review codes as review in field 2; and list the note-named supplies (tape ladders, activity sort cards) in field 8.

For the layers below: none.

Checked:
- All 11 day-list rows match days.csv word for word (school day, kind, goal, codes, note). Kind counts are 3/3/3/1/1, and section 2.1 owns every item.
- Skill arc: first tries are teacher-watched (coordination and speed on day 14, ladder, hop, reaction and power on day 16). The arc runs from stations to signals to a relay and reaction game on day 22. The cue card is withdrawn on day 22, before the check.
- Items: the sort key for 10 cases, the warm-up, cool-down and end-of-block stretch, the ladder cue and landing, and the conduct review. Each teacher-judged item has look-fors and meets/miss samples. The baseline on day 16 and the repeat on day 23 use the same landing cue.
- Time: teaching day 4+6+5+24+3+3=45. Check day 8+5+22+3+3+4=45, with 6×3:40=22:00 and 5×35 s=175 s (45 s spare per group). The 35-minute check is 8+3+21+3=35. Respond day 4+8+5+22+3+3=45.
- Safety: surface, clearance, heat, water, sun, dry land, no contact, private pulse, no body talk, injury roles. Both shortened-year paths keep one drill per part. Handoff days 25, 26, 49 to 51, 121 to 123 and 175 match the scope. There is no DEFAULTS.md, and the plan makes no false claim about it.
- unitplan.py check: PASS on s02.md, and no section-file lines for unit 2.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s02.md field 8 (Space): the surface rule now names the frame's surfaces (gym floor, carpet tiles or dry grass) and keeps the fallback for concrete, asphalt or other unyielding floors.
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:physical-education-grades-6-to-8:2": {"docs/courses/physical-education-grades-6-to-8/s02.md": "7694b2dfd116376a"}} -->
