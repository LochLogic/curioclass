STATUS: PASS
Line: days math-kindergarten 1-5

Read cold, in order: courses/math-kindergarten/u01-1/d001.md to d005.md in full, with their pieces, against the u01-1 plan's day blocks, days.csv rows 1 to 5, items.csv, s01.md and ENGINES `explicit` (K floors from `dayshape.py shape`: Warm-up 5 to 10, Teach and Together 15 to 21, On your own at least 12, Partners at most 9). Every day runs the engine in substance: a Warm-up where every pair or child shows a recall (day 1 the hook, days 2 to 5 a counted pass plus the return-and-repair routine, 5 + 1 + 1 + 2 + 1 = 10), Teach 6 to 8, Together 10 with a `Show:` line and a real move (scan every tray or set at each pause, isolate and replay a skip, park a revisit under a cover, rehearse a broken stretch), On your own 18 of solo passing, dotting and building with the flagged group for five minutes and six counts heard in five more (6 x 45 s + 30 s = 5 min), Partners 8 (15 pairs at once, 2 x 2 x 45 s = 3 min plus handling), and an 8-minute exit every child answers on paper (1 + 2 + 6 x 0.75 + 0.5 = 8), with Tomorrow naming the repair. Goals, items, exits, credits and hand-offs are kept. No FIRM found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-kindergarten/u01-1/d001.md:22 | SOFT | engine | The Warm-up is the three-cube hook; nothing precedes day 1, so it is recall of hand actions, not retrieval of taught work. Every pair shows, so I1 holds in form | None needed on day 1; keep |
| courses/math-kindergarten/u01-1/d001.md:64 (same wording d002 to d005 exits) | SOFT | other | "Uncover only at each child's turn. Read [[s01-X1]] aloud at each turn" reads as one child at a time, while the next paragraph has 24 working at once for 2 minutes | "Read the prompt once for the 24 and again at each of the six turns; the six keep slips covered until their turn" |
| courses/math-kindergarten/u01-1/d002.md:60 (d003:60, d004:60, d005:62) | SOFT | one-adult | The six heard in the last five minutes of On your own are the same six heard again at the exit (rows 7 to 12 on day 2, and so on) | Hear the next rows at one of the two slots |
| courses/math-kindergarten/u01-1/d005.md:40,48 | SOFT | engine | Both Together parts replay error A; the day's new error F (hidden edges) is only shown in Teach | Make the 3-minute part an F check on the signal |
| courses/math-kindergarten/u01-1/d005.md:70 | SOFT | timing | E5 is a silent tray choice ("Observe silently without requesting a count"), yet 4.5 minutes go to hearing six | Use those minutes for the 24's choice check, or hear the six count five loose pieces instead |

Counts: 0 FIRM, 5 SOFT. Per day: d001 0 FIRM 2 SOFT; d002 0 FIRM 1 SOFT; d003 0 FIRM 0 SOFT (shared wording counted on d001); d004 0 FIRM 0 SOFT (shared); d005 0 FIRM 2 SOFT.

Retrofit verdict per day:
- d001, explicit: better. The puppet skip is now a whole-class dot-and-scan with a replay, and the exit is on every child's paper.
- d002, explicit: better. Every child passes and dots during the revisit fix, and the flagged group is met.
- d003, explicit: better. Choral order plus a dot scan replaces a heard few.
- d004, explicit: better. A freeze-between-touches scan catches error D in every tray.
- d005, explicit: same to better. The support choice is real solo work, but the guided part repeats A rather than F.

Items whose printed task or key changed: none
Data fixes for the lead (days.csv, all columns other readers do not own; one list for days 1 to 17):
- `check_min`, rows 1 to 17, name the removed parts (Hook, Counting words, Explore and notice, Guided pairing, Familiar centers, Observation centers, Share and tidy...). Replace them with the parts as written. Day 1: "Warm-up 8; Teach 8; Together 10; On your own 18; Partners 8; Exit ticket 8". Days 2 to 11 and 14: "Warm-up 10; Teach 6; Together 7; Together 3; On your own 18; Partners 8; Exit ticket 8". Days 12 and 13: "Warm-up 10; Teach 6; Together 7; Together 3; Partners 8; On your own 18; Exit ticket 8". Days 15 to 17: "Warm-up 5; Teach 6; Together 7; Together 2; On your own 30; Partners 5; Exit ticket 5". Row 18 is unchanged.
- `opens` and `opens_min`, rows 1 to 17, name removed parts. Set `opens` to "Warm-up; Teach". Set `opens_min` to 16 on days 1 to 14 and 11 on days 15 to 17. This assumes the column means the parts before Together; the lead should confirm.
- `safety`, rows 1 to 18, ties washing to removed parts: "during exploration and Guided pairing" on rows 1 to 5, "in the last eight pair minutes and first fifteen center minutes" on rows 6 to 14, and "over 23 center minutes" on rows 15 to 18. Replace each washing sentence with "Sets stay personal; partners never exchange them. Use individual paper throughout; a child who handles another set washes with soap and dries before touching fresh pieces."
For the layer above: s01.md:161-183 (U6) claims "These schedules match the written days" but its Timed parts are the pre-retrofit ones for days 1 to 17. Replace each cell with the check_min strings above, in "N (Part)" form.
Checked / not checked:
- Checked: each part's minutes (all total 60), role words and order, `Show:` and the move behind it, On your own floor and solo doability, exit for every child, Tomorrow hand-offs both ways, days.csv goals and exits, item ids (all exist in items.csv), credit lines, six and nine kept out, safety (large paper, trays, no food, sets not exchanged).
- Not checked: print layout and page sides (no Chrome); At home steps only skimmed for timing (25 to 30 minutes).
The read found 0 FIRM. Fixed and re-checked: none
Checks after fixes: clean

<!-- read-hashes {"day:math-kindergarten:1": {"courses/math-kindergarten/u01-1/d001.md": "137f60f84220a022"}, "day:math-kindergarten:2": {"courses/math-kindergarten/u01-1/d002.md": "a02b10e250700480"}, "day:math-kindergarten:3": {"courses/math-kindergarten/u01-1/d003.md": "640cab6ba132d8e4"}, "day:math-kindergarten:4": {"courses/math-kindergarten/u01-1/d004.md": "e67bdd662c86ca71"}, "day:math-kindergarten:5": {"courses/math-kindergarten/u01-1/d005.md": "1347eada937ea190"}} -->
