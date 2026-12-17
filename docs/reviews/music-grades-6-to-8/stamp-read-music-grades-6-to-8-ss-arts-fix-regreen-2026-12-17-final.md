STATUS: PASS
Line: delta ss:music-grades-6-to-8
RIPPLE: yes (s01, s02, s09, s10 headers name the new sections; units 5 and 6 sections, see below)

The scope and days.csv split units 1, 2, 9 and 10 into two sections each (1.1 days 1 to 11 and 1.2 days 12 to 18; 2.1 19 to 24 and 2.2 25 to 36; 9.1 129 to 139 and 9.2 140 to 146; 10.1 147 to 152 and 10.2 153 to 164, day numbers unchanged), carry the frame's new content notes into days 72 and 83, swap day 52's audience guide source, add the program-source wording to days 137 and 139, rebuild days 134, 181 and 184 on Andrade's 1928 print of "Sambalele" (first verse cut, verses and refrain, groups as the class's arrangement, a steady clap the class adds), and mark the two "For the lead" items settled. The text matches the frame and holds; no hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| days.csv:66-83, 84-101; scope-and-sequence.md:165, 180 | SOFT (open item for the lead) | Units 5 (days 65 to 82) and 6 (days 83 to 100) are still one 18-day section each (5.1, 6.1), though they have the same shape as units 1 and 2, which were split, and unit_skeleton.py flags any section over 15 days. If they belong to the owner's "ten sections over 15 days" list, the split is missing here; if they were left on purpose, nothing to do. Not fixed: the split would change s05 and s06 headers, which are not my nodes. | Split as units 1 and 2: 5.1 days 65 to 75 (study), 5.2 days 76 to 82; 6.1 days 83 to 88, 6.2 days 89 to 100, after checking where the natural breaks fall; then fix s05 and s06 headers. |
| days.csv:84 (day 83) | SOFT | Content note "sent this day" on the day the song is first played. | Send a session ahead. |
| days.csv:73 (day 72) | SOFT | Same timing for the pipa note. | As above. |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the lower layers: s05 and s06 headers if units 5 and 6 are split.
Checked:
- Section spans read from days.csv: 1.1 11 days, 1.2 7, 2.1 6, 2.2 12, 9.1 11, 9.2 7, 10.1 6, 10.2 12; scope "Sections:" lines name the same spans; no day number, kind, code or school day changed.
- Day 134 note: Andrade 1928 print, first verse (spanking a sick child) left out, matches the given print fact; "collected in Sao Paulo state" matches IMSLP ("Collected in Laranjal (S. Paulo)").
- Days 181 and 184 claim no call and response from the print; the group split is labeled the class's arrangement; the clap is labeled class-added.
- Scope "For the lead" item 1 now quotes the frame's "a check day, the mark kept for the mid-year check" exactly; item 2 quotes the frame's school days 83 and 153 line exactly.
- CSV quoting fixed on days 83 and 134 (note fields with embedded quotes now properly quoted); plan.py parses the file.
- sequence.py check: 0 failures; unitplan.py check: all PASS; plan.py check: pass.
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"ss:music-grades-6-to-8": {"data/plans/music-grades-6-to-8/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "173cdfe9a1e7e64a", "docs/courses/music-grades-6-to-8/scope-and-sequence.md": "cf4bcd4810bc6af5"}} -->
<!-- read-kind delta -->
