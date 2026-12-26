STATUS: PASS
RIPPLE: none
Line: delta unit:computer-science-grade-3:1 to :5

# Small-change read and fix pass: computer-science-grade-3 units 1 to 5

A contributor read by a second reader who did not write the plan-repair edits. It covers only those edits to s01.md to s05.md, each in its field, against the scope, the frame, days.csv, the progression rows and section plans u01-1.md to u05-1.md. Three hard faults were found and fixed here. The same reader made the fixes, so the final read must judge them cold.

| file:line | FIRM or SOFT | kind | what is wrong | exact fix |
|---|---|---|---|---|
| docs/courses/computer-science-grade-3/s03.md:67 | FIRM, fixed | Answers given away | Item 5's bell row label "Corrected count" told the child the cause was the count, and the stem says "It should ring three times", so the repair could be copied. days.csv day 20 asks the child to find and fix the bug. | The label is now "Repair." The key is unchanged. u03-1.md:72 now matches. |
| docs/courses/computer-science-grade-3/s04.md:61 | FIRM, fixed | Answer keys | Item 4 asked only which retest was best, but its key requires the same set, the gain and the added kind. days.csv day 26 says the tallies are explained. | Added "Explain why its score changed." The key is unchanged. u04-1.md:75 now matches. |
| docs/courses/computer-science-grade-3/s03.md:133 | FIRM, fixed | Files that contradict each other | "Use five waves of three pairs" had lost its condition, so it read as the rule for every room. The same field supplies 15 devices for 30 children, and u03-1.md:111 keeps waves for three to five devices. | Now "With three to five devices use five waves of three pairs, switching halfway." |
| docs/courses/computer-science-grade-3/s01.md:60 | SOFT | Plain words | "Town problem from old times" could be read as long ago; the item means an out-of-date sheet of times. Copied at u01-1.md:65. | "Town problem from out-of-date times". |
| docs/courses/computer-science-grade-3/s04.md:108 | SOFT | Answers given away | Fresh form 4 prints "same 11" and "added curled leaves" in its stem, as it did before the edit. The child still has to explain the link. | None needed. Look here in the final read. |
| docs/courses/computer-science-grade-3/s05.md:48 | SOFT | Plain words | "From the first card to the last" can mean print order or time order. | "From the earliest card to the latest". |
| docs/courses/computer-science-grade-3/s05.md | SOFT | Files that agree | The error list's wording for F does not name the missing backup the edited item now catches. | Name the missing backup in F. |

Counts: 3 FIRM, all fixed; 4 SOFT, left.

## For the layer above
In a 30-minute room with one screen, unit 3 can seat 22 solo builds in class. The last eight need two supervised 20-minute sittings. The unit plan says so openly. The scope says the short path leaves the solo builds unchanged, so the lead may want to look at that line.

## Checked
- Keys: the edited items in all five units were worked again and agree with the section plans.
- Minutes: days 12, 20, 21, 26, 27, 29 and 32, the short-period versions of days 20 and 21, and the marking totals in unit 5 add up.
- Coverage: apart from the faults above, each edit still teaches and tests what days.csv and the scope name.
- unitplan.py check: PASS for every file of the course after the fixes.

## Not checked
Text the job did not change was read for agreement only. No device run was tried.

<!-- read-kind delta -->
<!-- read-hashes {"unit:computer-science-grade-3:1": {"docs/courses/computer-science-grade-3/s01.md": "9bc29651d21de3bf"}, "unit:computer-science-grade-3:2": {"docs/courses/computer-science-grade-3/s02.md": "e6e42870aa96f8d3"}, "unit:computer-science-grade-3:3": {"docs/courses/computer-science-grade-3/s03.md": "c5fe883ca46b3625"}, "unit:computer-science-grade-3:4": {"docs/courses/computer-science-grade-3/s04.md": "6ddeb8373a6797f9"}, "unit:computer-science-grade-3:5": {"docs/courses/computer-science-grade-3/s05.md": "bcd09b2ebcd41624"}} -->
