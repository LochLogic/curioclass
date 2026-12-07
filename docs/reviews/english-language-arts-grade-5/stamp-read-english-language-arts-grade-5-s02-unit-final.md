STATUS: PASS
Line: unit english-language-arts-grade-5 02 (trusted final read)

Read cold: docs/courses/english-language-arts-grade-5/s02.md in full, against the frame's unit 2 row, seams and sensitivity column, the scope and sequence's unit 2 section, text record and writing ledger (P4, P5), days.csv days 42 to 80, the filed texts it names (g5-u2-01, 02, 03, 05, 06, The Route Card, Recording a Quiet Plot), grade 4 days.csv for the Heracles and Anansi retrieval, and the grade 5 standards cited. The day span, sections (2.1 to 2.9), kinds (12, 15, 12), assessed days, retrievals and returns (days 87, 124 to 125 and 144) all agree with the data. Every check sums to its check_min (49: 35; 53: 35; 54: 35; 58: 35; 66: 15 and 20 at six stations; 72: 30; 76: 25; 77: 5 plus 35; 78: 20 and 40; 79: 30 and 20; 80: 30). Keys checked against the filed texts are right: the packet headings, the parrot counts (zero wild birds by 2019, 17 in 2021, report p. 17), the Río Abajo leadership, "like wood left out in the rain" and the gray island. As found, the read was FAIL on four FIRMs: a closing key pointing at content that exists nowhere, a stale stored day list, stale "to write" text statuses, and a missing no-student-account control for online work. All four are fixed in s02.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:348 | FIRM | wrong key | 80O scored RL.5.4 with a "stitched-silence key" ("calls join quiet spaces; literal cloth or sewing") from "day 60's independent language record". No filed text or plan item contains that figure. Day 60's language record holds only "Look before you leap" and "keep an eye on". | 80O now reuses corrected 58B and exit card 60 with the green-curtain and gray-island keys ("A drop in the corner of the map made a gray island of the pencil dust", g5-u2-05). Below: literal cloth or a real island (Z). |
| s02.md:468-506 | FIRM | mechanical field wrong against data | The stored "Day list (from days.csv, do not edit)" was stale. Days 48 and 60 were missing their added codes (RI.5.4 and L.5.4a to c; RL.5.10 and L.5.5a and b), which the plan's own field 2 already names. About 30 notes also differed from days.csv. | Rewrote the 39 rows from days.csv, touching s02.md only. |
| s02.md:88, 90, 193, 349, 452, 454, 462 | FIRM | wrong fact, contradicts layer above | The plan called *The Route Card*, the three models, 01, 03, 05, 06 and *Recording a Quiet Plot* "proposed ... to write". 80P said its items "finish when the story exists". "Still to make" listed the originals. The scope text record and ela-texts.csv list all of them as written (Route Card 824 words, Quiet Plot 906 words). | Each line now says written (with ids and word counts where useful). 80P's condition is removed. Still to make now lists visuals, measures and the cold key check. |
| s02.md:444 | FIRM | online-safety control missing | The frame's unit 2 row requires "no student account" for the shared-document exchange and the class page. The plan's exchange and publication said only "teacher-managed internet exchange". | Added: "No student account: the exchange and class page are teacher-managed and use pupil codes." |
| s02.md:47 | SOFT | wording | "Day 41's unwritten lesson leaves feedback for day 42" is unclear. s01 returns day 41 feedback in day 42's opener. | "Day 41's language and discussion feedback returns in day 42's first five minutes." |
| s02.md:56-68 | SOFT | retrieval table incomplete | The table omits days.csv retrievals on days 65 (e4-writing-process), 73 (e4-grammar), 75 (e5-discussion) and 77 (e4-writing-process). | Add the rows, or note that they repeat earlier retrievals. |
| s02.md:452-461 | SOFT | frame teacher notes not carried | The frame's unit 2 row has three items the plan lacks: name 2017's Hurricane Maria plainly, with a note that some families lived through it; most people born in Puerto Rico are US citizens at birth; and use Puerto Rican accounts for the island's history and the forest's place in community life. The plan's controls (preview, a different reading, no disclosure) are present. | Add one teacher-background sentence carrying the three frame notes. |
| s02.md:444 | SOFT | time and staffing | With six keyboards, the 40-minute typing sitting and the exchange run as five cohorts across the school day (8:50 to 2:10), outside the literacy block. The plan flags this for local confirmation. | Keep, or schedule a lab session when one can be booked. |
| s02.md:30 | SOFT | data match | The vocabulary table puts the week 9 list on day 42. days.csv introduces it on day 41 (s01's week 9 preview). | Write "41 (preview), 42". |
| s02.md:191 | SOFT | key | The 76B "reduce" sample ("We carried the notebook slowly to shelter") changes "held ... in both hands" to "carried". It is acceptable, but it loses a detail. | Prefer "We walked slowly to the shelter, notebook in hand." |

Counts: 4 FIRM, 6 SOFT.

For the layer above: none.
For the layers below: u02-9.md rows 80O and 80W still say the "stitched-silence" component is pending. They should now use the gray-island key that s02 names. The section plans for 2.8 and 2.9 should carry the no-student-account line. The answer-key agent still checks every item cold.

Checked:
- Header span, sections, kind counts and the day list against days.csv (day list regenerated)
- Every assessed day's items and minute sums against check_min; the scored items run only after their teaching days
- The retrieval table against days.csv retrieves; the Heracles and Anansi tales confirmed in grade 4 days 85 and 102
- Exit keys for days 43, 46, 48, 52, 59 and 60 against the filed texts; the parrot and Río Abajo facts against the filed federal selections and their sources
- The writing ledger P4 and P5 against the scope; the two-page typed piece; the W.5.6 records
- Frame sensitivity controls: a different reading, a child found within the day, no disaster disclosure, supervised search
- unitplan.py check

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. s02.md:348: 80O now uses the existing green-curtain and gray-island keys.
2. s02.md:468-506: day list rows regenerated from days.csv.
3. s02.md:88, 90, 193, 349, 452, 454 and 462: stale "to write" statuses corrected to written.
4. s02.md:444: the no-student-account control added.
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-arts-grade-5:2": {"docs/courses/english-language-arts-grade-5/s02.md": "48f93e03f5400b7f"}} -->
