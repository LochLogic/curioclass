STATUS: PASS
Line: unit psychology 15

I read docs/courses/psychology/s15.md in full with its facts from data (plan_facts.py). I judged it against the frame's unit 15 row and every line naming the unit, the scope's unit 15 section and course-level checks, the days.csv rows 139 to 160, the progression rows psy-abnormality-perspectives and psy-disorder-categories, and the shared context. The day span (141 to 150), the one section (15.1), the kinds (8 understanding, 1 check, 1 respond), the goals, skills and codes per day, and the assessed day (149) all match the layers above. The day list matches days.csv word for word (the only difference is a trailing space at the end of the notes for 143, 149 and 150 in the CSV). Readiness is "none", as the scope says, and day 140 carries the counselor alert and the notice. The safety controls match the frame and the rows: no acting out, no diagnosis, no disclosure, suicide named only as a risk on 146 and 147, self-harm only as a reason to get help, the eating-disorder limits on 148, "psychomotor slowing", help printed on every page, and the notice rules for students under 18 and 18 or older. I checked the dated figures against the live agency page: any mental illness 23.1%, treatment 50.6% and serious mental illness 6.0%, all from 2022. The sitting fits its minutes: 5 + 19 + 12 + 12 + 2 = 50. The model answers come to about 173 words for items 1 to 6 in 19 minutes, 75 for item 7 in 12 and 107 for item 8 in 12, and short phrases are accepted. Student print on 149 is about 410 words, under the cap of 450. Verdict as found: no FIRM. The SOFTs below are about weak item design.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/psychology/s15.md:49 (used by line 56) | SOFT | item gives answer away | Card B states both readings of the pause and the reason they differ ("where conversation usually continues"), so item 2 can be answered by copying. | Replace "Across the ridge, where conversation usually continues, the pause can suggest worry." with "Across the ridge, visitors sometimes take the pause as a sign of worry." |
| docs/courses/psychology/s15.md:49, 59 | SOFT | item gives answer away; two asks | Card B lists the person, family and valley effects that item 5 asks the student to trace, and item 5 joins two asks (effects, and the limits of C). | Give B one fact (the maker's lost focus) and let the student infer the family and community effects; or split item 5 into 5a and 5b. |
| docs/courses/psychology/s15.md:62 | SOFT | case not new (rule 4) | Item 8 ("a short glossary for a new exhibit") repeats the glossary and exhibit story of the exits on 145 to 147, so remembered exit answers pass it. | Set item 8 in another frame, such as a help-line volunteer's briefing card, with the same look-fors. |
| docs/courses/psychology/s15.md:61 | SOFT | one ask | Item 7 holds about nine asks. That is defensible for the full performance, but it is hard to score as one item. | Number its parts 7a (design), 7b (results) and 7c (reply to the editor) to match the two rows in field 7. |
| docs/courses/psychology/s15.md:148 | SOFT | exit gives answer away | The 141 exit stem states both interpretations ("signals welcome locally but would mark an emergency back home"). | Cut the second sentence to "A visitor from elsewhere calls a sung greeting alarming." |
| docs/courses/psychology/s15.md:119 | SOFT | wording | "Tools: None" sits beside the frame's unit 15 tool, a case-vignette reader, which the next sentence then names. | "Tools: the case-vignette reader on 145 (light, print only; practice with feedback)." |
| docs/courses/psychology/s15.md:125-127 | SOFT | field form | Field 9 holds the full bilingual note, where UNIT-PLAN field 9 asks for a one- or two-sentence summary (the note itself goes in family.md). | Move the two notes to family.md when the days are written, and keep a summary line here. |
| docs/courses/psychology/s15.md:136 | SOFT | source quality | Kappa is defined from a software library's reference page. | Define kappa from the Method Matters abstract or an open statistics text. |

Counts: 0 FIRM, 8 SOFT.

For the layer above: none. (Optional and cosmetic: days.csv notes for days 143, 149 and 150 end in a trailing space.)
For the layers below: none. No u15-*.md section plan exists yet, and unitplan.py check prints no line for one.

Checked:
- Header, day span, weeks 29 to 30, kinds and section against days.csv and the scope.
- Day list against days.csv, cell by cell, with a script.
- Compelling question (the frame's wording), hook, supporting questions with their days, closing answer on 148 with its two sources.
- Each code's verb against apa-hs-psych-2022.txt (all eight match).
- Every part of the standards covered on 149, each item taught before 149, items and look-fors with a Meets and a Miss sample, error letters, field 7 component table, timing arithmetic on 141 to 150, student print on 149.
- Safety and sensitivity controls against the frame, the progression notes and the days.csv notes.
- Facts: the NIMH 2022 figures (checked on the agency page), DSM-5-TR 2022, Engel 1977, Moncrieff 2022 and the details of the Chmielewski 2015 study. I could not open the abstract (PubMed and Europe PMC were blocked), so those details rest on the plan's citation and my memory.
- What APPROACH-SOCIAL-STUDIES.md says a unit carries: field 2 parts, check-set addition with its source, held-back packet labeled A to C, field 7 table, field 10.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none.
unitplan.py check: 0 failures on s15.md. Result after fixes: PASS.

<!-- read-hashes {"unit:psychology:15": {"docs/courses/psychology/s15.md": "3e8a6d5f5674ca65"}} -->
