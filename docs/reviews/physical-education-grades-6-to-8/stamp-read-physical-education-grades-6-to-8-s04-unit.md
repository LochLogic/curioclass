STATUS: PASS
Line: unit physical-education-grades-6-to-8 4

Unit 4, “Catch, pass and play together,” was read in full with its rendered facts, the course frame, scope and sequence, days ledger, progression handoffs, four named indicators and PE planning requirements. As found, the calendar was accurate, but the file was a starter. A teacher could see when to assess students without being able to give or score the assessment. The original verdict was FAIL. All eight findings were fixed in s04.md. Locations below refer to the file as first read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:45 | FIRM | Assessment | The four indicator rows contained placeholders. There was no catch prompt, five-pass observation, conduct guide or two-way-help knowledge task to administer. | Write items 1 to 5 for section 4.1. Score the catch on 46 against the day 38 baseline, carry the five-pass watch from 43, close the day 45 conduct record and ask a fresh knowledge question on 47. Give each a look-for and two samples. |
| s04.md:10 | FIRM | Skill progression | The card and teaching sequence were unwritten. The opening game gave the teacher no direction for the first watched, individual try. | Walk through the stalled round with familiar passes, model and watch each new skill, then vary the route and add players. Withdraw the card on 42 or before the independent round on 43 on the shorter path. |
| s04.md:76 | FIRM | Safe and accessible participation | The listed equipment lacked a safe small-room or wet-weather setup, noncontact rules and an injury alternative. The safety source was also blank. | Specify parallel lanes and safe clearance, ready signals, soft balls, checked scoop edges, a one-court rotation, indoor heat and rain alternatives, and a permitted role during injury. Name the frame and PE safety guidance read. |
| s04.md:64 | FIRM | Marking and response | The blank error register and response allocation gave one teacher no way to see 30 individual five-pass performances or act on the marks. | Put five four-minute court visits into day 43, use six four-minute groups on day 46, separate after-class marking and assign a new day 48 task to each error A to F. |
| s04.md:35 | FIRM | Retrieval | The scheduled tasks on days 38 and 39 had no prompts, criteria or action on a miss. | Elicit a moving exchange and a fair boundary call on 38 and a dispute restart on 39. Give examples, a retry and a private catch baseline. |
| s04.md:58 | FIRM | Daily evidence | All nine teaching days lacked the required goal map. The carried observations could not be traced back to practice. | Give each day from 37 through 45 an observable exit with a different practice shape and meeting and missing examples or a reference to the keyed item. |
| s04.md:1 | FIRM | Identity and handoffs | The title was “Unit 4: Unit 4.” Field 3 omitted the distinction between the immediate fitness handoff and the earlier ball skills, as well as later uses. | Restore the frame title and identify the grade 5 and Unit 1 prerequisites, day 36 handoff, day 53 retrieval, unscored mid-year carry, year-end samples and later grade handoffs. |
| s04.md:80 | FIRM | Family communication | A writer prompt occupied the required bilingual family-note field. The course's promised active break was absent. | Give the same short, partner-chosen rolled-sock activity in English and Spanish. |

Counts: 8 FIRM, 0 SOFT.

For the layer above: none
For the layers below: none

Checked:

- Grade 6, section 4.1, course days 37 to 48, school days 57 to 74. All 12 day-list rows match the ledger word for word. Kinds, goals, skill IDs, codes, retrieval, assessment and shorter paths agree.
- Compared the three owned progression rows and their named grade 5, 7 and 8 handoffs. Checked the local lines for SHAPE.S1.8.8, SHAPE.S1.8.14, SHAPE.S3.8.1 and SHAPE.S3.8.2, the PE standard, lens, approach and shared unit fields. No band DEFAULTS.md is present.
- Traced teaching, card withdrawal, written cue feedback and a retry before independent checks. Checked all nine exit shapes, knowledge and performance prompts, keys, conduct observations, access and privacy.
- Day 43 allows 20 watched minutes for 30 students making five passes each, eight seconds per pass. Day 46 allows 24 watched minutes for 90 catches, inside 45 minutes. Day 47 allows five minutes for the half-sheet, optional rolling oral answers and separate marking time.
- Checked equipment and space, dry-land play, weather, partner contact, injury and medical roles, body talk, family access, ordinary-room and no-equipment alternatives. Timing was checked on paper.
- Initial unitplan.py output for s04.md flagged rendered lines 30, 31, 32, 33 and 36 for writer prompts, line 37 for 19 further prompt lines, line 127 for the missing Spanish note, and field 5 for the missing goal map. After edits it printed `PASS docs/courses/physical-education-grades-6-to-8/s04.md`. It printed no u04 section failure.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 now supplies five keyed assessment items with owners, observation days, accommodations, examples and private scoring.
2. Field 2 now takes the catch and moving exchange from a watched first try to independent use in play.
3. Fields 8 and 10 now give safe setups, accessible alternatives and their source.
4. Fields 6 and 7 now connect each marked cue to a feasible observation schedule and a day 48 practice task.
5. Field 4 now sets out both retrieval days and the comparable day 38 baseline.
6. Field 5 now maps each teaching day to its practice and exit.
7. The title and field 3 now identify the unit and place it within the course and progression.
8. Field 9 now gives the family activity in both languages.

unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.
<!-- read-hashes {"unit:physical-education-grades-6-to-8:4": {"docs/courses/physical-education-grades-6-to-8/s04.md": "3f66857bbc840d2c"}} -->
