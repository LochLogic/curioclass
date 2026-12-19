STATUS: PASS
Line: days science-grade-3 74-81

Read cold: days 74 to 81 in courses/science-grade-3/u04-4/, each in full and in order. I judged them against the section plan, s04.md, the days.csv rows, items.csv, frame.md (course check 2), ENGINES.md and the `dayshape.py shape` output. Before and after fixes, `dayshape.py report --verbose` and `--plans --verbose` named none of these days, and `lesson.py check` gave 0 FAIL (NOTEs only). The retrofit holds in substance:
- Day 74 (Fluency, `explicit`): a real retrieval Warm-up with every mark checked; a `Show: boards` Together with a check-and-reteach move; 11 minutes On your own (a card, then an 8-minute solo item V revision, with the day 73 exit group pulled); an exit every child answers; a two-sided Tomorrow.
- Days 75 to 77, 79 and 80: correct check shape.
- Days 78 and 81: run the `respond` engine (return and sort with `Show: mark the page` and a scan, then Groups, then On your own of at least 11 minutes, then an exit).
As found, three opening parts could not run in their minutes with one adult, because handing back papers used up the time the retrieval mark and scan needed. I fixed all three.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d074.md:28 (and :18) | FIRM | timing | The Warm-up is 7 minutes: 2 for a sketch, scan and repair, and 5 for weather. It also had the teacher hand back 4 papers to each of 30 children (about 30 × 3 s = 1.5 min). That leaves about 0.5 min for a 2-minute sketch, a scan of 30 marks and the repair. | Before class places day 73's pages, tickets and item V on desks; the Warm-up says they are already on desks. Done. |
| d078.md:28 (and :18) | FIRM | timing | Return records is 5 minutes, all of it given to returns (2 + 2 + 1). The P78-1 sketch and mark (1 min) and scanning 30 marks (about 2 s each = 1 min) then had 0 minutes: 7 minutes needed in 5. | Folders on desks before class; 1 minute to read each of the three checklists, 1 to sketch and mark, 1 to scan = 5. Done. |
| d081.md:30 (and :18) | FIRM | timing | Return of feedback is 4 minutes, all of it given to returns (2 + 2). The recall mark and group-number mark (1 min) and the scan (1 min) had 0 minutes: 6 minutes needed in 4. | Packets placed on desks before class; 1 minute each to read days 79 and 80, 1 to mark, 1 to scan = 4. Done. |
| d074.md:40 | SOFT | engine | The `Show: boards` move checks and reteaches but does not say who joins the small group from the boards; the group comes only from the day 73 exit. | Add: "A child wrong twice joins the day 73 group in On your own." |
| d075.md:31 | SOFT | other | Errors go on "the unit 4 record sheet", which is not in day 75's materials or print list. | Add the unit 4 record sheet to materials. |
| d076.md:133 | SOFT | one-adult | 15 s for five children to change groups is tight (set by days.csv). Children who finish P76-1 well before their turn have no named next step. | "If done, add an arrow to each row." The 15 s is listed for the unit plan owner if it fails in class. |
| d077.md:70 | SOFT | other | Tomorrow lists s04-P77-1 (the weather row) among "the scored pages". | Say "the pages" or drop P77-1. |
| d078.md:152 | SOFT | engine | Groups 3 and 4 spend 6 of the 12 On your own minutes in conference, so each of those children has 6 minutes of solo writing for P78-6 (their group task was done alone in the Groups part). | No change needed; note for R4. |
| d078.md:200-232 | SOFT | mechanical | lesson.py NOTE: the student page prints P78-5 before P78-6, but the day teaches them the other way round. It is not wrong: P78-6 follows the group task. | none |
| d080 card (cards-check-79-80.md:146) | SOFT | content | "The chicks turn pink" gives no time. Real young flamingos take about 1 to 3 years to turn pink. | See the section report. |
| d081.md:164 | SOFT | engine | On your own names no teacher small group. The Groups part did the repair, and the teacher only walks. | "Sit with the J/K children for the first case." |

Counts: 3 FIRM, 8 SOFT. Per day:
- d074: 1 FIRM, 1 SOFT
- d075: 0 FIRM, 1 SOFT
- d076: 0 FIRM, 1 SOFT
- d077: 0 FIRM, 1 SOFT
- d078: 1 FIRM, 2 SOFT
- d079: 0 FIRM, 0 SOFT
- d080: 0 FIRM, 1 SOFT (the card)
- d081: 1 FIRM, 1 SOFT

Retrofit verdict per day:
| Day | Engine | Against a plain lesson for a grade 3 teacher | One line |
|---|---|---|---|
| 74 | explicit | better | Boards with a reteach, a named solo revision, a sized exit and a group pulled from the last exit. |
| 75 | check | same | The check shape is unchanged and correct. |
| 76 | check | same | Six heard groups of five fit 24 minutes (30 × 45 s + 6 × 15 s), with written work for the rest. |
| 77 | check | same | The check shape is unchanged and correct. |
| 78 | respond | better | A sort scanned on the page, four six-minute conferences, solo revision and a fresh exit for every child. |
| 79 | check | same | The minutes add up (5, 3 + 12, 4 + 16, 2, 3). |
| 80 | check | same | The minutes add up (4, 3 + 15, 3 + 15, 2, 3). |
| 81 | respond; check | better | A respond block of 35 minutes with a scanned sort and an exit every child answers, then a 10-minute readiness block. |

Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: none
Checked / not checked:
- Checked: I1 to I4 per day and the engine order and role words; minutes per part, with one-adult arithmetic; goals, items, exits and hand-offs against days.csv and items.csv; keys spot-checked (c2-E79b day 82, c2-X81f day 134, c2-E80c about 13 cm, the E1 to E12 counts against the cards), all right.
- Checked: safety (weather tools, living care, no handling of mealworms, allergies), and that no child is asked about home or family.
- Not checked: other sections' pieces beyond the names in leans_on; school_year pack (not an ELA or library course).
The read found 3 FIRM. Fixed and re-checked:
1. d074.md: Before class places day 73's pages, tickets and item V on desks; the Warm-up no longer hands them back.
2. d078.md: Before class places folders; Return records re-timed 1 + 1 + 1 + 1 + 1. The section plan line 110 was changed to match.
3. d081.md: Before class places packets on desks; Return of feedback re-timed 1 + 1 + 1 + 1.
Checks after fixes: clean (dayshape report and --plans name none of days 74 to 81; lesson.py: 0 FAIL in u04-4; d078 teacher prose 671 of 675 words)

<!-- read-hashes {"day:science-grade-3:74": {"courses/science-grade-3/u04-4/d074.md": "ea266c2a992ae367"}, "day:science-grade-3:75": {"courses/science-grade-3/u04-4/d075.md": "8b46605cecf35c1f"}, "day:science-grade-3:76": {"courses/science-grade-3/u04-4/d076.md": "7e3db0759fcde36f"}, "day:science-grade-3:77": {"courses/science-grade-3/u04-4/d077.md": "bf4675d11c63f24d"}, "day:science-grade-3:78": {"courses/science-grade-3/u04-4/d078.md": "d97916f022e6d088"}, "day:science-grade-3:79": {"courses/science-grade-3/u04-4/d079.md": "2eee737c089b9d83"}, "day:science-grade-3:80": {"courses/science-grade-3/u04-4/d080.md": "193968787bce6de5"}, "day:science-grade-3:81": {"courses/science-grade-3/u04-4/d081.md": "c4306cfbff658e78"}} -->
