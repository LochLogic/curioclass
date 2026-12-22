STATUS: PASS
Line: section world-history-i 3.4

Cold-read disclosure: a file listing (`head -2`) showed this reader the first two lines (STATUS: FAIL and the Line) of the two earlier 3.4 final reports, and nothing of their findings. The lead's task note named what the later patch reworked. The Source L sensitivity report was read as assigned. The 2026-11 unit-plan final read (docs/reviews) was also seen in part, including its finding that the day 45 sitting once overran.

Read in full: docs/courses/world-history-i/u03-4.md against s03.md, the section's data rows, its pieces and days 42 to 46.

Checked: days, kinds, codes and goals; exits E42, E43, E44 and E46 against items.csv; part minutes (each day 50); hand-backs in and out; feedback before scoring for the map and the claim; A1 to A6 minutes (40) in plan, unit plan and day page; sources and rights lines; sensitivity limits.

Verdict: no open FIRM; pass. The section plan itself was not edited.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| docs/courses/world-history-i/u03-4.md, Day 46 | FIRM, in the day page | The plan promises each group a new case; the day page lacked most of them | Cases added in d046.md |
| docs/courses/world-history-i/u03-4.md, Day 45 | SOFT | The sitting fills its 40 minutes with no slack; untested | None |

RIPPLE: none

## For the lower layers
None.

## Fixed and re-checked
unitplan.py check: PASS for u03-4.md and s03.md. chk.py u03-4: 0 failures.

## For the lead
- data/plans/world-history-i/materials.csv, row "map-and-explain folder": "after day 44 it stays with the teacher, scored as A2 that evening" -> "after day 44 it stays with the teacher, scored as A2 after class on day 45". SOFT: plan, opener and days all say day 45.
- Same file, row "day 42 option sheets": "Sources A to E, H and I" -> "Sources A to E and H to L". SOFT.

<!-- read-hashes {"section:world-history-i:3.4": {"courses/world-history-i/u03-4/family.md": "e31e859ea62cefa8", "courses/world-history-i/u03-4/opener.md": "69137d96ad0b5e9b", "courses/world-history-i/u03-4/record.md": "d62e5ac01f70944a", "courses/world-history-i/u03-4/sources-42a.md": "55fb4ad455ae417c", "courses/world-history-i/u03-4/sources-42b.md": "50944328f3945265", "courses/world-history-i/u03-4/sources-42d.md": "f0b6a05f475e423a", "courses/world-history-i/u03-4/sources-44.md": "e3b58e1ca2c59708", "courses/world-history-i/u03-4/sources-45.md": "4a55c3a68f5a2fe4", "docs/courses/world-history-i/u03-4.md": "6723adc42e74502c"}} -->
