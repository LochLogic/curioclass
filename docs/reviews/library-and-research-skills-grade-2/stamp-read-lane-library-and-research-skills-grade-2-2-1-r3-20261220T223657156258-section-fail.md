STATUS: FAIL  
Line: section library-and-research-skills-grade-2 2.1

I read the complete section plan, unit plan, relevant course records, ledger entries and engine requirements. The ordinary six-day sequence provides coherent instruction, individual evidence and fresh assessment cases. Three FIRM findings remain, concerning the release to partner work and two shorter-path schedules. No section pieces exist in this checkout, so the verdict covers the plan and its specified materials only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u02-1.md:145`, `115–126`, `166` | FIRM | handoff | The day 8 fold-in omits the changes required by `scope-and-sequence.md:232` on day 9. Children are asked to retrieve E8, which they never took. The stop-picture retrieval disappears, the three cover tries still occupy nine minutes instead of six, and day 12 expects nonexistent E8 strips. | Add the shortened-year branch to day 9. Replace the E8 opening with the three stop pictures, move the spoken source line inside the show-me, use six minutes for cover tries including the individual E9 response, and use E7 evidence for the small group. Remove E8 from the shortened day 12 return. Retain the six-minute solo floor. |
| `u02-1.md:151–160` | FIRM | timing | The assessment exceeds the unit's 15-minute allocation and cannot run as written on the shorter-period path promised in `scope-and-sequence.md:217–223`. Items 1–4 take 11 minutes. Changing panels takes 1. Item 5 takes 45 + 5 × 15 = 120 seconds. Item 6 takes 30 + 5 × 3 × 10 = 180 seconds. That is 17 minutes before Finish, against 16 available in a 20-minute session. Including Finish requires 19 working minutes. | Restore the unit's 15-minute assessment schedule. Use the change minute to fold the sheets and read item 5, then scan five tables at 12 seconds each. For item 6, allow 30 seconds to read and five tables × three simultaneous held points × six seconds, recording exceptions on a prepared seating grid. On the shorter path use the remaining working minute for completion and schedule necessary scribing during the written items. |
| `u02-1.md:105` | FIRM | engine | Day 8 releases pairs to find books and switch finders before the first individual board check. Checking the copied label after the search provides feedback but misses I2's check before partner release. | Begin the first guided round with the teacher presenting the request. Everyone independently copies and shows the label. Scan, retrace and recheck before releasing the finders. Repeat that order for each request within the existing six minutes. |
| `u02-1.md:142` | SOFT | timing | The share consumes precisely 180 seconds in a 180-second part. Two 45-second rounds, 20 seconds of contrasts and two 35-second reflections leave no time to form the seven groups or switch roles. | Assign neighboring pairs and the three-pair circle before class. Use two 40-second telling rounds, leaving ten seconds for switches. |
| `u02-1.md:143`, `167` | SOFT | handoff | Children record a new wonder, but the plan never sends it to the class wonder board as `frame.md:60–63` specifies. The slip also carries a private next step. | Separate the anonymous wonder from the private reflection and post the wonder during collection or the day 12 gallery. |
| `u02-1.md:166` | SOFT | engine | The Respond sort checks every child's symbol and corrects assignments, which supplies the substance of I2. Its closed-list `Show:` label is missing. | Add `Show: cards.` before the private symbol check. |
| `u02-1.md:122–125` | SOFT | content | Ledger cases `Red Dust` and `Wet Sand` describe individual credits, while the plan and the ledger's joint-credit routine give each child one part of each credit. | Clarify both ledger case notes to distinguish individual strip writing from the jointly completed credit. |

**Counts: 3 FIRM, 4 SOFT.**

**Data fixes for the lead:** In `data/plans/library-and-research-skills-grade-2/ledger.csv`, change the `note` cells for the two `u02-1` case rows through the ledger script.

- `Red Dust` — “Day 9. Ben Fox. Each child writes one credit strip independently. Partners join and check both parts.”
- `Wet Sand` — “Day 9. May Sun. Partners switch strip roles, write independently, then join and check both parts.”

**For the layer above:** none. The unit's assessment allocation and the scope's fold-in instructions can be preserved by revising the section.

**For the layers below:** none identified. No day files or section pieces were present to inspect.

### Late leans

None within section 2.1. The school-year pack identified links in units 3 and 4 only.

### Checked / not checked

- Read all 213 lines of the section plan, the complete unit plan, all columns of days 7–12, the relevant neighboring day rows and all 126 section ledger entries. Checked the applicable frame, scope, defaults, standards phrases and engine rules.
- Verified all six ordinary schedules total 25 minutes. Days 7–10 and 12 each provide six scheduled solo minutes. Day 10 provides 13 minutes of combined group and solo work.
- Checked the one-adult arrangements, including E7's 45 + 75 seconds, day 9's simultaneous spoken retrieval, the day 10 shelf lanes, day 11's live scans and day 12's 120 seconds of retry directions.
- Spot-checked shelf order, credit examples, assessment choices and retry keys. No additional key fault found. Reviewed privacy, borrowing, the optional display, disclosure handling and access alternatives.
- Both verbose `dayshape.py` reports ran successfully. Neither named section 2.1 or its days. `frame.py check` reported zero failures.
- The filtered `lesson.py check` stopped with `FileNotFoundError` because the sandbox had no usable temporary directory. It produced no matching section FAIL before stopping.
- The course data directory contains only `days.csv` and `ledger.csv`. There were no item, wrong-answer, part or materials CSVs, student masters, illustrations or rendered pages to verify.
- The book cases and illustrations are explicitly invented. No outside natural-history claim required verification. Error predictions are labeled from memory in the plan. Timing judgments are arithmetic estimates, untested in a classroom.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"section:library-and-research-skills-grade-2:2.1": {"docs/courses/library-and-research-skills-grade-2/u02-1.md": "931ff2d147ac49ab"}} -->
