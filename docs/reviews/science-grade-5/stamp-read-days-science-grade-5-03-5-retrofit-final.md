STATUS: PASS
Line: days science-grade-5 59-61

Read d059 to d061 in full. The Check days keep their own shape (no I1, I2 or exit), and every child gets a personal observed turn. Day 59: 6 visits x (5 x 45 s + 15 s) = 24 minutes. Day 60: pairs start at 30, 90 and 150 s, with 20 s stirring and 30 s observing, so the last ends at 200 s, inside the 4-minute visit; 5 checks x 10 s per visit. Washing: 5 x 40 s / 2 sinks fits each 2-minute slot. Marking time is 35 + 40 = 75 minutes, as s03 says. Day 61 runs respond: mark-the-page feedback with a rescan, four routed groups with the teacher at the largest, 12 On your own minutes (floor 11) and the readiness exit for all thirty, with rows sent to day 63. As found, one FIRM: a lesson.py FAIL on d061's At home, whose last part was "Readiness" and not the exit ticket naming the retry rows. Fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/science-grade-5/u03-5/d061.md:60 | FIRM | mechanical | lesson.py FAIL: "the last At home part is Readiness; on a teaching day it is the exit ticket", then "the At home exit ticket part does not name the paper exit row(s) s03-R61P ... s03-R61H". | Merged Retry and Readiness into "- **20 min. Exit ticket.**": one assigned slip of the eight named R61 rows for ten minutes, then N61a to N61c. (done) |
| courses/science-grade-5/u03-5/d059.md:27 | SOFT | one-adult | A 45-second personal turn holds tare, weigh, length and magnet; only pre-portioned cups make it fit. | Keep the before-class staging; a missed act stays unobserved, as written. |

Counts: 1 FIRM, 1 SOFT (59: 1 SOFT; 60: 0; 61: 1 FIRM).
Retrofit verdict per day:
- 59, check: same; unchanged Check shape, with personal turns and arithmetic that fits.
- 60, check: same; unchanged Check shape, and five observed actions per visit fit.
- 61, respond: better; the feedback mark is scanned, the repair groups are capped at four and every child does a fresh retry alone.
Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages.
Checked / not checked:
- Each day read in full, in order; minutes summed per part; I1 to I4 checked in substance; Tomorrow lines checked against the next day's Warm-up and On your own; item rows of every day read and spot-solved.
- One-adult arithmetic done for every station, turn and marking line (shown in the table where it bears on a finding).
- Not checked: printed side count (no Chrome); outside sources.
The read found 1 FIRM. Fixed and re-checked: 1. d061.md At home: Retry and Readiness merged into one Exit ticket naming the R61 and N61 rows; lesson.py re-run, 0 failures.
Checks after fixes: clean (dayshape report --verbose and --plans --verbose name none of these days; lesson.py check: 0 failures on each day).

<!-- read-hashes {"day:science-grade-5:59": {"courses/science-grade-5/u03-5/d059.md": "be931c9e8a5e2ffa"}, "day:science-grade-5:60": {"courses/science-grade-5/u03-5/d060.md": "681b06458527d934"}, "day:science-grade-5:61": {"courses/science-grade-5/u03-5/d061.md": "04c982882e065e21"}} -->
