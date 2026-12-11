STATUS: FAIL
Line: unit physical-education-grades-3-to-5 12

I read unit 12, “Volley, bump and serve,” against the grade 4 frame, scope and sequence, day records, progression and named standards. As found, the day list taught a hand position the check counts as an error, two generated fields contradicted their sources, the short path dropped part of two practice days, and a serve miss could send a child to the wrong response group. The two faults in authored prose are fixed. The overhead cue and the two generated fields still prevent a pass.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s12.md:8, 36, 110; frame.md:294; days.csv:114; physical-education.csv:72 | FIRM | Overhead set | Day 113 copies “hands together” from the day record and frame. The progression requires hands open and apart above the forehead. The teacher demonstrates that position and item 1 counts clasped hands overhead as error B. A child following the printed day goal can be marked wrong. | In the frame's unit 12 cue and the day 113 goal, change “hands together” to “hands open and apart above the forehead.” Refresh the verbatim day list after both corrections. Keep the joined-hands cue for the bump. |
| s12.md:8 (rendered field 2, line 21); frame.md:268 | FIRM | Carried model | The rendered field says “the frame names no model for this unit.” The frame includes unit 12 in the units that carry `cue-words`. Both owned progression rows carry it in and out. | Correct the shared rendering of the frame's Models carried table so field 2 lists `cue-words` for unit 12. |
| s12.md:86 (rendered field 8, line 124); days.csv:114 | FIRM | Supplies | The rendered list of days whose notes or goals name tools or supplies gives only day 116. Every day from 113 through 122 names 15 light trainer balls and a low net or rope. | Have the shared supply summary include the equipment named in the notes. The unit 12 list should cover days 113 through 122. |
| s12.md:76, 78; scope-and-sequence.md:456, 464 | FIRM | Shortened year | The 64-session path carried the wall count from day 117 and the hit choice from day 119. It dropped the low-swing feedback on target serves and the serve to a partner-called zone. The scope folds each dropped day's work into the next practice opener. | Put day 115's contacts after the day 116 retrieval, day 117's target serves, feedback and private counts at the opening of day 118 practice, and day 119's height call, return and called-zone serve at the opening of day 120 stations. |
| s12.md:38, 66, 67 | FIRM | Serve scoring | Item 3 labeled any four serves outside the zone as E, even four straight serves that fell short. E describes misses beyond the side. The “high swing” example for D also failed to show the downward swing that letter records. | Use a downward swing through contact for D and four balls past the side of the zone for E. Keep low contact and at least three of five in the zone as the meet criterion. |
| s12.md:50 | SOFT | Day 115 exit | The exit samples only a high return on a day that practices both the volley and the bump. Both are checked later. | Give one direction, “Return the next two feeds to your partner.” Send one high and one low from the new spot and note each contact. |

Counts: 5 FIRM, 1 SOFT.

For the layer above: In frame.md's unit 12 row and the days.csv day 113 goal, replace “hands together” with “hands open and apart above the forehead.” The progression already gives the correct cue. Two shared rendering fixes also need the lead: field 2 must show `cue-words` and field 8 must list supply-bearing days 113 through 122. Refresh the day list and render the plan again after the source fixes.

For the layers below: none.

Checked:

- All ten day-list rows match days.csv word for word across all six printed columns. Section 12.1 spans days 113 through 122. Day kinds, school days, skill IDs, standard codes, and assessment and retrieval placement match.
- Checked the two owned progression rows, their grade 3 catch and paddle prerequisites, the grade 5 net-game handoff and the four named indicator paraphrases. No cross-subject lean is recorded on the owned rows. The mid-year check carries the record unscored. Day 143 samples the three skills and day 188 retrieves the volley and serve.
- Checked fields 1 through 10 against the unit-plan guidance, PE STANDARD, lens and APPROACH. The course has no DEFAULTS.md. First tries are teacher-watched. The card comes away on day 118 before either scored watch. Cooperative exchanges introduce changing heights before grade 5 net games.
- Checked retrieval prompts, the eight teaching exits and the five teacher-judged check items for ownership, new cases, movement or knowledge evidence, look-fors, contrasting samples and response by cue. The serve is observed on day 120 and carried once. Day 121 repeats the baseline cue, marks the two contacts separately and records conduct once.
- For 30 children, day 120 allows 30 × 30 seconds = 15 minutes, including retrieval and changes. Day 121 allows 6 × 4 minutes = 24 minutes. In each group, 5 × 40 seconds leaves 40 seconds for resets. In the 25-minute version the 18-minute rotation allows 3 minutes per group. Five 25-second movement turns leave 55 seconds for the picture responses, retrieval and changeover. These are planning allowances.
- Checked soft balls, paddle clearance, stable net supports, court boundaries, one serving direction, whole-class retrieval signals, wet and warm weather, injury and medical alternatives, and the empty-room rehearsal with actual contacts pending. Marks are private. The unit uses dry land and names no cultural game or dance. The plan identifies its outstanding safety source check and offers a family activity in English and Spanish.

Not checked: section plans, days, items.

The read found 5 FIRM. Fixed in the unit plan and re-checked:

1. Field 5, item 3 (line 38), now gives an observable example for each serve error that matches its registered meaning and response.
2. Field 7 (line 78) now places the omitted target work and partner calls in the retained practice openers. The day 116 retrieval and day 120 closure keep their places.

unitplan.py check: 0 failures on s12.md. The checker printed PASS for s12.md and no u12 section lines. Result after fixes: FAIL.

<!-- read-hashes {"unit:physical-education-grades-3-to-5:12": {"docs/courses/physical-education-grades-3-to-5/s12.md": "1485677f7ef605c9"}} -->
