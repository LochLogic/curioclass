STATUS: PASS
Line: unit visual-arts-grades-k-to-2 7

Cold contributor read of Unit 7 (`docs/courses/visual-arts-grades-k-to-2/s07.md`, "Things we use, art we make", days 101 to 114) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `ncas-performance-standards-words.txt`, `APPROACH.md`, `arts.md`, and `UNIT-PLAN.md`. The plan aligns with the layers above on day span, standards, Cn10 public/invented option marked the same, Martinez geometric plate selection (no Avanyu, no copying Pueblo designs), retrieval (`va-k-design`, `va-k-judge` on day 102; `va-g1-revise` on day 103), 40-minute arithmetic across two check days (112, 113), clay/dry safe-use coverage across every day 101 to 114, and family notes. The read found 1 FIRM fault (multi-misconception error letters A, B, C, D in Field 6) and 0 SOFT notes. The FIRM was fixed cleanly in `s07.md`, prose was tightened to stay under the 1,600-word cap, and `unitplan.py check` passed with 0 failures.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/visual-arts-grades-k-to-2/s07.md:100-103 | FIRM | errors | Field 6 bundled multiple distinct errors into each of letters A (subject sorting vs. form features), B (school-only art vs. missing time/place/reason), C (non-use sort vs. unlabeled groups vs. unlinked/flat pot), and D (unsorted reason cards vs. omitted personal reason). | Split Field 6 into nine single-misconception letters A to I, updated Field 5 wrong-answer mappings and Field 7 response groups (up to four groups from most-missed letters, others in pairs), and trimmed redundant prose in Fields 3, 7, and 10 to stay under 1,600 words. |

Counts: 1 FIRM, 0 SOFT.

For the layer above: none.
For the layers below: none.

Checked:
- Day span (101 to 114), kinds, goals, skills, codes, and day list word for word against `days.csv` via `plan_facts.py` and `unitplan.py check`.
- Field 2 compelling question, parts, limits, Cn10 option, sensitivity controls, `Carried` models, step-card withdrawal (days 110, 111 before days 112 to 113 checks), and works studied (Ming dish Met 42497/1975.99, Maria and Julian Martinez AIC 104930 verified, teacher-photographed local mural).
- Field 4 retrieval (`va-k-design`, `va-k-judge` on day 102 with 10-minute reteach; `va-g1-revise` on day 103).
- Field 5 items across check days 112 and 113, unseen works, look-fors, two-level samples, goal map, and 40-minute arithmetic for days 111, 112, 113, and 114.
- Field 6 error register, Field 7 response allocation, Field 8 verbatim frame safety rules covering all days 101 to 114, Field 9 English/Spanish family notes, and house rules (no em dashes, US spelling, "Curio Class" in full, under 1,600 words).

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. Split bundled error letters A through D in `docs/courses/visual-arts-grades-k-to-2/s07.md` Field 6 into single-misconception letters A through I, updated Field 5 wrong answers and Field 7 response groups to match, and tightened prose in Fields 3, 7, and 10 to remain under the 1,600-word cap.
unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.

<!-- read-hashes {"unit:visual-arts-grades-k-to-2:7": {"docs/courses/visual-arts-grades-k-to-2/s07.md": "437813cf08d86fa9"}} -->
