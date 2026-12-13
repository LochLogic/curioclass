STATUS: PASS
Line: section math-kindergarten 2.3

Read cold: the section plan docs/courses/math-kindergarten/u02-3.md in full and all 19 pieces in courses/math-kindergarten/u02-3/ (opener, picture-routes, practice-records, blank-frames, practice-25 to 29, exit-25 to 29, heard-26 to 29, teacher-key). I judged them against s02.md, the days.csv rows for days 25 to 29, and the items.csv, wrongs.csv, errors.csv and materials.csv rows they use. I counted every SVG object, cell, dot and link. The math is right on every page:
- exit-25: 8 fish on an S.
- exit-26: 9 spread mugs against 10 close ones.
- exit-27: pencils 6/8, pegs 9/9, flags 10/7 on six same 2x5 frames.
- exit-28: 6 wide-spread buttons and 9 stars over two blank 10-frames.
- exit-29: 3 flowers and a blank panel.
- The heard sheets are 4/4 linked cups, 4/4 linked shells, 5 and 8 disks, and 5 blocks with 5 links to 8 crosses. Every practice picture matches its key.

The plan agrees with the unit plan and days.csv on days, kinds, goals, codes, exits, timings, listening rows (1-6, 7-12, 13-18, 19-24, 25-30), errors (register add P is in errors.csv) and safety. The read found 2 FIRM, both fixed in place: one plan line contradicted the day, and one piece did not match the routes the days point to it for.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-kindergarten/u02-3.md:47 | FIRM | other | O25 says to use "the repaired five-square route in practice-25.md". But the plan's own day 25 block (line 114) and d025 run O25 in the middle six center minutes, before practice-25 (s02-P25-1) is repaired in the last six. O25 actually runs on the line route repaired in Connected work. | Changed to "Use the five-square line route repaired in Connected work (s02-PR25-1)." (done) |
| courses/math-kindergarten/u02-3/picture-routes.md:18,24,30,36 | FIRM | content | The day 25 student page has four started routes, each with a start arrow (s02-PR25-1 to 4). In picture-routes.md, three of the four panels have no start arrow, they carry a stray underline, and the scatter is a different layout. d025 still says "Use picture-routes.md to identify the four started routes", and d027 says "Use picture-routes.md for the start arrow". | Replaced the four SVGs with the d025 student-page route SVGs: arrow, four or nine checks, and one missed square each. (done) |
| docs/courses/math-kindergarten/u02-3.md:88,92 | SOFT | one-adult | The plan never says how many adult-cut large squares each child needs. Days 27 and 28 builds use 13 (five against eight), so the room needs about 390. The teacher cannot plan the cutting time. | Add "About 13 large squares per child, cut once and kept in trays" to field 5. |
| courses/math-kindergarten/u02-3/heard-27.md | SOFT | other | heard-27 has the same geometry and links as heard-26 (4 compact over 4 spread), with only cups swapped for shells. It is legal (different children), but it adds no new case. | Optionally reverse which row is spread, or move one shell. |
| courses/math-kindergarten/u02-3 (practice-26 s02-P26-1, d028 s02-P28-2, d029 s02-F29) | SOFT | other | The same seven-dot, eight-square picture is repaired on days 26, 28 and 29. By day 28 the fix can come from memory. | Vary the missing cell on later copies (data rows name "third lower dot", so this is a data change for a later pass). |

Counts: 2 FIRM, 3 SOFT.
Items whose printed task or key changed: none.
Data fixes for the lead: none.
For the layer above:
- s02.md:204, s02-X26 spoken ask, reads "Ring the group with more. Ring both if they are the same." It should copy items.csv word for word: "Ring the group with more, or both groups if they have the same number."
- s02.md:205, s02-X27 wrong response, reads "...because their frame outlines have the same size." It should match wrongs.csv: "Calls six and eight equal because both frames have ten spaces."
- s02.md:94-95, goal map practice shapes. Day 28's "Fill two joined 5-frames for each group and count" and day 29's "Draw groups with a called comparison" share their exits' shapes (s02-X28 and s02-X29), against rule 4 and the section's Shape lines (u02-3.md:41, 45). Suggest "Complete one partly filled joined frame at a time" and "Repair started comparison drawings against five".
For the layers below:
- d025: the six heard children wait idle with covered slips for up to 6.75 minutes.
- d026, d028, d029: the work for the other children during the heard slot is thin.
- d026 and d027 had broken apostrophes (fixed).
- All are SOFT; see days-2.3.md.
Checked / not checked:
- Checked: the plan's fields against s02.md and days.csv; item stems, keys and wrongs against items.csv and wrongs.csv; the error register against errors.csv; materials against materials.csv; every exit, heard, practice and frame picture by object count; rule-4 Shape lines against what the days use; safety (adult-cut large paper, no food or clips).
- Not checked: the source lessons themselves; d0NN-key.html builds; other sections' pieces beyond the u02-1 record header.
The read found 2 FIRM. Fixed and re-checked:
1. u02-3.md:47: the O25 source is now the line route repaired in Connected work, which agrees with the day 25 block and d025.
2. picture-routes.md: the four panels now match s02-PR25-1 to 4 on d025, with start arrows, which agrees with the d025 and d027 references.
daycheck.py after fixes: clean

<!-- read-hashes {"section:math-kindergarten:2.3": {"courses/math-kindergarten/u02-3/blank-frames.md": "33d95c552316d0a4", "courses/math-kindergarten/u02-3/exit-25.md": "850f3dc95dc52707", "courses/math-kindergarten/u02-3/exit-26.md": "925b8b04685c3fe9", "courses/math-kindergarten/u02-3/exit-27.md": "fb026424467d50bc", "courses/math-kindergarten/u02-3/exit-28.md": "639bf69bffd2f977", "courses/math-kindergarten/u02-3/exit-29.md": "7d8faa9e600f8e97", "courses/math-kindergarten/u02-3/heard-26.md": "15370963faf43227", "courses/math-kindergarten/u02-3/heard-27.md": "7b1f699ca5f2de74", "courses/math-kindergarten/u02-3/heard-28.md": "aaa15d34f0812283", "courses/math-kindergarten/u02-3/heard-29.md": "88f4fe71a482a0ca", "courses/math-kindergarten/u02-3/opener.md": "af633b87279f6932", "courses/math-kindergarten/u02-3/picture-routes.md": "9f6976bfe1c5652e", "courses/math-kindergarten/u02-3/practice-25.md": "08d7f5b97692b8c1", "courses/math-kindergarten/u02-3/practice-26.md": "1261831ea6b304ed", "courses/math-kindergarten/u02-3/practice-27.md": "216782bf20d44a2c", "courses/math-kindergarten/u02-3/practice-28.md": "98d090a301a823bf", "courses/math-kindergarten/u02-3/practice-29.md": "2fa25c9575afd602", "courses/math-kindergarten/u02-3/practice-records.md": "6b34cf7d0b0356b4", "courses/math-kindergarten/u02-3/teacher-key.md": "ebe98301ebf2bb6b", "docs/courses/math-kindergarten/u02-3.md": "fb88d7582050894f"}} -->
