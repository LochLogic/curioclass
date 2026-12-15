STATUS: PASS
Line: section math-kindergarten 4.2

Read docs/courses/math-kindergarten/u04-2.md in full and its pieces (opener, exits 68 to 71, practice 68 to 71; teacher-key skimmed). Each Day block runs explicit with the unit 4 template (Warm-up 10, Teach 7, Together 8 with fingers or try it on the signal, On your own 5 + 15 with the exit group pulled in the retry, Partners 7, Exit 8). Stories use one actor (Rin), objects never children, paper beans. Day 71 starts the untimed game within five. Verdict as found: PASS, 0 FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-kindergarten/u04-2.md:93 | SOFT | engine | The 15 solo minutes run in three teacher-narrated five-minute steps, so children work in lockstep. | After one read, let children work the record at their own pace while the teacher circulates. |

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
Checks after fixes: clean (no fixes made; dayshape report --verbose and --plans --verbose name none of days 68-71; lesson.py check: 0 failures on every day and piece of this section)

<!-- read-hashes {"section:math-kindergarten:4.2": {"courses/math-kindergarten/u04-2/exit-68.md": "9db32de127670e16", "courses/math-kindergarten/u04-2/exit-69.md": "fa13ebbc157801dd", "courses/math-kindergarten/u04-2/exit-70.md": "5536d7f8fca779a9", "courses/math-kindergarten/u04-2/exit-71.md": "201437d46262c199", "courses/math-kindergarten/u04-2/opener.md": "d46d89a3faf0a224", "courses/math-kindergarten/u04-2/practice-68.md": "1529d3dfcd7c3a88", "courses/math-kindergarten/u04-2/practice-69.md": "847263828c38b6fe", "courses/math-kindergarten/u04-2/practice-70.md": "1f1cb0656abd0285", "courses/math-kindergarten/u04-2/practice-71.md": "1f94857f42b25a31", "courses/math-kindergarten/u04-2/practice-records.md": "6e51a7be15803a4a", "courses/math-kindergarten/u04-2/teacher-key.md": "d69047da339e0a71", "docs/courses/math-kindergarten/u04-2.md": "587fafde3e7830dd"}} -->
