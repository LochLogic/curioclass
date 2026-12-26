STATUS: PASS
Line: section science-grade-7 1.3

I read the section plan u01-3.md in full, all eight pieces (opener, checkpoint, mat, pieces, water, sort, treatments, claim), the unit plan s01 lines for days 13 to 17, days.csv, items, wrongs, handbacks and errors rows, DEFAULTS and ENGINES. The plan agrees with days.csv and s01 on days, minutes, exits and hand-offs. Pieces carry no key on a child's page, run paper only, and their numbers check (densities 1.0, 1.2/1.5, 0.90/0.94 g/mL from the sort table). One real FIRM: field 3 printed C13, E14 and E15 in words that differ from the item register. Fixed. The two Codex section FIRMs weighed: one fixed, one rejected.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u01-3.md:21-23 | FIRM | other (data copy) | C13, E14, E15 stems and model descriptions were paraphrased, not the printed s01-P13-1, X14, X15 stems (cup card vs bracket model; no [ab] inventory) | Replaced with the exact item stems, kept keys and wrongs; E15 key now says any grouping keeping all pieces is accepted, e.g. [aa] and [bb]; "names no record" became "names no test" |
| u01-3.md:99-107 / sort.md | SOFT | other | Day 16 has no flame record; flame arrives on day 17 (treatments.md). Arguable under scope-and-sequence line 17 | none (see rejected) |
| u01-3.md section 5 | SOFT | other | Instrument fit judgments (UNIT-PLAN rule 10) not stated per instrument | none |

Counts: 1 FIRM, 2 SOFT
Items whose printed task or key changed: none (plan copies now match items.csv; no item row touched)
Data fixes for the lead:
- days.csv/items.csv day 13: daycheck FAILs "an assessment day with no unit assessment items" and "shows names s01-P13-1; an assessment day names its own end-of-unit items". Day 13 is kind Check but s01-P13-1 is check=practice and the plan owns no end items. Either change day 13 kind from Check to a kind that fits a formative checkpoint, or set items.csv s01-P13-1 check to end (plan field 3 then needs "items owned"). The lead picks; no page can fix it.
- materials.csv: "Which records conflict?" used_days 11 -> 11 14; "Claim and evidence for day 12" used_days 12 -> 12 14; "Water, singles and pair" used_days 10 11 -> 10 11 14 (day 14 displays them).
- items.csv s01-X17 stem differs from the s01 field 5 day 17 wording ("Is the claim supported, and which evidence decides?" vs "How well does the evidence support... Cite the deciding comparisons") and omits "T, its condensate and G do not burn" as one sentence; plan says "as printed in s01 field 5". Align one to the other.
For the layer above: none beyond the data items above.
For the layers below: none (see days report).
Checked / not checked:
- Checked: plan vs days.csv, s01 field 5, items, wrongs, handbacks, errors; timing totals 50 each day; safety (paper only, no heat, flame or electricity); every piece; unitplan check PASS.
- Not checked: art; classroom trial.
The read found 1 FIRM. Fixed and re-checked: 1. u01-3.md:21-23 stems aligned to items.csv word for word; unitplan.py check PASS after.
Checks after fixes: daycheck FAIL lines are the two day 13 data lines above only; dayshape triage names none of 1.3.

Codex FIRMs weighed (section):
- Fixed: E14/E15 wording vs items.csv (real; fixed above).
- Rejected: day 16 "lost" gas-test evidence. days.csv day 16 note says gas tests are replaced by supplied observations and "retain condensation and mass-volume comparisons"; flammability records are in the day 17 supplement and E17, inside the same section. Adding an unverified "extinguished a flame" report to day 16 would invent a source and change P16-2's key (data).

<!-- read-hashes {"section:science-grade-7:1.3": {"courses/science-grade-7/u01-3/checkpoint.md": "d8a05262e2d67592", "courses/science-grade-7/u01-3/claim.md": "b94e69e86b61046a", "courses/science-grade-7/u01-3/mat.md": "6456799867a33072", "courses/science-grade-7/u01-3/opener.md": "56d21d6fa82dd5b6", "courses/science-grade-7/u01-3/pieces.md": "bbdab40f75b2bc60", "courses/science-grade-7/u01-3/sort.md": "091b03fd33a1bcf9", "courses/science-grade-7/u01-3/treatments.md": "014ec2debba3f8b8", "courses/science-grade-7/u01-3/water.md": "f912c6f085b05f5b", "docs/courses/science-grade-7/u01-3.md": "a5328cff3fca7f4b"}} -->
