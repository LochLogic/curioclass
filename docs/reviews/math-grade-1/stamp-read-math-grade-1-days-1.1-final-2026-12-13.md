STATUS: PASS
Line: days math-grade-1 1-6

I read days 1 to 6 (courses/math-grade-1/u01-1/d001.md to d006.md) in full and in order. I checked each one against its section plan block, its days.csv row (kind, goal, check_min parts and minutes, exit ids, supplies, safety), its items (exit, practice, retrieval, repair and synthesis rows) and its handbacks.csv row. Every day teaches its row in the plan's order, with the row's parts and minutes adding to 60. Each day names exactly its own exit items, and no deck, model or practice case reappears as the exit. For one adult and 30 children the arithmetic holds: card parts run 8 x 2 min = 16 of 25, or 12 x 2 = 24 of 30; Synthesis is 6 x 45 s = 4.5 of 5 min; exits are 3 min of marking in 5; repair groups run while pairs work alone. The rotating six reaches all 30 children by day 5 (days 1 to 5), and day 6 restarts at names 1 to 6 as record.md says. Math is right on every page. Safety and no-disclosure are met. As found, days 1, 2 and 3 had At home blocks of 35 minutes, over the 15 to 30 in DEFAULTS.md (FIRM). All three are fixed in place. The verdict after fixes is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-grade-1/u01-1/d001.md:68-80 | FIRM | timing | At home parts added to 5 + 5 + 10 + 10 + 5 = 35 minutes; DEFAULTS.md caps At home at 30 (section plan field 10: 30). | Removed the "5 min. Get ready" part and moved its two jobs into the Swap line ("Before you start, cut ten large paper squares and fold a sheet as the cover. Keep the exit slip folded."). Now 5 + 10 + 10 + 5 = 30. |
| courses/math-grade-1/u01-1/d002.md:80 | FIRM | timing | At home 10 + 15 + 5 + 5 = 35 minutes, over 30. | Model 10 min changed to 5 min (one worked frame, 6 + 4). Now 30. |
| courses/math-grade-1/u01-1/d003.md:68 | FIRM | timing | At home 10 + 15 + 5 + 5 = 35 minutes, over 30. | Model 10 min changed to 5 min (two short covered counts). Now 30. |
| courses/math-grade-1/u01-1/d001.md:30 | SOFT | timing | Warm-up: 5 x 45 s + 75 s = 300 s fills the 5 minutes with no room for the "+ and -" review said first. | Say the review inside box 4's 45 s, or set up in 60 s. |
| courses/math-grade-1/u01-1/d001.md:46 | SOFT | one-adult | "Read each card aloud as a join" does not say whether the teacher calls each card to the whole class every 90 s or partners read their own. With 15 pairs, only a whole-class call works. | "The teacher calls each card to the whole class every 90 seconds." |
| courses/math-grade-1/u01-1/d002.md:24-26 | SOFT | one-adult | The teacher hands back 30 slips "with one kind word" (about 30 x 5 s = 2.5 min) and also leads a whole-class repair (about 2 min) in 5 minutes. It fits only just. | Hand slips back face down at tables before the bell; give kind words in Match and record. |
| courses/math-grade-1/u01-1/d004.md:18 | SOFT | other | Day 4 says to cut the back arrow from method-mats.md and also to "keep the method mats for day 5". Cutting breaks that sheet. Day 5 prints fresh mats. | "Cut the back arrow from today's method-mats.md copy; day 5 prints fresh mats." |
| courses/math-grade-1/u01-1/d005.md:16,41 | SOFT | rule4 | The A repair card s01-P5-rep-1 (8 - 3) opens "eight (hold), seven", which is the X5a path for 8 - 1 the same day. It is a different case but the same first step. | Data change, see below. |

Counts: 3 FIRM, 5 SOFT. Per day: day 1 1 FIRM, 2 SOFT; day 2 1 FIRM, 1 SOFT; day 3 1 FIRM, 0 SOFT; day 4 0 FIRM, 1 SOFT; day 5 0 FIRM, 1 SOFT; day 6 0 FIRM, 0 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none required. Suggested (SOFT): items.csv s01-P5-rep-1 stem "Hold 6. Count back for 6 - 3.", answer 3, compute 6 - 3, value 3, note "Six (hold), five, four, three: 3 left." d005.md lines 16 and 41 would follow.
For the layer above: The section plan field 10 (30 minutes) agrees with DEFAULTS, but s01.md U10 asks for a 35-minute At home path; listed in the section report.
Checked / not checked:
- Checked: each part's minutes against check_min and the plan; one-adult arithmetic for every part; rotating six coverage (days 1 to 5 reach 30); exit and end items per row; rule 4 for models, decks, repairs and retrieval against each exit; shape lines (loose pieces vs printed exit, oral vs marked, mats without routes, results-only partner record); hand-offs (count on day 1, expression day 1 to 2, step boxes day 3, counting up day 4 before the day 4 and 5 exits accept it, puppet errors A/B/C/I shown before their repairs); Tomorrow lines against the next day's warm-up; hand-backs against handbacks.csv; safety; At home minutes and items.
- Not checked: the blind solve of every check item (keyread), the IM base lessons (not reachable).
The read found 3 FIRM. Fixed and re-checked:
1. d001.md At home: the Get ready part was folded into Swap; the total is now 30 minutes.
2. d002.md At home: Model is now 5 minutes; the total is 30.
3. d003.md At home: Model is now 5 minutes; the total is 30.
daycheck.py after fixes: clean

<!-- read-hashes {"day:math-grade-1:1": {"courses/math-grade-1/u01-1/d001.md": "193b1f77a075c959"}, "day:math-grade-1:2": {"courses/math-grade-1/u01-1/d002.md": "e3cf766906cdcd53"}, "day:math-grade-1:3": {"courses/math-grade-1/u01-1/d003.md": "39b6ee04a83e49fa"}, "day:math-grade-1:4": {"courses/math-grade-1/u01-1/d004.md": "d5988d6274824d80"}, "day:math-grade-1:5": {"courses/math-grade-1/u01-1/d005.md": "dc0b5e53d395ae69"}, "day:math-grade-1:6": {"courses/math-grade-1/u01-1/d006.md": "03100e064b914ad3"}} -->
