STATUS: PASS
Line: days math-kindergarten 81-83

Read d081 to d083 in full with their pieces (days 84 to 86 are course-level and skipped). Days 81 and 82 retrieve and repair, check fingers, boards or the signal with a retry, give 35 solo minutes with ten timed conferences, and end with an exit every child marks; day 83 closes records without new scoring and runs the unscored transfer cards in two timed ten-minute blocks (5 x 30 s + 6 + 1.5 = 10). Verdict as found: PASS, 0 FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-kindergarten/u04-5/d081.md:25 | SOFT | timing | Five-minute Warm-up is tight (same d082.md:25). | Trim the retry. |

Counts: 0 FIRM, 1 SOFT. Per day: d081 0 FIRM, 1 SOFT; d082 0 FIRM, 0 SOFT; d083 0 FIRM, 0 SOFT

Retrofit verdict per day:
- d081, explicit, same: zero and one shown on fingers by all; conferences dominate.
- d082, explicit, same: signs and reversed equations checked; conferences dominate.
- d083, check, same: unchanged Check day; transfers are unscored and timed.

Items whose printed task or key changed: none
Data fixes for the lead: days.csv rows 64 to 82, column check_min: the pre-engine part list ("Warm-up: Oral count 5; Return and repair 10; ...; Exit ticket 8"; days 80 to 82 "Exit ticket 8") no longer matches the days (days 80 to 82 exit 5 minutes inside the engine parts). ENGINES says how a day runs is the section plan's call; the lead may clear or regenerate check_min for days 64 to 82. No other data fix.
For the layer above:
1. docs/courses/math-kindergarten/s04.md "U6. Days" table: its timed parts are the pre-engine schedule (e.g. day 65: "5 (Oral count); 10 (Return and repair); 10 (Pictures and whole); 15 (Connected work); 12 (Centers and tidy); 8 (Exit ticket)"). The retrofitted section plans and days now run Warm-up, Teach, Together, On your own, Partners, Exit ticket. Exact change: regenerate the U6 rows from the section plans' `## Day N` part lines (owner call; never edited from below).
2. docs/courses/math-kindergarten/s04.md:101: "if more than a third miss ... use its repair in the next teaching day's first ten model and work minutes". The days follow ENGINES "Repairs fit the warm-up" (one 5-minute repair in Warm-up, retry in On your own). Exact change: "If more than a third miss an exit, use its repair in the next teaching day's Warm-up, with a retry in On your own; otherwise meet that group in the same slots."

Checked / not checked:
- Checked: the section plan in full; s03/s04 unit plans in full; days.csv rows; items.csv exit rows; ENGINES.md, DEFAULTS.md, dayshape shape; UNIT-PLAN section fields and rules; every `## Day N` block against its day (parts, minutes, Show: lines all match, scripted); minutes sum to 60 on every day; engine floors (Warm-up 5 to 10, Teach+Together 15 to 21, On your own at least 12, Partners at most 9); one-adult arithmetic of every observation and exit part; water, joins and small-piece safety.
- Checked lightly: exits and practice pages (text and printed labels; no giveaway found), opener, item keys only where they looked wrong (none did).
- Not checked: every svg drawing piece by piece, record.md and teacher-key.md in full, family pages, the Front Office facts link.
The read found 0 FIRM. Fixed and re-checked: none
Checks after fixes: clean (no fixes made; dayshape.py report --verbose and --plans --verbose name none of days 81-83; lesson.py check: 0 failure(s) on each day and piece)

<!-- read-hashes {"day:math-kindergarten:81": {"courses/math-kindergarten/u04-5/d081.md": "42545fab52333fb1"}, "day:math-kindergarten:82": {"courses/math-kindergarten/u04-5/d082.md": "5969b5571571fdb0"}, "day:math-kindergarten:83": {"courses/math-kindergarten/u04-5/d083.md": "aaa0899776dbb04e"}} -->
