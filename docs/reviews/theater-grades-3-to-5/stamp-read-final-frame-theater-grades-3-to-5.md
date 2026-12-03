STATUS: PASS
Line: frame theater-grades-3-to-5 (trusted final read, align up)

Read frame.md in full against its frames.csv row, the 24 th grade 3 to 5 progression rows, the arts lens, STANDARD.md and the named APPROACH sections, with the K to 2 and 6 to 8 theater Units tables for seams; no hard fault found, so the frame passes with ten SOFT notes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/theater-grades-3-to-5/frame.md:41-46 | SOFT | prose vs session counts | "the two freed sessions go to the design and community unit, the heaviest of the year", but in year 5 the design unit gets 8 sessions (16 days halved) and the actor unit gets 9; the heaviest year 5 unit is the actor unit (18 days). Also, halving 60 unit days already gives the 30 unit sessions, so nothing is "freed" to one unit. The listed counts (8, 8, 9, 5 / 8, 8, 9, 5 / 8, 9, 8, 5) agree with the Units table, so nothing taught changes | Replace with: "the year-end check and its respond session take the two check sessions, and the 30 unit sessions follow each unit's day load (the longest unit of the year gets 9)" |
| docs/courses/theater-grades-3-to-5/frame.md:81-84 | SOFT | range statement | The range list's Asia gives Japan, Indonesia, Korea, China, but unit 7 studies tholu bommalata of Andhra Pradesh, India | Add India to the Asia list |
| docs/courses/theater-grades-3-to-5/frame.md:148-152, 197-203 | SOFT | leave-out and sensitivity lists | Unit 7's tholu bommalata (a traditional shadow puppetry tied to temple festivals and the epics, "studied by looking only" at line 309) is missing from the Leave-out line of cultural or ceremonial traditions (STANDARD.md 5) and from the Sensitivity reads list of sources read first; unit 7 is named there only for FastHorse | Add "tholu bommalata of Andhra Pradesh, India, studied by looking only" to unit 7 in both lists, with a museum's or Indian cultural body's page read first |
| docs/courses/theater-grades-3-to-5/frame.md:176 | SOFT | self-contradiction | "each unit teaches its six to ten words", but units 3, 6, 7, 9 and 10 list 11 words and unit 11 lists 12 | Change to "six to twelve words", or trim those Words lists to ten |
| docs/courses/theater-grades-3-to-5/frame.md:142-144 | SOFT | wording vs evidence days | "that unit's showing to families ... is its own end-of-unit assessment", but on the two-session path the Units table puts the check on showing day 61/125/189 and the family showing on day 64/128/192, after the respond day; only the once-a-week path makes the family showing the check | Reword: "that unit's own showing check (the family showing itself on the once-a-week path) is its end-of-unit assessment" |
| docs/courses/theater-grades-3-to-5/frame.md:47-49 | SOFT | tight minutes, once-a-week story unit | Session 2 holds the baseline run, the judging teaching, rehearsal, the critique and the revision, and (year 4) the kept era chart and criteria card, in 28 working minutes (40 - 3 set-up - 5 warm-up - 4 close). Possible only if the baseline is a look during parallel group rehearsal | State that the baseline look is taken during parallel group rehearsal and that the kept cards may be finished in session 1, or let the scope and sequence show the minute split |
| docs/courses/theater-grades-3-to-5/frame.md:383-387 | SOFT | stale lead item | For the lead 3 asks the lead to put the "no K to 5 weekly-time figure" line in STANDARD.md 3.4; STANDARD.md 3.4's theater row (line 197) already carries it | Mark item 3 done, citing STANDARD.md 3.4 |
| docs/courses/theater-grades-3-to-5/frame.md:306 | SOFT | small inconsistency | Unit 4 Works says the Sosso-Bala is "listened to only"; line 149 and unit 4's notes column say "by hearing and looking only" | Use "by hearing and looking only" in the Works cell |
| docs/courses/theater-grades-3-to-5/frame.md:312 | SOFT | notes vs evidence | Unit 10 notes: "Defending a response: the experience may be invented", but the TH:Re8.1.5a evidence (and line 208-210) asks for at least one experience from this year's theater class | Change to "the second experience may be invented" |
| docs/courses/theater-grades-3-to-5/frame.md:293 | SOFT | model vs progression row | given-circumstances is listed as used again in unit 7 (th-g4-design) and unit 11 (th-g5-design), but those rows' model_in hold prop-sketch only | Mark those uses "as review", or ask the lead to add given-circumstances to those rows' model_in |

Counts: 0 FIRM, 10 SOFT.

Checked:
- frames.csv row: 12 units and 192 days, 40 minutes, 2 a week; Units table 16+16+18+10, 16+16+16+12, 16+18+16+10 = 60 a year, plus 4 check and respond days a year = 192
- Each unit's owned ids against its two progression rows: all 72 ids (24 a grade) placed once, each in its own grade's year (STANDARD.md 3.1, 3.2 count 72); "Assessed by unit N" in every row matches the frame's unit
- Evidence form per id (look-for, kept card, written item) matches every row's note (script comparison, no mismatch); at most two written items a unit
- Day numbering: showing, written, respond and family days per unit; check days 33/34, 53/54, 97/98, 115/116, 163/164, 181/182; weeks recomputed (ceil(n/2)) as 17, 27, 17, 26, 18, 27, none on the grade's core check weeks listed
- Once-a-week sessions: 8, 8, 9, 5 / 8, 8, 9, 5 / 8, 9, 8, 5 = 30, plus check and respond = 32; Units table cells agree; design starts week 17 (18 in year 5); year-end check week 26
- Minutes: showing day 39, written day 33, course-level check day 40
- Cn10: TH:Cn10.1.3a (invented town, marked the same), TH:Cn10.1.4a (about a studied play, not own life), TH:Cn10.1.5a (offered invented participant; line 207 marks units 3, 7, 11 the same)
- Seams: K to 2 Units 9 to 12 and band days match; grade 6 retrieval tasks (th-g5 rows, cue sheet, judging guide, commedia revisit, Kamiriithu moved to 6 to 8) are all taught here; all 14 models trace to model_out
- Facts checked (web where unsure): Scala 1611 Venice; Spolin 1906 to 1994; nogaku, wayang, pansori, meddah, Sosso-Bala on UNESCO's list 2008, Nasreddin Hodja 2022 multinational; Holder 1930 to 2014 and The Wiz 1975; Roadside Theater 1975; Grimm 1819 edition; Marcks statue 1953; Stanislavski 1863 to 1938; Chaplin 1889 to 1977, The Gold Rush 1925 public domain in the US; Deaf West 1991, Big River 2003; Appia 1862 to 1928; FastHorse Sicangu Lakota, 49 at her 2020 MacArthur award (born 1970 or 1971), revised Peter Pan premiered December 2023 and toured 2024; Mummenschanz 1972, two Swiss and one Italian-American founder; Mhlophe 1958; Epidaurus about 340 BCE; Andersen 1838; First Folio 1623; Cushing 1901; Perrault 1697; Duan Chengshi about 850; El Teatro Campesino 1965, Valdez 1940
- scripts/frame.py check and scripts/progression.py check arts: no line names this course with a failure (arts progression 0 failures)

For the layer below (not judged): none noticed (scope and sequence and days.csv not opened).

Not checked:
- scope and sequence, days.csv and every layer below (align up)
- Laedza Batanani's start year (1974) and name translation: published sources found but not readable from here; the frame already sends it to a recorded published account

<!-- read-hashes {"frame:theater-grades-3-to-5": {"docs/courses/theater-grades-3-to-5/frame.md": "855fe2a05ef5a26d"}} -->
