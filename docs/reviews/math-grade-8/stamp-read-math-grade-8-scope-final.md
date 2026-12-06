STATUS: PASS
Line: ss math-grade-8 (trusted final read)

Read cold: docs/courses/math-grade-8/scope-and-sequence.md in full and every row of data/plans/math-grade-8/days.csv (the 14 scope columns), against frame.md, the course rows in frames.csv and course-list.csv, the 24 grade 8 rows of data/progressions/math.csv, DEFAULTS.md, the CCSS code list and focus clusters. The scope's structure holds: unit count, order, day spans, checks, respond days, readiness and retrieval placements, ownership, focus arithmetic and the ladder all agree with the frame and the progression. The read found 5 FIRM: stale claims about what the frame says, a scope/days.csv contradiction on safety cells and on a product's name, a begun standard the frame places in unit 3 that the scope and days.csv left out, and a partial code (8.F.B.4) described as "checked in full" on a unit 3 mid-unit day. All 5 were fixed in the scope's home. The gate shows 0 new failing lines. Verdict after the fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:7 | FIRM | scope vs days.csv | Says "math safety cells empty", but days.csv fills safety on the 13 scissors days (2 to 5, 8 to 14, 18, 19) | Now: "safety cells are filled only on days whose supplies include scissors, with cutting and handling controls and a fold-or-tear alternative." |
| scope-and-sequence.md:44, 60, 78, 128 | FIRM | claim the source does not support | Four sentences say the frame holds an outdated readiness label for units 2 and 4, a day-share estimate, and science unit 4 starting on day 78. The current frame says units 2 and 4 "launch with retrieval" and gives day 77 | Clauses removed or restated: line 44 drops "It replaces the 65.25-percent lower bound and the frame's day-share estimate"; line 60 reads "as the frame sets"; line 78 reads "Day 56 is the launch with retrieval the frame sets"; line 128 reads "Science unit 4 starts on day 77, as the frame and the calendar agree." |
| scope-and-sequence.md:98 vs days.csv days 102 to 104 | FIRM | scope vs days.csv | The scope says "Pump model"; days.csv says "Tank model" for the same retained evidence | Scope now says "Tank model" |
| days.csv day 52; scope unit 3 | FIRM | frame not carried | The frame places 8.EE.C.8a as begun in unit 3 at IM 8.3.14 (two account-balance lines meeting) and says the unit text says so. Neither the scope nor day 52 mentioned it | Day 52 note appends: "Where two balance lines meet, read the week and balance that satisfy both equations, beginning 8.EE.C.8a; unit 5 owns, teaches and assesses systems." The scope's unit 3 paragraph gets the matching sentence |
| days.csv day 44 | FIRM | partial counted as complete | The progression starts 8.F.B.4 as ~8.F.B.4 (m8-linear-relationships), but the day 44 note said each listed code, 8.F.B.4 included, "is checked in full". Recoding to ~8.F.B.4 failed the unit plan gate (s03.md items), so that recoding was reverted | Day 44 note now adds: "8.F.B.4 is checked in its unit 3 linear portion only (the progression row starts it as ~8.F.B.4), and unit 6 completes and assesses it in full." Scope line 70 now says days 44 and 54 check only that linear portion |
| scope-and-sequence.md:13-36 | SOFT | precision | The earlier-row register lists the main teaching and assessment days but not every later use (for example m7-proportional-graphs 119, m6-four-quadrants 159, m7-decimal-expansion 52 and 88). The last-use grade, and so each treatment, is correct | none |
| days.csv days 15 to 17 vs day 19 | SOFT | wording | Days 15 to 17 "retain ... for the unit assessment", while day 19 calls them formative and scores day 18. Readable as drafts feeding day 18 | none |
| days.csv days 7, 99 | SOFT | kind | Day 7 is Fluency but teaches. Day 99 is Fluency on the first teaching of 8.F.A.2 (sequence.py notes) | none |
| scope-and-sequence.md:147 | SOFT | stale | "the frame punctuation and stale readiness directions are repaired" is history | none |

Counts: 5 FIRM, 4 SOFT.

For the layer above:
- data/progressions/math.csv m8-roots cites IM 8.8 lessons 3 to 5 and 13 to 14. In IM, the cube-root lessons are 12 and 13, and lesson 14 is decimal representations (days.csv maps it correctly). A note only.
- sequence.py's rule 2 note on unit 6 ("m6-exponents wants retrieval") disagrees with the frame's required day 92 readiness. m6-exponents was last used in grade 6, so the frame is right and the script note looks like a tooling quirk.

For the layers below:
- s03.md: the cleaner coding is ~8.F.B.4 on days 44 and 54. When I made that change, unitplan-math-grade-8 failed with "assessment day 44/54: no item for ~8.F.B.4" (s03.md:89). The lower-layer change needed: in s03.md, relabel the day 44 and day 54 items for 8.F.B.4 as ~8.F.B.4, so they count as linear-portion evidence. After that, days.csv days 44 and 54 can carry ~8.F.B.4.
- Unit 3 plan: carry the day 52 note on beginning 8.EE.C.8a (two balance lines meeting).
- Unit 6 plan: use the name "Tank model" for the day 102 product.

Checked:
- Units 20+16+19+14+21+23+20+20 = 153, plus 7 course days = 160; 160 x 50 = 8,000 minutes; 5 a week for 32 weeks.
- Each unit's week labels match its days, and so do checks on day 70 (week 14), day 116 (week 24) and days 158 to 160 (week 32).
- Source lessons: 121 kept + 10 cut = 131; 32 unit days + 7 course days = 39 original days. IM lesson-to-day mapping checked for units 8.1 to 8.8.
- Focus: 123 counted days give 4,945 of 6,150 minutes (80.41 percent). Unit 8 gives 555 of 800 (69.38 percent).
- Fold-ins: 10 x 50 = 500; 80 + 8 + 6 = 94 transferred minutes. Check budgets: 5+35+10, 5+25+15+5 and 5+30+10+5; tree 6+6+4+10+4 = 30. Shorter path: 5+8+20+7+5 = 45.
- All 24 owned rows are placed. All 36 grade 8 codes are taught before any mid, end or course assessment, and each gets a mid or end assessment. All 41 codes exist in CCSS.
- Practices MP1 to MP8 are on the named days. Readiness (days 1 and 92), the rebuilds (days 2, 6, 7 and 105) and the 18 grade 7 retrievals are placed as the frame sets.
- Grade 8 calendar: civics checks on days 48-49, 96-97 and 145-146; civics unit 4 on days 52 to 63; science check on day 75; science units 4 and 5 on days 77 to 104 and 105 to 131; ELA checks on days 89-90 and 125-126.
- Scissors safety controls are present on every day that lists scissors. No timer.

Not checked: unit plans, section plans, days, items.

The read found 5 FIRM. Fixed in the scope and re-checked:
1. Scope line 7: safety-cell sentence matches days.csv.
2. Scope lines 44, 60, 78, 128: stale or false claims about the frame removed or restated.
3. Scope line 98: Pump changed to Tank.
4. days.csv day 52 note and scope unit 3: 8.EE.C.8a begun at IM 8.3.14.
5. days.csv day 44 note and scope unit 3: 8.F.B.4 marked as its linear portion only on days 44 and 54. The ~ recode was reverted because it failed the unit plan gate; see "For the layers below".

SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures (3 notes, unchanged); gate: 0 new failing lines. Result after fixes: PASS.

Final message to the lead: STATUS PASS for ss math-grade-8: 5 FIRM (all fixed), 4 SOFT. Files changed: docs/courses/math-grade-8/scope-and-sequence.md and data/plans/math-grade-8/days.csv (day 44 and 52 notes). sequence.py: 0 failures. gate --course math-grade-8: 0 new failing lines. Recoding days 44 and 54 to ~8.F.B.4 was reverted because it failed unitplan (s03.md items). s03.md needs its 8.F.B.4 items relabeled ~8.F.B.4 before days.csv can carry the tilde.

<!-- read-hashes {"ss:math-grade-8": {"docs/courses/math-grade-8/scope-and-sequence.md": "6f8fc025302e3dbe", "data/plans/math-grade-8/days.csv": "7f127076c2ffe419"}} -->
