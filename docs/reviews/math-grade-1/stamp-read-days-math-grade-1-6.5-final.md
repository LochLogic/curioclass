STATUS: PASS
Line: days math-grade-1 126-128

Read cold: days 126, 127 and 128 in full (teacher page, At home, student page), against the section plan 6.5, the days.csv rows, items.csv, wrongs.csv, handbacks.csv, materials.csv, DEFAULTS.md, ENGINES.md and the unit plan, with day 125 and the opening of day 129 for the hand-offs. Part minutes sum to 60 on each day (5+4+15+16+13+2+5; 5+3+32+13+2+5; 5+10+8+17+15+5). Turns are counted: L 8 and 6, N 13 + 2 on each day, M 8, 8, 8 and 6, closure six at 40 seconds. Every Check line, exit key and error letter agrees with the data. Both `Show: boards` lines have a real move behind them (scan all, a named reteach past ten wrong, boards again). Four FIRM faults found, all fixed. Verdict: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d126.md and d127.md, materials and print | FIRM | materials | One number observation record was printed for the teacher; it has one row for each cue, so it cannot hold fifteen children a day or go back to each child. | 30 sheets, one a child: 15 on day 126, 15 on day 127. Fixed. |
| d126.md, Safety | FIRM | safety | Cubes, tabs and singles are on every desk, but the line left out the days.csv rule to keep pieces out of mouths (days 127 and 128 have it). | Added "and out of mouths". Fixed. |
| d127.md, Before class | FIRM | other | Written N with feedback went back to everyone, including children 16 to 30 who had not yet had the oral N. The plan (section 4) and handbacks.csv 126 to 127 say to withhold it until then. | "hold written N for children 16 to 30 until each has had the oral turn". Fixed. |
| d128.md, Before class | FIRM | other | M and N were already in the folders and set out in Directions, then the teacher was told to hand them back in Revision. | Folders hold L and S; M and all N stay in roster order for Revision. Fixed. |
| d126.md, length record | SOFT | timing | The first child in each L group is heard after one minute, before both slips can be drawn. Block two is the tightest. | "Hear first whoever has drawn both slips; send children 25 to 30 back as child 21 is heard", as day 125 does. |
| d126.md, length record, block two | SOFT | other | "Everyone else writes the familiar cards": no one is left over. | "Children who finish early". |
| d126.md, Warm-up | SOFT | timing | Sixteen L papers go back with a word or two each inside one minute. | Lay them in folders before class; say the notes in block two. |
| d126.md, story record | SOFT | timing | Six separate hand-outs and collections to 30 children eat into two and a half minutes each. | Hand out one closed packet; turn a sheet for each story. |
| d126.md, student page 3 and 4 | SOFT | other | The two repair cards sit together and each shows the other's answer (18 and 13; 5 fewer). | Fold the page so a child sees only the routed card. |
| d127.md, Warm-up, error D | SOFT | other | "Two overlapping on the eight-tab strip" does not say how many tabs to lay, and the data's last step, add the missing tab, is left out. | "Lay seven tabs, two of them overlapping"; end with "then add the missing tab". |
| d127.md, measurement record | SOFT | timing | Reading four prompts again to each group comes out of eight one-minute turns. | Read them while the group lays its first units, before the first turn. |
| d127.md, materials | SOFT | materials | The paper leaves and trails card is printed for each child but no part hands it out. | Hand it out with the bar mat, or print it only for At home. |
| d126.md to d128.md, loose units | SOFT | key | The number of units in a cup is not stated; a cup of exactly 11 or 16 gives the answer away. | "At least twenty in each cup." |
| d128.md, record review | SOFT | timing | Three short items and one extra for about fifteen minutes. | Name one more familiar card for early finishers. |

Counts: 4 FIRM, 10 SOFT. Day 126: 2 FIRM (the record sheet is shared with day 127). Day 127: 1 FIRM and the shared one. Day 128: 1 FIRM.
Items whose printed task or key changed: none.

## For the lower layers

None. Data and unit plan notes are in the section report; none blocks these days.

## Fixed and re-checked

1. d126.md and d127.md: 15 + 15 sheets = 30, matching number-observation.md and the rosters 1 to 15 and 16 to 30.
2. d126.md Safety: now agrees with the days.csv safety line.
3. d127.md Before class: agrees with plan section 4; the N part leaves time for children to revise after their turn.
4. d128.md Before class: agrees with Revision (3 minutes for N, children 1 to 15; 7 minutes for M and late N).
5. lesson.py check: day 126 clean at 899 teacher words (my edit had taken it to 903; the Safety line was trimmed), day 128 clean at 878. Day 127 (859 words) still has one gate failure that these fixes did not cause; see below.

## For the lead

- Gate, not a fault in the day: on this PC `lesson.py check` fails d127.md with "the exit ticket runs past its half page (2 side(s) at 7.15 by 4.75 in)". It measures the slip lesson.py builds from items.csv with both questions on one half page, not the two separate slips the day prints (exit-127-1.md and exit-127-2.md). Neither those slips nor the items were changed in this read. Cause not proven; commit aaa7e5299 had fitted these slips, so a font difference on this PC is possible. It needs a script or data decision (for example, build one slip per panel).
- The same built slip prints "The puppy path is twelve units" right under "How long is the puppy path?", which gives the first answer away. Teachers should print the two panel pieces only.

Not checked: rendered print pages.

## Late edits, re-checked by a fresh reader (2026-12-22)

- d127.md: `exit: half` became `exit: master`, since the day prints two cut panels and no combined slip. This clears the print check failure above. PASS.

<!-- read-hashes {"day:math-grade-1:126": {"courses/math-grade-1/u06-5/d126.md": "8c53f50991d4fc4c"}, "day:math-grade-1:127": {"courses/math-grade-1/u06-5/d127.md": "4ded298c3a6c2156"}, "day:math-grade-1:128": {"courses/math-grade-1/u06-5/d128.md": "b0e32b5ba5c0396c"}} -->
