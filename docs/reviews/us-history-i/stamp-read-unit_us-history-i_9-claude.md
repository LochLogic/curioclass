STATUS: PASS
Line: delta unit:us-history-i:9
RIPPLE: none

The parent diff changes one word in the scope and sequence: unit 8's Topics line now says "child labor laws" for "child labour laws" (US spelling). No day, code, count, pointer or name moved. Node file: docs/courses/us-history-i/s09.md. This unit leans on unit 8 in its Carried and Handoffs lines (unit 8's routines, what unit 8 leaves); none of those depends on the respelled word. I searched the node for every unit 8 pointer and for the respelled phrase; the node quotes neither the phrase nor anything that changed. Nothing breaks. Verdict: PASS; RIPPLE none. Separately, the node still carries the UK spelling "labour" in its own text; listed SOFT, unrelated to the parent change and not fixed here (only FIRMs may be fixed in this batch).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/us-history-i/s09.md:185, 189, 193 | SOFT | US spelling | "labour" in the error register (UK spelling). Not caused by the parent change. | "labour" to "labor" on each line |

Counts: 0 FIRM, 1 SOFT.
Fixed and re-checked: none
For the layer above: none

<!-- read-kind delta -->
<!-- read-hashes {"unit:us-history-i:9": {"docs/courses/us-history-i/s09.md": "97e1d11d883381d8"}} -->
