STATUS: PASS
Line: section science-grade-2 1.3

I read section plan docs/courses/science-grade-2/u01-3.md in full and all 8 pieces of courses/science-grade-2/u01-3/: opener, packet-day9 and its key, picture-map-template, retry-packet-day10 and its key, repair-set-day10, and extension-card-day10. I checked them against s01.md fields 5 to 7, the days.csv rows 9 and 10, the items s01-E4 to E6 and s01-X10, X10b and X10c, and the `respond` engine.
- Day 9 is the check: 5 + 25 + 5 min, as the unit plan says.
- Day 10 follows the unit plan's allocation: 5 feedback, 15 repair, 5 anchor, 10 retry, and a 2 min exit, 37 min in all. The repair is 4 groups x 3 min + 3 min of moves = 15 min, while the others work from picture directions or the extension. On your own is 10 min (floor 10), and the exit is a pointing move every child shows, scanned table by table (6 x 15 s = 90 s).
- The retry packet and its key match items.csv.

I found two FIRMs, both fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/science-grade-2/u01-3.md:68 | FIRM | timing | The day 10 5 min Groups part held "Hear six ... in three minutes" (6 x 30 s = 3 min). That left 2 min to return three records to 30 children, read feedback, give the fingers signal, check 30 signals against the record, and regroup. It cannot run in its minutes with one adult. | Fixed: deleted "Hear six optional next steps in three minutes." |
| courses/science-grade-2/u01-3/repair-set-day10.md:9 | FIRM | content | The group A with F repair needs a second record that adds a detail (s01.md register F; day 10 says "Add a log showing a pond by the shed"), but page 1 drew only two pages, an opinion and a map. The F repair could not run. | Fixed: page 1 now has three pages. The map has a lake and a shed but no pond, and a picture log of the same place shows a pond by the shed. The child finds the pond only the log shows. |
| docs/courses/science-grade-2/u01-3.md:70 | SOFT | engine | The whole-class consensus drawing is named `Groups: anchor explanation`. | Use `Share: anchor explanation` when the respond engine allows a Share. |
| courses/science-grade-2/u01-3/retry-packet-day10.md:18 | SOFT | other | The unit plan's "alternative caption gives only a favorite color" became "My favorite pond has ducks". This is still opinion-only, and the key accepts liquid or unmarked. | None needed. |

Counts: 2 FIRM, 2 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: none
For the layers below: d010 carried the same 5 min hear-six fault (fixed; see the days report).
Checked / not checked:
- Checked: the plan in full, every piece, both keys against items.csv and the unit plan look-fors, the respond engine order and floors, the group arithmetic, and the letter groups against the unit plan (A with F, B with D and G, C, E).
- Not checked: print layout.
The read found 2 FIRM. Fixed and re-checked:
1. u01-3.md:68: removed hearing six from the 5 min return part.
2. repair-set-day10.md page 1: added the log page that the F repair needs.
Checks after fixes: clean.

<!-- read-hashes {"section:science-grade-2:1.3": {"courses/science-grade-2/u01-3/extension-card-day10.md": "c8baadac594ebd20", "courses/science-grade-2/u01-3/key-packet-day9.md": "7176a2671261474b", "courses/science-grade-2/u01-3/key-retry-packet-day10.md": "9f9a975cbf0edf04", "courses/science-grade-2/u01-3/opener.md": "e44a1068e39da68d", "courses/science-grade-2/u01-3/packet-day9.md": "73dcd3884c20ccb7", "courses/science-grade-2/u01-3/picture-map-template.md": "50860d57a2ff023c", "courses/science-grade-2/u01-3/repair-set-day10.md": "d6f5a049bc1860d1", "courses/science-grade-2/u01-3/retry-packet-day10.md": "5fa3a6d46aa9e561", "docs/courses/science-grade-2/u01-3.md": "dc650476362fbc04"}} -->
