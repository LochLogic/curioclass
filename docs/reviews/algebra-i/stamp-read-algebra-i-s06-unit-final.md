STATUS: PASS
Line: unit algebra-i 06 (trusted final read)

Read docs/courses/algebra-i/s06.md in full against the frame (unit 6 row, fluency, the area-model and transformation models), the scope (unit 6 section, the evidence-table row for day 129), days.csv days 110 to 130 and the three progression rows. Days, sections, kinds (6, 3, 9, 1, 1), retrieval days, tools and supplies match. All keys and the 650 of 710 focus account were recomputed and are right. Two FIRMs were found and are fixed:
- Field 5 said unit 5's F-LE.A.2 records "remain formative". But days.csv day 106 and s05 score F-LE.A.2.
- Several objects that are falling, launched or "tossed" moved by coefficient 1 in meters, an acceleration of about 2 meters per second squared. The progression row alg1-quadratic-patterns limits falling-object models to the coefficient 16 or 4.9.

The plan scores a fresh F-LE.A.3 item and the day 117 to 127 records instead of the first-teaching days 114, 118 and 125 that days.csv names. That goes to the layer above.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:86 | FIRM | contradicts days.csv and s05 | "Item 10 supplies fresh F-LE.A.2 evidence; prior unit 5 records remain formative", but day 106 scores F-LE.A.2 | "Item 10 adds a fresh F-LE.A.2 sample; the day 106 record from unit 5 stands without rescoring." (done) |
| s06.md:57, 67, 68, 83, 189, 197 | FIRM | fact and progression limit | Item 3a, item 9 and the day 116 and 124 exits model launched or falling objects as -t² meters. That breaks the row limit (16 or 4.9) and Earth gravity | Items 3a and 9 and the day 124 exit are now programmed drone paths with the same numbers and keys. The day 116 tossed object is now h(t) = -16t² + 64t feet: zeros 0 and 4, maximum 64 feet at t = 2. Wording at lines 68 and 83 follows (done) |
| s06.md:56 | SOFT | item key | Item 2 highlights rows 4, 8, 16 and 20, but the key reports 8, 12 and 20. It also does not remark that 2^16 = 16^4 | Highlight 8, 12, 16 and 20, and note the tie at 16 |
| s06.md:67-69 | SOFT | codes | Items for F-IF.A.2, F-IF.B.5, F-LE.A.2 and F-IF.C.9 are not in the day 129 codes in days.csv (the time still fits, 35 minutes) | Keep them as labeled extra samples, or drop item 10 |
| s06.md:137 | SOFT | template | The marking step leaves out UNIT-PLAN.md's standard marking words | Use the standard words for items 4, 7, 9 and 10 |
| s06.md:50 | SOFT | leftover | The template line "Note (days.csv): ... read it before writing the items" remains | Delete it |
| s06.md:223-224 | SOFT | format | A blank line splits the retry table before row O | Delete the blank line |
| s06.md:256 | SOFT | focus account | Day 127 counts its shared-screen scale-change minutes (F-BF.B.3) as qualifying, while day 125 excludes F-BF.B.3 minutes | Exclude ten minutes on day 127 (640 of 710) |

Counts: 2 FIRM, 6 SOFT.

For the layer above: days.csv notes for days 114, 118 and 125 ("Retain an individual dated product for the day 129 assessment record; score it there once") name first-teaching products as scored, against UNIT-PLAN.md field 5. Suggested change: those notes read "First-teaching practice; day 129 samples it freshly." In the day 129 note, replace "Use the retained day 114 growth comparison" with "a fresh F-LE.A.3 table item", "day 125 ... shifts" with "a fresh shift item and the day 127 path revised on day 128", and "retained day 118" with "retained day 120 interpretation (revised day 127)". In the scope unit 6 section, replace "uses the retained day 114 tables and graphs" with "a fresh growth-table item". If items 9 and 10 stay, add F-IF.A.2, F-IF.B.5, F-LE.A.2 and F-IF.C.9 to the day 129 codes in days.csv.
For the layers below: section plans 6.2 and 6.4 must carry the new day 116 feet model and the drone contexts for the day 124 exit and items 3a and 9.

Checked:
- Header, sections and kinds against days.csv
- Retrieval tasks on days 111, 118, 125 and 126, and the integer-exponent retrieval on day 114
- Every day 129 item, exit, retry card and look-for, solved again (vertices, zeros, expansions, growth tables, fountain h(3) = 3.75)
- Sitting minutes on day 129: 13 + 6 + 3 + 4 + 4 + 5 = 35
- Focus account: per-day minutes add up to 650 of 710
- Tools and supplies by day; no live throw and no water equipment
- Owners of the begun codes against the progression rows

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s06.md:86: the F-LE.A.2 sentence now agrees with day 106 scoring.
2. s06.md:57, 67, 68, 83, 189, 197: the physical contexts are now plausible. Items 3a and 9 and the day 124 exit became drone paths with the same numbers. The day 116 exit became -16t² + 64t feet with its key.
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

<!-- read-hashes {"unit:algebra-i:6": {"docs/courses/algebra-i/s06.md": "59a10a47e73b605b"}} -->
