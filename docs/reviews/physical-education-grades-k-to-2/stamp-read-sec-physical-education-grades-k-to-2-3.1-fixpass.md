STATUS: PASS
Line: section physical-education-grades-k-to-2 3.1

Read the section plan u03-1.md in full, all eight pieces (catch, equipment, family, marks, opener, record, roll, slips), the days.csv rows 24 to 34, the items.csv rows the plan carries, and the s03 unit plan lines for exits, checks and the error register. Not read: the day pages. Part minutes in the plan add to 30 on every day, and I redid the turn arithmetic (days 24, 26, 27, 30, 31, 32/33 rotation of 180 s per group, 34). The plan agrees with the unit plan and data. Two FIRMs found, both fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/physical-education-grades-k-to-2/u03-1.md E28 (line 57) and E31a (line 69) | FIRM | key | items.csv s03-X28 says "Repeat if the receiver misses an accessible ball" and s03-X31a says "Replace a receiver error". The plan was silent, so a receiver's slip could be scored as the sender's fault and carry into item 1. | Added a sentence to each: repeat or replace the turn (E31a inside the day 31 change allowance), no sender coaching, no sender error, unresolved roll left open. |
| courses/physical-education-grades-k-to-2/u03-1/marks.md:10 | FIRM | content | Says "Trace the square"; the SVG is 158 by 112, a rectangle. | "Trace the rectangle on a nonslip surface." |
| record.md Day 32 and 33 calls | SOFT | other | The two position prompts had no scene before them in the teacher record. | Added "Give the made-up scene first: Imagine a partner with a scarf across from you." under both headings (fixed). |
| u03-1.md E24 | SOFT | other | Codex noted E24 might need a J exemption. E24 lists only A, B, G and the item sets no minimum distance, so none is needed. | None. |
| days.csv day 34 | SOFT | other | codes omit SHAPE.S3.2.7 though the goal and plan cover an equipment rule. | Layer above, see below. |

Counts: 2 FIRM, 3 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none required. Optional: add SHAPE.S3.2.7 to the day 34 codes in days.csv.
For the layer above: Days 24 and 26 goals in days.csv still say "balloon". The plan uses the latex-free soft ball throughout, which the safety column supports. Align the wording when authorized. Codex's short-period (20 to 25 minute) point concerns scope-and-sequence and s03 line 52, outside this section.
For the layers below: d028 and d031 must keep replacement of receiver errors. Codex says d031 permits skipping the home session. I did not read days; the lane rewrite must make up the conduct and closure watches before items 1, 2 and 4 are completed.
Checked / not checked:
- Checked: day minutes, plan against days.csv goals and kinds, exit calls against items.csv, error letters against s03 table, pieces for keys on a child page (none), safety and disclosure wording, no em dashes.
- Not checked: day pages, images beyond SVG shapes, outside sources again.
Codex FIRMs: 1 held (receiver error), 2 held (square). Its SOFTs on day 27 spacing and day 30 workload were left as taste; its layer-above notes were reviewed above.
The read found 2 FIRM. Fixed and re-checked: 1. E28 and E31a in u03-1.md; 2. marks.md line 10.
Checks after fixes: clean (daycheck 0 FAIL; dayshape no lines for u03-1)

<!-- read-hashes {"section:physical-education-grades-k-to-2:3.1": {"courses/physical-education-grades-k-to-2/u03-1/catch.md": "24d88ef042e20ed8", "courses/physical-education-grades-k-to-2/u03-1/equipment.md": "b0cbedb857503fd6", "courses/physical-education-grades-k-to-2/u03-1/family.md": "f785367bee39c1d9", "courses/physical-education-grades-k-to-2/u03-1/marks.md": "4ad9a5a352d5d352", "courses/physical-education-grades-k-to-2/u03-1/opener.md": "64092e5e244180ed", "courses/physical-education-grades-k-to-2/u03-1/record.md": "483c93cd075c9321", "courses/physical-education-grades-k-to-2/u03-1/roll.md": "05113b334ffbba82", "courses/physical-education-grades-k-to-2/u03-1/slips.md": "a070cb0cd4e40f02", "docs/courses/physical-education-grades-k-to-2/u03-1.md": "0b02be24e1976916"}} -->
