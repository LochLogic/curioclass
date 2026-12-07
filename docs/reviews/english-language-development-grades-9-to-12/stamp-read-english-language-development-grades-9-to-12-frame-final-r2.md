STATUS: PASS
Line: frame english-language-development-grades-9-to-12 (trusted final read)

Read in full: docs/courses/english-language-development-grades-9-to-12/frame.md. Also read the course's rows in frames.csv and course-list.csv, all 52 grade 9 to 12 rows of data/progressions/eld.csv, the grade 8 hands_on rows and the 6 to 8 frame's units 18 to 26 (one hop), the WIDA 2020 code list, the host frames' unit day ranges (through frame.py's calendar parser and the Statistics frame's own week line), and the core check weeks in data/plans/calendar.csv. As found, the frame was sound on counts, days, weeks, row placement, seams, hosts and safety. It had three FIRM internal contradictions: (1) The course in brief says every SI-review unit names its look-for, but units 11 and 12 carried a "begun" SI use with no look-for. (2) The brief says explain returns in every half-year, but grade 12's second half (units 33 to 36) has no explain. (3) The "leave one later host out" list, and For the lead item 3, left out units 28 and 32, which also each set aside a later host. All three are fixed in frame.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:282, 283 (with 15-17) | FIRM | self-contradiction | The brief lists units 11 and 12 among the SI-review units "each with its talk move ... and its look-for". Unit 11's SI Explain and unit 12's SI Argue were marked "begun" and had no look-for (unit 12 also had no id) | Both are now marked "review" with their id and a look-for (see Fixed 1) |
| frame.md:90 | FIRM | self-contradiction | "Explain and argue return in every half-year" is false for grade 12: units 33 to 36 hold no explain use, and the spine on line 79 gives grade 12 explain as 29, 30, 31 only | Reworded (see Fixed 2) |
| frame.md:58, 517 | FIRM | self-contradiction | The list of units that leave a later host out omits unit 28 (e12-lit-structure, ELA grade 12 unit 3, "later") and unit 32 (us2-research-paper, "later in the year and not used") | 28 and 32 added to both lists (see Fixed 3) |
| frame.md:274, 276-280, 287, 289 | SOFT | consistency | Units 3, 5, 6, 7, 8, 9, 16 and 18 have no "Retrieval on day 2" line, though every other unit has one. The Readiness bullet and the Seams tables still cover them | Add a "Retrieval on day 2: ..." line to each, naming the assumed row and its unit (e.g. unit 16: "grade 9's claim chart with a limit (g9-sc-argue, unit 4)") |
| frame.md:275, 285, 294, 303 | SOFT | clarity | Units 4, 14 and 23 end their respond day on day 78, but the unit runs to day 80. Unit 32's respond day is day 75, but the unit runs to day 77. Nothing says what those two days hold | Name them, e.g. "days 79 and 80: one more application day on the host and one Fluency day on review forms" |
| frame.md:61 | SOFT | completeness | The "a few days ahead" list (16, 27, 29, 33) omits units 17 (days 119 to 127) and 18 (days 141 to 144). Each of those also has an "If later" line | Read "units 16, 17, 18, 27, 29 and 33" |
| frame.md:274 | SOFT | precision (math) | "an inverse operation keeps the two sides equal": what keeps the sides equal is doing the same operation to both sides | "(the same inverse operation done to both sides keeps them equal)" |
| frame.md:299-307 | SOFT | clarity vs rows | "Levels 3 and 4 write from the [model] alone" in grade 12 units. The g12 rows still give levels 3 and 4 a frame until just before the end-of-unit task | Add "in the end-of-unit task" |
| frame.md:292 | SOFT | wording vs row | "señal and signal look alike but the card carries signal". The row says they "share a root but look different, so the card carries both" | Follow the row's wording |
| frame.md:301 | SOFT | consistency | Unit 30's level 1 and 2 cloze is different from the row's ("The model shows ___ because ___."), but it has no "in place of" note like units 10 and 29 | Add "in place of the row's cloze" or use the row's cloze |
| frame.md:293 | SOFT | relevance | The sensitivity note names Winthrop's sermon, which the unit does not use (it is a paired read in ELA) | Drop the Winthrop sentence or say "if the class meets it in ELA" |
| frame.md:305 | SOFT | fact (wording) | "suposición and assumption are close": these are not cognates (suposición matches supposition). The row uses the same wording | "suposición is closer to supposition; the card carries assumption" |

Counts: 3 FIRM, 9 SOFT.

For the layer above:
- none required. Optional: g11-sc-explain notes ("señal and signal share a root but look different") and g12-ma-argue notes ("suposición and assumption are close"): consider "señal and signal are cognates" and "suposición is closer to supposition; the card carries assumption".

For the layers below:
- The scope and sequence should name what the two days after the respond day hold in units 4, 14, 23 (days 79 to 80) and 32 (days 76 to 77).
- Retrieval tasks for units 3, 5, 6, 7, 8, 9, 16 and 18 are to be written from the Seams tables.

Checked:
- frames.csv and course-list.csv: 36 units, 640 days, 45 minutes, 5 a week, 128 weeks (32 x 4), year, rows grade:9|10|11|12. 160 x 45 min = 120 h a year.
- Per-year unit days: grade 9 24+18+18+20 = 80, then 16+17+15+13+13 = 74 (154). Grade 10 16+14+16+16+18 = 80, then 17+18+22+17 = 74. Grade 11 16+18+14+14+18 = 80, then 13+14+22+25 = 74. Grade 12 16+17+16+15+13 = 77, then 20+18+18+21 = 77. 8 checks x 3 = 24 days. Every unit's day range and week range is right at 5 a week. Every end-of-unit, draft, feedback and revision day falls inside its unit. No unit is over 25 days. The unit 36 fold adds to 5 (2+1+2).
- All 52 rows are placed exactly once, each in its own grade. No foreign rows. hands_on and assumes match at both ends in the band. All 13 grade 8 hands_on rows map to the stated 6 to 8 units (18 to 26). Owned codes are on grade 12 units only, and the 9 to 11 and SI codes are `~` and named "carried". All codes named exist in wida-2020.txt.
- SI coverage: 16 SI rows placed, and the 20 review units listed are exactly the units without an SI row. The key-language spine and the argue count (4 of 9 a year) were checked.
- Host day ranges against host frames: ELA 9 to 12, Algebra I, Geometry, Algebra II, Biology, Chemistry, Physics, World History I and II, US History I and II, US Government and Politics, Economics (spring, school days 89 to 98), Statistics (unit 7 days 93 to 116, plan days 47 to 48, end days 152 to 160), Calculus, Precalculus, Environmental Science, Earth and Space Science. All match, including the "weeks N to M" lines for the later hosts.
- Core check weeks per grade (from calendar.csv) match the Weeks paragraph exactly, and week 17 in grade 12 holds the ELA, Calculus and US History II checks.
- Texts and facts: Cask of Amontillado 1846 (retrospective narrator), Monkey's Paw, Odyssey books 9 to 12 as flashback, Frankenstein's opening letters, Tagore's "The Postmaster", Owl Creek Bridge 1890, Self-Reliance and Civil Disobedience, Common Sense 1776, Twain's "Two Views of the Mississippi" 1883, Du Bois 1903 chapter 1 and double consciousness, FDR's First Inaugural 1933 in ELA 12 unit 6, Toledo 2014, the island moose and wolf surveys, Greenland ice core, Chronicling America. Spanish notes: aunque, demostrar, fiable, actual, eventualmente, realizar and darse cuenta, política, definir (Latin) and sintetizar (Greek).
- Safety and sensitivity: invented applicant or character always allowed, no documents or family situation asked, no translating for others, no immigration in polls or votes, family-note previews on the flagged units, and 18-or-over notes.
- `frame.py check`: 0 failures for this course, before and after the edits.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. frame.md:282 (unit 11): "SI Explain (review; WIDA.ELD-SI.4-12.Explain, carried, owned in grade 4): explain to a partner why the class chose one cause as the strongest; look-for: a weighing word (strongest, mainly) with a reason; unit 15 teaches the two-listener explanation in full." frame.md:283 (unit 12): "SI Argue (review; WIDA.ELD-SI.4-12.Argue, carried, owned in grade 4): question a partner's reason politely in seminar; look-for: a question that names the reason doubted ("Why does ___ follow from ___?"); unit 14 teaches the several-source seminar in full."
2. frame.md:90: "Argue returns in every half-year, and explain in every half-year but grade 12's second, since the owner year's explain units (29 to 31) all come before its mid-year check."
3. frame.md:58: "(units 1, 4, 10, 14, 19, 21, 22, 24, 28, 29 and 32 each leave one later host out)". frame.md:517: "Units 1, 4, 10, 14, 19, 21, 22, 24, 28, 29 and 32 use one of their row's two hosts ..."
`frame.py check`: 0 failures. Status flipped to PASS.


## Delta fix after the scope read (Claude final read)

1. Course-level checks, "Weeks" paragraph (line 331 to 334): a real fault. Unit 9's SS Argue is not on any grade 10 check, because its matching unit 18 is grade 10's last unit and the grade 10 year-end check draws only from units 14 to 17. The scope (line 767) already gives the resolution, and the frame now says the same thing: "grade 9, 10 and 11's are checked again in the next year through the matching unit's retrieval, and units 18 and 27 also through that year's check (units 24 and 34); unit 9's has no grade 10 check, since its matching unit 18 is grade 10's last unit, and returns on the grade 11 year-end check (unit 24). Unit 36's record goes to the school's team." (The grade 11 year-end check samples unit 24, and the grade 12 year-end check samples unit 34.)
2. Unit 11 runs a few days ahead of World History II unit 3: a real fault. Unit 11 (ELD days 17 to 30) reads an imperial motive account from day 18. data/plans/calendar.csv and world-history-ii days.csv show that World History II unit 3 opens on day 27. The scope's unit 11 "Why this order" already says how this is handled. Two changes:
   - Line 61: the list now reads "few days ahead (units 11, 16, 27, 29 and 33, each with an "If later" line, ...".
   - Line 282, unit 11 cell: this line was added before "Out:": "If later: World History II unit 3 opens on day 27, so the imperial motive account read from day 18 is ELD's own short sourced text, read for its language before the host teaches it, and the alternate route uses the Industrial Revolution sources alone."
3. End-of-unit days for units 4, 14, 23 and 32: a real fault. The days were stale, and days.csv has "Check end" on days 78 and 79 with Respond on day 80 for units 4, 14 and 23, and days 75 and 76 with Respond on day 77 for unit 32. This matches the scope's For the lead item 1.
   - Unit cells, lines 275, 285 and 294: "(two days, days 78 and 79)" and "then a respond day (day 80)".
   - Unit cell, line 303: "(two days, days 75 and 76)" and "then a respond day (day 77)".
   - Checks table, line 313: "Unit 4's end-of-unit record (days 78 and 79)".
   - Checks table, line 319: "Unit 32's end-of-unit record (days 75 and 76)".

Not changed: nothing. No item needed a change to a progression row, and no other file was edited.
frame.py check: 0 failures. The frame still PASSES.

<!-- read-hashes {"frame:english-language-development-grades-9-to-12": {"docs/courses/english-language-development-grades-9-to-12/frame.md": "97f6e90679ff2826"}} -->
