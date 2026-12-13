STATUS: PASS
Line: days math-kindergarten 154-160

I read days 154 to 160 in full and in order, with their tickets and keys (d158, d159, d160). I judged each against its days.csv row (all columns), its items.csv, wrongs.csv and errors.csv rows (stretch C letters), the section plan (routing into days 154 and 155), s08 fields 7 and U11, scope and sequence (days 152 to 160 and the end of the course), DEFAULTS.md and LESSON-DAY.md. Every day adds to 60 minutes. Each one-adult part fits once the fixes below are in: 3 x 13-minute group slots + 1 = 40; centers are 2 x 8 + 4 = 20, with six heard children at 45 s each = 4.5 min inside them. Hand-offs run day to day without a gap (each Revision part returns the day before's paper), and day 160 is the course's last day according to scope and sequence. Safety is sound: large adult-cut paper pieces, low hefting, no food, one-actor invented scenes, and nothing that asks a child to disclose anything. I found 7 FIRM and fixed 5. Two remain. On days 156 and 158 the exit uses exactly the numbers the lesson taught, which LESSON-DAY rule 3 forbids, and only an items.csv change can fix that. Verdict: FAIL on d156 and d158.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d154.md:39 | FIRM (fixed) | ladder / layer above | s08 field 7 says "Day 154 groups address J or K through spoken transitions", and day 154 gives the tens transfer sC-X154-4. But no group taught tens transitions: the count group repairs an object route (sC-K154-1, K.CC.B.5). | Added to the count group: "A unit 8 J or K (days 146 to 148) works here on spoken transitions instead: move one loose ten-group per tens word, rebuild the missed decade bridge, then take sC-X154-4." Also added to the fact group: "A unit 8 M starts here (uncover and partition the fixed total); its transfer comes day 155." |
| d154.md:73 | FIRM (fixed) | content (self-contradiction) | Groups (line 37) defines error P as "replaces ten ones by one mark", which is what errors.csv says P means. Tomorrow said "Error P adds the whole teen again". Adding seventeen more is the whole used as a part, which is R in errors.csv and in wrongs for sC-X160. | Tomorrow now reads "Error R adds the whole teen again or omits a joined part, ...". The wrongs row has to change to match (data fix 3). |
| d156.md:41, 63 | FIRM (not fixed) | rule4 | The practice sC-P156-1, "Show this split of ten.", uses 4 and 6 (10 = 4 + 6). The exit sC-X156 uses six and four as the parts of ten: the same numbers. LESSON-DAY rule 3 says no exit may use the numbers of the practice. | Data fix 1. In the day, the At home line now reads "Expect the supplied two parts", so it fits either pair. |
| d158.md:37, 41, 94 | FIRM (not fixed) | rule4 | The worked example sC-K158-1 (10 = 4 + 6, four striped and six plain; children copy it onto their student page) and the practice sC-P158-1 (cards 4/6 and 6/4) teach exactly the exit sC-X158: four given, six needed. | Data fix 2. |
| d158.md:45 | FIRM (fixed) | timing | Read as a whole-class model, the parts sum to 5 min + 2 x 8 min centers + 4 min set-up = 25 min, but the part has 20. | Now reads "for five minutes with those children inside the first eight-minute center": 16 + 4 = 20. The teacher's minutes are 5 + 4.5 = 9.5 of the 16 center minutes. |
| d159.md:37, 45 | FIRM (fixed) | timing | Targeted centers had the same overrun as day 158: 5 + 16 + 4 = 25 > 20. Teaching first (10 min) also held an unbudgeted repair of up to 5 min for Q or B (s08: 5 to 10 min if many) before first teaching of a new routine (sC-K159-guess and sC-K159-count, twelve squares, writing 12). That leaves 5 min or less for new teaching. | The centers repair now sits "with those children, inside the first eight-minute center". The Q and B correction moved from Teaching first to Targeted centers ("complete-ten cards (day 158 Q or B)"). Teaching first keeps its 10 min for the new routine. |
| d159-ticket.md:15 | FIRM (fixed) | content | The Check row printed "=" between the "more than ten" choice picture (13 dots) and the numeral box. A correct answer would read 13 = 14 on the child's paper, a false statement. | Removed the "=" text element. The teacher explains the numeral box ("Explain fields" in the steps). |
| d154.md:97; d155.md:97 | SOFT | other | Side 2 of the student page prints an "Exit" box, but the Exit part has each child mark the assigned half-sheet Exit box. That gives two Exit boxes. Also, "Correct this twelve drawing" (sC-K154-2) prints with nothing to correct, for children outside the teen group. | Drop Side 2's Exit box, or say "Side 2 is spare paper". Print the supplied 12 drawing (one big mark and two dots) above the box. |
| d154.md:18 | SOFT | one-adult (prep) | The teacher hand-draws each assigned exit stimulus before class. sC-X154-4 alone needs one, four and three groups of ten individual ones: 80 dots a sheet, about 1.5 to 2 min each. For 10 children that is 15 to 20 min, plus four other routes. Before-class time is not budgeted. | Give the five routes as printed half-sheets (one master each), or let the teacher draw sC-X154-4 once on a shared card. |
| d155.md:39 | SOFT | timing | One 13-minute Comparisons slot can hold length, weight and attributes, each with different objects. | Name one comparison need per slot, as Groups already says ("one priority per child"). |
| d157.md:41 | SOFT | rule4 (shape) | The practice sC-P157-1 (draw two tray plans for ten) has nearly the exit's shape (sC-X157: draw a different tray plan). The exit adds only a supplied plan and a new actor. This is a weaker exit, so SOFT under AGENTS. | No change. Consider a fix or a different representation for the exit at the next data pass. |
| d158.md:22 | SOFT | other | The days.csv row for day 158 says the day opens with a 5-minute Revision part. The day opens with Counting; Revision is the third part. Days 159 and 160 are the same. daycheck.py checks only the minutes. | Either move Revision first or change opens to Counting (lead's call). |
| d158.md:41 | SOFT (fixed) | one-adult (materials) | "Work in fifteen pairs, one card at a time" with nine complete ten-frame cards could mean 15 x 9 = 135 hand-made cards. | Now "Hold up one class set of nine cards, one card at a time; fifteen pairs check it with squares": 9 cards x (2 x 30 s) = 9 min, plus 1 min tidy. |
| d159-ticket.md:15 | SOFT | other | The "more" choice picture shows 13 dots beside a 14-bar count, which invites labeling the count 13 (error L). | Use 15 or 16 dots for the "more" picture at the next ticket edit. |

Counts: 7 FIRM (5 fixed, 2 not fixed), 8 SOFT.
- d154: 2 FIRM (fixed), 2 SOFT
- d155: 0 FIRM, 2 SOFT
- d156: 1 FIRM (not fixed), 0 SOFT
- d157: 0 FIRM, 1 SOFT
- d158: 2 FIRM (1 fixed, 1 not fixed), 2 SOFT
- d159: 2 FIRM (fixed), 1 SOFT
- d160: 0 FIRM, 0 SOFT. The d160 NOTE about day 161 does not apply: scope and sequence makes 160 the last course day, and the day hands its paper to the next teacher.

Items whose printed task or key changed: sC-X159 (ticket picture: the "=" sign is removed; the stem, key and bars are unchanged). The student pages of d154 to d157 now print sC-PNNN-count, -gamea and -gameb in teaching order, which clears four daycheck NOTEs. No stem or key changed.

Data fixes for the lead:
1. items.csv sC-P156-1: change the pair from 4/6 to 2/8. Answer: "Two and eight; 10 = 2 + 8 and 2 + 8 = 10." The Look-for in steps and the Shown sample become "Same two/eight remains ten with total on either side." Keep the stem. The days.csv goal for day 156 is "Make and break apart ten and explain the complementary parts"; this tests the same thing.
2. items.csv sC-K158-1: change the pair from 4/6 to 2/8. Answer: "Two and eight make ten." Steps: "Supply ten occupied frame places, two striped and eight plain; complete card 10 = 2 + 8. Read aloud, count each part then whole. | Look for: Eight is the partner, not a copy of two; ten individual ones remain visible." Samples: "Shown: Connects eight plain places to eight on the card. | Not yet seen: Calls two its own partner. (error Q)". wrongs.csv sC-K158-1 shown: "Calls two its own partner.". In sC-P158-1, drop the 4/6 and 6/4 cards, which are reserved for sC-X158. Answer: "1/9, 2/8, 3/7, 5/5, 7/3, 8/2, 9/1; each pair totals ten." Steps: "Seven supplied COMPLETE records ...". The d158 text then changes "nine" to "seven" at lines 41, 49 and 59 (7 cards x 60 s = 7 min, 3 min tidy and talk). The days.csv goal for day 158 is "Find and record the partner of ten for a number 1 to 9"; the exit still samples one.
3. wrongs.csv sC-X154-2 "Adds seventeen more.": change error P to R. Note: "Error R: Adds seventeen more. Correct: Adds seven, preserves ten." P in errors.csv is "Ten ones become one mark".
4. days.csv day 155: add K.OA.A.5 to codes and mk-fluency-within-5 to skills. sC-K155-5 and the exit sC-X155-8 are K.OA.A.5, and `shows` lists sC-X155-8.
5. days.csv day 157: sC-K157-1 is coded K.OA.A.2, which the row's codes (K.OA.A.3; K.OA.A.4) do not hold. Add K.OA.A.2 to the row or recode the item K.OA.A.3.
6. items.csv: the duplicate stems that fail plan.py check (sC-P154 to P157 -count, -gamea, -gameb); details are in the section report.

For the layer above:
- LESSON-DAY rule 3 against the days.csv goal for day 158 ("partner of ten for a number 1 to 9"): a practice that checks all nine pairs means any partner-of-ten exit reuses a practiced pair. Owner call: exempt a full-set verification practice from rule 3, or keep data fix 2 (the practice holds back the exit pair).
- s08 field 7 against items.csv on where the exit 151 M transfer sits (day 154 or day 155): see the section report.

Checked / not checked:
- Checked: every part's minutes and its one-adult arithmetic; roster and turn counts; the exit routes against days.csv `shows`; error letters in the days against errors.csv (stretch C) and wrongs.csv; rule 3 and 4 numbers for every example, practice and fix against each exit; the SVG counts on the tickets (d158 pockets: 4 filled at top 1/3 and bottom 2/5, 6 empty; d159: 14 bars, choices of 7, 10 and 13; d160: 8 printed marks and a torn region, label 18); key lines for sC-F158-1 (3 + 3 leaves four places) and sC-X160 R (18 + 8 = 26); At home totals (30 min each); safety.
- Not checked: every key solved cold (the blind key read follows); generated d154 to d157 key pages; print layout in Chrome.

The read found 7 FIRM. Fixed and re-checked:
1. d154.md:39: the count group now takes unit 8 J/K tens transitions before sC-X154-4; the fact group starts unit 8 M.
2. d154.md:73: Tomorrow letter P is now R, matching errors.csv (data fix 3 aligns wrongs).
3. d158.md:45: the 5-minute model now sits inside the first eight-minute center (20 min).
4. d159.md:37, 45: the centers model is inside the first center; the Q/B correction moved out of Teaching first into centers.
5. d159-ticket.md:15: removed the "=" that made the record read 13 = 14.
Not fixed (data only): d156 (sC-P156-1 against sC-X156) and d158 (sC-K158-1 and sC-P158-1 against sC-X158). These pages stay FAIL until data fixes 1 and 2 are made.
daycheck.py after fixes: clean (no FAIL lines; d154 to d159 clean; d160 one NOTE).

## Lead data fixes (2026-12-13)

- Day FIRM d156 closed: items.csv sC-P156-1 is now the pair two and eight (answer "Two and eight; 10 = 2 + 8 and 2 + 8 = 10."; Look for and Shown "Same two/eight remains ten ..."); wrongs.csv note updated to match. days.csv day 156 goal: "Make and break apart ten and explain the complementary parts"; the item tests the same thing. d156.md prints the item by [[id]] and its At home line was already pair-neutral, so the day file needed no edit.
- Day FIRM d158 closed: items.csv sC-K158-1 is now 10 = 2 + 8 (answer, steps, samples as in data fix 2); wrongs.csv sC-K158-1 shown "Calls two its own partner."; sC-P158-1 drops the 4/6 and 6/4 cards (answer "1/9, 2/8, 3/7, 5/5, 7/3, 8/2, 9/1; each pair totals ten.", steps "Seven supplied COMPLETE records ..."). days.csv day 158 goal: "Find and record the partner of ten for a number 1 to 9"; the practice still verifies seven pairs and the exit samples one, so nothing tests less. d158.md: seven cards, seven minutes plus three tidy and talk, "never mastery of every partner", "seven-card round". d158-key.md synced word for word.
- wrongs.csv sC-X154-2: error P -> R, note "Error R: Adds seventeen more. Correct: Adds seven, preserves ten."
- Exit items sC-X156 and sC-X158 unchanged.
- Not applied: data fixes 4 and 5 (days.csv day 155 codes and skills; day 157 codes or sC-K157-1's code) go to the layer above, since days.csv is not edited here. Data fix 6 (duplicate stems of sC-P154 to P157 -count, -gamea, -gameb) is one of the 12 known plan.py check failures; it changes no key or sample, so it is left for the lead.

Checks after: plan.py tables (0 files changed; s08.md unchanged); plan.py check 12 FAIL, the same 12 known same-stem lines; daycheck.py 8.1, 8.2, 8.3 no FAIL lines.

<!-- read-hashes {"day:math-kindergarten:154": {"courses/math-kindergarten/u08-3/d154.md": "1eb8d9eb30a636d6"}, "day:math-kindergarten:155": {"courses/math-kindergarten/u08-3/d155.md": "464b85a7360b92dc"}, "day:math-kindergarten:156": {"courses/math-kindergarten/u08-3/d156.md": "608717e2b9efd372"}, "day:math-kindergarten:157": {"courses/math-kindergarten/u08-3/d157.md": "15299bf441ec47b7"}, "day:math-kindergarten:158": {"courses/math-kindergarten/u08-3/d158.md": "0f99516b8e0e1df7"}, "day:math-kindergarten:159": {"courses/math-kindergarten/u08-3/d159.md": "76c8d2e2c77afbca"}, "day:math-kindergarten:160": {"courses/math-kindergarten/u08-3/d160.md": "0d5394bf5a9d37e9"}} -->
