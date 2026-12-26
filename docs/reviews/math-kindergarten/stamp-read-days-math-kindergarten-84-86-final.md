STATUS: PASS
Line: days math-kindergarten 84-86

Read cold: days 84, 85 and 86 of math-kindergarten in full (teacher page, At home, student page), with cards-84-86.md, record-84-86.md, teacher-key-84-86.md and exit-86.md, against section plan 4.5 (already passed, not edited), the mid-year lines of frame.md, scope-and-sequence.md and s04.md, the days.csv, items.csv, wrongs.csv, handbacks.csv, materials.csv and errors.csv rows for these days, DEFAULTS.md and ENGINES.md. Section plan 4.5 covers days 81 to 83 only, so for 84 to 86 the reference is its carry-forward rules plus those course-level lines and rows.

Part minutes sum to 60 on every day: 84 is 5 + 5 + 50, 85 is 5 + 20 + 25 + 10, 86 is 5 + 13 + 19 + 15 + 8. Inside the parts: day 84 groups A to D 2 + 3 + 1.5 + 3.5 = 10, group E 2 + 4.5 + 3.5 = 10, five groups = 50. Day 85 labels 2 + 11 x 1.5 + 1.5 = 20; conferences 6 x 4 + 1 = 25, with 5 x 45 seconds + 15 seconds = 4 minutes. Day 86 sort 3 x 3 + 4 = 13, groups 3 x 3 + 8 + 2 = 19, own work 5 + 5 + 5 = 15 (25 percent, the respond floor), exit 3 + 4 + 1 = 8. One FIRM found (day 86 finger cue had two defensible answers) and fixed. Verdict: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-kindergarten/u04-5/d086.md:31 | FIRM | answer | Return and sort asked everyone to show fingers for "the unmatched disks" before the model is revealed. The displayed starter has six disks and only two links, so four disks are unmatched on the picture, while the key wants three left over after the third pair. A child who answers the cue correctly shows four and is treated as wrong, and today's signals choose the support. | Changed to "the disks left after every square gets a partner". Now three only. Fixed. |
| courses/math-kindergarten/u04-5/d085.md, tray K | SOFT | picture | The start arrow runs into the top dot, so its head sits inside the circle. Six dots can still be seen and counted. | Shorten the arrow so its tip stops above the dot, as on card H3. |
| courses/math-kindergarten/u04-5/d084.md, materials and group D | SOFT | materials | "Pair pieces on the paper" does not say how many paper squares each child needs. | Say eight squares per child in group D. |
| courses/math-kindergarten/u04-5/d086.md, materials | SOFT | materials | Paper squares and disks per child have no count. The lower pictures need up to seven squares, or five disks and two squares. | Give the counts. |
| courses/math-kindergarten/u04-5/d086.md, Exit ticket | SOFT | timing | Up to seven different prompts, some with an action, share three minutes. It fits at about 25 seconds each only if the slips and pieces are already sorted. | Add "Sort slips and pieces by prompt" to Before class. |
| courses/math-kindergarten/u04-5/d084.md, group E | SOFT | other | Six children name shapes in whispers together, so one may hear another's name. | Seat the listened-to child at the end of the table. |

Counts: 1 FIRM, 5 SOFT. Per day: 84: 0 FIRM, 2 SOFT. 85: 0 FIRM, 1 SOFT. 86: 1 FIRM (fixed), 2 SOFT.
Items whose printed task or key changed: none.

Checked:
- Drawings counted by script. Day 85 trays A to K hold 0, 7, 2, 10, 4, 1, 9, 3, 8, 5, 6, matching the keys. Cards H1 to H4 hold 7, 6, 9, 10; card J has ten tiles and a box; day 84 cards hold 7, 9 and 9, 6, 6 and 8, 9 and 4, and five shapes. Exit slips hold 8 seals with 7 record dots, 9 stamps, trays of 4, 8 and 0, choices of 4 and 5 dots, and rows of 4 and 7.
- The day 85 trays were also rendered in Chrome and looked at. No other page was rendered.
- Every item id on the three days has an items.csv row and a teacher-key entry. Exit cases differ from the practice cases, and no child page prints a key.
- Error routes A to O match wrongs.csv and errors.csv. Shape errors I and O are held for later, as errors.csv says. Hand-backs 83 to 84, 84 to 85, 85 to 86 and 86 to 87 land in named parts, and day 87 was checked by search only.
- `Show: fingers` on day 86 is on the closed list and has a scan and a recount behind it. Days 84 and 85 are Check days and need none.
- Safety lines are on all three days. Everything is read aloud.

Not checked: hand-copied pictures, which exist only once a teacher makes them; days 81 to 83 beyond the hand-off.

## For the lower layers

- data/plans/math-kindergarten/days.csv, day 86: `check_min`, `opens` and `opens_min` still describe the old day (Return and repair 5; Response launch 8; Focused groups 36; Independent practice 3; Exit ticket 8). handbacks.csv, errors.csv, record-84-86.md and the respond engine all agree with the day file (19 minutes of groups, 15 on your own). Not a fault in the day, and lesson.py check passes. Suggested sync: `check_min` = "Warm-up 5; Return and sort 13; Groups 19; On your own 15; Exit ticket 8"; `opens` = "Return and sort"; `opens_min` stays 13. Run lesson.py check after the change.
- data/plans/math-kindergarten/errors.csv, course rows I and O: they name "Day 86 Return and repair", now called Warm-up. Wording only.

## Fixed and re-checked

1. d086.md line 31: finger cue changed as above. Re-read in place with the starter description and the key: three squares, six disks, three left over.

After the fix, scripts/lesson.py check reports 0 failures for day 86 (760 teacher words, 15 student words, 60 minutes, 1 side). Days 84 and 85 were not edited and also report 0 failures.

<!-- read-hashes {"day:math-kindergarten:84": {"courses/math-kindergarten/u04-5/d084.md": "1efe84fa1f0ddbab"}, "day:math-kindergarten:85": {"courses/math-kindergarten/u04-5/d085.md": "e8bedc17a213e277"}, "day:math-kindergarten:86": {"courses/math-kindergarten/u04-5/d086.md": "4270228581854962"}} -->
