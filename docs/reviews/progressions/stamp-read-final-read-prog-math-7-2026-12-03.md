STATUS: PASS
Line: prog math 7
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/math.csv, the 23 grade 7 rows in full, with the grade 4 to 6 rows they assume and the grade 8 and high school rows they hand on to; the grade 7 Common Core list (7.RP, 7.NS, 7.EE, 7.G, 7.SP); `progression.py check math` (0 failures); the latest Codex read v101 and the fixes merged since.

Verdict: Every grade 7 standard has one full owner, with the lettered parts of 7.RP.A.2, 7.NS.A.1, 7.NS.A.2, 7.EE.B.4 and 7.SP.C.7 and C.8 placed, and the partial marks closed. Proportional relationships are built in tables, then equations, then graphs; rational-number operations come before expressions, equations and inequalities; geometry and probability and sampling close the year. The two skips across grade 6 (fraction addition and additive volume) are named with re-entry checks. Every assumes resolves and every hands_on is picked up.

Earlier findings: v101's eight FIRM rows. Four touch row cells and are SOFT below: "a map scale is a scale drawing" (the map is the drawing; the scale relates its lengths to ground lengths), "ages of two people are not" proportional (true only when their ages differ), and three re-entry notes that say "open with" a readiness check where the course runs one joint check at the end of the day before. The rest (the scope's single-section completion claims, the slanted prism section, the day 36 ratio direction, the unit 1 minute ledger) are course items.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/math.csv | m7-scale-drawings | SOFT | content precision | cross_subject: "a map scale is a scale drawing" | "social-studies:ss6-mena-maps (a map is a scale drawing; its scale bar gives the ratio of map length to ground length)" | frame.md:135 |
| data/progressions/math.csv | m7-proportional-tables | SOFT | content precision | "ages of two people are not" holds only when the ages differ | "ages of two people five years apart are not (5 and 10, then 10 and 15)" | none |
| data/progressions/math.csv | m7-rational-add-subtract, m7-rational-problems, m7-area-volume-composite | SOFT | handoff wording | "open with a short readiness check" where the course checks at the end of the preceding day | "give a short readiness check before the unit that uses it (the end of the preceding day is fine)" | frame.md:35 |

For the lower layers:
- docs/courses/math-grade-7/scope-and-sequence.md:5, s02.md:28 | each row's completion goes on the day its last part is taught and checked, not the unit's first section.
- docs/courses/math-grade-7/s07.md:68, :77 | S1: the z = x/2 section is a rectangle touching all six faces.
- docs/courses/math-grade-7/s03.md:72, :145 | day 36: ask for circumference over diameter (about 3.14), as the row does.
- docs/courses/math-grade-7/s01.md:26, :65, :195 to :198 | days 7 to 10 count assessment minutes as instruction; recount.

Counts: FIRM 0. SOFT 3. Lower-layer items 4.

<!-- read-hashes {"prog:math:7": {"data/progressions/math.csv#7": "978aea12c745adef"}} -->
