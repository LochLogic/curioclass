STATUS: PASS
Line: delta for prog english-language-development 7, prog english-language-development 8, frame and ss english-language-development-grades-6-to-8 (owner-approved lean change)

## data/progressions/eld.csv (3 rows changed, all other lines identical; exact string replacement, quoting and column order kept)
- g7-ma-argue
  - cross_subject: `math:m7-triangle-conditions (triangle conditions); math:m7-chance-probability (chance experiments)`
  - words: `condition; never; likely; according to the data; argues; however` (sample replaced: nothing in the row, the ELD unit 16 days or the host's chance days 139 to 143 uses "sample"; "likely" is the word ELD day 295 teaches and is in m7-chance-probability's words)
  - notes: "compare two populations from samples" -> "argue which outcome is more likely from chance experiments" (both places); Forms "condition, never and likely"; cognates "condición and condition, probabilidad and probability are cognates". The condition frame kept.
- g8-sc-argue
  - cross_subject: `science:s8-energy-transfer-argument (host investigation)`
  - words: `kinetic energy; counterclaim; claims; according to; however` (mass removed: no longer used; s8-energy-transfer-argument and science grade 8 days 47 to 74 do not use it)
  - notes: " and that gravity depends on mass" dropped (both places).
- g8-ma-explain
  - cross_subject: `math:m8-linear-equations (linear equations); math:m8-function-define (functions defined)`
  - notes: "how a function models a situation" -> "how a linear function's table and graph show a situation" (both places); also, to stay true, Forms "an explanation of solving and of what a function's table and graph show" (was "what a model shows") and the last sentence "explanations of solving and of what a function shows" (was "solving and modeling").

## Host days checked
- math.csv m7-chance-probability (7.SP.C.5, 7.SP.C.6; chance experiments, relative frequency over trials); math grade 7 days.csv: days 139 to 143 (plus check 156, respond 157). ELD unit 16 days 299 and 300 (grade 7 day 139 and 140) align.
- math.csv m8-function-define (8.F.A.1; input-output, table and graph of a function); math grade 8 days.csv: days 93 to 96 (and 103). ELD unit 22 days 413 and 414 (grade 8 days 93 and 94) align.
- science grade 8 days 99 and 100 (gravity) confirmed as the dropped lean's host; days 47 to 74 have no mass content.

## docs/courses/english-language-development-grades-6-to-8/frame.md
- Line 58: later-host list now "(units 1, 10, 11, 13, 18 and 19)" (16, 21, 22 removed).
- Handed-on row g7-ma-explain -> g8-ma-explain: "grows into slope and what a linear function's table and graph show".
- Unit 16 host: "its chance experiments (m7-chance-probability, days 139 to 143), alongside from day 139." (not-used clause removed). Title kept (already fits).
- Unit 21 host: "(s8-energy-transfer-argument), alongside to day 74." Gravity clause removed; word "kinetic energy, claims, counterclaim"; why-here "energy transfer is the row's one science lean and meets the SC Argue ids"; cognates "energía cinética and kinetic energy are cognates". Title kept.
- Unit 22 host: "(m8-function-define, days 93 to 96), alongside from day 93." Modeling not-used clause removed. Title kept.
- Cross-subject table: m7-compare-populations row -> "| m7-chance-probability (chance experiments), for g7-ma-argue | Math grade 7 unit 8 (days 139 to 157; chance experiments days 139 to 143) | 16 (days 132 to 144) | Alongside from day 139: unit 16 argues which outcome is more likely from the class's trials on days 139 and 140, as math unit 8 opens |"; m8-function-model row -> "| m8-function-define (functions defined), for g8-ma-explain | Math grade 8 unit 6 (days 93 to 115; functions defined days 93 to 96) | 22 (days 82 to 97) | Alongside from day 93: unit 22 explains what a linear function's table and graph show on days 93 and 94, as math unit 6 opens, with linear equations |"; s8-gravity-mass row deleted.
- For the lead 5: now "Three leans" (e7-text-organization, e7-evaluate-argument, e8-paragraph-structure), plus "Row changes applied in eld.csv (Lemay, 2026-12-07): ... so no lean of these three rows runs after its unit. No other row change is asked."

## scope-and-sequence.md
- Unit 16 (line 208): "Chance lean: m7-chance-probability, alongside on days 299 and 300."
- Unit 21 (lines 246-247): "One science lean: s8-energy-transfer-argument."
- Unit 22 (lines 252-253): "Function lean: m8-function-define (days 413 and 414)."

## data/plans/english-language-development-grades-6-to-8/days.csv (csv module; 4 rows changed, codes untouched)
- Day 292 note: "...unit 8's chance experiments (m7-chance-probability, days 139 to 143) alongside from day 139. Tight unit (13 days)."
- Day 379 note: "Science grade 8 unit 3 (days 47 to 74) alongside to day 74."
- Day 381 goal: "Word work: kinetic energy, claims, counterclaim; cognate energía cinética."
- Day 402 note: "...unit 6's first days on functions (m8-function-define, days 93 to 96) alongside from day 93."

## Checks
- `progression.py check`: eld 162 rows, 0 failures.
- `frame.py check`: english-language-development-grades-6-to-8 0 failures.
- `sequence.py check english-language-development-grades-6-to-8`: 0 failures.
- `gate.py --course english-language-development-grades-6-to-8`: 0 failing lines, 0 new note lines, 0 new orphans, not blocking (gates index-reports and plan-links exit non-zero but report no lines for this course).

## Other courses naming these rows
- ELD 9-12 frame (lines 203-204), scope (lines 30-31) and days 44 and 62 name g8-ma-explain and g8-sc-argue as retrieval; none depends on gravity, mass, populations or function models, so no change needed. Older review files under docs/reviews name the old leans (history; untouched).

RIPPLE: eld.csv rows changed, so the lower layers changed with them: ELD 6-8 frame, scope-and-sequence and days.csv; all re-checked (frame, sequence, gate) with 0 failures.

<!-- read-hashes {"prog:english-language-development:7": {"data/progressions/eld.csv#7": "6a935e76038ae229"}, "prog:english-language-development:8": {"data/progressions/eld.csv#8": "46d5f5dbc8feca78"}, "frame:english-language-development-grades-6-to-8": {"docs/courses/english-language-development-grades-6-to-8/frame.md": "d01391699bba4f32"}, "ss:english-language-development-grades-6-to-8": {"docs/courses/english-language-development-grades-6-to-8/scope-and-sequence.md": "8199586004d74153", "data/plans/english-language-development-grades-6-to-8/days.csv": "fb99136b3ef46e3f"}} -->
