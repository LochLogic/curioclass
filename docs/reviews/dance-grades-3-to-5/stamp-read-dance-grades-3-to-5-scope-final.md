STATUS: FAIL
Line: scope dance-grades-3-to-5 (trusted final read, align up)

The trusted final read of the text the contributor passed (docs/reviews/dance-grades-3-to-5/stamp-read-fix456-dance-grades-3-to-5.md) found 1 FIRM. The fixes were made in the scope's home in the same change and are re-checked in dance-grades-3-to-5-scope-final-recheck.md. The full read follows.


I read docs/courses/dance-grades-3-to-5/scope-and-sequence.md in full and the text of all 192 rows of data/plans/dance-grades-3-to-5/days.csv. I judged them against the frame (in full), the course's rows in frames.csv and course-list.csv, the 24 arts.csv rows for strand da, grades 3 to 5, the words-file lines for the 63 ids, the context pages and calendar.csv for the science and ELA weeks the scope cites. The scope and days.csv agree with the frame on units, day spans, checks, the once-a-week path, retrieval, safety and the Cn10 options. Every id is placed in its own grade's year and taught before it is assessed. I found one FIRM: the scope said a note was in days.csv that is not there. I fixed it with a one-line edit to the scope. Verdict after the fix: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| scope-and-sequence.md:27-28 | FIRM | claim the source does not support (scope against days.csv) | The scope says "units 1, 5 and 9 name the lean in day 1's connection", but the notes for days 1, 65 and 129 do not mention physical education, and no other row in days.csv does either. The lean is named only in the scope's own Leans lines for units 1, 5 and 9. | Change "(units 1, 5 and 9 name the lean in day 1's connection)" to "(units 1, 5 and 9 name the lean in their Leans lines below)". Done. |
| scope-and-sequence.md:149 (unit 1 Candidate settled); days.csv day 15 | SOFT | scope and days wording | The scope says the seated version is "used on days 3, 14 and 15". The notes for days 3 and 14 carry it, but day 15's note does not. The scope places it in the showing guide, so nothing contradicts. | For the next edit of day 15: add the seated or one-limb sentence that days 14 and 78 have. |
| scope-and-sequence.md:272-273 (unit 8 Candidate); days.csv day 124 | SOFT | scope and days wording | The scope says "inside days 118 and 124". Day 118's note names the seated audience place; day 124's note does not. | For the next edit of day 124: name the seated audience place in its stage plan. |
| scope-and-sequence.md:415-417 (Shorter path, year about 10 days short) | SOFT | internal wording | The bullet says a fold-in drill moves into "the two sessions after it". The table moves day 142 into day 141 and day 159 into days 157 and 158, which come before it. The table states each case, so a teacher is not misled. | Add "(or, where the table says, the sessions before it)" to the bullet. |
| days.csv, notes throughout (e.g. days 12, 14, 21, 65) | SOFT | style | Possessives are dropped in the notes: "the unit one critique", "the student own", "the school device with the family yes". | Restore the "'s" when each row is next edited. |
| days.csv days 31, 95, 161 | SOFT | boilerplate | The written-day note includes "show items at the teacher spot ... (12)", but units 2, 6 and 10 have no show items on those days. | Say "no show items; others finish a kept card" on those three rows. |

Counts: 1 FIRM, 5 SOFT.

For the layer above: none. (Advisory only: the year 4 year-end check puts three written items plus the twice-danced unseen phrase into a 10-minute written part. That is the frame's own budget and does not fail the scope.)
For the layers below: the unit 1 and unit 8 plans should carry the seated look-for version on day 15 and the seated audience place on day 124. Unit plans 5 and 9 should restate the floor rule's "seen in a suitable space before met" on the jump look-for days (70, 78, 134, 143, 179).

Checked:
- Arithmetic. 12 units; 192 days, 64 a year: 60 in units, 2 checks and 2 respond days. Unit spans and counts match the frame and the calendar table: 16, 16, 16, 12 in years 3 and 4; 17, 17, 14, 12 in year 5. Days run 1 to 192 with no gaps. Each unit's stretch and unit values match its days. Kinds are all valid. All 192 school_day values match the scope's formula. Weeks are right: unit 9 runs weeks 1 to 9, unit 10 weeks 9 to 17, and the checks fall in weeks 17 and 26 in years 3 and 4, 18 and 26 in year 5. Those weeks are clear of the core check weeks that CALENDAR.md lists for grades 3, 4 and 5. frames.csv matches: 12 units, 192 days, 40 minutes, 2 a week, 96 weeks. The course-list rows selector matches.
- Minutes. Day 2: 3+5+10+15+4+3 = 40. Unit showing day: 40. Written day: 37. Mid-year check: 40. Year-end check: 38. The 30-minute shorter period fits.
- Once-a-week path. Units take 8/8/7/5 sessions in years 3 and 4 and 9/8/6/5 in year 5, with 1 check and 1 respond session for each check: 32 a year. The session for every one of the 192 rows matches the scope's merge table and the frame. The unit 12 five-session plan matches the frame. Respond sessions fall in weeks 18 and 27 (19 and 27 in year 5).
- Course-level checks. Days 33, 51, 97, 115, 163 and 179 sample exactly the frame's ids. Respond days are 34, 52, 98, 116, 164 and 180. Each draws only on units assessed at least 7 weeks earlier. The pairing into two look-fors and the 42 unsampled ids add up: 13 + 15 + 14 unsampled against 8 + 6 + 7 sampled, which gives 21 a year.
- Placements. Each unit's codes in days.csv equal the frame's owned ids. Every code sits in its own grade's year (63 ids). Each id first appears on a teaching day before its first check day. Each retrieves cell names the year before's rows on day 2 of its unit, with the grade 2 reteach in year 3 and the mixed-class reteach in years 4 and 5.
- Cn10 options. The own-life ties in DA:Cn10.1.3a (days 21, 29, 31, 51) and DA:Cn10.1.4a (days 87, 93, 95) have the invented child or story character, marked the same. DA:Re7.1.5b's own-culture choice has the style cards, marked the same (day 171). The other Cn10 ids ask for no own-life tie.
- Safety. Every unit's day 1 copies the unit 1 hazards and controls. Days with their own hazard name it: spins (41), stamping in bare feet (41, 86), the plank limit (68), jumps (70, 134), found sound (133), outdoors (124, 187), light (59, 123), costume pieces and umbrellas (59, 184), no heights (181), no lifts and no partner throws (154). Recording needs the family's yes, feet or hands only, and a face is never required (182). Food is taught only through the invented dancer (69, 79, 136, 144).
- Facts checked against the frame and from knowledge; no web search was needed: Esplanade 1975, L'Ag'Ya 1938, Accumulation 1971, Triadic Ballet 1922, Fuji Musume, Beach Birds 1991, The Firebird with Tallchief and Chagall, Stomp 1991, Water Study, Cursive by Cloud Gate, Hard Time Blues, the Lindy hop at the Savoy, Emergence, Roof Piece, frevo. Science grade 4 unit 3 runs weeks 11 to 14 and science grade 5 unit 1 weeks 1 to 4 (calendar.csv). ELA grade 5 unit 3 runs weeks 17 to 25.
- Spelling and style: no em dashes, no UK spellings ("Theatre" appears only in a company's own name), "Curio Class" always in full.
- Script results. sequence.py check: 0 failures, before and after the fix. frame.py check: dance-grades-3-to-5 has 0 failures (notes: 60 unit days a year; 12 units, 192 days). gate.py --course: 0 failing lines, and 0 new against the baseline after the fix. The index-reports and plan-links gates exit non-zero, but they did so on the baseline run before any change too.

Not checked: unit plans, section plans, days, items.

The read found 1 FIRM. Fixed in the scope and re-checked:
1. scope-and-sequence.md lines 27-28: "(units 1, 5 and 9 name the lean in day 1's connection)" became "(units 1, 5 and 9 name the lean in their Leans lines below)". The Leans lines of units 1, 5 and 9 do name the physical education units. I re-ran sequence.py check (0 failures) and gate.py --course dance-grades-3-to-5 (0 new failing lines).
Result after fixes: PASS.

Final message to the lead: STATUS: PASS. 1 FIRM, 5 SOFT. The FIRM was a scope claim that days 1, 65 and 129 name the physical education lean; I fixed it by pointing to the scope's own Leans lines. Files changed: docs/courses/dance-grades-3-to-5/scope-and-sequence.md (one line). days.csv is unchanged. Gate: 0 new failing lines; sequence.py 0 failures; frame.py 0 failures for this course.


<!-- read-hashes {"ss:dance-grades-3-to-5": {"data/plans/dance-grades-3-to-5/days.csv": "3cbec762bae6963f", "docs/courses/dance-grades-3-to-5/scope-and-sequence.md": "4a167bb60a342c5c"}} -->
