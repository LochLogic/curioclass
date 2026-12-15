STATUS: PASS
Line: section math-kindergarten 4.3

Read docs/courses/math-kindergarten/u04-3.md in full and its pieces (opener, exits 72 to 76, practice 72 to 76, assessment-stories; teacher-key skimmed). Each Day block runs the same explicit template (Warm-up 10, Teach 7, Together 8 with mark the page or try it on the signal, On your own 5 + 15, Partners 7 with the 5-minute untimed game, Exit 8). Story numbers stay within ten and keys are right (8 - 2 = 6; 7 + 1 = 8; 6 - 2 = 4; 10 - 6 = 4; 3 + 7 = 10 and 10 - 7 = 3). Verdict as found: PASS, 0 FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| none | | | | |

Counts: 0 FIRM, 0 SOFT.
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
Checks after fixes: clean (no fixes made; dayshape report --verbose and --plans --verbose name none of days 72-76; lesson.py check: 0 failures on every day and piece of this section)

<!-- read-hashes {"section:math-kindergarten:4.3": {"courses/math-kindergarten/u04-3/assessment-stories.md": "5d3edff4d6d5a482", "courses/math-kindergarten/u04-3/exit-72.md": "3f3e2eb820f24829", "courses/math-kindergarten/u04-3/exit-73.md": "1c3b3d883a474132", "courses/math-kindergarten/u04-3/exit-74.md": "6b2b70e81f8288c7", "courses/math-kindergarten/u04-3/exit-75.md": "09cd74c28624ac96", "courses/math-kindergarten/u04-3/exit-76.md": "4542026fdc1aa68e", "courses/math-kindergarten/u04-3/opener.md": "4d052a1463c95867", "courses/math-kindergarten/u04-3/practice-72.md": "12aea15c86712009", "courses/math-kindergarten/u04-3/practice-73.md": "22720ba301069ff1", "courses/math-kindergarten/u04-3/practice-74.md": "a481c63c803c2755", "courses/math-kindergarten/u04-3/practice-75.md": "ad5151fe5b9ce16a", "courses/math-kindergarten/u04-3/practice-76.md": "589b5aba1f2d0646", "courses/math-kindergarten/u04-3/practice-records.md": "eddf30c64f7e0133", "courses/math-kindergarten/u04-3/teacher-key.md": "0fce71e7402157f0", "docs/courses/math-kindergarten/u04-3.md": "0c52f80bf822f8d1"}} -->
