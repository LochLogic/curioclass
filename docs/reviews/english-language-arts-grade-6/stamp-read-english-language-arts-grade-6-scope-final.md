STATUS: PASS
Line: ss english-language-arts-grade-6 (trusted final read)

I read all of docs/courses/english-language-arts-grade-6/scope-and-sequence.md and all 160 rows of data/plans/english-language-arts-grade-6/days.csv (scope columns only: day, stretch, unit, kind, goal, skills, codes, assess, school_day, note, retrieves). I judged them against the frame, the course's rows in frames.csv and course-list.csv, the 29 grade 6 rows of data/progressions/ela.csv (ela-excluded.csv excludes nothing at grade 6), RUBRIC-ELA, the ELA lens, DEFAULTS.md and the CCSS file. The scope and days.csv agree with each other and with the frame on unit order, day spans (32, 26, 24, 22, 24 and 20 days, plus 12 course days, 160 in all), the mid, end and course-check days, the respond days and the safety controls. All 29 owned rows are taught before they are assessed, and every code in days.csv is a real grade 6 code. The read found one FIRM: the unit 2 heading did not match the frame's unit name and stated a false fact. I fixed it in the scope. The verdict after the fix is PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:82 | FIRM | contradicts frame; false fact | The heading "Unit 2: The first written laws: Hammurabi's code" does not match the frame's unit 2 name ("Laws on stone in ancient Babylon"). It is also false: older written law collections exist, for example Ur-Nammu's. | Heading changed to "## Unit 2: Laws on stone in ancient Babylon" (done) |
| days.csv days 17, 18, 21, 22, 23, 27, 28 (retrieves) | SOFT | internal precision | `retrieves` lists e4-narrative, e4-fluency, e4-writing-tasks, e4-writing-process, e4-grammar and e4-theme-summary. The scope's prerequisite table names only e5 rows. Grade 5 days use each of these e4 rows, so the grade-number rule still gives retrieval and no readiness gap. These entries came with the section "Section instruments" text. | Add them to the table or drop them at the section layer (listed below) |
| days.csv day 30 assess; days 56, 81, 132, 149, 151, 152 | SOFT | field use | Day 30 uses `observe`, which sequence-write.md reserves for K to 2. The notes on days 56, 81, 132, 149, 151 and 152 name end-of-unit evidence, but their `assess` is blank, while days 83 and 84 are marked `end`. The notes do carry the frame's end evidence, so no owned row goes unassessed. | Optional: mark these days `end` consistently in a later scope pass |
| scope-and-sequence.md:146 | SOFT | stale register claim | Says every original has status "to write". ela-texts.csv now shows the unit 1 to 3 texts (and g6-u3-01) as written. The texts below the scope have moved ahead of it. | Restate the status at the next scope edit |
| scope-and-sequence.md:248 | SOFT | precision | Says thread 1 words (law, code, record, society, justice) recur in units 4 and 6. The week table plans only "record" (and "code" in week 12) in those weeks. | The text agent checks recurrence (already stated) |
| scope-and-sequence.md:180; DEFAULTS.md | SOFT | planning rate | The scope plans at 150 words a minute; DEFAULTS.md says about 120 in class. At 120, the 3000-word pilot days are about 25 minutes, which is tight but still fits. | None needed at this layer |
| days.csv day 111 note; days 44 and 99 | SOFT | wording | Day 111 carries a severe-weather sensitivity line on a public-records check. Days 44 and 99 use the UK spellings "contextualised" and "unpractised". | Fix at the next edit of those rows |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none. The frame gives social studies unit 4 as "about days 40 to 55" and math unit 8 as "about 143 to 158". The actual days.csv files give 39 to 54 and 142 to 157, and the scope uses those exact days. The frame's "about" covers the gap, so this is not a fault.

For the layers below:
- s02.md:1 still has the old unit 2 title "The first written laws: Hammurabi's code". It should become "Laws on stone in ancient Babylon".
- The days.csv notes on days 17 to 32 carry "Section instruments" text from the section layer, and it departs from the scope. Day 19 reads chapter 16, paragraphs 1 to 8, while the scope puts chapter 16 on day 20. Day 20 says "Observe the other fifteen pupils for P7", while day 30 says day 20 observes the first fifteen. u01-8.md records the P7 cohorts from days 10 and 20, not 20 and 30. Days 27 to 28 schedule 45-second spoken samples routed to days 29, 32, 35 and 36.
- The e4 rows in `retrieves` on days 17 to 28 (see the table).
- ela-texts.csv gives the King translation of Hammurabi's code (g6-u2-06) as 1915. The frame and scope give 1910, the translation's date.

Checked:
- Units and days: unit names, order and spans: 1 to 32, 33 to 58, 63 to 86, 87 to 108, 113 to 136, 137 to 156, with C on 59 to 62, 109 to 112 and 157 to 160. 148 + 12 = 160. frames.csv: 6 units, 160 days, 50 minutes, 5 a week, 32 weeks. course-list.csv rows = grade:6.
- Week claims: day 32 is week 7, 58 is week 12, 63 is week 13, 86 and 87 are week 18, 108 is week 22, 113 is week 23, 136 and 137 are week 28, 156 is week 32. Checks fall in weeks 12, 22 and 32.
- Assessments: mid days 6, 15 and 45; end days 30 to 31, 56 to 57, 81/83/84, 106, 132/134, 149/151 to 152/153; responses 32, 58, 85, 107, 135 and 154; course-check codes match the frame's check table.
- Conferences and routines: two conference days in every one of the 32 weeks, with none on protected days 43, 78, 149 and 153. 7 + 8 + 7 + 8 = 30 pupils at 90 seconds each, leaving 3 to 4.5 minutes for records. The weekly reread and the sentence practice are present, and word-part practice runs from week 7.
- Talks: unit 3 is 8 + 11 + 11 = 30 pupils at 3 minutes (90 teacher minutes); unit 6 is 2 × 15 pupils at 2.5 minutes (37.5 minutes a day).
- Writing and anchors: production days 12 + 11 + 9 = 32 (37.5, 34.4 and 28.1 percent); anchors 8 of 13 informational = 61.5 percent.
- Reading budget: 11 novella first-reading days for chapters 5 to 16.
- Shorter path: 10 fold-ins × 50 minutes = 500 minutes saved.
- Discussions: formal discussion days never more than 10 days apart.
- Ladder: all 29 owned rows are placed and taught before they are assessed (the RL.6.7 and W.6.7 to 8 evidence is named on days 132, 81 and 149). No other grade's row is claimed, and no `~` codes appear. All 80 codes are in the CCSS file, and every lettered part the frame names appears.
- Grade 5 evidence days in the prerequisite table, spot-checked against the grade 5 days.csv: 1, 2, 3, 13, 45, 46, 55, 57, 91, 97, 102, 121, 137 and 157 to 160. Grade 4 inventory of graph, scrib/script and aud confirmed in the progression.
- Cross-subject calendars against the sibling days.csv files: social studies units 4, 6, 8 and 11 (39 to 54, 75 to 84, 100 to 113, 143 to 156); science units 3 to 5 (52 to 89, 92 to 135); math unit 3 ends day 59, unit 8 is 142 to 157 with histograms on days 145 to 146. Other courses' check days: math 80 and 118, science 90, social studies 71 to 72 and 114 to 115.
- Facts: King's translation 1910; Legge's Shoo King 1865; the stele found 1901 and held in Paris; the Rosetta Stone taken 1801; Hangul 1443 to 1446; Stevenson 1885 and Rossetti 1872; Cline's report in Monthly Weather Review 1900 and his wife's death; Japan 2011 about 18,000 dead or missing; 925L to 1185L band; the 112 words-correct cue, which comes from the progression row.
- Gutenberg ebook numbers 1874, 16653 and 596 match data/library/sources.csv.
- Safety controls match the frame: no death on the page in unit 1; no sexual-offence laws and no role play in unit 2; no below-zero task in unit 3; no photographs of the dead in unit 6; course-written weak sources with no brands; fenced sources, no open search.

Not checked: unit plans, section plans, days, items. The Gutenberg numbers 22156, 46388 and 31259 were not checked because the network was not reachable.

The read found 1 FIRM. Fixed in the scope and re-checked:
1. scope-and-sequence.md:82: the unit 2 heading now uses the frame's name, "Laws on stone in ancient Babylon".

SOFT fixes applied: scope-and-sequence.md:118 "theatre-technique" changed to "theater-technique" (US spelling, the page being edited). Other SOFTs accepted. sequence.py check: 0 failures. frame.py check: english-language-arts-grade-6 0 failures. Gate: 0 new failing lines. Result after fixes: PASS.

Final message to the lead: STATUS: PASS. 1 FIRM (fixed), 6 SOFT. The unit 2 heading in scope-and-sequence.md did not match the frame and said "the first written laws", which is false; it now reads "Laws on stone in ancient Babylon". I also changed "theatre" to "theater". Changed: docs/courses/english-language-arts-grade-6/scope-and-sequence.md only; days.csv is unchanged. sequence.py check: 0 failures. Gate: 0 new failing lines. For below: s02.md still has the old title, and the section-layer instrument notes in days 17 to 32 drift from the scope (chapter 16 timing, the P7 cohorts, e4 retrieves).

<!-- read-hashes {"ss:english-language-arts-grade-6": {"docs/courses/english-language-arts-grade-6/scope-and-sequence.md": "52ae4d77bfc00340", "data/plans/english-language-arts-grade-6/days.csv": "e13838c64232a9a0"}} -->
