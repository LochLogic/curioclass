STATUS: PASS
Line: ss english-language-arts-grade-11 (trusted final read)

Read cold: docs/courses/english-language-arts-grade-11/scope-and-sequence.md in full and every row of data/plans/english-language-arts-grade-11/days.csv (scope columns only: day, stretch, unit, kind, goal, skills, codes, assess, school_day, note, retrieves), judged against frame.md, the course rows in frames.csv and course-list.csv, the 30 grade 11 rows of data/progressions/ela.csv (ela-excluded.csv holds no grade 11 code), the grade 10 ELA and Geometry day maps where the inventory cites them, data/plans/calendar.csv for the US History I, Physics and Algebra II seams, and the CCSS standards file. The structure is sound: 9 units, 160 days, every owned row placed, taught before it is assessed, and the arithmetic holds. The read found 8 FIRM faults. Six are frame or progression controls that the scope did not carry or that it contradicted: five missing content notes and one rule that grade 11 fades supports. The other two are a code-marking error and a retrieval-placement mismatch. All 8 are fixed in the scope's home. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 24; scope-and-sequence.md:186 | FIRM | safety | Frame unit 2 says to name the racism, religious generalizations, gendered labor and self-starvation in the Alcott sketch before reading. Neither day 24 (the first Alcott reading) nor the scope carries this. | Day 24 note appends "Before reading, name the sketch's racism, religious generalizations, gendered labor and self-starvation." The scope unit 2 paragraph adds the same control. |
| days.csv days 43 and 109; scope-and-sequence.md:220 | FIRM | safety | Frame unit 6 says to name the execution before Occom's sermon is read and to let students pass on its most distressing lines. Day 109 lacks this, and so does day 43, where the sermon is first read. | Days 43 and 109 append the execution note and the option to pass. The scope unit 6 paragraph names both days. |
| days.csv day 125; scope-and-sequence.md:228 | FIRM | safety | Frame unit 7 asks for a note before each Song of Myself section with sexual imagery (2, 5, 24) and names racial and disability labels. Day 125 reads sections 1, 2, 5, 6, 24 and 52 with no note. | Day 125 appends a note before sections 2, 5 and 24 (sexual imagery) and before the racial and disability labels in sections 6 and 24. The scope unit 7 paragraph says the same. |
| days.csv day 131; scope-and-sequence.md:236 | FIRM | safety | Frame unit 8 says to name Chinatown opium use (chapter IX), addiction, abuse, disability and the census death rates before reading. Neither file carried this. | Day 131 appends these items, named before reading. The scope unit 8 paragraph adds them. |
| days.csv day 144; scope-and-sequence.md:246 | FIRM | safety | Frame unit 9 says Franklin's satire holds a Native slur (rule XIX) that is omitted with a disclosed mark and never voiced. Day 144 and the scope lacked this. | Day 144 appends "The Native slur in rule XIX is omitted with a disclosed mark and never voiced." The scope unit 9 paragraph adds the same. |
| scope-and-sequence.md:50 (two sentences), :76; days.csv day 97 | FIRM | contradicts frame and progression | The frame and e11-reading-band say grade 11 keeps its routine reading supports all year and grade 12 fades them. The scope said "decreasing routine scaffolding" and "Begin fading routine supports in unit 6". The Scarlet Letter record said "Fade routine supports on evidence", and day 97 said "fade routine supports as evidence shows readiness". | Reworded so routine supports stay all year in grade 11 and grade 12 fades them. Day 97 now reads "keep routine supports before, during and after reading; grade 12 fades them." |
| days.csv days 24, 25 (RL.11-12.10) and 127 (L.11-12.4) | FIRM | code misuse | These unit rows list the parent code without `~`, which claims the band code is complete. The frame says every grade 11 row only starts its band code. | Changed to ~RL.11-12.10 (days 24 and 25) and ~L.11-12.4 (day 127). |
| scope-and-sequence.md:33 | FIRM | scope vs days.csv | The inventory gives the first retrieval of e10-rl-source-transformation as day 108. days.csv first retrieves it on day 43, which is right: unit 3 is the first unit to use e11-lit-american-periods. | Now reads "Retrieval day 43 before the first period reading, again day 108 for comparison and day 151 for versions". |
| days.csv day 130 | SOFT | precision | alg1-two-way-tables and geo-two-way-probability sit in `skills`. The `retrieves` column fits this lean better. The codes column claims nothing from math, and grade 10 ELA follows the same practice. | Accepted. Move to `retrieves` when the day is next edited. |
| scope-and-sequence.md:77 vs days.csv day 131 | SOFT | quantity | Riis chapter IV is "about 5,611" words in the scope and "about 5,640" (1,200 + 3,500 + 940) in day 131. Both are approximate. | Accepted. |
| days.csv day 11 | SOFT | kind | Kind is Fluency, but the goal revises writing (sequence.py note). | Accepted. |
| days.csv days 121 to 128 | SOFT | frame detail | The frame's unit 7 calls for Poe's prose returned for tone and for the Dickinson manuscript frog line set beside the 1891 printing. No day names either. | For the unit 7 plan. The Whitman catalog sentence routine was added to day 125 while that line was being edited. |
| days.csv units 3 to 9 | SOFT | routine placement | The scope (line 56) and e11-academic-words ask for three self-found words a unit, checked each unit. Only days 14 and 30 name the check. | For the unit plans. |
| days.csv day 110 | SOFT | sensitivity | The frame lists "the novel's ending in a death". Day 96 names the other unit 6 topics but not the death (chapter 23, day 110). | For the unit 6 plan. |
| days.csv day 154 | SOFT | wording | "reuse day 150 narrative evidence" has no bearing on an interpretations check. | Accepted. |
| scope-and-sequence.md:64, :84, :242 and elsewhere | SOFT | spelling | "catalogue", "mislabelled"; "pupil" in day 15. These are in the lint baseline. | Accepted. |

Counts: 8 FIRM, 6 SOFT (counting recurring style notes once).

For the layer above: none that blocks the scope. One note: the frame says it names no single day, yet it places the Alcott note at "day 25" and the Occom control at "day 109". The sermon is first read on day 43, so the scope now carries the control on both days.

For the layers below:
- Unit 7: place Poe's prose returned for tone and the frog-line manuscript/1891 comparison.
- Units 3 to 9: place each unit's three-word log check.
- Unit 6: name the death at the novel's end before chapter 23.
- Day 130: move the math retrieval skills to `retrieves`.
- Day 127: lists ~L.11-12.4 without e11-word-strategies in skills.
- Text preparation still owed, as the scope lists: the Douglass prefatory documents and Appendix, The Custom-House, the census scan, the testimony span and the remaining excerpt bounds.

Checked:
- Frame agreement: 9 units in order, with day counts 16/18/21/23/14/21/10/8/17 = 148, plus 12 check and respond days (2+1, 3+1, 3+2) = 160 days. Unit spans and week labels hold with week n = days 5n-4 to 5n.
- Due dates: process pieces on days 31 (week 7), 51 (week 11), 75 (end of week 15), 114 (week 23) and 150 (end of week 30). One-sitting essays on days 80, 118 and 157. Research milestones on days 60, 65, 70 and 75.
- Candidate additions: every one in the frame is kept or dropped.
- Progression placement: all 30 grade 11 rows are placed and assessed after teaching. No code outside the owned set. Every day code exists in the CCSS file. Unit rows use `~`, and course-check rows use plain codes, matching grades 9, 10 and 12.
- Retrieval: all 26 grade 10 retrieval days match the notes. All 26 grade 10 day-evidence claims match the grade 10 day map. Geometry days 147, 152 and 156 are confirmed.
- Calendar: the history, Physics and Algebra II day and week claims match calendar.csv.
- Arithmetic: reading budgets (Self-Reliance 2,530 a day; Thoreau 3,112; Alcott 3,027; Douglass 40,638 total and about 7,700 on day 89 against 52 minutes at 150 words a minute; Scarlet Letter 82,901 total, 1,479 a day of the frame, 8,342 on day 99 against 56 minutes; Riis 8,839 total and 3,950 on day 132 at 120 words a minute in 33 minutes). The 40- and 50-minute allocations each sum. Panels: 30 students, 6 panels of 5, 2 a day, 33 minutes. Conferences: 30 × 75 seconds = 37.5 minutes. Folds: 10 × 50 = 500 and 10 × 40 = 400.
- Ledgers: anchor ledger 13/9 = 59.1 percent (ungrouped 14/15 = 48.3 percent). Writing ledger 4/3/1. Word families fall in weeks 1 to 32 as stated. Check sampling ledger codes match days 79, 80, 117 to 119 and 156 to 158 exactly.
- Facts: titles, authors and dates, including Hawthorne 1835 and 1836, Mather 1693, Bierce 1890, Poe 1839, The Haunted Palace, Emerson 1841, Thoreau 1849, Alcott 1873 and 1876, Douglass 1845 and 1852, Robinson 1851, Gage 1863, Jacobs 1861 chapter I (her mistress teaches her to read; no sexual violence), Wheatley 1773 and 1774, Apess 1833, Second Inaugural 1865, the Dickinson editions of 1890 to 1896 (I'm Nobody in the 1891 second series), Lilacs 1865 to 1866, Riis IV and IX, Sui Sin Far 1909, Chopin 1894, Gilman 1892, Glaspell 1916, Franklin 1773, The War Prayer 1905/1916 in Europe and Elsewhere 1923, and Dunbar's 15-line poem of 1895. Song of Myself sections 6 and 24 hold the racial and disability labels, checked in library/whitman-myself.
- Gates: sequence.py check gives 0 failures (one note) and frame.py check gives 0 failures, before and after the fixes.

Not checked: unit plans, section plans, days, items.

The read found 8 FIRM. Fixed in the scope and re-checked:
1. Day 24 and scope unit 2: Alcott content note added.
2. Days 43 and 109 and scope unit 6: Occom execution note and option to pass added.
3. Day 125 and scope unit 7: Song of Myself sexual-imagery and label notes added.
4. Day 131 and scope unit 8: opium, addiction, abuse, disability and death-rate notes added.
5. Day 144 and scope unit 9: Franklin slur control added.
6. Scope lines 50 and 76 and day 97: grade 11 keeps routine supports all year.
7. Days 24, 25 and 127: partial codes marked `~`.
8. Scope line 33: source-transformation retrieval now starts on day 43.

SOFT fixes applied: day 125 names a Whitman catalog sentence for the weekly long-sentence routine. Other SOFTs accepted. sequence.py check: 0 failures (note on day 11 only); gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:english-language-arts-grade-11": {"docs/courses/english-language-arts-grade-11/scope-and-sequence.md": "90c082518c4dc568", "data/plans/english-language-arts-grade-11/days.csv": "ef15d6920e0dcfdb"}} -->
