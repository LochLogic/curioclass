STATUS: PASS
Line: section math-kindergarten 4.1

Read docs/courses/math-kindergarten/u04-1.md in full and its pieces (opener, exits 64 to 67, practice 64 to 67, frames, mats, retrieval, family, record; teacher-key skimmed) against s04.md and days.csv. Each Day block runs explicit: Warm-up 5 to 10 (oral count with every child touching the restart square; one repair), Teach 3 to 7, Together 8 to 17 with a scanned Show: and a retry, On your own 20 to 22 with the exit group and the unit 3 response timed (6 x 45 s + 30 s = 5 min), Partners 5 to 7, Exit 8 (1 read + 2 mark + 4.5 six talk turns + 0.5 collect). Zero and one are taught on day 67. Verdict as found: PASS, 0 FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-kindergarten/u04-1.md:68 | SOFT | engine | The unscored unit 2 retrieval (frame and spread, 5 min) sits inside the 17-minute Together; the Warm-up holds only the oral count. | Optional: move the retrieval into a 10-minute Warm-up and shorten Together to 12. |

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
Checks after fixes: clean (no fixes made; dayshape report --verbose and --plans --verbose name none of days 64-67; lesson.py check: 0 failures on every day and piece of this section)

<!-- read-hashes {"section:math-kindergarten:4.1": {"courses/math-kindergarten/u04-1/exit-64.md": "e6b1e0962e78c75e", "courses/math-kindergarten/u04-1/exit-65.md": "1aa2f828f3b93484", "courses/math-kindergarten/u04-1/exit-66.md": "4d3c0e68166367e9", "courses/math-kindergarten/u04-1/exit-67.md": "b9197d7b545b71b0", "courses/math-kindergarten/u04-1/family.md": "70bd730a1ddb7b7f", "courses/math-kindergarten/u04-1/frames.md": "3bc9a707548b7fa5", "courses/math-kindergarten/u04-1/mats.md": "51ce8cc64a696ad8", "courses/math-kindergarten/u04-1/opener.md": "c7e73fc5435bcd2b", "courses/math-kindergarten/u04-1/practice-64.md": "c58b5c12a2f49448", "courses/math-kindergarten/u04-1/practice-65.md": "38ed669bae66dcd3", "courses/math-kindergarten/u04-1/practice-66.md": "c9e9adc731c560be", "courses/math-kindergarten/u04-1/practice-67.md": "22bb84b41019dcba", "courses/math-kindergarten/u04-1/practice-records.md": "aad7d58f5a2c067c", "courses/math-kindergarten/u04-1/record.md": "f32c5625e0fbc4b6", "courses/math-kindergarten/u04-1/retrieval.md": "aee1d2d3b605b220", "courses/math-kindergarten/u04-1/teacher-key.md": "ec52707bdf00f871", "docs/courses/math-kindergarten/u04-1.md": "0eb88d8e110f3fc8"}} -->
