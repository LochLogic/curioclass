STATUS: PASS
Line: delta unit:math-grade-3:7
RIPPLE: none

The Codex cleanup made two edits to docs/courses/math-grade-3/s07.md, and the parent did not change. First, line 78 (Teacher judgments) now spells "unlabelled" the US way, "unlabeled". That is correct and changes nothing else. I re-derived the figures in that passage and next to it: the MP2 example 7 x 8 = 56 is right, and the "does not" example 7 + 8 = 15 is the intended error J. The day 132 timing adds up: 4 + 12 + 12 + 8 + 10 = 46, and 46 + 5 + 4 + 5 = 60. Day 123 and 124 timing on line 74 also adds up: 40 + 5 + 7 + 3 + 5 = 60. Second, line 149 (Still to make) changed the exit rule. It used to say each exit is "one unseen question with at most two parts and measures its whole goal". It now says "Each fresh exit asks for one response. Retain other independent evidence for the full goal." I checked the new rule against every built exit item, s07-X117 to s07-X131 in data/plans/math-grade-3/items.csv. Each is a single stem asking for one completed response, such as a filled record, a marked plot or an explanation. Each also covers its day's goal-map row, so no built exit breaks the new wording and nothing below needs a look. The section plans u07-1 to u07-4 name each exit (s07-X117 to s07-X131) on its day with 5 minutes, which matches the items. s02.md line 135 already uses the same "one response" pattern. `python -X utf8 scripts/unitplan.py check math-grade-3` passes for s07.md and u07-1 to u07-4. No day page was touched. Verdict: PASS with one SOFT. The new rule is stricter than the house rule ("one question with at most two parts"). It also drops "measures its whole goal" in favor of a vague call to keep other evidence, which is a weaker exit rule. Several goal-map exit shapes in the same file still read as two asks: line 94 (day 122, "Estimate then measure"), line 96 (day 124), line 97 (day 125, "... and say why") and line 103 (day 131, "... and why"). Under AGENTS.md a weaker exit is SOFT. The built items resolve the tension, since each asks for one combined response, so no teacher or child hits a fault.

| File:line | Severity | What | Fix |
|---|---|---|---|
| docs/courses/math-grade-3/s07.md:149 | SOFT | "Each fresh exit asks for one response. Retain other independent evidence for the full goal." This drops "measures its whole goal" and does not say what the "other independent evidence" is. "One response" also reads against the two-step exit shapes on lines 94, 96, 97 and 103 (estimate then measure; say why). The built items X122, X124, X125 and X131 each ask for one combined response, so nothing breaks. | Not fixed (SOFT). Suggest: "Each fresh exit is one unseen question with at most two parts, answered as one response, and measures its whole goal." |
| docs/courses/math-grade-3/s07.md:78 | none | "unlabelled" became "unlabeled" (US spelling). | Correct as changed |

For the layer above: none.

Data fixes for the lead: none.

<!-- read-kind delta -->

<!-- read-kind delta -->
<!-- read-hashes {"unit:math-grade-3:7": {"docs/courses/math-grade-3/s07.md": "81a32f378569b694"}} -->
