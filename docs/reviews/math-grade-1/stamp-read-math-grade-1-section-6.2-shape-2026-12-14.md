STATUS: PASS
Line: section math-grade-1 6.2

Read cold: the section plan docs/courses/math-grade-1/u06-2.md in full; its ten pieces (opener, length-units, practice-spans, measure-record, exit-115, exit-116, exit-117-1, exit-117-2, key-exits, key-practice); against s06.md (in full), days.csv rows 115 to 117, the items.csv and wrongs.csv rows of s06-X115 to X117b, s06-AM-*, every s06-*115/116/117 practice row, errors.csv (stretch 6), handbacks.csv rows 114 to 118, materials.csv rows of the section, DEFAULTS.md, LESSON-DAY "The day shape", UNIT-PLAN section fields. As found the section had four FIRM: two stale copies of item data in the plan, a plan line and a piece contradicting the days on when doubles are used, and a practice-spans sheet drawn at a different unit size from every other measuring piece. All four fixed; the read passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/u06-2.md:70 | FIRM | content | Day 115 On your own names strips fourteen and fifteen units long; items s06-P115-o1/o2 and the day are 18 and 20. | "fourteen and fifteen" -> "eighteen and twenty". Done. |
| docs/courses/math-grade-1/u06-2.md:97 | FIRM | content | Day 117 Together names a ten-unit runner with counts (10, 5); items s06-T117-1/2 are 20 singles and 10 doubles on a twenty-tab runner. | "ten-unit runner ... (10, 5)" -> "twenty-unit runner ... (20, 10)". Done. |
| docs/courses/math-grade-1/u06-2.md:56 and length-units.md:7 | FIRM | other | Plan and piece say the double stock is for day 117 only; E115's stock holds a double and day 116's Together and o3 trade doubles (plan line 83-84 too). Self-contradiction. | Plan: "used for the E115 stock, day 116's trades and day 117"; length-units note: doubles come out for the day 115 exit stock, day 116 trades and day 117. Done. |
| practice-spans.md:11 | FIRM | content | Strips drawn at 36 px a unit while length-units, exit-115/116/117 use 32 px on the same 620 viewBox: "ten-tab" strips 1 and 3 were 11.25 real tabs, so day 115's bookmark row (10) and day 117's strip 3 (10 singles, 5 doubles) could not come out whole. | Redrew at 32 px: strips 320, 384, 320; started span 64 with joint at 55; open-joint tabs 32 wide. Note names each strip's use. Done. |
| key-exits.md:16-19, 25-28 | SOFT | key | X115 and X116 key lists E and D but not the plan's C wrong (5 spaced; 4 with spaces kept); wrongs.csv lacks those rows. Days carry C. | Data fix below. |
| u06-2.md:20 | SOFT | other | Plan names M-length, M-space, M-overlap, M-mixed; the item ids are s06-AM-length etc. | Name the ids beside the labels on the next plan pass. |
| measure-record.md | SOFT | other | Piece named in days.csv leans_on and materials.csv (made 115) but no day prints or uses it; the plan's "boundary drawings go to 6.3" has no record sheet. | Lead: decide made_day or drop. |
| length-units.md / days | SOFT | safety | One tab prints about 1 cm; the unit plan says "large pieces". Paper, grade 1, supervised, so not a choking FIRM. | Consider a larger print scale for all unit 6 measuring pieces together. |
| length-units.md | SOFT | other | Adult cutting load: 35 singles a child (1,050) plus 300 exit pieces before day 115. | Name a paper cutter, stacked sheets, in the opener. |

Counts: 4 FIRM, 5 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: wrongs.csv add `s06-X115,5,1+1+1+1+1,5,C,Spreads the singles with spaces.` and `s06-X116,4,1+1+1+1,4,C,Keeps the spaces and counts four.` (both letters are in the plan and in the items' samples). materials.csv "practice measurement record": made_day 115 has no use on 115; set it to the day that first prints it.
For the layer above: s06.md U3 rows 115 and 116 ask more than the items and section plan: 115 adds "Why does it measure the rectangle?"; 116 asks to "mark the valid measurement and explain what each of the other three needs", while s06-X116 asks to fix one row. Owner call: bring U3 to the items (one ask each, DEFAULTS "three asks in one stem are three items") or add items.
For the layers below: day faults are in days-6.2.md (FIRM: cup tab counts on 115 and 116, pair long piece on 115, missing E branch and over-full On your own on 116, Together over-run and an off-limit extension on 117; all fixed).
Checked / not checked:
- Checked: plan vs unit plan and days.csv (days, kinds, goals, codes, exits, minutes, rosters, hand-backs); every SVG measured in px; all M and E pictures counted (M-overlap 10 - 2 x 0.5 = 9; M-mixed 7 + 2 = 9; E116 rows span 160 px = 5 units).
- Not checked: other sections' pieces beyond u06-1 record and feedback-slip names; the blind key solve (left to the key read).
The read found 4 FIRM. Fixed and re-checked:
1. u06-2.md day 115 strips 18 and 20.
2. u06-2.md day 117 runner twenty units, counts (20, 10).
3. u06-2.md field 5 and length-units.md note: doubles from the day 115 exit on.
4. practice-spans.md redrawn at the 32 px unit; note updated.
daycheck.py after fixes: clean

<!-- read-hashes {"section:math-grade-1:6.2": {"courses/math-grade-1/u06-2/exit-115.md": "db64cb7fe462fc6b", "courses/math-grade-1/u06-2/exit-116.md": "3b852adc7f1f52e2", "courses/math-grade-1/u06-2/exit-117-1.md": "a05b5cf87d66c6f4", "courses/math-grade-1/u06-2/exit-117-2.md": "dceea6d1b720612e", "courses/math-grade-1/u06-2/key-exits.md": "e1c805da2a3486a4", "courses/math-grade-1/u06-2/key-practice.md": "13b1ffd7a356f68b", "courses/math-grade-1/u06-2/length-units.md": "bcaf53762329d428", "courses/math-grade-1/u06-2/measure-record.md": "4591c12cbfa84011", "courses/math-grade-1/u06-2/opener.md": "cc8c19d69dba1fc3", "courses/math-grade-1/u06-2/practice-spans.md": "094522c8e81cfc5f", "docs/courses/math-grade-1/u06-2.md": "f62b29afde7f1ac6"}} -->
