STATUS: PASS
Line: prog library-and-research-skills K,1,2,3,4,5
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/library.csv, the K to 5 rows, with the grade 6 rows that receive them; the AASL competencies each row owns (data/standards/aasl-words.txt); data/progressions/library-edges.md; `progression.py check library` (0 failures); the latest Codex read v85 and the fixes merged since (PR 432, plus PR 413 from the cross-grade read).

Verdict: All 51 skills have one home and every handoff is picked up. PR 432 fixed the row faults v85 found: the grade 4 observation plan keeps students at a window or one dry, stable place with the teacher, with a printed fallback; the grade 2 credit line scores both the title-and-author line and reporting a fact in the child's own words; the grade 2 and grade 5 rows now claim only part of AASL II.B.2; the grade 3 key-word step no longer drops words by length; the grade 2 maker row leans on the ELA author's-purpose row as well; the grade 2 fact-sort handoff no longer promises self-planned boxes in grade 3; and grade 5 continues the set order rather than calling it new. No row states something false or unsafe. Seven SOFT items remain.

Earlier findings: v85 listed 18 FIRM and 7 SOFT. Eight FIRM were in the rows and are fixed. Eight cited course pages and days (the grade 2 fallback credit, grade 5 day 2 load, grade 3 independent source choice, the grade 3 catalog boundary, grade 2 days 5 and 13, grade 2 IV.B.1 scoring, grade 5 day 19, the grade 2 and 4 standard scoring) and are listed for the lower layers. Two are SOFT under this rubric: the grade 5 three-way sort and the grade 3 thick-question definition (the rows overlap categories; they state nothing false). Of the v85 SOFT, five still apply to the rows; two are course items.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/library.csv:44 | g5-research-or-guess | SOFT | content | "researchable" and "needs data no one has yet" overlap: a question that needs new data can be researched by collecting it, as grade 4 students did in g4-class-survey | rename the third pile "needs data we would have to collect first" and accept a plan to collect it as a research answer | grade 5 day 1 sort |
| data/progressions/library.csv:26 | g3-research-questions | SOFT | content | "thick (needs several sources)" defines depth by source count; one source can answer a why question and several may be needed for one date | "thin (one fact) and thick (needs explaining or several facts put together)" | grade 3 question rubric |
| data/progressions/library.csv:28 | g3-source-kinds-and-makers | SOFT | word meaning | the sort invites sorting a photo, log, letter or book by format; a letter can retell someone else's account | add "sort by whether the maker saw it or heard it from someone else, not by format" | grade 3 source-kinds day |
| data/progressions/library.csv:47 | g5-first-lateral-check | SOFT | source checking | a second source that repeats the first can look like corroboration | add "a page that copies the first counts once" | grade 5 lateral-check day |
| data/progressions/library.csv:48 | g5-search-log-look-back | SOFT | prerequisite | assumes g4-narrow-and-plan, but the search record it looks back on is taught in g4-search-more-kinds | add g4-search-more-kinds to assumes | none |
| data/progressions/library.csv:30 | g3-source-list | SOFT | vocabulary | publisher is a grade 3 word, but the grade 3 fields are title, author, year and kind; publisher is new in grade 5 | words: "source list; year; kind of source" | none |
| data/progressions/library.csv:5 | k-listen-and-retell | SOFT | coverage wording | "carried in K to 3" but no grade 1 to 3 row tags I.B.1 | "the habit returns in K to 3; owned in grade 4 (line 39)" | none |

For the lower layers:
- Grade 2 frame:199: the fallback reads an invented answer as "our school's gardener" and children credit a real role.
- Grade 5 days.csv:3 and frame:131: the ten-minute reteach does not fit day 2's 29 working minutes.
- Grade 3 frame:174 and scope: an individual card-free sitting scores source choice before grade 5 owns it.
- Grade 3 frame:173, 182 and scope: searching across kinds appears before grade 4.
- Grade 2 frame:196 and days 5 and 13: score solo research-question writing the row places in grade 3.
- Grade 2 frame:206, scope:206 and days.csv:28: call IV.B.1 fully checked from one lookup.
- Grade 5 days.csv:20 and the grade 2 and 4 scopes (day 25, day 20): score items that do not match VI.A.2, III.D.1 and II.A.1.
- Kindergarten scope:171 and grade 2 frame:103: the leave-out note and the stop-rule source attribution.

Counts: FIRM 0. SOFT 7. Lower-layer items 8.

<!-- read-hashes {"prog:library-and-research-skills:1": {"data/progressions/library.csv#1": "c6c9badfd218afb7"}, "prog:library-and-research-skills:2": {"data/progressions/library.csv#2": "b5a9d832b709f06c"}, "prog:library-and-research-skills:3": {"data/progressions/library.csv#3": "21ad3b9c11f33acf"}, "prog:library-and-research-skills:4": {"data/progressions/library.csv#4": "0e80321228bc82e2"}, "prog:library-and-research-skills:5": {"data/progressions/library.csv#5": "1248706fcc372f5f"}, "prog:library-and-research-skills:K": {"data/progressions/library.csv#K": "1cedfb9ca14e835b"}} -->
