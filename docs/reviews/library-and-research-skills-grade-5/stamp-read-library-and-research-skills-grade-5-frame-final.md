STATUS: PASS
Line: frame library-and-research-skills-grade-5 (trusted final read)

Read cold: docs/courses/library-and-research-skills-grade-5/frame.md in full, against its frames.csv and course-list.csv rows (library-5, grade:5), the nine grade 5 rows of data/progressions/library.csv and every grade 2 to 7 row they or the frame name (one hop), library-excluded.csv, APPROACH.md (kinds of day, plan fields, Sensitive ground, Pacing and dose), STANDARD.md sections 3 to 5, aasl-words.txt, aasl-2018.txt, CALENDAR.md and data/plans/calendar.csv, the grade 4 library frame's unit days and the health 3 to 5 frame's source-check card. The frame matches frames.csv (4 units, 30 days, 35 minutes, 1 a week, 30 weeks, year), places all nine owned rows once with correct owners, seams, handoffs and models, and its facts and safety controls hold. As found it FAILED on three FIRM internal contradictions: unit 4's revision day misnumbered in the seam table (and the seam rule's "second or third day" not covering it), unit 4's stated sitting total (27 minutes) not matching its parts (12 + 8), and page numbers in a credit listed as left out for grade 5 while unit 3's Check set adds offered them as a field. All three fixed in frame.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:143 | FIRM | internal contradiction (day reference) | Seam row puts the g4-revise-from-advice retrieval "inside the revision day (unit 4 day 4)", but unit 4's day list makes day 4 the draft inquiry day and day 5 the revision day | "unit 4 day 4" to "unit 4 day 5" |
| frame.md:131 | FIRM | internal contradiction | Seam rule says every retrieval opens the unit's second or third day, but the table puts unit 4's advice retrieval inside its revision day (day 5) | add "(unit 4's advice line sits inside its revision day, day 5)" after "second or third day" |
| frame.md:182 | FIRM | internal contradiction (minutes) | Unit 4 "End-of-unit evidence (about 27 minutes for 30)" but the written sitting's parts are 12 + 8 = 20 minutes (the product is scored on the share day) | "(about 27 minutes for 30)" to "(written sitting about 20 minutes for 30)" |
| frame.md:181 | FIRM | internal contradiction | Unit 3 Check set adds offers "its credit-with-page-number cell, as one optional field of the model", while the Check set read (line 121) lists page numbers in a credit as left out, to grades 6 to 8 | delete "; its credit-with-page-number cell, as one optional field of the model" |
| frame.md:70 | SOFT | source | "250 to 450 words" is attributed by placement to APPROACH.md section field 9, which names grade-level texts and a shorter set but no word range | mark the range as ours, provisional |
| frame.md:91-94 | SOFT | names | The frame names a national organization and its kit title; the frame itself says no organization's name goes on student, teacher or family pages, which holds, but the brief's no-company-names rule may want it as a description only | leave, or describe as "a national child-safety center's free grades 3 to 5 presentation" |
| frame.md:24 | SOFT | wording | Two back-to-back parentheticals "(its revision day ... inquiry day) (its split is in the check table)" | merge into one sentence |
| frame.md:76-79 | SOFT | precision | "no owned or carried code needs technology" while AASL.VI.A.1 (devices used responsibly) is carried in unit 2 | add "met on paper through the stop rule" |
| frame.md:52-53 | SOFT | precision | Host tasks bullet cites "unit 2, below" as the case where a host topic breaks the neutral rule, but unit 2's named host (ELA rainforest) is neutral; the non-neutral one is social studies' revolution sources, a lean, not the host | "(unit 2's social studies lean, below)" |

Counts: 4 FIRM, 5 SOFT.

For the layer above: none

For the layers below:
- Scope and sequence and unit 4's plan must number the revision day as day 5 (course day 25) and place the advice retrieval there.
- Unit 4's written sitting is budgeted at about 20 minutes; the unit plan may use the rest of the 29 working minutes for a second fresh try or settling.
- Unit 3's bibliography model stays without a page-number field (grades 6 to 8).

Checked:
- frames.csv: 4 units, 30 days, 35 minutes, 1 per week, 30 weeks, year; course-list rows `grade:5` = the nine grade 5 rows. frame.py: 4 units, 30 days.
- Days: 6 + 6 + 6 + 7 = 25 in units, + 2 check + 3 respond = 30; each unit's day list counts out (unit 1 to 3: show-me, show-me, practice, inquiry, assessment, respond; unit 4: show-me, three inquiry, revision, share, assessment). Weeks: units 1-6, 7-12, check 13, respond 14, 15-20, 21-27, check 28, respond 29-30, matching calendar.csv.
- Minutes: unit 1 sitting 8+10+8 = 26; unit 2 12+15 = 27; unit 3 13+12 = 25; unit 4 12+8 = 20 (fixed); year-end check 5+8+12+2 = 27; respond day 1 12+12+5 = 29; unit 1 inquiry day 15+8+6 = 29; unit 4 share 10 groups x 90 s plus questions, about 20, fits 29.
- Standards: six owned (IV.A.1, I.D.4, IV.A.3, IV.B.3, III.A.1, I.C.4) and twelve `~` match the rows; every `~` named with its true owner row (g3-research-questions, g4-search-more-kinds, g6-group-wiki, g3-safe-searching, g4-evidence-notes x2, g2-credit-line, g4-honest-use, g7-sources-disagree, g4-class-survey, g3-make-product, g4-revise-from-advice); quoted words match aasl-words.txt; all codes exist in aasl-2018.txt; no AASL text copied. Excluded file has nothing at this grade.
- Seams: all nine grade 4 assumes listed, with grade 4 unit days (1-6, 7-13, 16-21, 22-28) matching the grade 4 frame; no intra-grade assumes. Handoffs: every hands_on matches and each grade 6 row's assumes names it back; grade 6 ownership claims (I.D.1, IV.C.1, VI.A.3, II.A.2) true. Models: model_in/out of research-cycle, search-plan, citation, lateral-reading true for every row named.
- Out lines: filters grade 7 (g7-search-results), operators grade 9 (g9-databases-operators), citation style grade 7, note cards grade 6.
- Calendar: grade 5 core checks science 10/21/30, math 11/22/31, social studies 16/29, ELA 17/32; library checks in 13 and 28 avoid them; health in 28 allowed by CALENDAR.md rule 1 (specials). Host and lean days/weeks (science units 1, 5, 6; ELA units 2, 3; social studies unit 3; health unit 16) match calendar.csv.
- Pacing default (3 to 5: 30 sessions of 35 minutes, about 17.5 hours) matches APPROACH.md; health's source-check card wording matches the health frame; the NetSmartz resources listing exists at the URL given.
- Safety: paper path complete, stop rule, privacy, honest use without shaming, neutral case sets, unit 4 audience and home route keep APPROACH.md Sensitive ground items 1 to 5 and 8. Supplies sum $8+$10+$8+$9 = $35.
- frame.py check: 0 failures for this course.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. frame.md:143, seam table: now "Retrieval inside the revision day (unit 4 day 5): one log line for a piece of advice".
2. frame.md:131, seam rule: now "five minutes at the opening of the unit's second or third day (unit 4's advice line sits inside its revision day, day 5), never on day 1".
3. frame.md:182, unit 4: now "End-of-unit evidence (written sitting about 20 minutes for 30): the shared product ...".
4. frame.md:181, unit 3 Check set adds: now ends "Candidate: the continuum's grade 5 cells on notetaking chosen for the purpose and on organizing notes into an outline or mind map, at the notes step" (page-number clause removed).
`frame.py check`: 0 failures. Status flipped to PASS.

<!-- read-hashes {"frame:library-and-research-skills-grade-5": {"docs/courses/library-and-research-skills-grade-5/frame.md": "00af41611f06280b"}} -->
