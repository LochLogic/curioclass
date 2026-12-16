STATUS: PASS
Line: delta frame:health-grades-k-to-2
RIPPLE: none

The change is the switch to the DEFAULTS.md marking scale in three places in frame.md: the assessment paragraph (line 74, "The teacher marks shown, shown with help or not yet seen; shown with help covers a step seen on some tries or only after a cue"), the unit 6 row's doing record for NHES.S7.2.2 (line 248, "marked shown, shown with help or not yet seen on the steps"), and the kindergarten mid-year check row (line 269, the respond day re-rehearses each "not yet seen" step). Each sentence keeps its meaning and grammar, the scale now matches DEFAULTS.md word for word, and the gloss on the middle mark keeps the old "partly" meaning (partial or prompted). No other wording moved. The parent diff is a key artifact: the recorded parent was a physical-education header line that now resolves to nothing; no progression row content changed. The units and days below already carry the same scale (scope-and-sequence.md and days.csv use it), so nothing below needs a look. Verdict: PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| frame.md:74 | SOFT | The gloss "shown with help covers a step seen on some tries or only after a cue" sits mid-bullet after a long sentence; it reads fine but could be its own short sentence after "The teacher marks...". | none (SOFT) |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none (parent diff only drops a physical-education header line from the recorded key; data/progressions/health.csv rows unchanged in content).
For the lower layers: none.
Checked:
- DEFAULTS.md line 11 "One marking scale: shown, shown with help, not yet seen" matches all three switched sentences exactly.
- No "met, partly" or bare "not yet" left in frame.md (grep); the remaining "met" uses elsewhere in the course are "standard 3 is met" / "pressure met here", not the scale.
- Unit 6 row: doing record still scored on the steps, cough marked when seen and not required; "not yet seen" fits a not-required step without implying failure.
- Mid-year check row still agrees with days.csv day 13 (respond, "not yet seen" step on a new scenario).
- Current frame.md matches the JSON "+" lines exactly (no later fix-pass edits).
- sequence.py check health-grades-k-to-2: 0 failures; unitplan.py check health-grades-k-to-2: all PASS.
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"frame:health-grades-k-to-2": {"docs/courses/health-grades-k-to-2/frame.md": "877db8e489952e4f"}} -->
<!-- read-kind delta -->
