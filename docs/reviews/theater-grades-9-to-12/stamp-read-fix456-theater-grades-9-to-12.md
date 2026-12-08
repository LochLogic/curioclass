STATUS: PASS
Line: scope theater-grades-9-to-12

Contributor read of `docs/courses/theater-grades-9-to-12/scope-and-sequence.md` and `data/plans/theater-grades-9-to-12/days.csv` against the green frame after fixing the FIRM and actionable SOFT findings from `stamp-read-final-scope-theater-grades-9-to-12.md` (issue #456, #272).

Fixes applied:
- **FIRM** `days.csv:84` (day 83 goal): corrected Laterna Magika attribution and premiere to "Laterna Magika, created by the director Alfred Radok and the designer Josef Svoboda (first shown at Expo 58, Brussels, 1958; a Prague company of the National Theatre since 1959)" (verified against Wikipedia "Magician's Lantern" and expats.cz; matching frame fix goes in its own separate PR per #456).
- **SOFT** `days.csv`: updated day 84 to credit Radok and Svoboda; updated day 202 to "Paris and Moliere's Palais-Royal theater of the 1660s"; added "(or an invented reader's, marked the same)" to day 237 (and `scope-and-sequence.md:190`); added the public or invented viewpoint option marked the same on days 384, 385, 392 and 395; replaced duplicate respond codes on day 318 (`TH:Re8.1.IIb`) and day 478 (`TH:Re8.1.IIIb`); clarified day 636 minute budget ("warm-up folded into set-up; self-check done on the respond day").
- **SOFT** `scope-and-sequence.md:364`: updated Level 4 senior-path rule to "keeps its peer feedback round and at least one other session" to match unit 20's fold list.

Self-check:
- Scope and `days.csv` only edited (`frame.md` untouched in this PR).
- All 20 units, 640 days, 72 high school Theater ids, check weeks, short-path counts and Cn10 options match the green frame.

<!-- read-hashes {"ss:theater-grades-9-to-12": {"data/plans/theater-grades-9-to-12/days.csv": "5c1d08387b966c3b", "docs/courses/theater-grades-9-to-12/scope-and-sequence.md": "5809caa5a9b17591"}} -->
