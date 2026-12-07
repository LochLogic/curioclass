STATUS: PASS
Line: unit social-studies-grade-3 07 (trusted final read)

Read cold: docs/courses/social-studies-grade-3/s07.md in full, against the frame's unit 7 row, seams and handoffs (ss4-regional-cultures, ss4-canada-mexico-research, ss4-disasters-response), the informed-action and sensitivity lines, the scope and sequence's unit 7 section, days.csv days 139 to 160, the progression rows ss3-community-history, ss3-biography and ss3-informed-action, the lens, STANDARD.md, DEFAULTS.md and the codes MA.3.T1.2, MA.3.T6.1, D2.His.1, D2.His.3, D4.2, D4.3, D4.7, D4.8, D3.4 and D4.1. As found the plan had two FIRMs. First, the generated day list's day 158 note had drifted from days.csv. Second, the plan contradicted itself on the transfer case: Boston is every class's worked case (days 141 to 145: the Massachusett account, Wheatley, Boston population), yet only Massachusetts classes were sent to a non-Boston edition, so other classes would meet the "unseen" day 159 transfer on the town they were taught. Both are fixed. Other checks hold: the action is the class's choice and never a cause the course picks; there are no status questions, families choose the interview questions, and there are no reenactments. Days 158, 159 and 160 fit their 40 minutes. The facts check out: Wheatley's book while enslaved and her later letter, Hayden, John Peters, Nell, Buell 1784 with Maine, Carleton 1798, and the Boston 1980 count.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s07.md:216 | FIRM | mechanical field wrong against data | Day list (marked "from days.csv, do not edit") left out day 158's "compressible (shorter block)" | Row set to days.csv by hand (plan.py tables not run) |
| s07.md:74 | FIRM | plan contradicts itself; not a new case | "A Massachusetts class takes a non-Boston edition, since Boston is its worked case", but lines 21, 177 and 180 make Boston the worked case for every class | Now: "Every class takes a non-Boston edition, since Boston is every class's worked case (days 141 to 145); the Boston edition is the model the other four follow." |
| s07.md:55 | SOFT | goal part | Day 159 goal says "from an interview excerpt and a photograph"; Q1's B and C hold no photograph (the photograph is judged only through P0a, day 147) | Add one captioned photograph card to each transfer edition |
| s07.md:57 | SOFT | goal part | Day 159 asks "two questions about a person"; Q3 asks one and takes the rest from the day 150 notes | Ask for two questions in Q3, or say plainly that the second comes from the revised day 150 notes |
| s07.md:104 | SOFT | layer above tension | "Day 158 does not fold", while days.csv marks it compressible. The plan is right: it is a scored revision and observed retry day | See "For the layer above" |
| s07.md:117, 126 | SOFT | wording | Goal map 146 ("open question and a follow-up") and 155 differ from the exit table (remembered time against recording date; no day 155 exit) | Align the goal map to the exit table |
| s07.md:27 | SOFT | handoffs | "the listed grade 4 handoffs" are not listed | Name ss4-regional-cultures, ss4-canada-mexico-research and ss4-disasters-response |
| s07.md:74 | SOFT | packet still to make | With Boston now a model only, the four regional editions, the only usable transfer packets, are all still to make | Keep them first on "Still to make" |

Counts: 2 FIRM, 6 SOFT.

For the layer above: days.csv day 158 note (and the scope's list of 20 compressible days): drop "compressible (shorter block)" from day 158. The day carries scored revisions and the observed civic retry the day 159 rubric needs, and no route folds it. The same holds for days 104 and 119 (unit 5) and 134 (unit 6); see the s06 report for the 150-day route change.
For the layers below:
- u07-5 and items: the transfer packet is a non-Boston edition for every class; Q1 and Q3 anchors stay Boston as models.
- u07-5: add a photograph to each transfer edition.

Checked:
- Day span 141 to 160, five sections, kinds (7/1/10/1/1), codes per day, retrieval days 141 and 146, end assessment on 159, respond on 160, against days.csv, frame and scope.
- Frame safety: no family immigration or legal status; families choose interview questions; enslaved and free workers named; the class chooses its action; no travel, fundraising or hazardous cleanup; sensitivity study named.
- Inquiry arc and closing claim; given action case (Nell, the New England Freedom Association) before the local problem.
- Exits and day 159 items for one ask, new case and kind; portfolio components P0a to P4 scored only after revision.
- Minute arithmetic on 158, 159 and 160; the facts listed above; sources named.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s07.md:216: day 158 day-list note set to days.csv.
2. s07.md:74: every class takes a non-Boston transfer edition; Boston stays the model.
unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.

<!-- read-hashes {"unit:social-studies-grade-3:7": {"docs/courses/social-studies-grade-3/s07.md": "e4760b36380d4019"}} -->
