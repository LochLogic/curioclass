STATUS: PASS
Line: delta ss:visual-arts-grades-3-to-5
RIPPLE: yes (the day 182 text changed and unit 12 quotes it; s12 body aligned in this pass. Unit 11's check day 179 names Fiegnon, see below.)

These days.csv scope cells changed:
- Day 121: the teacher checks the community source list before day 121.
- Day 131: the Yangliuqing source may be a museum's, library's or reference work's page.
- Day 146: Hazoumè's Fiegnon, a portrait, in place of "masks". "No child wears it."
- Day 179: the year-end check names Fiegnon.
- Day 182: Moran's 1871 survey pictures and The Grand Canyon of the Yellowstone (1872).

scope-and-sequence.md matches on all of these. The CSV quoting is valid, and the frame agrees with every change. Day numbers, codes, kinds and minutes are unchanged. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| days.csv day 146 | SOFT | "Hazoume" without the accent, while the prose spells it Hazoumè (an existing style) | none |
| scope-and-sequence.md:146 | SOFT | "not ceremonial masks, and no child wears one": "one" refers back to masks, so the meaning is clear | none |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: s11.md (not my node) should be checked to confirm that its day 179 wording names Fiegnon, not "mask". A grep of s11.md found no "mask".
Checked:
- Fiegnon at the Brooklyn Museum, 2014.32.2, called a portrait by the museum.
- Moran survey claim backed by NPS (nps.gov/articles/thomas-moran.htm).
- The scope prose matches the days.csv cells.
- sequence.py, plan.py: 0 failures.
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"ss:visual-arts-grades-3-to-5": {"data/plans/visual-arts-grades-3-to-5/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "1f97e8ba83f33387", "docs/courses/visual-arts-grades-3-to-5/scope-and-sequence.md": "f16e78e7d1cc9300"}} -->
<!-- read-kind delta -->
