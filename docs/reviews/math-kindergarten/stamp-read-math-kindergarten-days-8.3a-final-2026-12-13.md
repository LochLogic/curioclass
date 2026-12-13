STATUS: PASS
Line: days math-kindergarten 146-153

I read days 146 to 153 in full, in order, against each day's section plan block (146 to 151), its days.csv row and its items, wrongs and handbacks rows. Days 152 and 153 are course-level check days (unit C), so I read them against their days.csv rows and the unit plan. As found, there were 19 FIRMs, all in days 146 to 151:
- daycheck failures: F2/F1 ids named on days that do not own them, and day 151 not naming the eleven retained-record rows it judges;
- C151 choices used in practice: the 4 - 3 game card every day and the day 150 model;
- the C151 key expression 4 - 1 = 3 shown in the day 147 and day 151 models, against the plan;
- the plan's practice-hearing roster dropped from Connected work on days 147 to 150;
- day 151 routing error M to day 155 against the plan, the unit plan, d153 and errors.csv.

All are fixed in the day files, and daycheck is clean. The one-adult arithmetic holds on every part (shown below). Days 152 and 153 have no FIRM. Verdict after fixes: PASS.

Timing arithmetic, one adult, 30 children:
- Every Connected work part: 30 s launch + 6 x 45 s = 5:00 while pairs work alone. On day 148 this takes the last 5 of 10 minutes.
- Counting observations: 10 x (120 + 45 + 15 s) = 30:00.
- Fluency observations: 10 x (4 x 45 + 15 s) = 32.5 min + 2.5 setup and tidy = 35:00.
- C151: 30 s + 6 x 45 s = 5:00.
- Exits: hand-out, then 3 paper minutes with at most 2 x 45 s heard inside them, then 30 s collection, about 4.5 of 5 minutes.
- Day 153 Groups: 6 groups x (5 x 2 x 45 s = 7.5 min + 0.5 min) = 48:00.
- Day 152 Numeral display: 21 x about 1 min + 4 = 25. Collection and teen display: 7 x 2 + 9 (holding 6 x 45 s = 4.5) = 23.
- Hearing reaches every child: F2 rosters 1-10, 11-20 and 21-30 on days 146 to 148; F1 the same on days 149 to 151; practice hearing 25-30, 1-6, 7-12, 13-18 and 19-24 on days 146 to 150.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d146.md:44 | FIRM | content | The game uses card s08-G146-4 (4 - 3 = 1), a C151 choice. Plan field 8 says "Keep every C151 choice off practice cards" | The card list drops it: "set card [[s08-G146-4]] (four minus three) aside, kept for a later check" |
| d146.md:38 | SOFT | one-adult | The six practice hearings named no roster. Plan field 3 sets 25 to 30 for day 146 | Added "from children 25 to 30" (done, to close the rotation) |
| d146.md:24 (and 147 to 151) | SOFT | other | The unscored "Start at forty-seven" block repeats every day. days.csv sets it for day 146; plan days 147 to 151 say "Retry a short stretch with teacher cues" | Keep it on day 146 only, or keep it as unscored rehearsal |
| d146.md:30 | SOFT | rule4 | Repair s08-R146 (Rin, four remove one leaves three) mirrors the C151 case five days later | Data recase (section report) |
| d147.md:44 | FIRM | mechanical | daycheck: [[s08-F2-ones]] and [[s08-F2-tens]] belong to day 146 | Changed to `s08-F2-ones` and `s08-F2-tens` |
| d147.md:34 | FIRM | content | [[steps:s08-P147-2]] printed "show complete 3 + 1 = 4 and 4 - 1 = 3". Plan day 147 says "Keep the complete subtraction off the mat", and the C151 shape bars the key expression from models | Replaced the steps with prose that ends "Keep the complete subtraction off the mat." The home part now names [[s08-RK147]], not P147-2, because the home view prints P147-2's look-fors |
| d147.md:38 | FIRM | one-adult | Connected work dropped the plan's six heard turns (field 3: day 147 roster 1 to 6; DEFAULTS: "hears a rotating six a day") | Added "After a 30-second launch, hear children 1 to 6 for one 45-second comment each while pairs work; record names heard." (5:00) |
| d147.md:46 | FIRM | content | The game uses s08-G147-4 (4 - 3), a C151 choice | Set aside, as on day 146 |
| d147.md:71 | SOFT | other | After the fix, the home block has no removal item (P147-2 had none either) | Restore P147-2 at home once its steps lose the equations |
| d148.md:46 | FIRM | mechanical | daycheck: F2 ids belong to day 146 | Backticks, as on day 147 |
| d148.md:40 | FIRM | one-adult | Connected work dropped the six heard turns (roster 7 to 12) and the plan's Ask "Which domino total needs fixing?" (field 7) | Added both in the last five minutes: 30 s + 6 x 45 s |
| d148.md:48 | FIRM | content | The game uses s08-G148-4, a C151 choice | Set aside |
| d148.md:28 | SOFT | handoff | All of day 147's papers come back in Return and repair. The plan returns E147 in Connected work, where its L repair sits | Say "Hold E147 for Connected work" |
| d149.md:38 | FIRM | one-adult | Connected work dropped the six heard turns (roster 13 to 18; plan "Hear six explanations of corrections") | Added: 30 s + 6 x 45 s |
| d149.md:44 | FIRM | content | The game uses s08-G149-4, a C151 choice | Set aside |
| d149.md:30 | SOFT | other | The O fallback repair reuses s08-P149-2, the Fact model item of the same day | Use a fresh empty-result case |
| d150.md:44 | FIRM | mechanical | daycheck: [[s08-F1a-d]] belong to day 149 | Backticks |
| d150.md:34 | FIRM | content | The Fact model taught s08-P150-1 (4 - 3, a C151 choice). Plan day 150: "Verify supplied pictures for 3 - 2 = 1 and 4 + 0 = 4 ... Do not use a C151 choice" | The model now verifies game card [[s08-G150-3]] (3 - 2) and [[s08-P150-2]] (4 + 0); P150-1 is left unused and removed from the student page; home Show is P150-2 and Paper is [[s08-R150]] (3 - 2) |
| d150.md:38 | FIRM | one-adult | Connected work dropped the six heard turns (roster 19 to 24) and the plan's Ask "How can you check that answer?" | Added: 30 s + 6 x 45 s |
| d150.md:46 | FIRM | content | The game uses s08-G150-4, a C151 choice | Set aside |
| d151.md:42 | FIRM | mechanical | daycheck: F1 ids belong to day 149 | Backticks |
| d151.md:54 | FIRM | mechanical | printday FAIL x 11: s08-R-sort ... s08-R-stories (day 151) print on no page and are not named by the day | Named all eleven [[s08-R-...]] where day 151 closes the earlier components after class |
| d151.md:28 | FIRM | rule4 | [[steps:s08-P151-1]] had the teacher point to 3 + 1 = 4 and 4 - 1 = 3 on four objects five minutes before C151, whose key is 4 - 1 = 3. The C151 shape says no complete choice expression in the models | Replaced with prose: cover three of four, correct the claim, "Name the parts in words only, with no equation." Home Show now names [[s08-P151-3]], not P151-1, because the home view prints P151-1's answer |
| d151.md:44 | FIRM | content | The game uses s08-G151-4, a C151 choice | Set aside |
| d151.md:83 | FIRM | handoff | Tomorrow routes E151 error M to "day 155 Groups". Plan field 4, s08.md line 109, d153 Tomorrow and errors.csv (C Z, day 154) all say day 154 | Changed to "day 154 Groups"; handbacks.csv row listed for the lead |
| d151.md:26 | SOFT | other | The first five Hidden-part minutes differ from the plan, which says five squares all covered and 5 + 0 = 5 against 5 - 5 = 0. The day uses P151-1, P151-2 and P151-3 | Align the plan block or the day at the next edit |
| d152.md:32 | SOFT | key | The 21 numeral items are named only as "sC-E152-N01 through N21", never as [[ids]]; printday does not check unit C | Name each [[sC-E152-Nnn]] once |
| d152.md:68 | SOFT | handoff | Tomorrow names errors L, P and J but not K (N01, 1 for none) or A (L, A, C and S, omits one) | Add K and A to the day 154 list |
| d152.md:8 | SOFT | other | The header says `exit: half`, and materials and print list half-sheet exits for days 154 to 157, but the day has no exit | Drop those lines |
| d153.md:72 | SOFT | other | The Side 1 items say "squares" but the page draws small dots | Draw squares |

Counts: 19 FIRM, 11 SOFT.
Per day:
- day 146: 1 FIRM, 3 SOFT
- day 147: 4 FIRM, 1 SOFT
- day 148: 3 FIRM, 1 SOFT
- day 149: 2 FIRM, 1 SOFT
- day 150: 4 FIRM, 0 SOFT
- day 151: 5 FIRM, 1 SOFT
- day 152: 0 FIRM, 3 SOFT
- day 153: 0 FIRM, 1 SOFT
Items whose printed task or key changed: none. No row was edited. s08-P150-1 no longer prints on day 150's student page, and s08-G146-4 to s08-G151-4 are set aside on their days.
Data fixes for the lead:
- items.csv s08-G146-4, s08-G147-4, s08-G148-4, s08-G149-4, s08-G150-4, s08-G151-4: set `path` to `spare` (or retire them and mint a non-C151 removal card, for example 3 - 1). Then drop the "set card ... aside" clause from days 146 to 151 and the `s08-G14x-4` entries from the return lists of days 147 to 152. Those entries are kept only because the gate's hand-back check asks for them.
- items.csv s08-P150-1: set `path` to `spare` (or rewrite it as the plan's 3 - 2 = 3 claim, answer one). Then drop d150's "Leave row ... unused" sentence and `s08-P150-1` from d151's return list.
- items.csv s08-P147-2 steps: delete "After checking, show complete 3 + 1 = 4 and 4 - 1 = 3."
- items.csv s08-P151-1: answer and samples (Shown) become "Four total, one visible, three hidden."; delete "Point to complete joining/taking equations for same four squares." from steps; raise version; regenerate key-teacher.md.
- handbacks.csv `151,155,s08-X151 and remaining gaps,Groups,5,M,...`: to_day 155 becomes 154.
For the layer above: none
Checked / not checked:
- Checked: every part's minutes against days.csv; the one-adult arithmetic above; rosters and coverage; each exit and end item against its plan line and the practice of its day (rule 4, C151 reservations); the Tomorrow and Return hand-offs 145 to 154 against handbacks.csv; safety (large adult-cut paper, low hefting, no food, no disclosure); the student-page SVG counts for days 147 to 153 (day 152's 21 panels, 0 to 20, match N01 to N21; L 20, A 18, C 13, S 9; the nineteen repair shows 10 + 9).
- Not checked: every key (left to the blind key read); built HTML and display pages; days 154 to 160 (the other reader).
The read found 19 FIRM. Fixed and re-checked:
1. d147, d148: F2 ids in backticks. d150, d151: F1 ids in backticks.
2. d151: the eleven s08-R rows named in the after-class judgment sentence.
3. d146 to d151: the 4 - 3 game card set aside in each game list.
4. d147: the P147-2 steps replaced with prose and no equations; home uses RK147.
5. d150: the Fact model uses G150-3 and P150-2; P150-1 is unused and off the student page; the home part uses P150-2 and R150.
6. d151: the P151-1 steps replaced with words only; home uses P151-3.
7. d147, d148, d149, d150: six heard Connected work turns added for rosters 1 to 6, 7 to 12, 13 to 18 and 19 to 24, with the plan's Asks on days 148 and 150.
8. d151: Tomorrow M route changed from day 155 to day 154.
Each fix was re-run through daycheck.py.
daycheck.py after fixes: clean (no FAIL lines; NOTE lines only)

## Lead data fixes (2026-12-13)

- items.csv s08-G146-4 to s08-G151-4 and s08-P150-1: `path` set to `spare` (kept in data, printed on no page). The days' "set aside" clauses, d150's "Leave row ... unused" sentence and the return-list entries were left as they are (day pages are outside this job; they still read correctly).
- items.csv s08-P147-2 steps: dropped "After checking, show complete 3 + 1 = 4 and 4 - 1 = 3."
- items.csv s08-P151-1: answer and Shown sample now "Four total, one visible, three hidden."; dropped "Point to complete joining/taking equations for same four squares." from steps; version 2.
- handbacks.csv `151,155,s08-X151 and remaining gaps,...`: to_day 155 -> 154. daycheck then required day 154 to name s08-X151, so d154's fact group now reads "A unit 8 M from day 151 (`s08-X151`) starts here ...".
- key-teacher.md (u08-3) synced word for word for P147-2 and P151-1.
- Not applied: restoring P147-2 on day 147's home block (a day page change); recasing s08-R146 (SOFT).

Checks after: plan.py tables (0 files changed; s08.md unchanged); plan.py check 12 FAIL, the same 12 known same-stem lines; daycheck.py 8.1, 8.2, 8.3 no FAIL lines.

<!-- read-hashes {"day:math-kindergarten:146": {"courses/math-kindergarten/u08-3/d146.md": "128dc0f731aad4c7"}, "day:math-kindergarten:147": {"courses/math-kindergarten/u08-3/d147.md": "e13528013e605649"}, "day:math-kindergarten:148": {"courses/math-kindergarten/u08-3/d148.md": "274ed68562ef8423"}, "day:math-kindergarten:149": {"courses/math-kindergarten/u08-3/d149.md": "061242377c38aa39"}, "day:math-kindergarten:150": {"courses/math-kindergarten/u08-3/d150.md": "60c7931b9eb82981"}, "day:math-kindergarten:151": {"courses/math-kindergarten/u08-3/d151.md": "b3b7976a86bc9a65"}, "day:math-kindergarten:152": {"courses/math-kindergarten/u08-3/d152.md": "894f1efff5d22a69"}, "day:math-kindergarten:153": {"courses/math-kindergarten/u08-3/d153.md": "bc04588d4e6a78d1"}} -->
