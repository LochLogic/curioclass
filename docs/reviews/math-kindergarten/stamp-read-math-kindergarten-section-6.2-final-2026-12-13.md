STATUS: PASS
Line: section math-kindergarten 6.2

Read cold, in full: the section plan docs/courses/math-kindergarten/u06-2.md and all ten pieces (opener, teacher-key, practice-108 to 111, exit-108 to 111), against the unit plan s06.md, the days.csv rows for days 108 to 111, their items.csv, wrongs.csv, handbacks.csv and materials.csv rows, DEFAULTS.md, LESSON-DAY.md and the math lens. The plan agrees with s06 and data on days, kinds, codes, exits (X108, X109, X110 with X110b, X111), the error routing (I, B, C, F, G and their repair days), the rotating six-child roster and the observation minutes. Item stems in the plan and pieces match items.csv word for word. Every picture counts correctly: exit-108 has 17 pennants in one row and a 10-numeral bank of 11 to 20; exit-109 has two empty 2 by 5 frames; exit-110 has 10 tabs in a patch plus 1 beside it; exit-111 has two blank regions; practice-108, 109 and 111 show ten plus one under the target 12; practice-110 shows ten plus two. No child page prints a key; no safety or disclosure problem. Verdict as found: no FIRM, five SOFT.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-kindergarten/u06-2.md:139 | SOFT | other | "same (u02-2)": the word same is taught on day 20, which is unit 2.1 (days.csv), so the unit label is wrong. | Fixed: "same (u02-1)". |
| courses/math-kindergarten/u06-2/teacher-key.md:end | SOFT | key | The key leaves out the three spoken observation items the days use: s06-P109-2, s06-P110-2 and s06-P110-3. | Fixed: added the three entries, copied from the items.csv and wrongs.csv rows (no stem or answer changed). |
| courses/math-kindergarten/u06-2/exit-108.md:18 | SOFT | other | Of the children not heard, 24 can only link to 17 in the bank. Only 11 has been taught as a numeral by day 108, so the link depends on remembering the teacher's even reading. The plan already allows this and leaves the total open. | None (plan design). Consider leaving the bank link as optional evidence only. |
| courses/math-kindergarten/u06-2/practice-108.md:15, practice-109.md:15, practice-111.md:15 | SOFT | other | The practice picture is identical on three days (ten plus one, target 12), so by day 111 the repair can be done from memory. | None now. Later, vary the missing place or arrangement (the plan's "change the picture and arrangement"). |
| data/plans/math-kindergarten/materials.csv "large counters" | SOFT | other | Data has 20 per pair, but every day header says twenty per child, and day 111 Before class needs 14 squares per child at once (28 per pair). | See Data fixes. |

Counts: 0 FIRM, 5 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: materials.csv row "large counters": change `per` from `pair` to `student` (the days and day 111's ten-plus-four per child need twenty per child).
For the layer above:
- s06.md U3 table, rows s06-X108 and s06-X110b: the spoken asks do not match items.csv. Change "Show how many pennants there are by separating ten ones from the further ones." to "Show the pennant count with ten ones circled." Change "What are its two parts?" to "How many tabs are in each part?" Evidence: items.csv stems, which the plan and exit masters print.
- s06.md field 5 goal map, practice shapes for 108 ("Circle ten in arranged pictures, count the rest"), 109 ("Fill paired frames, then tell") and 111 ("Add extra ones to a full ten"): each repeats its exit shape, against the rule that practice never shares the exit's shape. u06-2 field 3 rightly uses supplied-picture repair. Change them to "Repair a supplied ten-and-more grouping", "Repair filled paired frames" and "Restore a missing further mark on a supplied picture".
For the layers below: none. The day faults found were SOFT and are in days-6.2.md.
Checked / not checked:
- Checked: the plan against s06 fields 2, 5, 6 and U3/U6, days.csv rows (goal, codes, exit, check_min, supplies, safety, retrieves, shows), and items, wrongs, handbacks and materials rows. Also checked every picture count, numeral stroke description and Rin game fact (2+1, 4-1, 1+3, 5-2), the day cross-references (days 1, 2, 20, 25, 30, 31, 36, 45, 60, 71, 87, 97 and their units), and US spelling and dashes.
- Not checked: unit 6.1 pieces beyond their existence and names; sources; the blind key read (left to that read).
The read found 0 FIRM. Fixed and re-checked: none (SOFT fixes: 1. u06-2.md:139 unit label; 2. teacher-key.md three spoken items added).
daycheck.py after fixes: clean

<!-- read-hashes {"section:math-kindergarten:6.2": {"courses/math-kindergarten/u06-2/exit-108.md": "8b530df1bc409c57", "courses/math-kindergarten/u06-2/exit-109.md": "2b253dce91a563d1", "courses/math-kindergarten/u06-2/exit-110.md": "57f05a11808097ee", "courses/math-kindergarten/u06-2/exit-111.md": "f8800e23eb7bafe5", "courses/math-kindergarten/u06-2/opener.md": "75b32cb62f7e2f29", "courses/math-kindergarten/u06-2/practice-108.md": "c68272bd3660cff5", "courses/math-kindergarten/u06-2/practice-109.md": "1cbbdd0e9a5720cb", "courses/math-kindergarten/u06-2/practice-110.md": "9bc592f8fd4e4396", "courses/math-kindergarten/u06-2/practice-111.md": "d320204057495237", "courses/math-kindergarten/u06-2/teacher-key.md": "0cbd6ec39bce9f7b", "docs/courses/math-kindergarten/u06-2.md": "9b9cb65cdfc017c4"}} -->
