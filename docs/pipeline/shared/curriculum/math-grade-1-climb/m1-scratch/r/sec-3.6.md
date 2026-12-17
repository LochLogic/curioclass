STATUS: FAIL
Line: section math-grade-1 3.6

Read cold: the section plan docs/courses/math-grade-1/u03-6.md in full, and all 19 pieces in courses/math-grade-1/u03-6/ (opener, S64 slip, sort cards, unknown-equation sheet, related story cards, deck 66, M3 private cards and paper panels, story fragments, three-group story sheet, closing ten sheet, split removal slip, make-ten and reach-ten closing slips, exits 64 to 67, exit key). I judged them against s03.md, the days.csv rows for days 64 to 68, and the items.csv rows. The math on every piece is right: every count, picture, key and wrong answer checks out. Every copy of data matches. The plan has three FIRMs. Two are fixed in place. One cannot be fixed in my files: on day 67, M3 for roster 16 to 30 gets about 12 teacher minutes against the 15 the unit plan budgets. The same day also drops the roster 13 to 18 Synthesis turns that days.csv requires. The block minutes come from days.csv and the day shape, so the fault sits in the layer above, and the read stays FAIL.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/u03-6.md:132-133 | FIRM | one-adult | Day 67 M3 for roster 16 to 30 runs "about 13 minutes in all": 8 page minutes less 1 for reading the cards, plus Partners 5, leaves 12 teacher minutes. 15 turns at 60 s (m3-private-cards "one quiet minute"; day 66 protocol 30 + 10 + 20 s) need 15 minutes. That is 3 short, and day 66 carry-overs come on top. Unit plan field 5 says "fifteen minutes each for fifteen children"; U6 row 67 says "15 for the remaining mental observations". days.csv day 67 also asks Synthesis to hear roster 13 to 18 (6 x 45 s = 4.5 min) while the teacher is at M3. | Unfixed: the block minutes are data. See "For the layer above". |
| docs/courses/math-grade-1/u03-6.md:133 | FIRM | handoff | "they speak first on the next day with a Partners part": day 69 (u04-1/d069.md:52) hears roster 25 to 30, not 13 to 18. | Now: "Roster 13 to 18 is not heard today, because M3 holds the teacher; they are next heard when the rotation reaches them in unit 4." |
| docs/courses/math-grade-1/u03-6.md:69 | FIRM | other | The error table puts the A repair in a "Day 67 small group (On your own), 5 minutes". The day 67 block (lines 129, 132) says the A repair is the warm-up's and M3 takes the small-group time, so the plan contradicts itself. | Row A now reads: day 67 warm-up, inside its 5 minutes (M3 takes the small-group time). |
| docs/courses/math-grade-1/u03-6.md:54 | SOFT | other | The E66a wrong answer was worded differently from items.csv s03-X66a. | Now verbatim: "14, counting back with eighteen as the first word (A)". |
| docs/courses/math-grade-1/u03-6.md:67, 118 | SOFT | other | The F repair says "retry on a fresh story, 16 − □ = 12", but that story is the whole-class warm-up retry the same day (s03-P66r-1), so it is not fresh for the small group. | Lead's choice: a new small-group story, such as 15 − □ = 11 (needs an items row). |
| docs/courses/math-grade-1/u03-6.md:102-103 | SOFT | other | The Teach puppet shows error L on □ + 3 = 11, and Together story 1 is the same equation. The Together check repeats a case just modeled. | Optional: a different start-unknown for the puppet (data change on s03-K65 / plan line). |
| courses/math-grade-1/u03-6/sort-cards.md:11 | SOFT | other | The plan says "picture labels", but the headings print words only ("a double", "count up", "down to ten"). Day 64 draws the cues on the board, but the printed cards and the student page carry no picture cue. | Add a picture cue beside each heading word when art is made. |

Counts: 3 FIRM, 4 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: days.csv day 67 `note`: replace "Synthesis hears roster 13 to 18, six 45-second turns; everyone else marks the Synthesis response card, returned privately with the next Practice return." with "Roster 13 to 18 is not heard on day 67: M3 holds the teacher through Synthesis; the rotation reaches them again in unit 4." Also the M3 split below, if adopted.
For the layer above:
1. Day 67 M3 cannot fit. Proposed: M3 hears roster 16 to 27 on day 67 (12 minutes, one minute each). Roster 28 to 30 takes the first 3 minutes of day 68 Familiar puzzles, before the owed S67-story turns (25 x 45 s, about 19 minutes, still fits in the 22 left). Edit to match: s03.md field 5 M3 ("days 66 and 67, fifteen minutes each" and "No new interview"), s03.md U6 row 67, and the days.csv notes for days 67 and 68. The section plan and days 67 and 68 then follow.
2. s03.md U3 exit table disagrees with items.csv. Day 66 reads "15 - 8 and 4 + 7 ... Seven and eleven", but s03-X66a/b are 18 − 5 = 13 and 7 + 7 = 14. Day 67 reads "write its equation with an unknown total and mark a ten", but s03-X67 says "The total, 16, is not required". Align U3 to items.csv.
3. s03.md field 5 S67b says "write the steps you take", but the s03-S67b stem says "Draw to find out, then write the number". Pick one.
For the layers below: day 67's M3 FIRM (above) stays open on d067. Day 69 (courses/math-grade-1/u04-1/d069.md:26) should name "day 68's assessment" for the hand-back of C1 and C2: the d068 gate line. All other day faults are fixed (see days-3.6.md).
Checked / not checked:
- Checked: the plan against s03.md fields 2, 5, 6, U3, U6, U10, the days.csv rows for days 64 to 68, and every items.csv row for these days; all piece math and pictures (dot counts, tracks, frames, kites); rule 4 overlaps of exits and checks with decks and practice; safety lines.
- Not checked: scope-and-sequence.md and frame.md beyond the 60-minute day; other sections' pieces beyond those my days use; I did not solve every check item (the blind key read does).
The read found 3 FIRM. Fixed and re-checked:
1. u03-6.md:133: false hand-off to day 69 replaced with a true line.
2. u03-6.md:69: error A row moved to the day 67 warm-up.
(Unfixed: the day 67 M3 and roster 13 to 18 timing, which goes to the layer above.)
daycheck.py after fixes: no FAIL line. One gate line remains: "d068.md: items 1 and 2 are judged after class, but day 69 never hands back "day 68's assessment"". Only day 69 (unit 4) can fix it.
