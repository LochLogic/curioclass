STATUS: PASS
RIPPLE: yes (items.csv s06-X123 and the day 123 pieces should take up the new card requirement for processing and sales; see below)

Line read: delta unit:social-studies-grade-4:6

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/social-studies-grade-4/s06.md:162 | SOFT | Cards C and D must now show processing and sales, but the key still names only settlement (homes near grain use) and movement (wood shipped away). It does not mention the oatmeal sold to shops, so a reader may not know whether a sales link earns credit. | Proposed: add "a sales link (oatmeal to shops, boards to buyers) also counts as movement". |
| docs/courses/social-studies-grade-4/s06.md:139 | SOFT | The fresh Southeast and Southwest comparison of production and sales is added to the 17-minute "Compare and repair" part, on top of four separate account rows. That is tight but workable. | Teacher-facing, none needed. |

Substance checked:
- The days.csv row 123 goal is "Compare how resources shaped industry and trade in the other four regions" (D2.Geo.8.3-5; MA.4.T4a.4). The change strengthens the fit: the Southeast and Southwest are now compared in practice, the Midwest and West in E123, and both exit cards must show processing (industry) and sales (trade).
- The minutes are unchanged at 5+8+17+5+5 = 40.
- "Savannah cotton shipping and forced labor before the Civil War" is accurate and correctly dated.
- Codes and register (G and U) are unchanged and match the row.

## Fixed and re-checked
none (no FIRM)

## For the layer above
none

## For the layers below
- items.csv s06-X123: the key text speaks of "boards shipped away" and homes near the mill, but the held cards must now include oatmeal sold to shops and boards shipped to buyers. The item's card text and look-fors (and the u06 day 123 cards) should show both processing and sales.
- The day 123 lesson should hold the new step (after the separate rows, a fresh Southeast and Southwest comparison of production and sales, with the two links recorded separately).

## Checked / not checked
Checked: both hunks in context (lines 31, 137 to 141, 160 to 163, 192, 234); the days.csv rows 122 and 123 scope columns; s06-X123 in items.csv. Not checked: the day 123 lesson pieces. Parent diff: empty.

<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-4:6": {"docs/courses/social-studies-grade-4/s06.md": "20b7c7abad869e76"}} -->
