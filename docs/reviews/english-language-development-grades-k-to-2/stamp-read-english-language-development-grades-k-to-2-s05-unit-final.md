STATUS: PASS
Line: unit english-language-development-grades-k-to-2 5

Read cold: docs/courses/english-language-development-grades-k-to-2/s05.md in full (with plan_facts.py), against the frame's unit 5 row, course brief, seams, models, course-level checks, cross-subject leans and sensitivity lines; the scope and sequence's unit 5 section, course-level checks and shorter path; days.csv days 114 to 135 (all columns); progression rows k-ss-inform and k-si-argue and their hands_on rows (g1-ss-inform, g1-ss-argue, g1-si-argue); the three WIDA codes in wida-2020-words.txt; APPROACH, UNIT-PLAN, the ELD lens and rubric criteria. As found, the unit plan agrees with the layers above: 22 days, kinds 6/6/7/2/1, hosts, codes, retrieval days (114, 115, 120), the withdrawal days (5 and 6 after 118 and 125; 3 and 4 on 130; 1 and 2 lose the cloze, keep the bank), the change of audience (118, then 126 and 127), the self-check (129), the class vote (125, 128), the year-end carry, the shorter path (day 119) and the family-work safeguard. The end-of-unit assessment covers all three codes with new cases, one heard item keyed with distractor meanings, and look-fors with two samples per entry point for every judged item. Every part fits its minutes. Verdict as found: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s05.md:98-102 | SOFT | sources | The error register's Source column names the item or row where each error shows, not where the reason comes from. The reasons are the writer's own judgment. | Add "reasons from memory" to each Source cell, or put one line under the table: "Reasons and repairs are from memory." |
| s05.md:11 | SOFT | late lean | "If the host starts later, stay with class jobs until it opens" is unclear when social studies' goods and services opens in week 27, as the reference year has it. Read literally, days 122 and 123 would drop goods and services, but items 2 and 3 still sample making and repairing. The plan already names a good and a service on day 122 itself. | Change to "If the host starts later, teach the two words on day 122 with class jobs (a snack made, a door held) and leave the host's examples until it opens." |
| s05.md:106 | SOFT | time | On day 133, dictating labels for item 2 (levels 1 and 2) competes with the 20 conference minutes. About 10 dictations at roughly 20 seconds each take 3 to 4 minutes, so they fit the 5 spare minutes. The fit is tight but it works. | Optional: "take dictations first, before the conferences start." |
| s05.md:124 | SOFT | field 10 | APPROACH field 10 asks the plan to say what is from memory. Field 10 does not say it (the error reasons and the "Language Dive" description come from local pages or from memory). | Add "From memory: the error reasons in field 6." |
| s05.md:46 | SOFT | item | Item 2 at levels 5 and 6 ("alike or different") asks for a comparison of two making jobs. Comparison practice in the plan is mostly on helpers (field 2, levels 5 and 6), not on materials and products. It is taught in substance, but no day names it on goods. | Optional: on day 123 let levels 5 and 6 compare the baker and the knitter. |

Counts: 0 FIRM, 5 SOFT.

For the layer above:
- days.csv day 129: the goal ("say what 'because' does in a vote turn") is SI Argue, but the skills and codes name only k-ss-inform / WIDA.ELD-SS.K.Inform.Expressive. Suggested change: skills "k-ss-inform; k-si-argue", codes "WIDA.ELD-SS.K.Inform.Expressive; ~WIDA.ELD-SI.K-3.Argue".
- days.csv day 130: the goal includes "give a vote turn with a reason", but the codes list SS Inform only. Suggested change: add "~WIDA.ELD-SI.K-3.Argue" to codes and "k-si-argue" to skills.
- frame cross-subject row ssk-goods-services-money and the days.csv day 122 note say the host opens in week 25. On the reference year (school_year.py) it is first taught in week 27. Suggested change to the day 122 note: "Just in time: if social studies grade K unit 6 has not opened, the day names a good (a thing made) and a service (work done for someone) with class-job pictures."

For the layers below: none (no section file exists for unit 5; the unit is one merged document).

Checked:
- Day list matches days.csv word for word, 22 rows (script compare: kind, goal, codes, note).
- Header: days, weeks 23 to 27, kind counts, hosts (social studies K units 2 and 6 titles checked in that frame).
- Codes and own words against wida-2020-words.txt. The ~SI Argue id is carried, with the owner year (grade 3) named.
- Progression entry-point frames, words, model (text map review, claim chart introduced) and teacher note; hands_on band days 208 and 250 recomputed.
- Field 4: "Retrieval only", which matches days.csv (no readiness day) and the frame (kindergarten builds on nothing).
- Items 1 to 4: one ask each, new cases (lunch helper, potter and woodworker, bike and shoe repair, ball and net), no reuse of teaching cases, kinds match the verbs, taught before they are assessed, look-fors and two samples at each entry point.
- Minutes: day 133 is 5+3+20+2=30, day 134 is 3+20+5+2=30, each conference block is 15×1+5=20, day 128 is 30 turns×20 s=10 min, day 135 is 3+4×6+3=30, marking is 30 papers×1 min=30.
- APPROACH fields 2 to 10: host-teacher note, error register with repairs, response groups (at most four), supplies and setting, newcomer, long-term English learner and disability notes, the language-need line, family note in English and Spanish, sources, sensitivity and Spanish reads named.
- Safety and sensitivity: no task asks about family work; home language welcome; a reason counts in any language; no translating.
- unitplan.py check: PASS on s05.md.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

Late leans:
- note overlap-lean k-ss-inform on social-studies:ssk-goods-services-money (first taught week 27, unit 5 runs weeks 23 to 27): (c). The plan's day 122 already teaches "a good is a thing made, a service is work done for someone" itself, and no check item needs the host lesson. Suggested: add a "Just in time:" line to days.csv day 122's note (see For the layer above) and clarify s05.md line 11's "If later" sentence (SOFT above). Not FIRM: the day runs without the host lesson.

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:5": {"docs/courses/english-language-development-grades-k-to-2/s05.md": "274ba95aedd33b04"}} -->
