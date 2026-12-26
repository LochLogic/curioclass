STATUS: PASS
Line: days social-studies-grade-3 22-22

Read in full: days 5, 14, 22 and 24, their four printed slip pages, the exit cards and exit keys of sections 1.2, 1.4 and 1.6, the three openers and section plans, and these days' rows in items, wrongs, handbacks and days.csv. I did not draw the maps or write the days. I edited the lines in the table, so for those lines this is a check of my own fix.

## Verdict

The four maps match their keys, can be read in black and white, and do not state an answer. No FIRM is left open in these days.

| Day | Measured by script | Seen on the printed page (gray, letter size) |
|---|---|---|
| 5 | All ten points of the star are in column C, row 3; rows count up from the bottom | C3 |
| 14 | A is on land inside the part that sticks out; B is in water inside the curve; C and D are on land | A cape, B bay, C beside the triangles, D beside the wavy line; the key uses the same two signs |
| 22 | Marks 2.5 inches apart, bar 0.5 inch: exactly 5 bars | Two marks, one bar, no count printed |
| 24 | Well directly below the barn, arrow to the left edge: west | The bottom of the page is not south, so error C can show |

- Every slip page prints on one side: two half slips (days 5, 14) or four quarter slips (days 22, 24). All copies of a map are identical. Nothing is cut off. Map lettering is about 11.5 to 16 point. Only black and white are used.
- The questions on the slips are the item stems word for word. Day 14's C and D are read aloud and written in the exit box, as the day says.
- Print and materials lines name the slip page. Before class and exit lines agree with it.
- No printer: day 5 has the board and the opener's layout; day 14 has the drawing notes in the teacher key; days 22 and 24 have the opener's layout. Each gives the same answer as the printed map.
- Part minutes sum to 40 on each day.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| items.csv s01-E14c, s01-E14d; key-exits-11-15.md:49, 52 | FIRM | Key answers named brown triangles and a blue line; the map is black and white | Color words cut |
| wrongs.csv s01-E14; key-exits-11-15.md:44 | FIRM | Color-guess wrong answer "It is the brown one." cannot come from this map | "It is the white one." |
| key-exits-11-15.md:66 | FIRM | No-printer notes told the teacher to draw in brown and blue, unlike the slip | Color words cut |
| d005.md, d014.md, d022.md, d024.md, header | SOFT | Slip page listed twice in leans_on; `exit: master` twice on days 22 and 24 | Repeats removed |
| d005.md:87 | SOFT | The student page says "the letter, then the number", which helps against error L at the exit | none; the child must still read the right column and row |

RIPPLE: none

## For the lower layers

None.

## Fixed and re-checked

Changed text re-read. keypages.py check: 0 lines. The page check on u01-2, u01-4 and u01-6: 0 failures in these files.

## For the lead

`stamp.py line` refuses the line above ("not a queue line"). It takes a range only: file as 5-5, 14-14, 22-22 and 24-24.

<!-- read-hashes {"day:social-studies-grade-3:22": {"courses/social-studies-grade-3/u01-6/d022.md": "31dc1246afee4743"}} -->
