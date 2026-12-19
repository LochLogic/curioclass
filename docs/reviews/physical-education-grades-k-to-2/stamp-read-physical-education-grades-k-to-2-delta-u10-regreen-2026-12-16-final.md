STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:10
RIPPLE: none

The change marks the kindergarten handoffs as "planned only" and adds "retrieve, demonstrate and retry each routine before relying on it." In the marking paragraph it replaces "accuracy or form alone is partly" with "note accuracy and form separately" plus the DEFAULTS.md scale per feature, and it updates the scale note in the day 110 and 111 rows. The item rule (three catchable sends with the cues is shown) is unchanged. The per-feature scale covers partial work as shown with help, which matches DEFAULTS.md and frame.md. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s10.md:93 | SOFT | After the change, no sentence says how accuracy without the cues is marked at item level. The general scale line covers it, but only implicitly. | Optionally "accuracy or form alone is shown with help". |
| s10.md:50 | SOFT | "Accuracy meets and the step needs practice" keeps the old word "meets". | Optionally "accuracy shown". |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Check day: 3+3+4+17+2+1 = 30. Marking 3 x (5 x (24 + 6) + 30) = 9 min. The rest is 8 minutes of movement.
- "Planned only" handoffs fit the frame (kindergarten units are plans). Retrieval rows 102 and 103 still retrieve them before use.
- days.csv rows 110 and 111: days, kind, codes and the scale note match.
Fixed and re-checked: none. unitplan.py check: PASS (no edit).

<!-- read-hashes {"unit:physical-education-grades-k-to-2:10": {"docs/courses/physical-education-grades-k-to-2/s10.md": "304063c459655f5a"}} -->
<!-- read-kind delta -->
