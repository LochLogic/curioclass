STATUS: PASS
Line: delta unit:science-grade-6:4
RIPPLE: none

Unit 4 owns days 92 to 115, so most of the diff is its own day rows. Goals, codes and notes are unchanged on every row; the day list in s04.md still matches them word for word. Two things changed. First, retrieves values: day 92 (s6-water-cycle-energy; s6-particle-temperature), 94 (s4-earth-feature-maps; s4-weathering-erosion; s5-sphere-interactions; s5-water-distribution), 97 (s6-particle-temperature), 98 (s5-particles), 101, 106 (s4-earth-feature-maps), 105 (s6-state-change), 109 (s4-earth-feature-maps; s4-rock-layers), 113 (s6-water-cycle-energy). The plan's day 94 retrieval row (s04.md:52) covers water-feature mapping, erosion and both grade 5 rows, so it matches. The other values agree with the "Carried" and "Where it sits" lines (energy-transfer retrieved on 92, interior energy on 97, deposition and compaction on 98, melting on 105, water cycle supporting surface transport, rock and fossil matching on 109), and s4-earth-feature-maps and s4-rock-layers were checked on day 91 and repaired on 93. Second, assess = observe on days 112, 113 and 114. The kit defines observe as a record scored later. The plan already collects G on 112 and 113, collects T on 112, revises both on 114 and scores them after class, with day 115 reusing them, so it agrees. scripts/unitplan.py check science-grade-6 passes s04.md, including its observation-day rule. Verdict: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/science-grade-6/s04.md:49-53 | SOFT | completeness | The retrieval table lists only day 94. The parent now names retrieves on days 92, 97, 98, 101, 105, 106, 109 and 113 that the table does not give a prompt for (the Carried line covers them in prose). | At the next full read, consider one short retrieval row each for day 98 (s5-particles, year before) and day 92 (s6-water-cycle-energy, s6-particle-temperature); the rest are this-year or readiness-checked rows. |

Counts: 0 FIRM, 1 SOFT.
Fixed and re-checked: none
For the layer above: none

<!-- read-kind delta -->
<!-- read-hashes {"unit:science-grade-6:4": {"docs/courses/science-grade-6/s04.md": "a9252aafaf71f121"}} -->
