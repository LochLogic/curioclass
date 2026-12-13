STATUS: PASS
RIPPLE: yes: section u18-1 (the blank card in the day 199 snack and drink arrays, the record-only-selection note)

Line read: delta unit:physical-education-grades-k-to-2:18

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/physical-education-grades-k-to-2/s18.md:42 | SOFT | "Use the independent day 196 placements for planning evidence" is vague. It does not say whether day 196 evidence is recorded with the check or kept apart. Days.csv's day 199 prompt (pick a snack and a drink for before play, say what to drink while playing) is still fully asked on day 199, so nothing tests less. | Proposed: "Keep day 196 placements as practice evidence, apart from the check marks." |
| s18.md:42 | SOFT | "Accept water, plain milk if appropriate or another suitable drink" sits beside "Meets: points to plain water". This is consistent (the meets is a sample), but a reader may take water as the only meet. | Proposed: "Meets, for example: points to plain water." |

## Fixed and re-checked
None (no FIRM).

Checked without change:
- The snack and drink items still match days.csv day 199 (picture cards, a snack and a drink for before play, water during play) and section 2's S2.2.11 line.
- A blank card for another choice adds no answer picture and keeps the wrong-answer options (water only, E; soda, I).
- The facts are sound: food gives energy, water during play, and caffeinated soda is unsuitable for children.
- Field 8's food rules (no good/bad food, allergies respected) are untouched.
- Day 199's minutes are unchanged (3+2+3+2+18+1+1 = 30). The answers still fit 15 s a child, with closure for extra answer time.

## For the layer above
None.

## For the layers below
- u18-1 already offers blanks on days 193 and 196. Its day 199 rows (around u18-1.md:100) should show the blank "another choice" card in the row 2 and row 3 arrays and accept "another suitable drink".
- u18-1 should carry "record only the selection".
- u18-1 records "shown, shown with help, not yet seen", while s18.md:83 and days.csv use met / partly / not yet. The section should map its scale (this is an unchanged line here, noted for the section's own read).

## Checked / not checked
Checked: the hunk in context (section 5, section 7, error register E/F/G/I). Also checked against days.csv rows 191 to 200 and the Health K to 2 handoff named in section 3. Not checked: unchanged lines, the section and day files.

<!-- read-kind delta -->

<!-- read-hashes {"unit:physical-education-grades-k-to-2:18": {"docs/courses/physical-education-grades-k-to-2/s18.md": "7f0fae627491180d"}} -->
