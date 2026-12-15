STATUS: PASS
Line: section math-kindergarten 4.4

Read docs/courses/math-kindergarten/u04-4.md in full and its pieces (opener, exits 77 to 80, practice 77 to 80, expression-cards, assessment-symbols; teacher-key skimmed). Days 77 and 78 run the template; day 79 gives On your own 22 (2 + F2 10 + F1 8 + collect 2), matching days.csv; day 80 runs Warm-up 5, Teach 5, Together 7 + 3, On your own 35 with ten children x four 45-second asks = 30 minutes, Exit 5 in 15 pairs. Equations are shown with the total on both sides. Verdict as found: PASS, 0 FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-kindergarten/u04-4.md:158 | SOFT | timing | The 5-minute Warm-up holds the count, the return, two minutes to correct and two to retry; the exit group then gets one On your own minute. | Run the count during the return as written, or trim the retry to 90 seconds. |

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
Checks after fixes: clean (no fixes made; dayshape report --verbose and --plans --verbose name none of days 77-80; lesson.py check: 0 failures on every day and piece of this section)

<!-- read-hashes {"section:math-kindergarten:4.4": {"courses/math-kindergarten/u04-4/assessment-symbols.md": "1ce8a1f358aae998", "courses/math-kindergarten/u04-4/exit-77.md": "b7d11ca667fb4f6b", "courses/math-kindergarten/u04-4/exit-78.md": "c25945fe7d7a9689", "courses/math-kindergarten/u04-4/exit-79.md": "173443da580fb58c", "courses/math-kindergarten/u04-4/exit-80.md": "e5397e9bf52d8172", "courses/math-kindergarten/u04-4/expression-cards.md": "a1497196cd40cd2e", "courses/math-kindergarten/u04-4/opener.md": "d33e515c22d8bd8a", "courses/math-kindergarten/u04-4/practice-77.md": "c255f30d95acf8d0", "courses/math-kindergarten/u04-4/practice-78.md": "e81b915ddfc433b9", "courses/math-kindergarten/u04-4/practice-79.md": "f7ef2ab8c359568c", "courses/math-kindergarten/u04-4/practice-80.md": "36e75c548261631a", "courses/math-kindergarten/u04-4/practice-records.md": "cdc7f3b124d093f2", "courses/math-kindergarten/u04-4/teacher-key.md": "c4deba3af40b4dd6", "docs/courses/math-kindergarten/u04-4.md": "e317ae7410bf4a5e"}} -->
