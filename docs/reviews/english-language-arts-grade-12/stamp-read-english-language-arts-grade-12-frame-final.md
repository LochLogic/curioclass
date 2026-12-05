STATUS: PASS
Line: frame english-language-arts-grade-12 (trusted final read)

Read in full: the grade 12 frame, its frames.csv and course-list.csv rows, all 30 grade 12 rows of data/progressions/ela.csv (with the grade 11 rows as context), the ELA lens, RUBRIC-ELA.md, AGENTS.md "Reads and stamps" and DEFAULTS.md, and ran `frame.py check` (0 failures). The frame is sound in its day arithmetic, row placement, `assumes` order and standards coverage. It fails on one internal contradiction: one sentence says the research question is chosen on a check 3 respond day, but everywhere else it is chosen when unit 8 opens on day 125.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/english-language-arts-grade-12/frame.md:145 | FIRM | frame contradicts itself | The shared brief says the question is "chosen at check 3's respond day here". Check 3's respond days are days 123 and 124 (line 132: check days 121 to 124, 2 check and 2 respond). But line 8 says "this course on its day 125", line 122 says "question chosen about day 125 (history's day 123)", line 132 says "Two respond days, then the research question opens unit 8" and line 177 says unit 8 "opens about day 125". Choosing the question on a respond day would also put unit 8 work into the 11 check and respond days. | At line 145, replace "chosen at check 3's respond day here and unit 9's respond day there" with "chosen on unit 8's first day here (about day 125) and on unit 9's respond day there (about day 123)". |
| docs/courses/english-language-arts-grade-12/frame.md:122 | SOFT | minutes | Talks run on days 150 to 156 (7 days, 350 minutes). Each talk is about ten minutes and is given twice, so 30 students (the class size line 126 uses) need about 600 minutes of talk time. That only fits with parallel panels, and the teacher is named as lead judge for every talk. | State that the rotating panels run in at least two parallel groups and that the teacher judges in rotation (or by a panel record), or name the class size the talk days assume. |
| docs/courses/english-language-arts-grade-12/frame.md:131 | SOFT | calendar | "Days 83 to 86, week 17": week 17 is days 81 to 85, so day 86 falls in week 18. | Write "weeks 17 and 18". |
| docs/courses/english-language-arts-grade-12/frame.md:118 | SOFT | wording of a text | Calls "November Cotton Flower" in Cane a "section". It is a single short poem in Part One. (The progression row says "excerpts".) | Write "Jean Toomer's Cane (1923): the poem 'November Cotton Flower', whole". |
| docs/courses/english-language-arts-grade-12/frame.md:116 | SOFT | fit to row | The Hamlet themes named (knowing and acting; corruption; mortality) differ from e12-lit-themes (revenge and justice, action and delay, appearance and truth, mortality, meeting in the graveyard scene). | Name the row's themes, or mark them as examples. |
| docs/courses/english-language-arts-grade-12/frame.md:117 | SOFT | fit to row | L.11-12.5b near-synonyms are practiced on Swift and Austen. The e12-figurative-nuance row's grade 12 change asks for near-synonyms that carry legal weight in court opinions and addresses. | Add a return in unit 7 (near-synonyms in the opinions), or note that the legal-weight part is met there. |
| docs/courses/english-language-arts-grade-12/frame.md:115 | SOFT | fit to row | e12-narrative offers "one short story choice for students who prefer fiction", but unit 1 offers only the reflective personal narrative. | Add "a short story option for students who prefer fiction" to unit 1's narrative task. |
| docs/courses/english-language-arts-grade-12/frame.md:184 | SOFT | consistency | Line 19 says every unit gets the sensitivity read, but line 184 lists only units 1, 2, 3, 4 and 7. Unit 5 (Du Bois on lynching) and unit 8 carry no sensitivity-read line. | Line 184: "Every unit gets the sensitivity agent's read; units 1, 2, 3, 4 and 7 after the study the brief names." Add the read to unit 5's notes. |
| docs/courses/english-language-arts-grade-12/frame.md:8 | SOFT | wording | "for three structural rows": of unit 5's rows (RI.2, RI.3, RI.5), only RI.5 is a structure row. | Write "for three informational rows". |
| docs/courses/english-language-arts-grade-12/frame.md:92,105 | SOFT | models table | argument-map lists unit 6 again, but no unit 6 row carries it. text-structure leaves out unit 6, although e12-informative carries it. | argument-map: "5, 7"; text-structure: "3, 5, 6, 7". |
| docs/courses/english-language-arts-grade-12/frame.md:15 | SOFT | fit to row | "about 8 to 10 words a week" differs from e12-academic-words ("eight shared words a week"). | Write "about eight shared words a week". |

Counts: 1 FIRM, 10 SOFT.

For the layer above: none.

Checked:
- Units 15+23+12+18+11+16+18+36 = 149; checks (2+1)+(3+1)+(2+2) = 11; total 160. This matches frames.csv (8 units, 160 days, 50 minutes, 5 a week, 32 weeks). The day ranges are contiguous (1-15, 16-38, 39-50, 51-53, 54-71, 72-82, 83-86, 87-102, 103-120, 121-124, 125-160).
- All 30 grade 12 rows are placed exactly once. No grade 11 row is claimed as owned. Every `assumes` is a grade 11 row, so the unit order is not constrained by the chain.
- Every lettered part (W.1a-e, 2a-f, 3a-e, 9a-b; SL.1a-d; L.1a-b, 2a-b, 3a, 4a-d, 5a-b) matches the CCSS file and is taught in its unit. Shakespeare in RL.4/7, the American dramatist part of RL.7, the early twentieth century in RL.9, and RI.9's seventeenth- to nineteenth-century documents are covered.
- Check days: no code is claimed before it is taught. Process due days (14, 37, 101, 119, 158) fall inside their units. The cross-references to days 13/14, 35, 36, 48, 49, 51, 52, 69, 80, 81, 84, 85, 99, 117, 119 and 122 fall in the right units.
- The models table's origins and grade 11 carriers match the progression's model_out columns.
- Text dates and facts: Twain ch. 9 (1883), Addams ch. 4 (1910), Frost, Coleridge 1818, Swift 1729, Austen 1813, Wilde 1895, Gatsby 1925, McKay 1919, Cullen 1925, Toomer 1923, Prufrock 1915, Sugimoto 1925, Mena 1913, Mourning Dove 1927, Du Bois chapter titles, Woolf 1929, FDR/JFK/Reagan, Federalist 10/51, Plessy, Brown, Tinker, Mahanoy and Walker 1829. The 1930 US public-domain line is correct for 2026. The reading-band figures (1185 to 1385) and the 61.1 percent (11 of 18) and 60/20/20 arithmetic are correct.
- Home reading for Gatsby (about 48,000 words in about 18 days) fits 20 to 30 minutes a night.
- `python -X utf8 scripts/frame.py check`: english-language-arts-grade-12 has 0 failures (8 units, 160 days, 149 in units, 11 for checks).

Not checked: scope and sequence, days.csv, unit plans, days. Also grade 11 and other-course frame claims (for example the shelf's Up from Slavery and the US History II and Government day numbers), and the course text record's anchor list behind the 18-anchor count.

## Fixed and re-checked
- FIRM, frame.md:145: the research question is now "chosen on unit 8's first day here (about day 125) and on unit 9's respond day there (about day 123)", matching lines 8, 122, 132 and 177; no unit 8 work sits in the check days.
- SOFT, frame.md:118 applied: "Jean Toomer's Cane (1923): the poem 'November Cotton Flower', whole".
- SOFT, frame.md:122 applied: for a class of 30 (about 600 minutes of talks in 350) the panels run in at least two parallel groups, and the teacher judges in rotation with a panel record for the talks not seen live.
Context: Codex never read this frame (the PC paused at its usage cap); Lemay asked Claude to finish ELA from the cloud, so this is the first and trusted read.
`frame.py check`: 0 failures. Status flipped to PASS.
<!-- read-hashes {"frame:english-language-arts-grade-12": {"docs/courses/english-language-arts-grade-12/frame.md": "4fcb6eae2919d646"}} -->
