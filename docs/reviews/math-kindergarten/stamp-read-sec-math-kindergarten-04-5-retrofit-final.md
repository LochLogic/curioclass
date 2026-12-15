STATUS: PASS
Line: section math-kindergarten 4.5

Read docs/courses/math-kindergarten/u04-5.md in full and the pieces days 81 to 83 use (opener, exits 81 and 82, practice 81 to 83, transfer-83, teacher-key); cards-84-86, record-84-86 and teacher-key-84-86 belong to the skipped course-level days 84 to 86 and were not read. Days 81 and 82 run Warm-up 5, Teach 5, Together 7 + 3, On your own 35 (ten children x 3 minutes = 30), Exit 5; day 83 is the Check day (10, 10, 20, 20), no new scored product. Verdict as found: PASS, 0 FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-kindergarten/u04-5.md:99 | SOFT | timing | As day 80: five Warm-up minutes hold count, return, correct and retry; exit group gets one minute. | Trim the retry. |

Counts: 0 FIRM, 1 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: days.csv rows 64 to 82, column check_min: the pre-engine part list ("Warm-up: Oral count 5; Return and repair 10; ...; Exit ticket 8"; days 80 to 82 "Exit ticket 8") no longer matches the days (days 80 to 82 exit 5 minutes inside the engine parts). ENGINES says how a day runs is the section plan's call; the lead may clear or regenerate check_min for days 64 to 82. No other data fix.
For the layer above:
1. docs/courses/math-kindergarten/s04.md "U6. Days" table: its timed parts are the pre-engine schedule (e.g. day 65: "5 (Oral count); 10 (Return and repair); 10 (Pictures and whole); 15 (Connected work); 12 (Centers and tidy); 8 (Exit ticket)"). The retrofitted section plans and days now run Warm-up, Teach, Together, On your own, Partners, Exit ticket. Exact change: regenerate the U6 rows from the section plans' `## Day N` part lines (owner call; never edited from below).
2. docs/courses/math-kindergarten/s04.md:101: "if more than a third miss ... use its repair in the next teaching day's first ten model and work minutes". The days follow ENGINES "Repairs fit the warm-up" (one 5-minute repair in Warm-up, retry in On your own). Exact change: "If more than a third miss an exit, use its repair in the next teaching day's Warm-up, with a retry in On your own; otherwise meet that group in the same slots."

For the layers below: none
Checked / not checked:
- Checked: the section plan in full; s03/s04 unit plans in full; days.csv rows; items.csv exit rows; ENGINES.md, DEFAULTS.md, dayshape shape; UNIT-PLAN section fields and rules; every `## Day N` block against its day (parts, minutes, Show: lines all match, scripted); minutes sum to 60 on every day; engine floors (Warm-up 5 to 10, Teach+Together 15 to 21, On your own at least 12, Partners at most 9); one-adult arithmetic of every observation and exit part; water, joins and small-piece safety.
- Checked lightly: exits and practice pages (text and printed labels; no giveaway found), opener, item keys only where they looked wrong (none did).
- Not checked: every svg drawing piece by piece, record.md and teacher-key.md in full, family pages, the Front Office facts link.
The read found 0 FIRM. Fixed and re-checked: none
Checks after fixes: clean (no fixes made; dayshape report --verbose and --plans --verbose name none of days 81-83; lesson.py check: 0 failures on every day and piece of this section)

<!-- read-hashes {"section:math-kindergarten:4.5": {"courses/math-kindergarten/u04-5/cards-84-86.md": "5c575a9b525d9936", "courses/math-kindergarten/u04-5/exit-81.md": "76f006e69d02ad95", "courses/math-kindergarten/u04-5/exit-82.md": "a2ad7af375bba774", "courses/math-kindergarten/u04-5/exit-86.md": "b180647f9d62a1d6", "courses/math-kindergarten/u04-5/opener.md": "fdd21c167062092e", "courses/math-kindergarten/u04-5/practice-81.md": "a1f775850a1a7ad4", "courses/math-kindergarten/u04-5/practice-82.md": "228f399ea389d226", "courses/math-kindergarten/u04-5/practice-83.md": "bff127c43adb563f", "courses/math-kindergarten/u04-5/practice-records.md": "729778b409942c13", "courses/math-kindergarten/u04-5/record-84-86.md": "a9178df146a67a56", "courses/math-kindergarten/u04-5/teacher-key-84-86.md": "60d46adf8f0ef4c4", "courses/math-kindergarten/u04-5/teacher-key.md": "14f95b8733cf27e5", "courses/math-kindergarten/u04-5/transfer-83.md": "a3185d1eb671b99f", "docs/courses/math-kindergarten/u04-5.md": "5b972b40077b4b9b"}} -->
