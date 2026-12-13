STATUS: PASS
Small-change read of ss:english-language-arts-kindergarten

## ss:english-language-arts-kindergarten

**What changed.** One hunk of data/plans/english-language-arts-kindergarten/days.csv, rows for days 1 to 19 (days 20 to 22 are unchanged context). `shows` was regrouped on days 1 to 19: goal pieces were merged, and day exits (`X..b`) and end-of-unit items (A, B, O, P, T, V) were added. The shows of the two respond days 8 and 19 were emptied. "Check the named outstanding production and read tasks before use." was removed from the notes of days 1 to 9, 12 and 14 to 19. Day 5's read is now gk-u1-folio-a The Puppet, and gk-u1-01 is used for browsing only. `check_min` changed on day 5 ("ABC song 3" became "Familiar print 3"), day 17 (parts relabelled to O1, O2/O3 and "Oral return 3") and day 18 (parts relabelled). No goal, kind, unit, codes, skills or assess value changed.

**Checked and sound.**
- Every id in the new `shows` exists in items.csv with a matching skill. Day exits are `exit` items on their own day. End items sit on the scope's assessment days: A on day 5, O1 to O3 on day 17, O4 on day 18, B on day 28, P1 on day 30, T on day 31 and V on day 32.
- The book-parts and creators items (B2, B13, B14) on day 28 match the scope's days 28 to 31 battery. T1 on day 31 matches the "topic/detail questions on Bouncing Toys" check, and V on day 32 matches the word-relationship task.
- gk-u1-folio-a exists in ela-texts.csv as the paired text for the day 5 assessment (A1, A2, A6). It is "withheld from teaching days", which agrees with the scope's day 5 mid-unit assessment.
- The check_min totals are unchanged on days 5, 17 and 18 (80 + 40 rotations on days 17 and 18). Only the labels moved. The day 17 groups (30 min for 6 groups of 5) still fit.
- The scope and frame are untouched. The mid-unit assessments (day 5, days 17/18), the respond days (8, 19) and the end-of-unit window (28 to 33) all still agree with days.csv.
- `plan.py check`: sequence 0 failures and items 0 failures (584 items). For days 1 to 19 it gives notes only, no FAIL: day 2 and day 9 "read" pieces are set-up, and day 6 shows no end item. The script exits 1 because of FAILs outside this delta (see the lower layers).

Verdict: PASS. No FIRM fault. The change adds evidence links and contradicts neither the scope nor the frame.

| file:line | FIRM/SOFT | issue | fix |
|---|---|---|---|
| days.csv:9 (day 8) | SOFT | `shows` emptied although s01-X8 and s01-X8b exist as day 8 exits. Every other respond day (34, 48, 64, 79...) maps its retry. | Restore "Respond ... fresh story passage = s01-X8; partner talk = s01-X8b". |
| days.csv:20 (day 19) | SOFT | `shows` emptied although s01-X19 exists as the day 19 exit. | Restore the mapping to s01-X19. |
| days.csv:2-20 (notes) | SOFT | The read-task reminder was dropped on days 1 to 19, but ela-texts.csv still lists open art, credit and text-read todos for every gk-u1 text. Days 20+ keep the line, so the notes are now inconsistent. | Restore the line, or drop it only once the text reads close. |
| days.csv:6 (day 5) | SOFT | A5 to A5f (ek-discussion: ask for help, ask what "lifts" means) now sit under "key-detail questions" rather than "several exchanges about sharing". | Move A5 to A5f to the exchanges piece, beside A3 and A4. |
| days.csv:2 (day 1) | SOFT | "Open the toy question = s01-X1": X1 checks a polite request to a partner, not the opening of the unit question. | Mark this piece as set-up (= none), as it was before. |

RIPPLE: none

## For the lower layers
- The day 5 unit plan and day page should name gk-u1-folio-a as the read and "Familiar print" in place of the ABC song. Days 17 and 18 should take the relabelled parts.
- `plan.py check` FAILs outside this delta: shape-note is missing on u01-5.md days 20 to 25, u01-6.md days 26, 27 and 30, and u01-7.md days 31 to 34. one-ask fails on s02-G1d and s02-P1a (unit 2 items).
- Day 27 note: "Rehearse several interview exchanges" is shown only by end items I1 and I3, not by a day exit.

## Fixed and re-checked
none

<!-- read-kind delta -->
<!-- read-hashes {"ss:english-language-arts-kindergarten": {"docs/courses/english-language-arts-kindergarten/scope-and-sequence.md": "e30a3d9760580574", "data/plans/english-language-arts-kindergarten/days.csv": "72db23fd56b21bb8"}} -->
