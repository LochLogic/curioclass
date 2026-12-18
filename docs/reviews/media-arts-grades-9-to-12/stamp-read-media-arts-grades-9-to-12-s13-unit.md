STATUS: PASS
Line: unit media-arts-grades-9-to-12 13

Cold contributor read of `docs/courses/media-arts-grades-9-to-12/s13.md` (Unit 13, Systems and rules, Level 3, days 359 to 396) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, and `data/standards/ncas-performance-standards-words.txt`. As found, the plan had 1 FIRM: Field 4 line 33 stated `Given: none (days.csv holds no readiness check before this unit and no retrieval task in its days)`, contradicting `days.csv` day 360 (`retrieves: ma-g10-ideas; ma-g10-craft`) and lines 35 to 43 of `s13.md` itself. That line was fixed to `Retrieval only:` naming day 360's retrieval of `ma-g10-ideas` and `ma-g10-craft`. All other checks pass (5 owned ids, `MA:Pr5.1.IIIc` tool-use observation over days 390 to 392 and never on a check day, Molnár and Lozano-Hemmer rights and living status as of December 2026, strobe ban and school clearance, 45-minute timing, 0 `unitplan.py check` failures).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s13.md:33 | FIRM | layer-agreement | Field 4 first line said `**Given:** none (days.csv holds no readiness check before this unit and no retrieval task in its days).`, contradicting `days.csv` day 360 retrieval (`ma-g10-ideas; ma-g10-craft`) and lines 35 to 43 below it. | Replaced line 33 with `**Retrieval only:** day 360 opener (10 minutes) retrieves Level 2 `ma-g10-ideas` and `ma-g10-craft` (no separate readiness check before this unit; both rows were last used in Level 2).` |
| s13.md:119 | SOFT | error-register | Error D joins two items ("names a broad topic instead of framing a testable question or skips logging adaptive fixes") under one letter. | Split into two letters if section 13.3 needs separate repairs. |

Counts: 1 FIRM, 1 SOFT.

For the layer above: `data/plans/media-arts-grades-9-to-12/days.csv` day 368 ("Framing the question: what is the piece really asking") carries code `MA:Pr5.1.IIIc` rather than `MA:Pr5.1.IIIb`; `s13.md` faithfully mirrors `days.csv`.
For the layers below: none.

Checked:
- Agreement with frame, scope, `days.csv`, and `data/progressions/arts.csv` (days 359 to 396, kinds 9U/4F/21A/2C/2R, `ma-g11-ideas` and `ma-g11-craft`, 5 owned `.III` ids, day 360 retrieval, mid-unit check day 374, end check day 395, verbatim day list).
- Making arc: rule-based sequencing across conventional and experimental toolsets with one innovative method; 2 works (Molnár *(Des)Ordres* 1974, Lozano-Hemmer *Vectorial Elevation* 1999 to 2000, living as of December 2026) with rights lines; `storyboard`, `production-roles`, and step cards withdrawn before checks.
- Tool-use evidence (`MA:Pr5.1.IIIc`): explicitly observed over the last three production sessions (days 390, 391, 392; 10 students per session, ~90 seconds each, individual record field), never a check-day task.
- Check items, timing, and goal map: all 5 ids covered with 5 look-fors and two samples; day 374 checkpoint (24 min table walkthroughs while others self-check), day 395 screening (39/45 min, 6 teams x 4 min = 24, paper grids/dice equal device pieces, solo role path named), respond days 375 and 396 (45 min, counted once); all 34 teaching days in goal map with distinct exit and practice shapes.
- House rules and `unitplan.py check`: US spelling, no em dashes, "Curio Class" in full, never "grade 11", LF line endings, family notes under 150 words, 0 failures.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. `docs/courses/media-arts-grades-9-to-12/s13.md` line 33: replaced `**Given:** none (...)` with `**Retrieval only:** day 360 opener (10 minutes) retrieves Level 2 `ma-g10-ideas` and `ma-g10-craft` (no separate readiness check before this unit; both rows were last used in Level 2).`
unitplan.py check: 0 failures on s13.md. Result after fixes: PASS.

<!-- read-hashes {"unit:media-arts-grades-9-to-12:13": {"docs/courses/media-arts-grades-9-to-12/s13.md": "7e70a0a8bd908d5c"}} -->
