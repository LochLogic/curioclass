STATUS: PASS
Line: section social-studies-grade-5 6.2 (trusted final read)

Read docs/courses/social-studies-grade-5/u06-2.md in full (days 83 to 86) against s06.md, days.csv rows 83 to 86 and the course rules. No pieces exist. Exits E83 to E86 match s06; coordinates (Fort Mandan about 47 N 101 W, Fort Clatsop about 46 N 124 W), journal dates (May 16, August 8 and 17, 1805), York enslaved by Clark and both Sacagawea origin accounts are right. As found it FAILED on one contradiction: it moved days.csv's day 85 retrieval on ss4-political-map (and s06's map-scale retrieval) to day 84. Fixed by moving the block back.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u06-2.md:17,87,96 | FIRM | contradicts days.csv | Map/scale retrieval placed on 84; days.csv and s06 put it on 85 | 7-minute retrieval block moved to 85 after Return and repair; 84 layer work 7 to 14 min; 85 route application 12 to 8, journal annotation 10 to 7 (three 45 s observations); error C row moved to 85 |
| u06-2.md:39 | SOFT | sourcing | E86's named-nation assistance detail still source to check | Data picks and verifies it |
| u06-2.md:44 | SOFT | exit | Q2b key gives direction as "generally west overall"; route first runs northwest | Accept northwest then west |

Counts: 1 FIRM, 2 SOFT.

Items whose printed task or key changed: none.
For the layer above: Owner column: Q1 and Q2 belong to 6.2.
For the layers below: teaching layers and maps, X83 to X86, retrieval scale master, contributor cards.

Checked:
- Days, goals, codes; retrieval placement; E83 to E86 keys; errors I, A, B, W, C, K, L, J.
- Sensitivity: York's enslavement plain, nations named separately, no identity scoring, no reenactment.
- Minutes: 83 to 86 each 40 after the move.
Not checked: day files.

The read found 1 FIRM. Fixed and re-checked:
1. u06-2.md days 84 and 85 and field 2: map retrieval returned to 85, minutes rebalanced.
Checks: unitplan.py PASS for u06-2.md; plan.py no lines naming the file; gate.py 0 failing findings. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-5:6.2": {"docs/courses/social-studies-grade-5/u06-2.md": "c532ae559946d26e"}} -->
