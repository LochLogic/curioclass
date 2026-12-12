STATUS: PASS
Line: unit psychology 16

I read docs/courses/psychology/s16.md in full with its facts from data (plan_facts.py). I judged it against the frame's unit 16 row, the Seams, Models carried and Course-level checks sections, the scope's unit 16 and year-end check sections, the days.csv rows 150 to 160, the progression rows psy-treatment-types and psy-treatment-ethics-resources, and the shared context. The day span (151 to 158), the section 16.1, the kinds (6 understanding, 1 check, 1 respond), the goals, codes and assessed day 157 match. The day list matches days.csv word for word (apart from a trailing space at the end of the notes for 155, 157 and 158 in the CSV). Readiness is "none" and the help list is checked before 151, as the scope sets. Field 3's claim that day 159 samples THR.1.1 through conditioning and drug action matches the scope. The safety controls match the frame: medicines named by class with no doses or product names, no therapy technique practiced, no student asked about treatment, help on every page, forced treatment of gay people named plainly with "being gay is no disorder", and youth suicide figures dated with recovery shown. The facts I checked hold. The 2025 national youth survey, table 46, gives attempted suicide at 6% (fetched today). The Walkup 2008 trial figures (488 participants aged 7 to 17, 59.7 / 54.9 / 80.7 / 23.7%), Barkham 2021 (510 adults), Cipriani 2018 (522 trials), 988 since July 2022, the Massachusetts c.123 s.36B trigger and APA ethics standards 3, 4 and 10 agree with my knowledge. The sitting fits its minutes: 6 + 14 + 25 + 3 + 2 = 50, with about 61 model words for item 1 and 183 for items 2 to 6. Student print is about 276 words plus a list capped at 170, so 446, under 450. Verdict as found: no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/psychology/s16.md:54 (with 142, 163) | SOFT | case not new (rule 4) | Item 2's opioid-use-disorder shift worker repeats the story of the 153 teaching case and the 153 exit, and its Meets is nearly the exit's Meets. | Set item 2 on another condition from the readings, such as adult depression with a person who prefers talk therapy and has no evening transport. |
| docs/courses/psychology/s16.md:21, 23, 24 | SOFT | verbs | The verbs for THR.1.3 (Explain), THR.2.2 (Explain) and THR.2.3 (Describe and locate) differ from the standards file's verbs (Describe, Name, Name). The plan raises the demand and still covers each target. | Lead each line with the file's verb, e.g. "THR.2.2 Name legal and ethical duties and explain the limits on privacy." |
| docs/courses/psychology/s16.md:161 | SOFT | load | Day 151 asks 18 teaching minutes to cover six treatment families, the Barkham table, consent and assent, and help-seeking. It can be done, but it is dense for a teacher with no prep. | Move the consent and assent contrast into the 152 practice, where the evidence table is still out. |
| docs/courses/psychology/s16.md:49, 165 | SOFT | own-state method | The duty-to-warn example uses one state's statute. "Check local law separately" is there, but no second state is shown. | Add on 155: "Other states set different thresholds; some permit rather than require a warning." |
| docs/courses/psychology/s16.md:166 | SOFT | wording | "Present the CDC estimate under field 8": field 8 holds no estimate, only the safety and source-dating rules. | "Present the national youth survey estimate under the field 8 safety rules, checked December 12, 2026." |
| docs/courses/psychology/s16.md:32 | SOFT | wording | "Day 160 ... returns the list": the help list went home on 156, so this is unclear. | "Day 160 responds and revisits unit 14's action unscored; the help list stays with each student." |

Counts: 0 FIRM, 6 SOFT.

For the layer above: none. (Optional and cosmetic: days.csv notes for days 155, 157 and 158 end in a trailing space.)
For the layers below: none. No u16-*.md section plan exists yet, and unitplan.py check prints no line for one.

Checked:
- Header, day span, weeks 31 to 32, kinds and section against days.csv and the scope.
- Day list against days.csv, cell by cell, with a script.
- Compelling question (the frame's wording), hook, supporting questions with their days, closing answer on 156 from a reading and the local list.
- Each code against apa-hs-psych-2022.txt.
- Every target covered on 157 after teaching, Meets and Miss samples with error letters, field 7 component table, timing arithmetic on 151 to 158, student print on 157.
- Safety and sensitivity against the frame, the progression notes and the days.csv notes (151, 152, 154 and 156 flags).
- Facts and sources listed in the paragraph above.
- What APPROACH-SOCIAL-STUDIES.md says a unit carries, including the check-set addition (access to care on 154, with its source).
- unitplan.py check.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none.
unitplan.py check: 0 failures on s16.md. Result after fixes: PASS.

<!-- read-hashes {"unit:psychology:16": {"docs/courses/psychology/s16.md": "ae68a99d556db4e7"}} -->
