STATUS: PASS
Line: delta unit:music-grades-6-to-8:8
RIPPLE: none

The unit plan did not change (diff empty); only the layer above did (days.csv section splits and notes in units 1, 2, 4, 5, 6, 9, 10, 11, 12, and scope-and-sequence lines on Sambalele, the section splits, unit 12 and the For the lead notes). Unit 8 (days 115 to 126, section 8.1) is not named in any changed line. Three spots touch changed layers and all agree: its Limits line puts 'practice true to a culture' in unit 12, which the changed retrieval line and unit 12 summary still hold (Sambalele performed with practice true to its culture, day 181); its 'class criteria chart returns in Unit 12 (day 183)' matches the unchanged 'student's own criteria (180, 183)'; and its day 125 concert in week 31 is a unit check day, consistent with the frame's week-31 shorter-path session on school day 153 and 'weeks 17 and 31 hold no core check' (a unit check, not a course-level check). No FIRM, no edit.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| none | | | |

Counts: 0 FIRM, 0 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Parsed the parent_diff (same for all three nodes): days.csv changes are the section splits of units 1, 2, 9 and 10 (days 12 to 18 to 1.2, 25 to 36 to 2.2, 140 to 146 to 9.2, 153 to 164 to 10.2) and note edits on days 53, 72, 83, 134 to 136, 169, 181, 184; no changed row has stretch 8.
- Scope changes: the retrieval line ("Sambalele" as a Sao Paulo children's circle song from day 134), section lines for units 1, 2, 9, 10, unit 12's summary (Mario de Andrade's 1928 print, a steady-beat clap the class adds, day 181), and the For the lead items 1 and 3 (showing days settled; shorter-path check sessions on school days 83 and 153). Unit 8's own scope section is unchanged.
- Grepped s08.md for every changed day number, section id, samba/Bahia, week 17/31, shorter path and check-session wording: Limits line (unit 12, practice true to a culture), Comes back line (unit 12 day 183, year-end check day 127), day 125 concert in week 31; all consistent.
- unitplan.py check music-grades-6-to-8: PASS for s08.md (read only, no edit).
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:music-grades-6-to-8:8": {"docs/courses/music-grades-6-to-8/s08.md": "aaaa6d2294ad6013"}} -->
<!-- read-kind delta -->
