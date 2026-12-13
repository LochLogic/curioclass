STATUS: PASS
RIPPLE: yes (unit plans and day pages for each unit's day before the check and its two check days: 27-29, 58-60, 82-84, 110-112, 132-134, 157-159, 181-183, 203-205, 223-225, 242-244, 269-271, 292-294, 317-319, 336-338, 355-357, 375-377, 397-399, 422-424, 449-451, 477-479. Short-year fold-in days changed: kindergarten 109 to 105, grade 2 129 to 114; no unit plan lists fold-in days)

Line read: delta ss:english-language-development-grades-k-to-2

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| scope-and-sequence.md:200-201 (Shorter path, "A year about 10 days short") with days.csv 449 and 110 | FIRM | Grade 2 fold-in day 129 (band 449) is now unit 19's day before the check, which holds about ten talk tasks: "nothing assessed" is false for it. If it is dropped, those ten talk tasks have nowhere to go, because both check days are full at ten each. Kindergarten fold-in day 109 folds into day 110's first ten minutes. Day 110 now holds the small group and ten talk tasks (about 24 minutes), so 10 + 24 + set-up does not fit in 30. (In the 20-minute path, 109 is also one of the "two days before".) | Made: kindergarten 109 replaced by 105 (unit 4 Fluency, how-to rounds; next day 106 is Application). Grade 2 129 replaced by 114 (unit 19 Fluency, word rounds; next day 115 is Application). Unit 4 still has two fold-ins and unit 19 still has two. |
| days.csv 82, 110, 242, 292 (goal) | SOFT | Each of these days before the check opens with "Hear a report or a cause and point", which needs a reader. The teacher is busy for about 24 of the 30 minutes. | For the layers below: read it first to the whole class, or play a recording, before the hearing starts. |
| days.csv 375 (goal) | SOFT | Unit 16's day before the check is the make-alone writing day and the last framed day. The note's "while the others rehearse or work in pairs" does not match working alone, and the ten heard lose about 6 minutes of their make-alone. It still runs. | Proposed: note "rehearse or work"; or the unit plan moves make-alone a day earlier. |
| days.csv day-before rows (codes) | SOFT | Each day before the check now holds talk tasks, and sometimes the interpretive item, on codes that row does not list (for example, 477 lists only ~SI Narrate but hears the LA Narrate retell). This is the same as the mid-unit overflow precedent (438 into 439), so it is not a contradiction. | Leave as is, or add "(check codes as day N+1)". |
| days.csv day-before rows (note) | SOFT | The note "Where the talk task tells about the check's new text" is the same conditional on all 20 rows. The scope does not say which units trigger the small group, and "report" is open to reading (for example, unit 3, "tell what the new plant or animal needs"). | Proposed: name the units, or leave the call to each unit plan. |

All other changed lines hold:
- **Minutes, 30-minute path:**
  - Day before: about 26 minutes.
  - Check day 1: about 27-29 minutes.
  - Check day 2: about 20 minutes.
  - Count: 10 + 10 + 10 = 30, matching scope line 28's "class of 30".
- **Minutes, 20-minute path (end-of-unit, at 2 minutes a student):**
  - Each of the two days before: 20 minus set-up and the 4-minute group leaves about 14 minutes, so about 7 heard.
  - Check day 1: about 6 heard after the whole-class heard part.
  - Check day 2: about 9 heard.
  - Respond day's first 10 minutes: about 5 heard.
  - Total about 34, which covers 30.
- **20-minute path wording:** the scope's text matches the owner's ruling, and each day-before group first takes the heard part and its item.
- **Frame against scope and days.csv:** they agree on ten a day, up to about two minutes, the day before, the small group with the text read twice and its item (about four minutes), the first ten drawing or writing only on check day 1, and each student heard once.
- **Diff shape:** all 60 changed rows changed only goal or note. Kind, codes, assess, stretch and school_day are unchanged, so "Fluency 118 of 399" still stands.
- **Coverage:** the day before every unit's first end Check (20 of 20) carries the note word for word. Every check day 1 and check day 2 carries the new wording, and no end-of-unit row still says "first half", "second half" or "about 15".
- **Mid-unit and course-level checks:** they keep about a minute each and about 15 a day (scope:176, days 86/87, 136/137, 246/247, 296/297, 401/402, 453/454, and the mid-unit days), as the frame says.
- **Interpretive item:** it stays fair, because every student meets it at first hearing before their talk task.

## Fixed and re-checked
- **scope-and-sequence.md:200:** kindergarten fold-in "99, 109, 119" changed to "99, 105, 119".
- **scope-and-sequence.md:201:** grade 2 fold-in "95, 125, 129" changed to "95, 114, 125".
- **Re-check:** a script checked all 30 fold-in days against days.csv:
  - Each is a Fluency day with nothing assessed.
  - Only one next day is an assessment day: kindergarten 45, whose next day 46 is a mid-unit check. That was there before this change, and at a minute each (about 15 a day) the 10-minute fold still fits, so I left it.
  - The new 105 and 114 are followed by Application days.
  - Per-unit counts are kept (kindergarten units 1 to 4 have two each, as the line says).
  - No other file lists these fold-in days.
- **Combined paths:** with both short paths (10 days short and 20 minutes), no fold-in day is now one of the "two days before" a check.

## For the layer above
- None blocking.
- Optional frame wording (see the frame report): seat the day-before small group apart and keep the text within the group; say "interpretive items" (plural).

## For the layers below
- **Unit plans and day pages:** they must carry the day-before hearing and the small-group heard part on the 20 days before the check, and "the last talk tasks, about ten" on check day 2.
- **Readers:** days 82, 110, 242 and 292 need a reader before the hearing starts.
- **Unit 16 (day 375):** the make-alone writing day loses about 6 minutes for the ten heard.
- **Unit plans for units 4 and 19 (if any mention it):** day 109 or 129 being short-year optional is now 105 or 114.

## Checked / not checked
- **Checked:** the whole ss diff (20 days.csv hunks, 60 rows; 2 scope hunks) in context. The scope's "How every unit runs" and Shorter path sections. Fold-in days against days.csv. Course-level check rows. Minutes re-added for the 30- and 20-minute paths.
- **Not checked:** unit plans (sNN.md, excluded), the shows column, and git history and earlier reviews.
- **Footers:** the node JSON asks to keep footers, but BRIEF.md says to add no footer. I followed BRIEF.md.

<!-- read-kind delta -->

<!-- read-hashes {"ss:english-language-development-grades-k-to-2": {"docs/courses/english-language-development-grades-k-to-2/scope-and-sequence.md": "48753bda09fc0a6d", "data/plans/english-language-development-grades-k-to-2/days.csv#-shows": "18e652ecd993e3f4"}} -->
