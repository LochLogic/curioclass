STATUS: PASS
Line: delta ss:english-language-arts-grade-3
RIPPLE: none

Checked the two scope-level changes from the data-fix log (ela3/datafix-log.md items 9 and 23) in fx-ela3: the days.csv `note` for day 30 (Reads now adds g3-u1-02, Picture-book story: a boy who walks to a once-a-week book bus) and day 38 (Reads g3-u1-06 replaced by g3-u1-09, The Library Notice Copy (practice panel with diagram and glossary)). Day 30: d030 gives each child "Sam Meets the Book Bus" (materials) and has children "find the bus detail's page in the bus story" for s01-P30-6 (one detail per story); u01-7.md plans a boat and a bus detail; texts/g3-u1-02.md now lists day 30; scope-and-sequence.md ledger row I04 (days 30-37) names "g3-u1-01 to 03", so the added read agrees with the scope. Day 38: d038 uses only the library notice panel (leans_on g3-u1-04 and g3-u1-09; no g3-u1-06); g3-u1-09's front matter says day 38 only and calls itself the separate sidebar for g3-u1-06; the note's title matches the ela-texts.csv inventory title, as scope-and-sequence.md line 266 requires. The rest of each note (day 30 word record reused on 38, no new collection) still agrees with scope-and-sequence.md lines 123 and 262 and frame.md row 1. Both notes now match the s01.md day rows exactly (lines 382 and 390, compared field for field). No other unit's plan names days 30 or 38, so no ripple. Nothing edited in scope-and-sequence.md or frame.md.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/english-language-arts-grade-3/scope-and-sequence.md:275 | SOFT | g3-u1-06 placement still "15, 18 to 24 and 38"; day 38 now reads g3-u1-09, the separately filed sidebar of g3-u1-06. Defensible as the parent text, but no longer what the day note names. | Owner call at the next ss edit: "15, 18 to 24; its sidebar g3-u1-09 on 38". Not edited. |
| docs/courses/english-language-arts-grade-3/scope-and-sequence.md:271 | SOFT | g3-u1-02 placement "6 to 9; 35 recording choice" omits the contract days 30 and 33 (33 was already omitted before this pass); row I04 covers them. | Optional at the next ss edit. Not edited. |
| data/plans/english-language-arts-grade-3/sources.csv:3 | SOFT | g3-u1-02 days "6 7 8 9 33 35" lack 30; texts/g3-u1-02.md now says 30. | Data fix below. |
| courses/english-language-arts-grade-3/texts/g3-u1-06.md:11 and sources.csv:7 | SOFT | g3-u1-06 days still include 38, though day 38 hands out only g3-u1-09 (its teacher note explains the split). | Data fix below (or keep, as the parent of the sidebar). |

Fixed and re-checked: none (unitplan.py check english-language-arts-grade-3: all PASS).

Data fixes for the lead:
- data/plans/english-language-arts-grade-3/sources.csv g3-u1-02 days: "6 7 8 9 33 35" -> "6 7 8 9 30 33 35".
- Optional: drop 38 from g3-u1-06 days in texts/g3-u1-06.md and sources.csv, since d038 hands out only g3-u1-09.

<!-- read-kind delta -->
<!-- read-hashes {"ss:english-language-arts-grade-3": {"data/plans/english-language-arts-grade-3/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "2c3d821e4caa005e", "docs/courses/english-language-arts-grade-3/scope-and-sequence.md": "7d301ebb62763026"}} -->
