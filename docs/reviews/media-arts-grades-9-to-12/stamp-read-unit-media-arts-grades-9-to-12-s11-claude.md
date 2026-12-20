STATUS: PASS
Line: unit media-arts-grades-9-to-12 11

I read docs/courses/media-arts-grades-9-to-12/s11.md in full and its merged view (`plan_facts.py ... s11.md`). I checked it against the frame (course brief, Units row 11, Seams, Models carried, Recording and kept work, Leave-out, Safety read), the scope and sequence (counting rules, retrieval table, Unit 11), the days.csv rows for days 321 to 326 (all columns), APPROACH.md, STANDARD.md 3.2, UNIT-PLAN.md ("Facts live in data", "The rules", fields, Length) and AGENTS.md "Reads and stamps". The unit owns no Level 3 id, so there are no arts.csv rows to check. The day list matches days.csv word for word. The kinds (U3, A1, C1, R1), the frame's six words, the 39-of-45 screening budget, the 45-minute respond day, the leave-out line and the family note all agree with the layers above. I checked the facts about the work at the source. The maker's page gives *Kicking the Clouds* as 2021, 15:37, "guided by" a recording about 50 years old of his grandmother learning Pechanga from her mother. The NGA holds the work (2023.101.1) and showed it in 2026. The Barnes Foundation's *Red Metal Dust* runs through January 2027, which supports "living and actively exhibiting". I did not verify the MoMA record. `unitplan.py check` prints PASS for s11. The verdict is PASS, with two SOFTs.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s11.md:28-32 | SOFT | other | Field 4 describes the day-321 readiness check only by topic. It has no item table (item, code or row, key, the reteach it feeds), so the check rests on a "readiness card" that field 10 lists as still to make. | Add a four-row table under the note, one item each for ma-g10-ideas, ma-g10-make, ma-g10-judge and ma-g10-present, each with its key and the day-322/323 station it sends a miss to. |
| s11.md:17, 49 | SOFT | one-adult | The screening is budgeted as "six teams of five at 4 min". Day 324 also allows a placing student to work alone, which adds slots. With p solo placers there are ceil((30-p)/5)+p slots. At p = 3 that is 9 x 4 = 36, plus 15 = 51 of 45 minutes. | Add: "With more than six pieces, each slot is 30-second piece + purpose line + change-over, about 2.5 min (9 x 2.5 = 22.5 of the 24)." |

Counts: 0 FIRM, 2 SOFT.
Data fixes for the lead: none
For the layer above: none (the day-325 note's "six teams of five" carries the same solo-placer arithmetic. It is SOFT here, so I list no change.)
Checked / not checked:
- Checked: day list against days.csv; kinds and counts; words; showing and respond-day minutes; consent and the 18+ rule; leave-out; family note EN/ES; work facts on skyhopinka.com, nga.gov and barnesfoundation.org; gate PASS.
- Not checked: the MoMA record; the film itself (not watched); the Spanish wording beyond meaning.
The read found 0 FIRM. This is a no-edit final: nothing was changed.

<!-- read-hashes {"unit:media-arts-grades-9-to-12:11": {"docs/courses/media-arts-grades-9-to-12/s11.md": "f7e2b4b0103d8749"}} -->
