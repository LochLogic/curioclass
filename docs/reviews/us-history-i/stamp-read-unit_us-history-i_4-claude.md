STATUS: PASS
Line: delta unit:us-history-i:4
RIPPLE: none

The parent diff changes one word in the scope and sequence: unit 8's Topics line now says "child labor laws" for "child labour laws" (US spelling). No day, code, count, pointer or name moved. Node file: docs/courses/us-history-i/s04.md. Its Returns line points to unit 8 day 123 (retrieving reform ideas); the unit 8 topics still teach Progressive reform. I searched the node for every unit 8 pointer and for the respelled phrase; the node quotes neither the phrase nor anything that changed. Nothing breaks. Verdict: PASS; RIPPLE none. Separately, the node still carries the UK spelling "labour" in its own text; listed SOFT, unrelated to the parent change and not fixed here (only FIRMs may be fixed in this batch).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/us-history-i/s04.md:40, 49, 50, 97, 101, 136, 138, 147, 173, 181, 208, 257 | SOFT | US spelling | "labour" in the node's own prose (UK spelling); the parent swept its own instance to "labor". Not caused by the parent change. Line 273 sits in the generated day list and follows days.csv day 57. | "labour" to "labor" on each line when the page is next edited; fix day 57's goal in days.csv, then regenerate the day list. |

Counts: 0 FIRM, 1 SOFT.
Fixed and re-checked: none
For the layer above: none

<!-- read-kind delta -->
<!-- read-hashes {"unit:us-history-i:4": {"docs/courses/us-history-i/s04.md": "d889dd9f1400b355"}} -->
