STATUS: PASS
Line: delta unit:career-exploration-grades-6-to-8:4
RIPPLE: none

Three lines changed in s04.md: the readiness repair now uses a new invented usage table (March 52 kWh, April 61 kWh) and keeps May and June for the check, item 3b now asks how area covered and uncertainty limit a town prediction, and the accommodation note now asks for separate marks for geography and uncertainty. The arithmetic holds, the repair fits ten minutes on the second meeting, and 3b still needs the student to explain both limits. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/career-exploration-grades-6-to-8/s04.md:89 | SOFT | 3b now names the two limits (area covered, uncertainty) in the prompt, so it cues the categories; the student must still explain each (national not town, an estimate that can differ). Weaker but not gameable. | Optional: "Give two reasons these projections cannot predict jobs in one town." with the separate marks kept in the key. |
| docs/courses/career-exploration-grades-6-to-8/s04.md:43 | SOFT | "use unit 1 headings on a new invented 2026 usage table" reads as if unit 1 had a usage table. | "a new invented 2026 usage table laid out with unit 1's headings". |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- 61 - 52 = 9 kWh, keyed correctly; repair 3 + 3 + 4 = 10 minutes on day 49 (days.csv: reteach on the next unit's second day); shorter paths keep it on day 50, the second meeting (unchanged paragraph).
- Repair figures differ from the readiness item (May 80, June 100), so the check stays unseen.
- Item 3 key still gives US scope and uncertainty separately; CD5.K3 line in field 2 asks students to explain scope and uncertainty, which 3b now asks directly. Accommodation line now matches "Score comparison and limits separately".
Fixed and re-checked: none. unitplan.py check: PASS (s04.md, unchanged).

<!-- read-hashes {"unit:career-exploration-grades-6-to-8:4": {"docs/courses/career-exploration-grades-6-to-8/s04.md": "a5717428858e9f48"}} -->
<!-- read-kind delta -->
