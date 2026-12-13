STATUS: PASS
RIPPLE: none

Line read: delta unit:physical-education-grades-k-to-2:19

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/physical-education-grades-k-to-2/s19.md:31 | SOFT | Field 5 still says "Day 211, one visit per child", but item 2 now moves to a whole-class closure answered in parallel. | Add "item 2 at closure (field 7)". |
| docs/courses/physical-education-grades-k-to-2/s19.md:65 | SOFT | days.csv 211 says "say why". Closure now accepts answers on blank panels or by sign. This keeps both reasons and the oral prompt, but drawing a fairness reason is a weaker channel for grade 2. | Prefer a private spoken or signed answer, with a panel as the fallback. |

## Fixed and re-checked
none needed. Re-added the day 211 minutes: 2 + 3 + 3 + 18 + 2 + 2 = 30. Each group gets 5 x 30 + 30 = 180 s. Marking takes 30 x 5 s = 150 s. Closure takes 30 + 45 + 45 = 120 s, which is the 2 minutes. Item 2 still asks for both a safety reason and a fairness reason, which matches days.csv 211, and the two are marked separately. Conduct (S3.2.9) is still watched in the moment. Safety holds: bats are down for clarification, and foam balls are preloaded.

## For the layer above
none

## For the layers below
The day 211 page needs item 2 moved to closure, the two-part prompt and the panels.

## Checked / not checked
Checked: both hunks in context (the field 5 table and intro, field 7), and days.csv rows 205, 210, 211 and 212. Parent diff is empty. Not checked: unchanged fields.

<!-- read-kind delta -->

<!-- read-hashes {"unit:physical-education-grades-k-to-2:19": {"docs/courses/physical-education-grades-k-to-2/s19.md": "561f36ed0a2ab1e2"}} -->
