STATUS: PASS
Line: delta unit:career-exploration-grades-6-to-8:4
RIPPLE: none

Three lines changed in s04.md. The ten-minute readiness repair now models a fresh invented 2026 usage table (March 52 kWh, April 61 kWh, 9 kWh more) and keeps the readiness figures (May, June) back. Item 3b now asks how area covered and uncertainty limit a one-town job prediction. The accommodation line now asks for separate marks for geography and uncertainty. The parent diff is empty. The current file matches the JSON's "+" side. The arithmetic, the minutes and the key all hold.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s04.md:89 | SOFT | Item 3b now names both limits (area, uncertainty), so the student explains them rather than finds them. The item is weaker but still needs the explanation, and the key is unchanged. | Optional: keep it as is, or ask "What two limits..." without naming them. |
| s04.md:43 | SOFT | "Reserve the May and June figures for readiness" is teacher shorthand; "readiness item 1" would be clearer. | Optional wording. |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- 61 - 52 = 9 kWh. The fresh months do not reuse item 1 (80 and 100 kWh, key 20).
- Repair minutes: 3 + 3 + 4 = 10, on day 49 (the second meeting), as days.csv says ("Ten-minute readiness reteach"). The shorter paths keep it on day 50, unchanged.
- Item 3b still serves CD5.K3 ("Explain their scope and uncertainty", field 2), and the day 55 exit taught it. The key (US-wide estimate; future can differ; town needs local evidence) answers the new prompt. The accommodation line agrees with the key's "Score comparison and limits separately".
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:career-exploration-grades-6-to-8:4": {"docs/courses/career-exploration-grades-6-to-8/s04.md": "a5717428858e9f48"}} -->
<!-- read-kind delta -->
