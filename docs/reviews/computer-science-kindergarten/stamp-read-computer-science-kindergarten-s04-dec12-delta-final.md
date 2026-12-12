STATUS: FAIL
Small-change read of unit:computer-science-kindergarten:1, unit:computer-science-kindergarten:2, unit:computer-science-kindergarten:3, unit:computer-science-kindergarten:4

## unit:computer-science-kindergarten:1 (s01.md)

Changed: the Carried line (model hidden for day 1's first solo, back for day 2, away before day 3's station match), the day 5 sitting timing (paper 3 to 18, four tables of six in minutes 9 to 29 at 5 minutes each, fifth table on day 6), the item 2 scene and prompt, and the day 6 minutes.
Verdict: PASS. The minutes add up: day 5 is 3 + 15 of paper, visits 9 to 29 (4 x 300 s), and collection 29 to 30. Day 6 is 3 + 5 + 2 + 11 + 6 + 3 = 30. The fifth table falls inside the first 10 minutes of day 6, as the frame and days.csv day 6 require. Item 2 still asks for a rule and its benefit (IM-13).

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| s01.md:42 | SOFT | 5 minutes a table against the frame's and days.csv's "about 4 minutes a group". The structure still holds (unreached groups heard early on day 6). | none |

## unit:computer-science-kindergarten:2 (s02.md)

Changed: field 5's day 12 timing was replaced by "Timing unresolved for 30 children" (45 s per ask, 135 minutes, owner to decide), the same for the 20-minute period, item 1's Follow directions, the unit 1 samples scene, and field 7's day 13 line ("subject to the capacity decision").
Verdict: PASS after fix.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| s02.md:49-51 | FIRM | The sitting is declared unrunnable in its minutes. This contradicts the frame (Evidence) and scope and sequence (Evidence): short spoken answers, one word per IM-03 picture prompt, about 4 minutes a group of six, unreached groups in the first 10 minutes of day 13 at every session length. It also contradicts days.csv day 12. | Restored a schedule that fits the frame: four tables at 5 minutes from minute 5 to 25, the fifth on day 13, and the 20-minute variant (3 tables, then 2 on day 13 in minutes 0 to 10). Kept "read paper directions before interviews" and "record each look-for separately". |
| s02.md:93 | FIRM | The day 13 line deferred to a capacity decision that no longer exists. | Changed to "5 for the fifth table's six speakers". |

Item 1 and the unit 1 samples changes are fine. The samples still give a device-rule scene judged right or wrong, as days.csv day 12 asks. Day 13 still adds up to 30.

## unit:computer-science-kindergarten:3 (s03.md)

Changed: field 5's day 21 timing became "Timing unresolved" (45 s per response, 90 minutes). Item 1's prompts were split (route, then account, checked against the child's own strip). Item 4's prompt changed. Field 7's marking line was tightened. Field 8's three-device plan became five pairs per station staggered 30 s, done in six minutes.
Verdict: PASS after fix.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| s03.md:48 | FIRM | The sitting is declared unrunnable. This contradicts the frame and scope and sequence (about 4 minutes a group, unreached groups in the first 10 minutes of day 22) and days.csv day 21. | Restored: three tables in the 12 minutes at about 4 minutes, beginning during paper time if a table finishes early, and the other two tables in minutes 3 to 10 of day 22. |

The field 8 stagger checks out: the 10 keyboard windows per station do not overlap and the last pair ends at 6:00. Section 3.1 field 5 exists and says the same. Item 4 keeps its meaning-and-action look-fors. Day 22 adds up to 30.

## unit:computer-science-kindergarten:4 (s04.md)

Changed: field 5's day 27 timing became "Timing unresolved" (2 x 45 s per child, 45 minutes). Item 2 got a tie fallback (a separate simultaneous paper comparison). Field 7's day 28 line was tied to the capacity decision.
Verdict: PASS after fix.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| s04.md:45 | FIRM | The sitting is declared unrunnable. This contradicts the frame and scope and sequence (about 4 minutes a group, unreached groups in the first 10 minutes of day 28) and days.csv day 27. | Visits begin during paper, about 4 minutes a table for the two separately recorded asks, and any table not reached is heard in minutes 3 to 10 of day 28. |
| s04.md:81 | FIRM | The day 28 line deferred to the field 5 decision. | "Reserve the next 7 minutes for up to two tables not reached on day 27, about 35 seconds per child." |

The item 2 tie fallback is fine. Day 27 is 2 + 15 + 12 + 1 = 30. Day 28 is 3 + 7 + 1 + 6 + 10 + 3 = 30.

RIPPLE: yes. Section plans u02-1.md, u03-1.md and u04-1.md need a look on their check-day and respond-day timing, to see that they follow the frame's pace. s05.md:68 and u05-1.md (days 31 and 32) carry the same "Timing unresolved" pattern. They were not in this read and need the same treatment.

## For the lower layers

- The Codex lane jobs used a "45 seconds per ask" pace. That made every check sitting in units 2 to 5 unrunnable against the frame's one-word, about 4 minutes a group design. The section plans for days 12/13, 21/22, 27/28 and 31/32 should hear each table at about 4 to 5 minutes with short answers, and leave the unreached tables for the first 10 minutes of the respond day.
- For the layer above (owner call, not a fail here): if the lead judges that about 40 to 45 seconds per child cannot cover the item 1 label plus five short IM-03 and HU-15 answers on day 12, that is a frame and scope question (Evidence, "about 4 minutes a group"). It should go to Cory, not be settled inside the unit plans.

## Fixed and re-checked

- s02.md:49, "Read paper directions before interviews. Collect in minutes 25 to 29 ... The owner must resolve capacity before use." -> "Read paper directions before interviews. From minute 5 to 25 visit four tables of six, 5 minutes a table: 30 seconds to move and show the prompts, then 45 seconds per child ... (30 + 6 x 45 = 300 seconds). Record each look-for separately. Children finish their packets, then take an unrelated picture activity. Collect in minutes 25 to 29 and clear in the last minute. The fifth table answers on day 13, still this sitting's evidence. Keep day 11 as practice."
- s02.md:51, "Even full overlap with paper ... The same decision is needed here." -> "Hear three tables at the same pace from 2 to 17 as children work. On day 13 hear the other two tables in minutes 0 to 10 while the others do the two-minute retrieval and then picture practice."
- s02.md:93, "5 reserved for outstanding individual answers subject to the capacity decision in field 5," -> "5 for the fifth table's six speakers,"
- s03.md:48, "**Timing unresolved for 30 children.** Four responses ... Resolve capacity with the owner before use." -> "Hear three tables of six in the 12 minutes, about 4 minutes a table, with a short account and one phrase per sign. If a table finishes paper early, begin its turns during paper time. The other two tables answer in minutes 3 to 10 of day 22, still this sitting's evidence."
- s04.md:45, "Begin visits as children finish their paper choices. Others finish or draw quietly. **Timing unresolved ...** resolve capacity with the owner before use." -> "Begin visits as children finish their paper choices, about 4 minutes a table of six for the cart question and the vote reason, each asked and recorded separately. Others finish or draw quietly. Hear any table not reached in minutes 3 to 10 of day 28, still this sitting's evidence."
- s04.md:81, "Reserve the next 7 minutes for outstanding responses, at most nine individual asks at 45 seconds each. Leave any unheard component open pending the field 5 decision." -> "Reserve the next 7 minutes for up to two tables not reached on day 27, about 35 seconds per child."
- `python -X utf8 scripts/unitplan.py check computer-science-kindergarten`: PASS for s01 to s05 and u01-1 to u05-1. days.csv was not edited, so plan.py check was not needed.

As read, unit:computer-science-kindergarten:4 failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-kind delta -->
<!-- read-hashes {"unit:computer-science-kindergarten:4": {"docs/courses/computer-science-kindergarten/s04.md": "dd4ad5b3b7b3c5e1"}} -->
