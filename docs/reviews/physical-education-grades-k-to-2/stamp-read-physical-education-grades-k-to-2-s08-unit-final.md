STATUS: PASS
Line: unit physical-education-grades-k-to-2 8

Read docs/courses/physical-education-grades-k-to-2/s08.md in full with its plan_facts output, against the frame's unit 8 row and lines naming it, the scope's unit 8 section, assessment pattern, shorter path and course-level checks, days.csv days 81 to 90 (and 123, 124, 137, 151, 161, 213, 220 to confirm "Comes back"), progression rows g1-travel-ways, g1-move-words, k-locomotor-basics, k-own-space, k-in-place, k-roll and the grade 2 rows they hand on to, the PE APPROACH, lens, UNIT-PLAN fields and the SHAPE codes. The plan agrees with the layers above on span, kinds (U4 F3 A1 C1 R1), codes, retrieval days, the check (all three S2.2.3 settings, as days.csv adds), conduct from day 88 practice, the 64-session folds and the safety controls; the day list matches days.csv word for word. No FIRM found. "Tools: None" with the frame's picture cards listed as supplies follows the course's house pattern.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s08.md:45 | SOFT | item clarity | "On the second, change the way you are going" can be heard as changing the travel pattern, not direction. | "On the second, change the direction you are going." |
| s08.md:93 | SOFT | time | 20-minute day 89: 45 seconds for 15 replies and ticks (9 s a child) and 20 s for three demonstrations. Tight. | Take the travel to 30 s and give replies 55 s, or note that missed replies move to day 90's opening. |
| s08.md:113 | SOFT | source | PEI pages 113 and 232 cited, link opens #page=120; the federal guidelines' page 92 sits in chapter 7 "Active and Safe" (starts p. 87) but is called "weather guidance". Neither page was confirmed in this read. | Align the page numbers with the link and call it "the federal activity guidelines' safety chapter, page 92 (source to check)". |
| s08.md:39 | SOFT | item design | Children reply in turn at the teacher's spot after one group demonstration; later children may hear earlier answers. | Have the rest of the group travel at the review station while each child answers. |
| s08.md:8 | SOFT | activity | Day 81: other groups "move on their spots" through six 2-minute baseline watches. | Send them to a familiar review station. |

Counts: 0 FIRM, 5 SOFT.

For the layer above: none
For the layers below: plan_facts.py tilde-code text calls ~SHAPE.S3.2.4 "begun here; owned later", but it is a unit 1 review code (tooling).

Checked:
- Span, section 8.1, kinds, codes, retrieves (81, 84, 85), assess day 89, respond day 90 against days.csv; day list word for word (script compare).
- Check items: one ask each, new case, look-fors and two samples, taught before assessed (direction day 82, level day 84, object paths day 85, zigzag day 81); cards withdrawn day 87.
- Time: day 89 2+3+3+18+2+1+1 = 30, visit 20+50+30+80 = 180 s; 20-minute version 1+1+1+1+2+2+12 = 20, visit 15+40+20+45 = 120 s; day 90 2+3+4+17+2+1+1 = 30.
- Shorter path: 83 and 86 into 88; 83 alone into 86, per the scope rule.
- Safety: one-way then two-way after the space check, no races or contact, surfaces, heat, wet weather, empty room, medical needs.
- "Comes back" days 123, 124, 137, 151, 161, 213, 220 confirmed in days.csv.
- APPROACH unit fields present; unitplan.py check. One web fetch (two calls) on the federal guidelines PDF; page 92 text not reached.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s08.md. Result after fixes: PASS.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:8": {"docs/courses/physical-education-grades-k-to-2/s08.md": "e542af35d68130fa"}} -->
