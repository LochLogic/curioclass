STATUS: PASS
Line: unit physical-education-grades-6-to-8 18

I read docs/courses/physical-education-grades-6-to-8/s18.md in full, along with its plan_facts output. I judged it against the frame's unit 18 row and the frame lines naming the unit (the model carries, the hands-on rows, the leans on health, SEL and dance, and the mid-year and year-end checks). I also checked it against the scope's unit 18 section, the 64-session path and candidate table, days.csv days 231 to 241, 260 and 287, and the progression rows g8-fitness-dance-apply and g8-leading, one hop along assumes and hands_on. The plan agrees with the layers above on the day span, the kinds, the codes, the retrieval days 231 and 232 (no readiness check, which is right), the "posture" baseline on 232 repeated on 237, the conduct recorded on 236 and closed on 237, the one check day with all four leadership links, the respond day 238, and the handoffs to 239, 241, 260 and 287. The day list matches days.csv. Every timed block adds up for 30 students at 45 and at 35 minutes. No FIRM was found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s18.md:68 | SOFT | check minutes | On 237, five oral slots of 30 s per group cover all 30 students, yet "everyone else" answers in closure. It is also unclear who answers orally, and four links do not fit in 30 s. | Say the oral slots are for students who need an oral answer, and any unused slot goes to a performance retry. |
| s18.md:44 | SOFT | sample | Item 1a's meets sample fixes the order (side taps, then forward), but each student chose their own phrase order on 231. | Say "in the student's planned order". |
| s18.md:53 | SOFT | item design | Four scenes are matched to four labeled terms, so the last match can be found by elimination. The "how it helps" part still needs reasoning. | Add a fifth distractor scene, or ask for the term in the student's own words. |
| s18.md:113 | SOFT | tools | The plan says "Count aloud without music", while days.csv lets music play from the teacher's device. Not a contradiction, because music is optional. | Add "music optional". |

Counts: 0 FIRM, 4 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Header days, school days (378 to 389, which is 58 to 69 in grade 8), weeks and kind counts.
- The day list matches days.csv (unitplan.py PASS, and read by eye).
- Codes per day; the carried ~S1.8.2, S1.8.3 and S1.8.4 claims; S3.8.10 grepped in shape-pe-2024.txt.
- Retrieval rows against days.csv `retrieves`. Team talk is quoted word for word from the scope's shared card.
- The skill arc goes phrase alone, then planned week, then routine and circuit. Each first try and first lead is watched. Both cards are withdrawn before the last round of 235.
- Items 1a to 1c, 2 and 3a to 3d: one ask each, look-fors, meets and misses samples, new cases.
- Minutes, with the arithmetic: the daily 45, 232 (4 + 15 + 3 = 22), 234 and 236 (15 + 9), 237 (6 x 230 s = 23 min), and the 35-minute versions of 232, 237 and 238.
- APPROACH unit fields, EL words and frame, seated versions, injury roles, sensitive ground (no body measures, private grouping, leading only a small group).
- Safety and space: arm's length, traction, heat, a bare room, dry land.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s18.md. Result after fixes: PASS.

<!-- read-hashes {"unit:physical-education-grades-6-to-8:18": {"docs/courses/physical-education-grades-6-to-8/s18.md": "0d0b009c2ff9a6d4"}} -->
