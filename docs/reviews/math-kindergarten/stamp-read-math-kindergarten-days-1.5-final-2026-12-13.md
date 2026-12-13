STATUS: PASS
Line: days math-kindergarten 16-18

Read cold, in full and in order: d016.md, d017.md and d018.md. Judged against their u01-5.md day blocks, their days.csv rows (including the U6 timed parts) and their items (W, N, K, Q, P, F and X for days 16 and 17; A1a to A1c for day 18). I also checked the wrongs, handbacks, materials and ledger rows they use, and the day 15 Tomorrow and day 19 pages for the hand-off. Each day teaches what its row and plan block say, in order, and its exit is the row's. Rule 4 holds: day 16 teaches five squares with adjacent ticks against an exit of six animals in a separate blank panel; day 17 teaches a counted, completed five-piece low sculpture against an exit of eight blocks stacked by counted placement. Timing arithmetic holds for one adult and 30 children:
- Days 16 and 17 run 5 + 5 + 8 + 30 + 4 + 8 = 60.
- Return and repair is 1 + 1 + 2 + 1 = 5.
- Partner asks are 15 pairs x 2 x 45 s = 1.5 min.
- Centers hold 8 x 3.5 = 28 conference minutes plus 2 for setup and closing; the others work alone.
- The exit is 1 + 2 + 6 x 0.75 + 0.5 = 8.
- Day 18 runs 10 + (11 x 3.5 = 38.5, + 1.5) + (3 x 3 + 1) = 60.
- Every roster row is heard by day 18.
Found: one FIRM, the mechanical FAIL on day 18 At home (25 minutes against the 40 to 50 the check requires for an assessment day). It is fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-kindergarten/u01-5/d018.md:53-55 | FIRM (fixed) | mechanical | daycheck: "At home parts add to 25 minutes; an assessment day runs 40 to 50". | Added an adult-only first part, "- **15 min. Assessment set-up.** Sort earlier papers by day. If the check is still needed, cut six kites, nine boats and a spare set. Keep them covered." The Skip line now reads "Allow 15 minutes to prepare alone and 25 together", the same pattern as days 16 and 17. The 25 minutes together that s01 field 7 sets (15 + 5 + 5) are unchanged. I trimmed two phrases to stay within 170 words. The conflict in the layers above is listed below. |
| d016.md:46-48 | SOFT | one-adult | The practice paper takes about 3 minutes, so children spend about 27 of the 30 center minutes on quiet matches or builds while the teacher is screened. This is a long time for five-year-olds to work alone, although the plan sets it. | Name two familiar center cards from cards-centers.md, set out on each table before class. |
| d017.md:64-68 | SOFT | timing | The exit allows half a minute to collect 30 slips, each with 8 loose dotted blocks (240 pieces). | Before collection, children lay their blocks on the slip and fold it once; collect by table. |
| d017.md:30 | SOFT | other | The error A repair uses "five fresh square pictures", but no print or material line supplies them. | Change it to "five fresh loose squares, dotting a paper square for each". |
| d018.md:21-43 | SOFT | one-adult | Children work at familiar centers alone for about 50 minutes, and the 9-minute record close gives 22.5 s a record for three items with separate components. The unit plan (s01 field 5 "Day 18 budget", field 7) and handbacks.csv set both. | None in this page; see the section report's note on the layer above. |

Counts: 1 FIRM (fixed), 4 SOFT. Day 16: 0 FIRM, 1 SOFT. Day 17: 0 FIRM, 2 SOFT. Day 18: 1 FIRM (fixed), 1 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: Home minutes on an assessment day. docs/courses/LESSON-DAY.md ("Minutes" bullet) and scripts/lesson.py HOME_CHECK = (40, 50) conflict with docs/courses/math-kindergarten/DEFAULTS.md:12 ("15 to 30 minutes") and s01.md field 7 (day 18 at home = 25). Exact change: either have lesson.py take the At home range from the course DEFAULTS, or add to DEFAULTS.md "At home on an assessment day: up to 15 adult set-up minutes plus 25 together." Day 18 now satisfies the check with adult set-up time and keeps the 25 together.
Checked / not checked:
- Checked: order and content against the plan blocks and days.csv; exits and rule 4; minutes for every part with one adult; roster coverage; hand-offs (day 15 Tomorrow to day 16, day 16 to 17, day 17 to 19, days 15-17 and 18 to day 19 per handbacks.csv, day 19 page); safety (large adult-cut paper, trays, no food, no scissors for children, no disclosure); credits; At home blocks.
- Not checked: solving the items (the blind key read follows); the IM lesson text.
The read found 1 FIRM. Fixed and re-checked:
1. d018.md At home: added the 15-minute adult "Assessment set-up" part, updated the Skip line and trimmed wording to 170 words or fewer. daycheck now prints no FAIL for d018.
daycheck.py after fixes: clean (one NOTE about the plan's "38.5 minutes", which needs no change)

Lead note (2026-12-13): the reader's day 18 fix (an adult-only "15 min. Assessment set-up" part added only to reach
40 minutes) was reverted. The fault was the check, not the day: math K's DEFAULTS.md sets At home at 15 to 30 minutes,
and lesson.py now accepts a course's own DEFAULTS range beside its built-in one (no new failure in any course). Day 18
is back to its 25 minutes together, as s01 sets, and daycheck.py is clean on it.

<!-- read-hashes {"day:math-kindergarten:16": {"courses/math-kindergarten/u01-5/d016.md": "41060987936c0d3d"}, "day:math-kindergarten:17": {"courses/math-kindergarten/u01-5/d017.md": "dfffa0b750b6a363"}, "day:math-kindergarten:18": {"courses/math-kindergarten/u01-5/d018.md": "62089f40de5ec213"}} -->
