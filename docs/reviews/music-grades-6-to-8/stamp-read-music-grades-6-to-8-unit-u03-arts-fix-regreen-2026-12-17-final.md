STATUS: PASS
Line: delta unit:music-grades-6-to-8:3
RIPPLE: none

The unit plan did not change (diff empty); only the layer above did (days.csv section splits and notes in units 1, 2, 4, 5, 6, 9, 10, 11, 12, and scope-and-sequence lines on Sambalele, the section splits, unit 12 and the For the lead notes). Unit 3 (days 39 to 50, section 3.1) is not named in any changed line. Its references to the layers above that the change could touch, unit 1's symbols retrieved on day 42 and unit 4's day 52 retrieval of its score, match the unchanged retrieval line ("unit 1's symbols (mu-g6-read) on days 24 and 42, unit 3's score (mu-g6-document) on day 52"). Unit 1's new section split (1.1 days 1 to 11, 1.2 days 12 to 18) does not touch any section id unit 3 cites (unit 3 cites only 3.1). No FIRM, no edit.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| none | | | |

Counts: 0 FIRM, 0 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Parsed the parent_diff (same for all three nodes): days.csv changes are the section splits of units 1, 2, 9 and 10 (days 12 to 18 to 1.2, 25 to 36 to 2.2, 140 to 146 to 9.2, 153 to 164 to 10.2) and note edits on days 53, 72, 83, 134 to 136, 169, 181, 184; no changed row has stretch 3.
- Scope changes: the retrieval line ("Sambalele" as a Sao Paulo children's circle song from day 134), section lines for units 1, 2, 9, 10, unit 12's summary (Mario de Andrade's 1928 print, a steady-beat clap the class adds, day 181), and the For the lead items 1 and 3 (showing days settled; shorter-path check sessions on school days 83 and 153). Unit 3's own scope section is unchanged.
- Grepped s03.md for every changed day number, section id, samba/Bahia, week 17/31, shorter path and check-session wording: the only hits are day 42 (unit 1 symbol retrieval, matches scope) and 'Unit 1 symbols', no section id from units 1 or 2.
- unitplan.py check music-grades-6-to-8: PASS for s03.md (read only, no edit).
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:music-grades-6-to-8:3": {"docs/courses/music-grades-6-to-8/s03.md": "6a2b50e0d3065229"}} -->
<!-- read-kind delta -->
