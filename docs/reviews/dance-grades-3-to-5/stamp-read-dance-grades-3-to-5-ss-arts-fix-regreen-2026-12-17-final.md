STATUS: PASS
Line: delta ss:dance-grades-3-to-5
RIPPLE: none

days.csv rows 86, 99, 123, 132, 135 and 169 changed only in goal and note text (scope columns: no day number, unit, section, kind, skill, code or assess cell changed), and the unit 7 arc in scope-and-sequence.md now says chance set Beach Birds' lighting. The new facts (Beach Birds' chance lighting, Urban Bush Women at Brooklyn Botanic Garden in 2019, sasa through a Te Ara photograph, Water Study's film not shown, Mandinka Memories of 2007) all check out, agree with the frame, and each unit plan quotes the new rows word for word. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| scope-and-sequence.md:280 | SOFT | The unit 9 arc still says "the sasa watch (132)" while row 132 now has the class meet sasa through a reference work's photograph. Wording only. | for the lead: "the sasa work card (132)" |
| days.csv row 99 | SOFT | "learns chance set its lighting, as Cunningham often set a dance's order by chance" reads a little awkwardly; true. | none |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Scope columns of rows 86, 99, 123, 132, 135, 169 (day, unit, section, kind, skills, codes, assess, school_day) unchanged; only goal and note text changed.
- Beach Birds lighting by chance (Cunningham Trust page); UBW July 2, 2019 (BBG page); Mandinka Memories March 2, 2007 (Northrop page); Water Study content warning (numeridanse); sasa photograph (DigitalNZ, Te Ara).
- Day lists of s06, s07, s08, s09, s11 match days.csv goal and note cells exactly (script compare).
- `python -X utf8 scripts/unitplan.py check dance-grades-3-to-5`: s06, s07, s08, s09, s11 PASS; `sequence.py check` and `plan.py check`: 0 failures.
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"ss:dance-grades-3-to-5": {"data/plans/dance-grades-3-to-5/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "85deb6649f462352", "docs/courses/dance-grades-3-to-5/scope-and-sequence.md": "489b6f02f61161c4"}} -->
<!-- read-kind delta -->
