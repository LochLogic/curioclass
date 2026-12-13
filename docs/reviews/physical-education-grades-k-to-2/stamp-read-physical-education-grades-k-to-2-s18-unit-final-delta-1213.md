STATUS: PASS
RIPPLE: none

Line read: delta unit:physical-education-grades-k-to-2:18

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/physical-education-grades-k-to-2/s18.md:43 | SOFT | "Use the independent day 196 placements for planning evidence" is unclear. Day 196 is a feedback and revise day (line 16), so "independent" needs qualifying. This evidence also sits outside the day 199 check, which days.csv limits to picking a snack, a drink and the drink for during play. It does not reduce what the check tests. | Say "the day 196 exit layout (after the trade, before feedback)" or drop the sentence. |
| docs/courses/physical-education-grades-k-to-2/s18.md:42-43 | SOFT | The Meets samples (tortilla, plain water) are narrower than the accept lines (either food, milk or another suitable choice). This was already so before the change. | Mark the samples as one example of meeting. |

## Fixed and re-checked
none needed. The change adds a blank for another choice and widens what is accepted. Both items still ask for a choice for before play from picture cards, which matches days.csv 199. The "during" item is unchanged. The food sensitivity rules (never good or bad, allergies) still hold.

## For the layer above
none

## For the layers below
The day 199 page and picture cards need the blank "other choice" card.

## Checked / not checked
Checked: field 5 in context, line 16 (day 196), and days.csv rows 196 and 199. Parent diff is empty. Not checked: unchanged fields.

<!-- read-kind delta -->

<!-- read-hashes {"unit:physical-education-grades-k-to-2:18": {"docs/courses/physical-education-grades-k-to-2/s18.md": "7f0fae627491180d"}} -->
