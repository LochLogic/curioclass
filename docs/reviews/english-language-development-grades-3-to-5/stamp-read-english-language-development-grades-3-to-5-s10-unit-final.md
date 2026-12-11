STATUS: FAIL
Line: unit english-language-development-grades-3-to-5 10

Read docs/courses/english-language-development-grades-3-to-5/s10.md in full with its plan_facts view, against the frame's unit 10 row and its lines (text map, claim chart, ss4-primary-source, course-level checks), the scope's unit 10 section, readiness table, shorter path and course-level checks, days.csv rows 178 to 195 (and 198, 211, 212, 232 to 234, 367, 368, 462), progression rows g4-ss-argue and g4-si-inform with their assumes rows g3-ss-argue and g3-si-inform, APPROACH.md, the ELD lens, AGENTS.md rules and the three WIDA codes. The day list matches days.csv cell for cell. Kinds, codes, help withdrawal (5 and 6 off SS after 183 and SI after 189, 3 and 4 from 190, 1 and 2 lose the cloze before 193), retrieval days 179 and 182, check days 193 and 194, respond day 195, and the returns agree with the layers above. Verdict as found: FAIL, with 2 FIRM. Day 179's minutes come to 36, and the header's school-day label contradicts days.csv. Both are fixed, so the result is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s10.md:115 | FIRM | minutes | "On 179 use 10 for retrieval and 4 for talk, keeping the other blocks" gives 2 + 6 + 4 + 10 + 4 + 10 = 36 minutes in a 30-minute day. | "On 179 use 10 for retrieval, 4 for talk and 4 to work with the source, keeping the other blocks (2 + 10 + 6 + 4 + 4 + 4 = 30)." (done) |
| s10.md:3 | FIRM | mechanical field | "school days 18 to 35" contradicts days.csv, where school_day is 178 to 195. Scope: school_day equals the course day, and the year's own day is school_day minus 160. | "grade 4 days 18 to 35" (done) |
| s10.md:55 | SOFT | item | Item 1 has partners say their comparisons aloud before each child writes an individual slip, so a child can copy what a partner said. | Have each child write the slip first, then share with a partner. |
| s10.md:44 | SOFT | layout | The day 193 heading repeats "End-of-unit assessment" and runs into the "Student sheet" paragraph with no blank line. | "**Day 193.** ..." followed by a blank line. |
| s10.md:131 | SOFT | family note | The note's frame ("The map shows ___. Another source shows ___.") is neither the class's main frame nor the exact level 1 and 2 cloze. | Use "My claim is ___. For example, the source says ___." or the cloze "The source shows ___. Another source ___." |
| s10.md:139 | SOFT | sensitivity | The frame's "a student may share if they choose" is not stated next to "never ... ask a child to represent one". | Add: "A student from Mexico or Canada may share if they choose." |

Counts: 2 FIRM, 4 SOFT.

For the layer above: none.
For the layers below: none found (section plans not opened).
Generator note (scripts/unit_skeleton.py, not a fault in the unit): the facts view lists g4-si-inform under "Progression skills owned" and flags WIDA.ELD-SI.4-12.Inform as an "owned code on no assessment day of this unit". The frame's unit 10 row owns no standard, and SI Inform is owned and assessed in unit 11 (days 211 and 212).

Checked:
- The day list against days.csv cell for cell, and the kinds, span and codes.
- Standards and limits against the frame and wida-2020-words.txt (carried SS ids; SI Inform reviewed here, owned in unit 11).
- Help-withdrawal days against scope "Help withdrawn" and the days.csv notes on 188, 190 and 194.
- Readiness and retrieval days 179 and 182, returns 198, 211 and 212, 232 to 234, 367 to 385 and 462, and the shorter-path cuts 186 and 192.
- The check sources' internal consistency, item keys, error letters, and the meets and not-yet samples at three entry points.
- Minutes: the teaching day, day 179, day 187 visits, days 193, 194 and 195, and marking (15 + 22.5 = about 38 minutes).
- The APPROACH fields: newcomer, long-term learner and disability notes, host-teacher note, change of audience (189), language talk (190), family note in English and Spanish, C16 line, setting, sensitivity and Spanish reads.
- unitplan.py check.

Not checked: section plans, days, items.

Late leans:
- g4-ss-argue on social-studies:ss4-primary-source (warn, week 13, after the unit): (a). The demand is already lowered, as the frame directs. The unit works from the research unit's own maps, photographs and records, and field 2 says the observer's record stands without the later primary-source lesson. Not FIRM.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s10.md:115 (field 7): day 179's minutes now come to 30 (2 + 10 + 6 + 4 + 4 + 4).
2. s10.md:3 (header): "school days 18 to 35" is now "grade 4 days 18 to 35".
unitplan.py check: 0 failures on s10.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:english-language-development-grades-3-to-5:10": {"docs/courses/english-language-development-grades-3-to-5/s10.md": "7b4c51ad2328148d"}} -->
