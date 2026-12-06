STATUS: PASS
Line: ss english-language-arts-grade-4 (trusted final read)

I read docs/courses/english-language-arts-grade-4/scope-and-sequence.md in full and every row of data/plans/english-language-arts-grade-4/days.csv in the scope columns (day, stretch, unit, kind, goal, skills, codes, assess, school_day, note, retrieves). I judged them against the frame (frame.md, its frames.csv and course-list.csv rows), the 30 grade 4 rows of data/progressions/ela.csv (ela-excluded.csv is empty), RUBRIC-ELA, the ELA lens and the CCSS text, and checked them against calendar.csv, the grade 3 ELA and social studies day maps, and the ela-texts.csv catalog. The structure holds: 4 units of 38, 39, 39 and 37 days, 7 course-level days, 160 days, every owned row taught before it is assessed, and sections, weeks and check days matching the frame. The read found 8 FIRM faults. Three were gaps between the scope and the frame: unit 3 and unit 4 weeks with no word lists, the Check 2 tale set, and the anchor measure targets. The rest were contradictions between the scope prose, its text record and days.csv: day 34's assessment flag, text placements, text statuses, false claims about the frame's calendar, and the count of original days. All 8 are fixed in the scope's home. The read passes after the fixes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv days 81, 86, 91, 96, 101, 106, 111, 116, 146, 151, 156; scope-and-sequence.md:58 | FIRM | scope vs days.csv; frame word lists | The scope says the first row of each five-day week names its word-analysis focus and eight vocabulary targets, and the frame says the scope sets each weekly list. Weeks 17 to 24 and 30 to 32 had neither. | Each of those rows now has "Week N word-analysis focus: ... Planned text vocabulary: ..." (8 words), before "Base lesson map" where there is one. Unit 3 words were checked against the written canal, play and tale texts. Weeks 17 and 18 add struct and form, as line 60 says. |
| days.csv day 34 | FIRM | scope vs days.csv; ladder | The scope puts unit 1's end components on days 34 to 36 (literary forms, narration, presentation). Day 34 had assess=observe, so its RL.4.5, RL.4.6 and RL.4.7 evidence was not an end-of-unit assessment. Without it, unit 1 never assessed RL.4.7. | assess `observe` changed to `end`. |
| scope-and-sequence.md:242; days.csv day 157 | FIRM | contradicts frame | The frame's Check 2 asks for two brief, unfamiliar traditional tales from different named cultures, each credited to its people, compared on a tale-pattern map with a detail from each. The scope and day 157 had one new quest tale compared with unit 3's set. | Scope line 242 and day 157 (goal and note) now name two brief, unfamiliar tales from different named cultures, credited to their tellers, in the existing literary reading time. The map compares how each tale's events develop a shared theme, with one detail from each. |
| scope-and-sequence.md:72 | FIRM | contradicts frame | "The frame's measure targets" gave animal 800 to 1000, canal 800 to 1010 and chapter book 850 to 1010. The frame and the scope's own text record give 740 to 870, 770 to 900 and 800 to 930. | Replaced with "animal book about 740 to 870, canal book about 770 to 900, chapter book about 800 to 930". |
| scope-and-sequence.md:212, 224 | FIRM | claim the source does not support | The scope said the frame gives science unit 6 as about days 125 to 156 and social studies unit 5 as about days 77 to 100. The frame now gives 118 to 147 and 80 to 103. | Both clauses now say "as the frame records". |
| scope-and-sequence.md:84 to 112 (Course text record, Reading placements) | FIRM | scope vs days.csv | Placements disagreed with the days.csv "Reads:" lines for 13 texts (u1-05, u1-08, u1-09, u2-01, u2-02, u3-01 to u3-04, u3-07 to u3-09). For example, the tales were listed on day 115, which reads the cold set c115, and u3-03 on day 86 instead of 88. | The placement column was rebuilt from the days.csv Reads lines. |
| scope-and-sequence.md:84 to 112 (Use; status), :265 (For the lead 1) | FIRM | false fact | The record says catalog statuses are "retained as supplied", but it showed "to write" and "to choose" where ela-texts.csv now has "written" or "on file". For the lead 1 said most texts remain unwritten. | Statuses now match the catalog. The u3-04 author cell reads "Various travelers of the period (catalog author blank)". For the lead 1 now says the commissioned texts are written and the selections are on file, and that measured scores, rights and vocabulary attestation remain open. |
| scope-and-sequence.md:244 | FIRM | false fact | "it also names the four original unit days": source-map.csv has six `ours` rows (days 1, 85, 102, 103, 142, 155), and day 155 replaces base M4U3L14. | The sentence now names the six original days and the L14 replacement, with release drafting moved to day 156. |
| scope-and-sequence.md:97 | SOFT | product name | "Lexile 890" names a product. | Changed to "measure 890" (the row was already being edited). |
| scope-and-sequence.md:98, 107 | SOFT | wording vs frame | "(frame, lower half of the band)" for the canal and chapter book; the frame says "spanning the band midpoint of 875". | Fixed in the rows already being edited. |
| scope-and-sequence.md:267 | SOFT | wording | "the reported stagger result below": the stagger result is above, in Course-level checks. | Accepted. |
| scope-and-sequence.md:84 to 112, 114 | SOFT | stale wording | The length column still says "measured when written", and line 114 still asks for poem counts. The catalog now has word counts. | Accepted. |
| scope-and-sequence.md (recurring) | SOFT | spelling | UK "catalogue" recurs, inherited from the frame. | Accepted; the new text uses "catalog". |

Counts: 8 FIRM, 5 SOFT.

For the layer above:
- frame.md, Source map, row "Module 4, unit 3": it says "Kept, except lessons 5 and 6 ... merged", and "Left out" names only those lessons. Lesson 14 is also left out: days.csv and source-map.csv replace it with day 155's short narrative, under the DESK-ANSWERS decision that grade 4 keeps the 30/35/35 split with a short narrative piece in unit 4. The frame should record that replacement. The scope follows the owner decision, so this read does not fail it.

For the layers below:
- Days 34, 81, 86, 91, 96, 101, 106, 111, 116, 146, 151, 156 and 157 changed in days.csv and need their day reads again.
- Day 34 is now assess=end: section 1.8 and its items should treat it as an end component.
- Day 157's cold packet, items and section plan need two brief, unfamiliar tales from different named cultures, each credited, and the tale-pattern map comparing them. s03/s04 and items currently assume one quest tale.
- The new weekly word lists for weeks 17 to 24 and 30 to 32 should be carried into s03.md ("Vocabulary awaits manuscripts"), s04.md, the u03/u04 section plans and wordlist.csv. u04-6 and u04-7 already use the week 30 to 32 words.
- source-map.csv is consistent with days.csv. It disagrees only with the frame row above.

Checked:
- Day count: units 1 to 38, 39 to 77, 81 to 119 and 120 to 156 give 38 + 39 + 39 + 37 = 153 days. Course days 78 to 80 and 157 to 160 give 7, for 160 in all. Days run 1 to 160 with no gaps. school_day is blank (course day = school day). frames.csv: 4 units, 160 days, 90 minutes, 5 per week, 32 weeks.
- Weeks: day d falls in week (d-1)//5+1. That gives unit 1 weeks 1 to 8, unit 2 weeks 8 to 16, Check 1 week 16, unit 3 weeks 17 to 24, unit 4 weeks 24 to 32 and Check 2 week 32. All match calendar.csv. The other subjects' check weeks (math 12/23/31, science 10/19/30, social studies 8/21/27) do not clash with ELA 16/32.
- Calendar: science unit 6 is school days 118 to 147, science unit 5 is 97 to 117, social studies unit 4 is 60 to 79 and social studies unit 5 is 80 to 103.
- Sections: all section day ranges in the scope match the days.csv unit column. The scope's per-unit day loads also match: 16/10/11, 12/12/15, 11/13/15 and 10/13/14.
- Assessments: mid-unit and end days match the scope prose: unit 1 9/13/17/27/30 and 34 to 36, 38; unit 2 44/48/56/62/70 and 74 to 76; unit 3 86/91/98/99/108 and 115 to 117, 119; unit 4 123/124/129/137/142/146 and 151 to 153, 156. Course check days 78, 79, 157 and 158 match.
- Ladder: for every code (each part), the first assessed day comes after the first taught day. All 30 owned rows are taught and assessed, and no other grade's row is claimed. L.4.1 parts close on 27, 62/75, 98/115 and 137/153, with the full set on 157. RL.4.4 allusion is taught on day 85 before day 115.
- Grade 3 assumptions: all 28 e3 evidence day pairs are mid/end/course rows naming that skill in grade 3's days.csv. ss3-claim-evidence is on days 19 and 23, ss3-timeline is a course check on day 122, and m3-scaled-graphs is a real row (3.MD.B.3). Each retrieval sits on the day the scope names.
- Formal discussions are on days 10, 20, 26, 33, 40, 50, 60, 68, 90, 99, 104, 114, 128, 134, 140, 145 and 155, all with SL.4.1a to d. Pattern probes are on days 14, 29, 44, 59, 89, 104, 119 and 134, with regrouping practice on 74 and 149. The root weeks match the progression inventory.
- Long texts: the verse novel is read in parts 1 to 8 through day 15, with the December 5 lines on 29 and 32. The chapter book's installments 1 to 20 run from day 120 to day 141.
- Timing: fall screens 9 + 7 + 9 + 5 = 30 children. Rereading groups: 6 groups of 5, two per week, cycle over 3 weeks. Day 38: 6 rounds x 5 minutes + 10 + 5 + 15 = 60. Days 157 (5 + 35 + 20) and 158 (5 + 40 + 15) each fill the 60-minute lesson. Skills week: 50 + 30 + 10 + 60 = 150.
- Shorter-year folds: the 10 folded days are unassessed, giving 900 minutes saved, 14,400 - 900 = 13,500 minutes, and unit counts of 34/35/38/36 plus 7, for 150 meetings.
- Facts: Rossetti's "Who Has Seen the Wind?" is excluded. Heracles' stables were cleaned by turning two rivers; Anansi is Akan and Momotaro is Japanese. The memorial was drafted by Clinton (1816). The canal dates run 1808 to 1825. Safety controls match the frame: no role simulation, no Native or victim impersonation, teacher-managed web work with no student accounts, a classroom audience, and no cause the teacher chooses.
- Scripts: `sequence.py check english-language-arts-grade-4` gives 0 failures, with the same three unit 1 parent-code notes as before. `frame.py check` gives english-language-arts-grade-4 0 failures, with the note "4 units, 160 days (153 in units, 7 for checks and respond days)".

Not checked: unit plans, section plans, days, items.

The read found 8 FIRM. Fixed in the scope and re-checked:
1. days.csv: word-analysis focus and an 8-word vocabulary list added on days 81, 86, 91, 96, 101, 106, 111, 116 (weeks 17 to 24) and 146, 151, 156 (weeks 30 to 32).
2. days.csv day 34: assess changed from observe to end.
3. scope-and-sequence.md Check 2 paragraph, plus days.csv day 157 goal and note: two unfamiliar tales from different named cultures, compared on the tale-pattern map, as the frame asks.
4. scope-and-sequence.md text-demand paragraph: measure targets now match the frame.
5. scope-and-sequence.md units 2 and 3: false "not the frame's approximate" clauses replaced with "as the frame records".
6. scope-and-sequence.md Course text record: reading placements rebuilt from the days.csv Reads lines.
7. scope-and-sequence.md Course text record statuses, the u3-04 author cell and For the lead 1: now match the ela-texts.csv catalog.
8. scope-and-sequence.md source-map sentence: names the six original days and the L14 replacement.

SOFT fixes applied: "Lexile 890" changed to "measure 890"; "lower half of the band" changed to "spanning the band midpoint of 875" for the canal and chapter book. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines (155 failing lines, unchanged from the baseline). Result after fixes: PASS.

<!-- read-hashes {"ss:english-language-arts-grade-4": {"docs/courses/english-language-arts-grade-4/scope-and-sequence.md": "e2af89df0526a542", "data/plans/english-language-arts-grade-4/days.csv": "7a4f7574d5c3ef69"}} -->
