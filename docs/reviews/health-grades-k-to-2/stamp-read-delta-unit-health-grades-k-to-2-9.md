STATUS: PASS
Line: delta unit:health-grades-k-to-2:9
RIPPLE: none

Read s09.md whole, its packet, and the matching days, items, section and scripts. The file on disk matches the packet's "+" side. The changes are item 4 without "an adult is nearby", the separate pushing picture on day 47, the "planned only" line, the day 48 scene in the goal map, the three mark names on day 50, the Unit 10 notice dates, and the day 50 note. Each one agrees with the section and days. The new day 48 row, "A character wants a good school day," matches scripts.md, luz.md, the plan and the materials row, and it no longer hands over the reason. Item 4 now leaves the child to name the adult, and it agrees with scripts.md, fall.md and the plan. The changes are already carried below, so nothing further needs a look.

| Where (file:line) | FIRM or SOFT | Finding | Exact fix |
|---|---|---|---|
| docs/courses/health-grades-k-to-2/s09.md:52 | SOFT | The unit uses a scooter. The section uses a skateboard and gives the reason at u09-1.md:47. | Change "scooter" to "skateboard" both times. |
| s09.md:79 | SOFT | Day 49 is split 3, 4, 5, 3, 6, 4, 3 and 2. The section uses 5, 2, 2, 8, 8 and 5. Both total 30. | Replace the split with "Use the timing in section 9.1." |
| s09.md:81 | SOFT | The mark names lack a last joining word. | "Record shown, shown with help or not yet seen on the steps." |

**Counts.** FIRM 0. SOFT 3.

**For the layer above.** None. scope-and-sequence.md and s09.md agree on days 46 to 50.

**For the lower layers.** days.csv day 46 omits HECAT.PA.HBO4, which s09.md:10 names.

**Checked.** Day 49: 3+4+5+3+6+4+3+2 = 30. Day 50: 2+8+5+5+3+2+5 = 30. Marking: 30 x 2 min = 60 min. The notice dates agree with d047.md:59, d049.md:57 and u09-1.md:115 and 147. The day 47 pushing picture agrees with d047.md:39 and u09-1.md:111, with only the adult narrating.

| Exit | Taught at | Where I looked for a copyable answer | Result |
|---|---|---|---|
| 47a, 47b | d047.md:37, 43, 45, 49 | Jo scene, page 47 (turned over), help cards (hidden) | Clear |
| 48a | d048.md:35, 37, 55 | Row 62, Luz scene, stem, safe list cards | Clear |
| 48b | d048.md:35, 43, 49 | Row 62, Luz scene, stem, key.md:29 | Clear. Repeating the scene is barred |
| 4a | d047.md:35, d046.md:31 | Row 52, ride scene, key.md:49 | Clear. Naming the missing helmet is barred |
| 4b | d047.md:37 | Row 52, fall scene, materials row | Clear now. No adult is named |

<!-- read-kind delta -->
<!-- read-hashes {"unit:health-grades-k-to-2:9": {"docs/courses/health-grades-k-to-2/s09.md": "7a36f2a1b01f38d1"}} -->
