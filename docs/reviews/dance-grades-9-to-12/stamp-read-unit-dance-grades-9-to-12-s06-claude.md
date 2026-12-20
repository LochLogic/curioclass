STATUS: PASS
Line: unit dance-grades-9-to-12 06

I read docs/courses/dance-grades-9-to-12/s06.md in full, with its merged view (plan_facts.py), against the frame (course brief, unit 6 row, safety, scored evidence, leave-out), the scope and sequence (Level 2 head and unit 6), days.csv days 159 to 168 and the portfolio days 205, 238, 281 and 317, the da-g10 progression rows, APPROACH, STANDARD, UNIT-PLAN and AGENTS "Reads and stamps". unitplan.py check prints PASS for s06. The Day list matches days.csv word for word. The header's day counts, school days and weeks are right. The unit owns no id, and the plan says so and scores none. The day 165 timing adds up: 3 + 7 + 18 (six groups of five at 3 minutes) + 10 + 4 + 3 = 45. Sinfonietta's facts are right: Kylián, born 1947 in Prague, living; 1978; Nederlands Dans Theater; Janáček. Its rights line is "described and linked". Safety, consent and the placement-without-penalty rule are all present. Verdict: no hard fault, so PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:41, 44 | SOFT | data-agreement | days.csv day 165 says placement is scored against "the Level 1 year-end check and unit 5's guide". The plan names only the year-end guide. No unit 5 (staging or connecting) look-for appears in the scoring guide. | Add to look-for 3: "with one unit 5 concert look-for (etiquette and the use of the performing space) seen in the phrase, for placement only". |
| s06.md:74 | SOFT | timing | Day 166 runs 3 + 7 + 23 + 9 + 3 and names no cool-down after the dancing retries. The frame requires a cool-down after every dancing session. | Write "goal-setting, cool-down and reflection 9" in the day 166 split. |
| s06.md:74 | SOFT | one-adult | "~15 min" after class to read 30 statements and 30 analyses with motif sheets is about 15 seconds a piece, which is not credible. | Write "about 45 minutes after class (30 students × about 90 seconds)". |
| s06.md:18, 51 | SOFT | other | Day 165 mixes a showing with a written sitting. The frame's "Scored evidence" says the two are "never mixed on one day". days.csv requires both, so the fault is in the layer above (see below). | None in the plan. |

Counts: 0 FIRM, 4 SOFT.
Data fixes for the lead: none.
For the layer above: in the frame's "Scored evidence" bullet (frame.md line 133), "Two kinds of check day, never mixed on one day" conflicts with the frame's own unit 6 row and with days.csv day 165 ("each Level 1 phrase re-danced for the class; a short statement and a written analysis"). The unit 11 review likely has the same conflict. Exact change: add "except the Level 2 and 3 review units' placement day (units 6 and 11), which runs a short showing and a ten-minute written item".
Checked / not checked:
- Checked: unitplan.py check; the Day list against days.csv 161 to 166; kind counts; day 165 timing arithmetic; the Sinfonietta facts; the frame's unit 6 row and leave-out; the Level 1 model ids against the frame's models table; consent and recording lines; the comes-back days 168, 208, 244, 284, 205, 238, 281 and 317.
- Not checked: the NDT and Kylián pages live (from knowledge, not fetched); the safety PDFs.
The read found 0 FIRM. This is a no-edit final: nothing was changed.

<!-- read-hashes {"unit:dance-grades-9-to-12:6": {"docs/courses/dance-grades-9-to-12/s06.md": "8f22d595f817fc74"}} -->
