STATUS: PASS
Line: unit media-arts-grades-9-to-12 12

Cold contributor read of `docs/courses/media-arts-grades-9-to-12/s12.md` (Unit 12, Many media, one world, Level 3, days 327 to 358) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, and `data/standards/ncas-performance-standards-words.txt`. As found, the plan had 1 FIRM: Field 4 line 34 stated `Given: none (days.csv holds no readiness check before this unit and no retrieval task in its days)`, contradicting `days.csv` day 328 (`retrieves: ma-g10-read; ma-g10-society`) and lines 36 to 44 of `s12.md` itself. That line was fixed to `Retrieval only:` naming day 328's retrieval of `ma-g10-read` and `ma-g10-society`. All other checks pass (4 owned ids, 3 works with rights lines and cultural/poverty controls, invented/public options for `MA:Cn11.1.IIIa`/`IIIb`, 45-minute timing, step cards withdrawn, 0 `unitplan.py check` failures).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s12.md:34 | FIRM | layer-agreement | Field 4 first line said `**Given:** none (days.csv holds no readiness check before this unit and no retrieval task in its days).`, contradicting `days.csv` day 328 retrieval (`ma-g10-read; ma-g10-society`) and lines 36 to 44 below it. | Replaced line 34 with `**Retrieval only:** day 328 opener (10 minutes) retrieves Level 2 `ma-g10-read` and `ma-g10-society` (no separate readiness check before this unit; both rows were last used in Level 2).` |
| s12.md:19 | SOFT | spelling | *waka tauā* carries a macron on the final `a`; standard te reo Māori spelling is *waka taua*. | Change *waka tauā* to *waka taua* on next edit. |
| s12.md:53 | SOFT | check-item | Day 339 mid-unit sitting names illustrative kinds ("e.g., data chart, silent clip, photo essay") rather than naming the three specific public domain unseen pieces (listed as still to make in Field 10). | Name the three specific public domain unseen pieces when writing section 12.1. |

Counts: 1 FIRM, 2 SOFT.

For the layer above: `data/plans/media-arts-grades-9-to-12/days.csv` day 335 note says "Practice of the two sense days just taught" (inherited from Levels 1 and 2); Unit 12 days 333 and 334 are systems and finding-examples days, so a future `days.csv` cleanup could update that phrase to "Practice of the two systems days just taught."
For the layers below: none.

Checked:
- Agreement with frame, scope, `days.csv`, and `data/progressions/arts.csv` (days 327 to 358, kinds 11U/5F/10A/4C/2R, `ma-g11-read` and `ma-g11-society`, 4 owned `.III` ids, day 328 retrieval, mid-unit check day 339, end checks days 355 to 357, verbatim day list).
- Making arc: cross-kind synthesis and route mapping; 3 works (Du Bois 1900 public domain charts, Varda *The Gleaners and I* 2000, Mita *Mana Waka* 1990) with rights lines, *Mana Waka* watched only, Varda no family-means prompts; `look-describe-interpret`, `media-ethics-check`, and step cards withdrawn before checks.
- Sensitive ground and Cn11: invented or public option marked the same on `MA:Cn11.1.IIIa`/`IIIb` in Fields 2, 5, and 9.
- Check items, timing, and goal map: all 4 ids covered with look-fors and two samples; day 339 sitting (40/45 min), day 355 gallery showing (40/45 min, paper equal to device), days 356 and 357 written checks (30+5 min), respond days 340 and 358 (45 min, counted once); all 26 teaching days in goal map with distinct exit and practice shapes.
- House rules and `unitplan.py check`: US spelling, no em dashes, "Curio Class" in full, never "grade 11", LF line endings, family notes under 150 words, 0 failures.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. `docs/courses/media-arts-grades-9-to-12/s12.md` line 34: replaced `**Given:** none (...)` with `**Retrieval only:** day 328 opener (10 minutes) retrieves Level 2 `ma-g10-read` and `ma-g10-society` (no separate readiness check before this unit; both rows were last used in Level 2).`
unitplan.py check: 0 failures on s12.md. Result after fixes: PASS.

<!-- read-hashes {"unit:media-arts-grades-9-to-12:12": {"docs/courses/media-arts-grades-9-to-12/s12.md": "cdfe71935bcb3b0d"}} -->
