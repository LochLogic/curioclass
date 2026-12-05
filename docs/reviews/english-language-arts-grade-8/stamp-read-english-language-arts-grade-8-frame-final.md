STATUS: PASS
Line: frame english-language-arts-grade-8 (trusted final read)

Read in full: docs/courses/english-language-arts-grade-8/frame.md, its frames.csv and course-list.csv rows, all 29 grade 8 rows of data/progressions/ela.csv with the grade 7 and grade 9 rows as context, the ELA lens, RUBRIC-ELA, AGENTS.md "Reads and stamps" and DEFAULTS. The frame matches frames.csv (5 units, 160 days, 50 minutes, 5 a week, 32 weeks), places each of the 29 rows exactly once, covers every grade 8 CCSS code, and its facts and hand-offs hold; no FIRM fault, so it passes with soft notes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/english-language-arts-grade-8/frame.md:147 | SOFT | standard wording | RI.8.6 is listed as owned, but the unit text names only "how an author acknowledges and responds to conflicting evidence or viewpoints"; the standard's first half, "determine an author's point of view or purpose", is not stated (it is implied by the editorials and Banneker's letter) | Before "How an author acknowledges", add "Each author's point of view or purpose determined (the two editorials, Banneker, Jefferson), then" |
| docs/courses/english-language-arts-grade-8/frame.md:146 | SOFT | standard wording | SL.8.1c is given as "questions that connect several speakers' ideas" without "respond to others' questions and comments with relevant evidence, observations and ideas"; SL.8.1d as "views qualified by evidence" without acknowledging new information and justifying | Write "questions that connect several speakers' ideas, and answers to others with relevant evidence (SL.8.1c), new information acknowledged and views qualified or justified by the evidence (SL.8.1d)" |
| docs/courses/english-language-arts-grade-8/frame.md:150 | SOFT | standard wording | SL.8.5 given as "media that clarify and add interest"; the standard also asks media that strengthen claims and evidence | Write "media integrated to clarify information, strengthen claims and evidence, and add interest (SL.8.5)" |
| docs/courses/english-language-arts-grade-8/frame.md:146 | SOFT | standard wording | W.8.2d given as "precise words"; the standard is "precise language and domain-specific vocabulary" | Write "precise language and domain-specific words (W.8.2d)" |
| docs/courses/english-language-arts-grade-8/frame.md:149 | SOFT | standard wording | W.8.3a given as "point of view and a situation"; the standard also asks for introducing a narrator or characters and an event sequence that unfolds naturally and logically | Write "context and point of view, a narrator and characters introduced, and an event sequence that unfolds logically (W.8.3a)" |
| docs/courses/english-language-arts-grade-8/frame.md:162 | SOFT | count not reproducible | "7 informational of 12" cannot be rebuilt from the Units table's Texts column: counting its named anchors one per item gives about 9 informational of 14 (64 percent, still inside 45 to 65), and the clustering that yields 12 is not stated | Name the 12 anchor records in one parenthesis (which features, pages and media sets count as one cluster), or point to the scope and sequence line that holds the count |
| docs/courses/english-language-arts-grade-8/frame.md:197 | SOFT | count does not sum | "about 23 original texts" but the parenthesis lists 19 (novella 1, stories 2, poem 1, play 1, features 4, editorials 2, news reports 2, recorded talk 1, news story in three media 3, advertisements 2); the cold-check and unseen texts are not named | Change to "about 19 unit originals (...), plus the unseen unit 5 literary text and the course-check cold texts, about 25 in all" or correct the number to match the list |
| docs/courses/english-language-arts-grade-8/frame.md:15 | SOFT | clarity | "three pieces through the full writing process" while unit 3's research article (line 148) is drafted, commented on, revised and published, which reads as a fourth process piece | Add after "six shorter ones": "(the unit 3 research article is revised with partner comments but is counted as a research piece, not one of the three full-process pieces)" |
| docs/courses/english-language-arts-grade-8/frame.md:171 | SOFT | table column | The editorial row's "The other course should teach it by" cell names civics unit 9 (days 131 to 144), but ELA comes first (days 38 to 41) and the bridge text describes ELA's own teaching | Put "Not needed: ELA teaches it first (days 38 to 41); civics unit 9 applies it" in that cell and "None needed" in the bridge cell |
| docs/courses/english-language-arts-grade-8/frame.md:157 | SOFT | clarity | Day 125 "comparing a cold modern story and its traditional source on unit 1 missing-record content" is hard to parse (a myth-based story about the unit 1 archive topic?) | Write "a cold modern story built on a traditional tale, set in an archive like unit 1's, compared with its traditional source" |

Counts: 0 FIRM, 10 SOFT.

For the layer above: none.

Checked:
- frames.csv: 5 units, 160 days, 50 to 50 minutes, 5 per week, 32 weeks; unit days 30+32+26+32+28 = 148, plus 3 checks x (2+2) = 12, total 160; day ranges 1-30, 31-62, 63-88, checks 89-92, 93-124, checks 125-128, 129-156, checks 157-160 agree everywhere they appear.
- All 29 grade 8 rows placed exactly once (10, 6, 4, 5, 4); no grade 7 or 9 row claimed as owned; no grade 8 row assumes another grade 8 row, so no order constraint is broken.
- Every grade 8 CCSS code (RL 1-7, 9, 10; RI 1-10; W 1-10; SL 1-6; L 1-6) is listed under a unit, and each lettered part named in line 21-22 appears in the unit text.
- Seams: every grade 7 row's hands_on matches the pick-up table, and every grade 8 row's hands_on matches the grade 9 table; grade 9 rows' assumes agree.
- Models carried match model_in/model_out of the rows; cross-subject leans match the rows' cross_subject fields.
- Writing calendar against the rows (argument 3, informative 2 to 3, narrative 2 plus a grade 7 review, research 2, talks 2) and RUBRIC-ELA 2o counting rule.
- Knowledge threads against e6/e7/e8-reading-range notes; Ovid in grade 9, Gettysburg (9), Harper (10), Douglass (11) against the rows; Anansi in the grade 4 frame.
- Facts: Banneker letter and Jefferson reply 1791; Carey 1793; Jones and Allen 1794; Adams 1905; The Jungle 1906; Wiley bulletins from 1904; Pure Food and Drug Act 1906; Hawthorne 1853; Bulfinch 1855; First Amendment 1791; 17 U.S.C. 105; public domain through 1930; 925 to 1185 band.
- Day and minute feasibility of each unit and each check day (novella at about 120 words a minute in class plus home reading fits 30 days).
- `python -X utf8 scripts/frame.py check`: "frame english-language-arts-grade-8: 0 failure(s)", note "5 units, 160 days (148 in units, 12 for checks and respond days)".
- Not verified (network blocked): the Borrow Turkish Jester Gutenberg number 16244 and "1924 Norwich reprint"; the "Figure 1" label in the 2012 supplement (the repo uses it consistently).

Not checked: scope and sequence, days.csv, unit plans, days.

<!-- read-hashes {"frame:english-language-arts-grade-8": {"docs/courses/english-language-arts-grade-8/frame.md": "034d29be10fbe28f"}} -->
