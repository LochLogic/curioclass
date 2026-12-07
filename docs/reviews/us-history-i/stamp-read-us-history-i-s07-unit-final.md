STATUS: PASS
Line: unit us-history-i 07 (trusted final read)

Read cold: docs/courses/us-history-i/s07.md in full (days 110 to 122), against the frame's unit 7 row, seams, cross-subject and sensitivity lines, the scope and sequence's unit 7 section and course-level checks, days.csv rows 109 to 123, the progression rows us1-industrialization and us1-immigration (with their assumes wh2-industrial-revolution, wh2-industrial-cities, wh2-imperialism-impact), the social studies lens, DEFAULTS.md and the MA codes T6.1, T6.2, T6.4. As found the plan agreed with the layers above on day span, sections, kinds, codes, assessed and respond days, retrieval days, safety controls (no family immigration stories, Rock Springs named plainly, no slurs, no strike reenactment) and minutes (day 121: 10 + 12 + 23 + 5 = 50; day 122: 5 + 10 + 15 + 10 + 10 readiness = 50). Two FIRMs: one data-filled day-list cell did not match days.csv, and one exit key contradicted the plan's own assessment. Both fixed; the read passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/us-history-i/s07.md:188 | FIRM | mechanical field against data | Day list (marked "from days.csv") note reads "ss5-women-suffrage"; days.csv day 122 and the progression id read "ss5-womens-suffrage". | Changed to "ss5-womens-suffrage". Done. |
| docs/courses/us-history-i/s07.md:85 | FIRM | plan contradicts itself | E118 key says "Rock Springs is left to day 121 evidence", but no day 121 item (items 1 to 3) uses Rock Springs, and the goal map (line 103) teaches it on 118. | Replaced with "Rock Springs is taught in the lesson and kept out of the exit." Done. |
| docs/courses/us-history-i/s07.md:51 | SOFT | one ask | Item 1 bundles three asks (explain causes, draw the supply shift, name a model limit). | Section plan may split it into 1a and 1b with the same ten minutes. |
| docs/courses/us-history-i/s07.md:79 | SOFT | key beyond prompt | E112 key requires "the law's enforcement limit", which the prompt does not ask. | Add "and what could the law not do at once?" or drop that part of the key. |
| docs/courses/us-history-i/s07.md:77, 81, 82 | SOFT | one ask | E110, E114 and E115 each carry two asks. | Section plans keep one ask per exit. |
| docs/courses/us-history-i/s07.md:138 | SOFT | routing | Response groups route "union membership (day 114 exit)" to error J, but E114 tests error E and no exit or item probes J. | Route J from the day 114 practice, or add a membership detail to E114. |
| docs/courses/us-history-i/s07.md:57 | SOFT | source to check | Carnegie's wartime rail-demand passage placed in chapter IX (Bridge-Building); chapter VIII covers the Civil War period. Not verifiable here (archive unreachable). | Confirm the chapter when the excerpt is cut. |

Counts: 2 FIRM, 5 SOFT.

For the layer above: none.
For the layers below: section plans must cut and verify the still-unchosen cards (C2 photograph, C3 commission passage, 1880s Irish letter, Korean account, railway table) and recheck the item 3 key against them before production, as the plan already says; Italian and Eastern European teaching sources for 116 are not yet chosen.

Checked:
- Day span 110 to 122, sections 7.1 and 7.2, kinds count, weeks 22 to 25, codes per day, assessed day 121, respond day 122 with unit 8's readiness in its last ten minutes; day list compared cell by cell with days.csv.
- Retrieval days 110, 111, 113, 116 against days.csv notes, frame seams and scope; no readiness check (none in scope).
- Compelling question matches the frame; supporting questions add up; strikes and exclusion carry more than one account.
- Assessment parts against the MA code text; each exit on a new case after teaching; exit kinds against goal verbs.
- Facts: Sherman Act sections 1 and 2 (1890), Edison patent 223,898 (1880), Exclusion Act 1882 to 1943, Rock Springs 1885, Strike Commission report title, Holt 1906 narrators, Allen 1902 and Korean migration to Hawaii, 1911 Immigration Commission.
- Minutes for days 121 and 122; sensitivity controls; paper path; unitplan.py check.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s07.md:188, day list note "ss5-women-suffrage" corrected to "ss5-womens-suffrage" to match days.csv.
2. s07.md:85, E118's false "Rock Springs is left to day 121 evidence" replaced with "Rock Springs is taught in the lesson and kept out of the exit."
unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.

<!-- read-hashes {"unit:us-history-i:7": {"docs/courses/us-history-i/s07.md": "26ef9488ddfa2eb1"}} -->
