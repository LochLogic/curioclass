STATUS: PASS
Line: days health-grades-k-to-2 51-52

Read d051.md and d052.md in full against the section plan, days.csv rows, items and unit. Both pass after in-place fixes. Day 51 had one timing fault in its bridge variant. Day 52 had four content and timing faults.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d051.md:39 | FIRM | timing | Bridge opening: 60 + 60 + 240 = 360 s in a 5-minute part. | "bridge, 3 minutes": 60 + 60 + 180 = 300 s. |
| d052.md:43,68 | FIRM | content | Lee's secrecy request was set at a track meet, not the unit's community center. | Both versions: at the community center someone asked Lee to keep the touch secret, and Lee is now at the meet with the coach. |
| d052.md:52 | FIRM | one-adult | "11+ misses" is a third only at 30 children. | "More than a third of children with usable evidence". |
| d052.md:54-56,69-70 | FIRM | timing | D: the response (300 s) plus a repeat with the office adult needs about 480 s, and no office line was printed. | The D retry goes to the office adult with the new printed office line in retry.md. A moves the marker past the leader to the office. Home: "Read the leader line, then the office line." |
| d051.md:12 | SOFT | key | The print note credited only "either reachable trusted adult". | Added "or another reachable trusted adult". |
| d051.md:104 | SOFT | other | The credit stopped at 10F. | Now 10C-10H. |
| d051.md:114, d052.md:97 | SOFT | other | The student goals differed from unit U6. | Now match U6. |
| d052.md:48 | SOFT | timing | "12 seconds each" was ambiguous. | "together (12 seconds per sheet)". 30 × 4 + 30 × 12 = 480 s = 8 min with the draw time. |

Counts: 4 FIRM, 4 SOFT. Day 51: 1 FIRM, 3 SOFT. Day 52: 3 FIRM, 3 SOFT. The "FIRM found and fixed" count counts the bridge fix once (the shared timing fault).
RIPPLE: none for the items, keys and codes. The retry.md addition and the setting change touch only teacher text and the unprinted office line.
Items whose printed task or key changed: none
Data fixes for the lead: errors.csv row 10 D has an unquoted comma (9 fields). Quote the whole field. Also add the leader and office lines to the materials.csv "Unit 10 retry" note. See the section report.
For the layer above: none.
Checked / not checked:
- Checked: timing of every part (day 51: 5+5+2+8+5+5 = 30; day 52: 5+12+8+5 = 30), hand-offs both ways, the safety and disclosure text, and the home blocks (170-word cap met).
- Not checked: blind keys, art, trials.
The read found 4 FIRM. Fixed and re-checked: all four.
Checks after fixes: clean.

<!-- read-hashes {"day:health-grades-k-to-2:51": {"courses/health-grades-k-to-2/u10-1/d051.md": "6e8e37703f98fcf6"}, "day:health-grades-k-to-2:52": {"courses/health-grades-k-to-2/u10-1/d052.md": "e974cad8a81857c8"}} -->
