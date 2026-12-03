STATUS: PASS
Line: prog health-and-pe 9,10,11,12
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/health.csv and data/progressions/physical-education.csv, the grade 9 to 12 rows, with the grade 8 rows they assume; `progression.py check health` and `check physical-education` (0 failures each); the latest Codex read v76 (FAIL, 23 FIRM under the old rubric), the fix run x80 (applied 53, merged as PR 426), and PR 441 (kept rows from the closed PR 424).

Verdict: Every NHES and SHAPE high-school indicator still has one owner in the band. The row faults v76 found are fixed in the rows: the sensitive units send the note to a student who is 18 or older and leave the choice with them; shared-food work is optional, no-cook and knife-free after an allergy-plan check; the swing, racket and target rows mark each player's swing space, direct throws one way and use foam balls and plastic clubs; the strength rows use body weight or inspected bands, remove damaged bands, give a mat and a standing option, and send loaded lifting to a staffed weight room; g9-force-motion no longer says a bigger force always changes motion more; the plank is a steady hold; g10-outdoor no longer offers paddling or climbing. No hard fault remains in the rows.

Earlier findings: v76 listed 23 FIRM. Under this rubric: items 1 to 5, 7, 8, 9 and 20 were row faults and are fixed (PR 426 and PR 441). Items 6, 10, 15, 16, 17, 19, 21, 22 and 23 are course-page agreement and load, below for the lower layers. Items 11, 12, 13, 14 and 18 are a missing standard part, a coverage tag or a flat ladder step, which are SOFT: 12 is fixed in the row (g10-choose-active-apply now compares two ways and judges them), the rest are below.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/physical-education.csv:190 | g11-lead-feedback | SOFT | standard part | claims practice of S3.12.8 (judging leadership) but asks only for leading and feedback | add "and judges how well the session was led, with one change for next time" | grade 11 unit 15 |
| data/progressions/physical-education.csv:200 | g12-community | SOFT | standard part | S2.12.14 asks how activities shaped societies over time; the case can be present-day only | add "and how its place in that culture changed over time" | grade 12 community case |
| data/progressions/physical-education.csv:171 | g10-outdoor | SOFT | ladder | hiking and orienteering repeat grade 8 without a stated step up | name the step: a longer route planned and led by the student group, or a new activity | grade 10 outdoor unit |
| data/progressions/health.csv:206 | g9-sh-health-and-consent | SOFT | coverage tag | serves HECAT.SH.HBO1 (body changes) though the unit does not revisit body change | drop HBO1 from Serves, or add one review line on body change | none |
| data/progressions/physical-education.csv:184 | g10-choose-active-apply | SOFT | wording | "(Cory, 2026-11-20)" is a working note in a row | move the name and date to the change log | none |

For the lower layers:
- Health 9 to 12 frame unit 19 and its days: "the only certain way to prevent infection and pregnancy" overstates; say which risks abstinence removes and which other steps lower (v76 item 6).
- Health 9 to 12 unit 7, day 25: the personal influence plan the row requires is optional on the page; make it required and private (item 10).
- Health 9 to 12 unit 18: reach labels are given automatically; students judge the level their ask reaches (item 22).
- PE 9 to 12 frame: unit 13 dance-only check, unit 17 term length, unit 9 sepak takraw rally owner, recording optional versus required analysis, unit 11 reach-rescue check, and the daily-semester tool fortnight (items 15, 16, 17, 19, 21, 23).

For the layer above: none.

For the owner: no row fix is needed for this slice to pass.

Counts: FIRM 0. SOFT 5. Lower-layer items 4.

<!-- read-hashes {"prog:health-and-pe:10": {"data/progressions/health.csv#10": "f762749d6ca00452", "data/progressions/physical-education.csv#10": "6a1cbb8d29c70fe8"}, "prog:health-and-pe:11": {"data/progressions/health.csv#11": "f762749d6ca00452", "data/progressions/physical-education.csv#11": "0f50f06f03b3cb4c"}, "prog:health-and-pe:12": {"data/progressions/health.csv#12": "f762749d6ca00452", "data/progressions/physical-education.csv#12": "ac1b851e4da14e32"}, "prog:health-and-pe:9": {"data/progressions/health.csv#9": "2835ea17e09d6a4a", "data/progressions/physical-education.csv#9": "654be619494874df"}} -->
