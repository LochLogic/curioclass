STATUS: PASS
Line: section math-grade-1 6.3

Read cold: the section plan docs/courses/math-grade-1/u06-3.md in full and its ten pieces (opener, count-retrieval, long-row-stock, long-row-record, check-and-retry, exit-118, exit-119, exit-120, key-exits, key-practice). I judged them against s06.md, the days.csv rows for 118 to 120, the items, wrongs, errors, parts and materials rows, DEFAULTS.md, LESSON-DAY "The day shape" and the math lens. I recounted every exit picture from its SVG: 9 strips + 7 singles / 13 singles with the star shared gives 109; 11 strips + 6 singles gives 116; 224 = 7 x 32 gives 7 units; and the count sheet shows 18. As found, the plan contradicted the items in two Together lines, and the long-row stock had about 5 mm squares, against the days.csv safety line ("Adult cuts large pieces") and s06 field 8 ("Use large pieces"). All three FIRMs are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/u06-3.md:78 | FIRM | other | Day 118 Together: "then six more ... (101, 107, 105)". The items are s06-T118-2 "Seven more squares", 108; daycheck NOTE: the plan names 107 but no day or item uses it (107 is the N-write2 end key). | "then seven more ... (101, 108, 105)". |
| docs/courses/math-grade-1/u06-3.md:92, :43 | FIRM | other | Day 119 Together and E119b shape: "trail 107 to 112". The item the day prints, s06-T119-2, is 108 to 111. The data contradicts itself (the X119b steps text says 107 to 112). | Both plan lines now say 108 to 111; the X119b steps text is under data fixes. |
| courses/math-grade-1/u06-3/long-row-stock.md:11 | FIRM | safety | Squares were 16 of 620 units wide, about 5 mm, against days.csv safety "Adult cuts large pieces" and s06 "Use large pieces". One print per child held 13 singles, but day 118 needs 46 (28 for the tray and 18 for the count). | Redrawn at the unit-6 tab size (32, the same as length-units.md): eight rows, each a ten-strip beside eight singles. That is 8 strips and 64 singles a sheet. The teacher note gives the scale and how to cut. |
| courses/math-grade-1/u06-3/exit-119.md:13, exit-118.md:13 | SOFT | other | The printed singles are 5 to 6 units wide (about 1.5 mm), so they are hard for a six-year-old to count. A miscount reads as error G. | Widen the singles in a later draft (not FIRM, so the item pictures are unchanged). |
| docs/courses/math-grade-1/u06-3.md:54,56,57 | SOFT | other | Field 4 gives wrong-beside-right examples for G (day 118) and C and D (day 120) that the days never show (one priority letter a day). | Name these as small-group examples or drop the day. |
| courses/math-grade-1/u06-3/opener.md:14 | SOFT | content | "join the ten as one group of ten ones" was a muddled K repair. | Now: "join each ten as one whole ten-strip, never as one single". |
| courses/math-grade-1/u06-3/exit-120.md:7 | SOFT | other | The teacher note says "cut at this printout's unit size" but never names the unit. | Add: a unit is a square as tall as the strip (length-units scale). |

Counts: 3 FIRM, 4 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: items.csv s06-X119b, steps column: "Practice writes other trails (89 to 94, 107 to 112)" changes to "Practice writes other trails (89 to 94, 108 to 111)". This matches s06-T119-2, and plan line 43 already says this.
For the layer above: none
For the layers below: day faults are in days-6.3.md (7 FIRM, all fixed).
Checked / not checked:
- Checked: the plan against s06 (days, kinds, codes, exits, N items, readiness, tools, safety); every exit and practice SVG recounted; the keys and wrongs against the data; the grade 1 fit of each piece.
- Not checked: the 6.1 and 6.2 pieces beyond their use here; the base text (not reachable).
The read found 3 FIRM. Fixed and re-checked:
1. u06-3.md:78: 107 changed to 108, "six more" to "seven more".
2. u06-3.md:43 and :92: the trail changed to 108 to 111.
3. long-row-stock.md: redrawn at 32-unit squares, 8 strips and 64 singles; teacher note rewritten.
daycheck.py after fixes: clean

<!-- read-hashes {"section:math-grade-1:6.3": {"courses/math-grade-1/u06-3/check-and-retry.md": "b69dfe9d04acb6c4", "courses/math-grade-1/u06-3/count-retrieval.md": "fdfdd50c18d3feb0", "courses/math-grade-1/u06-3/exit-118.md": "78d7919cf42afce9", "courses/math-grade-1/u06-3/exit-119.md": "f69af24d3447a97a", "courses/math-grade-1/u06-3/exit-120.md": "323cd285e9715041", "courses/math-grade-1/u06-3/key-exits.md": "66af8009d83b4919", "courses/math-grade-1/u06-3/key-practice.md": "84f02b35bf832ee0", "courses/math-grade-1/u06-3/long-row-record.md": "91c0d00a060cbfac", "courses/math-grade-1/u06-3/long-row-stock.md": "b4b61be8d377a3da", "courses/math-grade-1/u06-3/opener.md": "b636d5aa9063c5d6", "docs/courses/math-grade-1/u06-3.md": "ca98d1cc0d3995e1"}} -->
