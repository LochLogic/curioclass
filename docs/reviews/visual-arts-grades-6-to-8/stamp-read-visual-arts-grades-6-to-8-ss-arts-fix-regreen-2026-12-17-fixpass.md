STATUS: PASS
Line: delta ss:visual-arts-grades-6-to-8
RIPPLE: yes (s05 and s09 Day lists quote rows whose section column changed; units 1 and 3 quote days 5 and 35, already in step; unit 9 plan must follow day 129's Rigaud-only text)

The scope columns of days.csv change on days 5 (museum collection), 35 (ivory), 56 (teacher feedback line before the day 58 revision), 99 (Minard copy source), 129 (Wiley and the Obama sensitivity line removed) and the section ids of units 5 and 9 (split 5.1 days 65 to 69, 5.2 days 70 to 82; 9.1 days 129 to 137, 9.2 days 138 to 146); scope-and-sequence.md adds the matching Sections lines, the day 56 feedback sentence, and the self-portrait as unit 9's second portrait. All agree with the frame; sequence, unitplan and plan checks pass. No FIRM.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| days.csv units 1.1, 2.1, 11.1 | SOFT | Three sections still run 16 days, over the owner's 15-day split line; only the 18-day units 5 and 9 were split | none (lead to decide; would need a natural break for units 1, 2, 11) |
| scope-and-sequence.md:89, :141 (once a week) | SOFT | Merges 69 and 70, and 137 and 138, now straddle the new section boundaries | none |
| scope-and-sequence.md:139 (9.1 summary) | SOFT | Lists the hook, one-color printing, copyright, plate, Samba; leaves out the two-color registration days 134 and 135 | none |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the lower layers: s05 and s09 (another reader's) should reflect the section split if they name sections; s09 must drop Wiley.
Checked:
- Section day counts from days.csv: 5.1 = 5, 5.2 = 13 (18); 9.1 = 9, 9.2 = 9 (18); day numbers and school days unchanged.
- Day 5 and 35 rows match s01 and s03 Day lists word for word; day 35's ivory matches s03's goggles record (carved ivory, NMAI 23/5639).
- Day 56 feedback line: one teacher, about 30 drafts, written after class, read before day 58; runs.
- Day 63, 127, 191 notes already said units 2 and 3, 6 and 7, 10 and 11; the frame now agrees.
- Day 142 self-portrait precedes the day 145 written VA:Re7.1.8a item, so the id is taught on two portraits before it is assessed.
Fixed and re-checked: none. sequence.py, unitplan.py, plan.py check: PASS.

<!-- read-hashes {"ss:visual-arts-grades-6-to-8": {"data/plans/visual-arts-grades-6-to-8/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "6824234c14ed74bb", "docs/courses/visual-arts-grades-6-to-8/scope-and-sequence.md": "1e25411ad3e15f67"}} -->
<!-- read-kind delta -->
