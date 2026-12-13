STATUS: PASS
RIPPLE: none

Line read: delta unit:english-language-development-grades-k-to-2:15

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/english-language-development-grades-k-to-2/s15.md:17 | SOFT | The cut removed "in writing (356) and talk (355, 356 or 357)" from the MA Expressive line, so field 2 no longer names the days for that evidence. Field 5 (lines 48-72) still carries it in full and matches days.csv 355-357, so nothing is lost. | None needed. Could restore "(356 in writing; 355 to 357 aloud)" if the word cap allows. |
| s15.md:172 | SOFT | "including blank student sheets and a separate teacher key" was cut from the still-to-make list. Field 8 (line 158) still lists blank check pages and field 5 keeps the script out of view, but a separate teacher key is no longer named as a thing to make. | Optional: add back "and a separate teacher key". |

No FIRM found. Every cut line was checked against what remains and against the layers above:
- Line 15: the "354 independent writing / 355 unframed rehearsal" sentence is still covered by the field 2 withdrawal table (lines 21-23) and the goal map rows 354-355, which agree with the days.csv 354 and 355 notes.
- Line 25: the "355 picture bank only; keep the bank at the check for 1 and 2" sentence is still covered by line 21 ("Keep the picture bank ... available at the check") and goal map 355 ("only picture-word help"). This agrees with days.csv 354/355 ("entry points 1 and 2 keep the picture word bank").
- Line 150: the visit parts are unchanged at 5+35+45+15+10 = 110 s = 1 min 50 s; ten visits take 18:20, inside 19. Day 355: 3+19+6+2 = 30. Day 356: 2+5+2+19+2 = 30. Day 357: 2+19+7+2 = 30. Teaching days: 4+6+12+5+3 = 30. Respond day 358 (line 154, unchanged): 3+4×6+3 = 30. "While pairs rehearse" for 355 was cut here but is still stated in field 5 (line 48) and goal map 355, matching the days.csv 355 note.
- Line 170: the EL Education CC BY 4.0 credit for 342 is still there and matches days.csv 342. The cut "as recorded in days.csv" was only a cross-reference.
- No ids, codes, keys, minutes, assessment days or day-list rows changed. parent_diff is empty.

## Fixed and re-checked
none (no FIRM)

## For the layer above
none

## For the layers below
none

## Late leans
None of the flagged late leans fall in the changed lines.

## Checked / not checked
Checked: every hunk of the node diff in context (fields 2, 7 and 10), the days.csv rows for 353-358 (goal, codes, assess, note), the scope-and-sequence unit 15 entry, the minute sums for all day types, and AGENTS.md "What a read fails on", "Layers align up" and "Fixes never align down". I ran `python -X utf8 scripts/unitplan.py check english-language-development-grades-k-to-2`: "PASS docs/courses/english-language-development-grades-k-to-2/s15.md".
Not checked: unchanged lines beyond the context the hunks touch, frame.md in full (no change touches the check-run rule beyond what days.csv carries), docs/reviews, and git history (cold read per brief).

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:15": {"docs/courses/english-language-development-grades-k-to-2/s15.md": "00b07971f8a7159e"}} -->
