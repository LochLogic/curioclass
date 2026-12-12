STATUS: PASS
Line: unit physical-education-grades-9-to-12 04

I read docs/courses/physical-education-grades-9-to-12/s04.md in full, with its data facts from plan_facts.py. I judged it against the frame (unit 4 row, Seams, Models carried, Safety read), the scope's unit 4 section and shorter path, days.csv days 40 to 53 (with 78, 79, 122 and 125 for its return claims), and the progression rows g9-casual-rec and g9-lifetime-tactics, with one hop to the grade 8 play and tactics rows. The plan agrees with the layers above on:
- the day span and kinds (5/2/2/2/1), and codes per day;
- retrieval only, on day 42, covering every row in the retrieves cell;
- check days 50 and 51 (skill task for groups 1 to 3, knowledge task for 4 to 6, then swapped);
- conduct from the day 47 record, marked once on day 50;
- unit 5's readiness in day 52's last ten minutes;
- the 64-session drops (44, 47, 48, with day 49 absorbing 48 and the conduct record) and the 20-day folds (44, 47).

Every block of minutes adds up: teaching days 45 and 35, check days 45 (3 + 15 + 9 = 27 focus) and 35 (3 + 15 = 18), the lane rotation 5 × (25 + 25) + 50 = 300 seconds, marking 15 × 40 seconds = 10 minutes, and respond day 4 + 4 + 5 + 17 + 2 + 3 + 10 = 45. There are enough moderate-to-vigorous minutes. The skill arc goes from solo, to stations, to doubles and round robin. Cards are withdrawn before day 47. Every teacher-judged item has look-fors and two samples. The tactic keys are sound. Verdict as found: no FIRM; PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:123 | SOFT | safety source | Eyewear "throughout", with badminton reduced to empty-hand patterns without it, goes beyond the frame (no eyewear in its $195 cost). The Ophea page cited for it refused an automated read in this pass, so it is unconfirmed. This is cautious, not unsafe. | Mark the Ophea line "browser check" in field 10, and let the safety read decide whether eyewear is required or recommended; if required, price it in the unit's cost line. |
| s04.md:69 | SOFT | clarity | In the check lanes "a third student lofts a light ball", but each lane holds only one skill player and one tactic player, so it is not said who the third student is. | Say "a student from the footwork group of that rotation lofts the ball". |
| s04.md:56 | SOFT | new case | Item 3 on day 51 (teammate moves right, so take left) is nearly the day 45 exit case (teammate shifts to a sideline, so cover the near side). | Use a depth case on day 51 as well, for example teammate drops deep on a short serve, so cover front. |
| s04.md:155 | SOFT | one ask | The day 49 exit asks for three moves at once (serve, bag, disc). | Keep the low serve as the exit, since that is its look-for; the bag and disc stay as practice. |
| s04.md:25 | SOFT | time | Four retrieval prompts at one minute each fill the 4-minute opening and leave no time for the stated re-try on a miss. | Take the re-try into the first minutes of the warm-up. |
| s04.md:119 | SOFT | supplies | 15 racquets with eyewear "borrowed" is a cost not on the frame's line. | Covered by the first SOFT. |

Counts: 0 FIRM, 6 SOFT.

For the layer above: none
For the layers below: the section plan should carry the day 47 conduct watch (15 pairs × 20 seconds) and, on the 64-session path, the day 49 conduct watch; unitplan.py printed no lines for u04 files.

Checked:
- Day list against days.csv (gate), and kinds, codes and assess per day by hand; header counts.
- Field 4 "Retrieval only" against days.csv's retrieves cell and the frame's Seams (no readiness due).
- End-of-unit items against the frame's Ends: two games' moves shown and named, a sport tactic and a backyard tactic explained and used, conduct by team-talk; owners; look-fors and samples; baseline repeated.
- All time arithmetic; the short paths against the scope's tables.
- Facts: disc, bean-bag and badminton cues (frame cues), the tactic keys, health's team-talk steps from days.csv.
- Safety: one swinger per space, one direction, collecting on signal, golf foam balls only, weather, bare room, injury roles, no elimination, no gender split.
- APPROACH.md unit fields, all present.
- Codes S1.12.2, S2.12.1, S2.12.2, S3.12.2 in shape-pe-2024.txt.
- unitplan.py check: PASS on s04.md.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

<!-- read-hashes {"unit:physical-education-grades-9-to-12:4": {"docs/courses/physical-education-grades-9-to-12/s04.md": "fe9b8be4ba4ed9cf"}} -->
