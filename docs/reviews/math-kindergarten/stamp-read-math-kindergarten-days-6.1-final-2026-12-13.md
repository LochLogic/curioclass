STATUS: PASS
Line: days math-kindergarten 104-107

Read cold: days 104, 105, 106 and 107 in full, in order. I judged each against its section-plan block, its days.csv row, its items and handbacks, and the pieces it leans on. I also read the day 103 Tomorrow note and the day 108 and 109 Return and repair parts for the hand-offs. As found, each day teaches its row's goal in the plan's order. Each exit is the row's exit item. No exit case is reused in practice, though the day 104 growing line does pass through 13. Every part fits its minutes for one adult and 30 children. The rotating exit rosters reach children 1 to 24 in this section and 25 to 30 on day 108. Repair routing hands off cleanly both ways. No FIRM was found. daycheck.py is clean.

Timing arithmetic (one adult, 30 children):
- Every exit (104, 105, 107): 1 launch + 6 private marking + 1 collect = 8 minutes. Six turns of 45 s = 4.5 min inside the 6-minute marking, with 1.5 min to move between children.
- Day 106 exit: 1 + 3 + 3 + 1 = 8. Three turns of 45 s = 2.25 min inside each 3-minute panel.
- Centers model work, days 106 and 107: 0.5 setup + 6 x 0.75 = 4.5 + 3 circulating = 8 minutes.
- Rin game every day: 4 moves x 1 min + 1 min to file = 5.
- Pair feedback: 15 pairs at once, 2 x 45 s = 1.5 min inside the 2 or 3 minutes allowed.
- Day 104: 5 + 8 + 5 + 7 + 2 + 25 + 8 = 60. Centers: unit 5 work 5 + 5, game 5, path 6, feedback 2, tidy 2 = 25. Model: 2 + 2 + 3 = 7, about 36 touches of 12 plus one regrouping, about 100 s, inside the first 2 minutes.
- Day 105: 5 + 10 + 7 + 30 + 8 = 60. Centers: unit 5 transfer 3 + 6 + 1 (six groups x 30 s = 3 min), game 5, route 8, cards 3, feedback 2, tidy 2 = 30. Return and repair: 1 + 2 + 2 per five-minute slot.
- Day 106: 5 + 10 + 12 + 25 + 8 = 60. Connected work: 3 + 2 + 4 + 3 = 12; its last 3 minutes are 2 rounds x 2 turns x 45 s. Centers: 5 + 8 + 7 + 3 + 2 = 25.
- Day 107: 5 + 10 + 12 + 25 + 8 = 60. Connected work: 5 + 3 + 4 = 12, with two volunteers x 45 s = 1.5 min inside the 5. Centers: 25, as on day 106.
- After class: 30 packets x 30 s = 15 min each day. Day 105 adds 30 min to rejudge unit 5 (one per child), as the plan says.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d104.md:44 | SOFT | rule4 | The M104-4 model grows a line of squares through thirteen and places a 13 card. The exit is 13 bells in a line. The objects and task differ, and the plan requires teaching all labels 11 to 20 on day 104. | None needed now. If the item is reversioned, an exit total the model does not dwell on would remove the overlap, but every total from 11 to 20 is touched by the model. |
| d104.md:6 (same in d105-d107 line 6) | SOFT | other | The materials line gives twenty counters and numeral cards "Per child". materials.csv rows "large counters" and "numeral cards" say per pair, and all the work is in pairs. | Change to "Per pair: twenty large counters (adult-cut paper squares), numeral cards (handwritten cards). Per child: paired frames, ..." |
| d104.md:54 (same in d105:44, d106:44, d107:46) | SOFT | other | The game boxes on the student page are four plain boxes. The opener's cover-and-uncover routine and leans_on game-record.md assume the game-record pictures. | See the section report: print game-record.md or cut the opener sentence. |
| d105.md:38 | SOFT | content | Connected work rehearses one count-out target, 14 (s06-P105-2). The plan block asks for "partly filled requests with targets from one to twenty". | Add one sentence: "Repeat with a target of five from eight if time remains." (Or accept: day 106 covers 1 and 20.) |
| d106.md:46-48 | SOFT | one-adult | Center model work says "hear six" but does not name which roster. "Check supplied cards for 0, 5, 8 and 10 against matching sets" does not say who builds the sets: 23 squares per pair, set up for 15 pairs. | Name the six (for example 25 to 30), and say "partners build each set from their squares, then check the card." |
| d107.md:48-50 | SOFT | one-adult | Same unnamed six. The cards for 0, 10 and 20 need 30 squares at once if a pair holds 20. | Name the six (for example 1 to 6). Say "check 10, then add ten more to check 20." |

Per day: day 104: 0 FIRM, 3 SOFT. Day 105: 0 FIRM, 1 SOFT (plus the shared materials and game-box SOFTs). Day 106: 0 FIRM, 1 SOFT (plus the shared ones). Day 107: 0 FIRM, 1 SOFT (plus the shared ones).
Counts: 0 FIRM, 6 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: none beyond the section report (the s06 U3 stems for s06-X104 and s06-X106a differ from items.csv).
Checked / not checked:
- Checked: each day's parts against its plan block and the days.csv check_min, opens and opens_min; exit ids against the days.csv exit column; the arithmetic above; hand-offs from day 103 (unit 5 revision on day 104, transfer on day 105) and to days 108 and 109 (I first, then carried C, then B to day 109 after F); safety (adult-cut large paper squares, supervision, nothing in mouths, no food, no fingers or skin printing, family note optional with nothing reported back); At home minutes (30 each day) with the exit last.
- Checked: the student-page pictures against their practice pieces (identical), and the keys for P104 to P107, the F, M and K items and the G games.
- Not checked: a blind solve of every item (key read follows); the rendered print layout.
The read found 0 FIRM. Fixed and re-checked: none
daycheck.py after fixes: clean

<!-- read-hashes {"day:math-kindergarten:104": {"courses/math-kindergarten/u06-1/d104.md": "671468f7123bc297"}, "day:math-kindergarten:105": {"courses/math-kindergarten/u06-1/d105.md": "8ce302756fa2a88a"}, "day:math-kindergarten:106": {"courses/math-kindergarten/u06-1/d106.md": "589e56e1496bff50"}, "day:math-kindergarten:107": {"courses/math-kindergarten/u06-1/d107.md": "1f4d9cb35071e217"}} -->
