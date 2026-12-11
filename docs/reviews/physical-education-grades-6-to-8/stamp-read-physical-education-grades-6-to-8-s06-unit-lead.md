STATUS: PASS
Line: unit physical-education-grades-6-to-8 6

Lead read of Unit 6, Dances in many styles (days 66 to 79, section 6.1). I read the whole plan and its rendered facts against the frame row (the cultural-pick note "For the lead 5", the calm-steps and goal-cycle carried models, the year-end check row and the SEL and dance cross-subject rows), the scope's unit 6 section and band rules, the days.csv rows for days 66 to 79, the progression rows g6-dance-sequences and g6-express-variety (plus g5-gym-dance-sequence and g5-review-experiences, one hop), and the PE APPROACH, lens and UNIT-PLAN guidance. I also read the contributor report. Its three fixed FIRMs (the day 67 baseline timing, the item 2 explanation and the optional calm step) still hold. Its two open FIRMs are not faults in this plan. One is in the generated facts view (field 4 lists retrievals on day 79), which is a generator note. The other is a days.csv code (day 78 bare SHAPE.S3.8.1), which is a layer-above note. The plan itself calls S3.8.1 a review from unit 4, as the frame does. I found no new FIRM. Verdict: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:47 | SOFT | Transfer | Item 3's new activity break gives no condition, so a student can copy the preference straight from the private record (contributor SOFT, still open). | Give the break one condition, such as "a shared space with no equipment". |
| s06.md:30 | SOFT | Tight watch | In a 35-minute period the teacher watches three dancers' joins at once: ten trios at 24 s each fill the whole 4 minutes. That is possible but hard. | Watch pairs and let the rest finish in warm-up, or accept a later watch for unseen dancers. |
| s06.md:24 | SOFT | Handoff wording | "Dance returns in grade 8 units 18 and 22": unit 22's ginga is a capoeira step in a circle, more a cultural practice than a dance unit. | Write "Routines return in grade 8 unit 18, and a circle movement with music in unit 22." |

Counts: 0 FIRM, 3 SOFT.

For the layer above: data/plans/physical-education-grades-6-to-8/days.csv, day 78, codes: replace `SHAPE.S3.8.1` with `~SHAPE.S3.8.1`. The frame calls the conduct "S3.8.1 review" (owned by unit 4), and day 76 already writes it with `~`. Generator (unit_skeleton.py / plan_facts.py), not a unit fault: build field 4's retrieval rows from the `retrieves` cells only (both on day 67), so the forward reference in day 79's note generates nothing; show S3.8.1 as a review in field 2.

For the layers below: none.

Checked:
- All 14 day-list rows match days.csv word for word. Kinds are 4/3/4/2/1, and section 6.1 owns all four items. Retrieval and the "transition" baseline fall on day 67, conduct on 76, checks on 77 and 78, and response on 79.
- Cumbia stays a candidate: the plan teaches an original no-touch partner phrase until the sensitivity confirm, as frame "For the lead 5" and the scope require. There is no costume or imitation of a people, partners are set without gender roles, and showings are to small groups only. The calm-down card and the goal steps card match the SEL wording exactly.
- Skill arc: first tries are watched on days 66, 67 and 69. The arc runs from partner and formation changes to the group routine and small-group showing. The cue card is withdrawn on day 74, before the check. The day 77 sequence repeats the baseline cue with a new starting phrase.
- Items: each teacher-judged item has look-fors and meets/miss samples. Item 2 asks for an explanation of an observed change.
- Time: day 67 is 4+5+3+8+22+3=45, with 15 pairs×32 s=8 min. Days 76 and 77 are 4+5+3+6+24+3=45, with 6×4 min and 5 runs×24 s=2 min. Day 78 is 4+5+3+5+23+5=45. Day 79 is 4+5+3+5+25+3=45. The 35-minute versions are 1+4+4+21+2+3 and 4+4+4+16+2+5. Both shortened-year paths are handled.
- Handoffs: days 81, 94 to 96, 151, 162 to 174 and 175 to 189 match the scope. Space, dry floor, mobility aids, heat and water, privacy, body talk, the counselor and disclosure steps are covered, and both family notes are present. There is no DEFAULTS.md, and the plan makes no claim about one.
- unitplan.py check: PASS on s06.md, and no section-file lines for unit 6.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none.
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:physical-education-grades-6-to-8:6": {"docs/courses/physical-education-grades-6-to-8/s06.md": "69a87d5e11a5a1ee"}} -->
