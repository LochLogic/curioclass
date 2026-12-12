STATUS: FAIL
Line: unit physical-education-grades-6-to-8 9

Read cold: s09.md in full, both raw and through plan_facts.py; the frame's unit 9 row and every line that names unit 9 (grade outcomes, the shorter path, the safety read, seams, models carried, the mid-year check); the scope's unit 9 section, "How the band runs", course-level checks and the shorter path tables; days.csv days 106 to 135; the progression rows g7-invasion-attack, g7-invasion-defend and g7-net-invasion-toward, with one hop to g6-strike-net-toward and g7-game-plans-feedback; and the context pages. The plan matches the layers above on day span, kinds, codes, cues, settings, retrieval days, check content, the baseline cue, the 64-session and ten-days-short folds, and safety (no contact, sticks below the knee, pinnies, dry land, heat). The skill arc moves from watched solo tries to varied defenders to three-on-three, and the cue card goes on day 116, before the check. Two FIRMs were found, both in timing: the day 119 oral station could not hold four explanation items in 40 seconds, and the short-period split departed from the scope's and left 1 minute for closure. Both are fixed. Verdict after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/physical-education-grades-6-to-8/s09.md:51 | FIRM | time | Day 119 hears oral answers to items 2 to 5 at "five at 40 seconds each". Four questions read aloud (about 10 s each) plus four spoken answers with pointing (about 10 to 15 s each) take about 80 to 100 s, so 40 s cannot hold them. | Changed to "up to two a group at 90 seconds each with the questions read aloud, using arrows, and 30 seconds to change (3½ minutes)": 2 x 90 + 30 = 210 s = 3½ min, which fits the rotation. |
| docs/courses/physical-education-grades-6-to-8/s09.md:128 | FIRM | contradicts layer above / time | The short-period split was 2 + 4 + 4 + 21 + 2 + 1 + 1 = 35. The scope's "A shorter period" gives instant activity 4, warm-up 4, focus 15, cool-down 2, closure 3 and equipment 4. The plan's 1-minute closure cannot hold the private cue recall that field 5's exits need. | Changed to the scope's split, 2 + 4 + 4 + 15 + 2 + 3 + 2 = 32 with 3 spare. Day 110 is now 2 + 8 + 4 + 14 + 2 + 3 + 2 = 35. Day 113 uses the focus plus the spare minutes for four stations of 4½ min (18). A station needs 1 min demo + 8 slots x 16 s (about 2.1 min) + about 1 min changeover = about 4.1 min, so it fits. |
| docs/courses/physical-education-grades-6-to-8/s09.md:70 | SOFT | clarity | Item 6 is dated day 119 and has a live play prompt, but field 7 says conduct is watched on day 117. On day 119 the teacher is at the station for all 21 minutes. | Say that item 6's prompt runs on the day 117 courts and the mark is closed on day 119. |
| docs/courses/physical-education-grades-6-to-8/s09.md:98 | SOFT | exit | The day 113 exit is done without equipment, yet its miss is "waits for a bounce on the volley" (M), which a mime cannot show. | Use a self-toss with a soft ball for the volley exit, or change the miss to contact shown below the waist after an imagined bounce. |
| docs/courses/physical-education-grades-6-to-8/s09.md:10 | SOFT | APPROACH field 2 | Field 2 does not give the grade 7 outcome per standard in its own line ("explains attack and defense in invasion games"), with how it is checked. | Add one line naming the outcome and pointing to items 1 to 5. |
| docs/courses/physical-education-grades-6-to-8/s09.md:159 | SOFT | source | The CDC heat page URL (heat-health/...) differs from the one unit 10 cites (extreme-heat/...), so one of them may be stale. The site refused an automated read. | Browser check both and make them agree. |

Counts: 2 FIRM, 4 SOFT.

For the layer above: days.csv day 119 writes "SHAPE.S3.8.3" without the `~`. The scope's "How the band runs" says a conduct review outside the owning unit writes the S3 id with `~`, and day 117 does so. Suggested change: day 119 codes "SHAPE.S2.8.2; SHAPE.S2.8.3; ~SHAPE.S3.8.3". The generated field 2 skel then also stops listing S3.8.3 as a whole standard of unit 9.
For the layers below: no section plan u09-1.md exists yet. Field 5's generated block prints two "Time:" lines ("1 row below to sample" and "3 rows below to sample"); the lead should check the items.csv rows behind them.

Checked:
- Header kinds, days and school days against days.csv; the day list rendered from days.csv.
- Codes, cues, settings, check content, the baseline cue and conduct (S3.8.3 review) against the frame row and the scope section.
- Retrieval rows and days (110, 113, 117) against days.csv `retrieves`; no readiness check is placed or needed.
- The 64-session path (112 to 115 dropped) and the ten-days-short fold (114 into 116).
- The skill arc: teacher-watched first tries, changing conditions, the small-sided game, and the cue card withdrawn before day 116's exit.
- Items 1 to 6: one ask each, fresh cases, look-fors with a meets and a misses sample, and error letters.
- Minute arithmetic on every day type (45, 45, 45) and on the watches (days 110, 113, 117, 118, 119).
- Safety and sensitivity controls against the frame and APPROACH; standards grepped in shape-pe-2024.txt.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s09.md:51: the day 119 oral station now takes up to two students a group at 90 s, with 30 s to change (3½ min).
2. s09.md:128: the short-period split is now the scope's (32 + 3 spare), with day 110 and day 113 recomputed.
unitplan.py check: 0 failures on s09.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:physical-education-grades-6-to-8:9": {"docs/courses/physical-education-grades-6-to-8/s09.md": "63d22017eb1f2361"}} -->
