STATUS: PASS
Line: prog science 9
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/science.csv, the 24 grade 9 (Biology) rows in full, with the grade 6 to 8 rows they assume and the Chemistry, Physics and Environmental rows they hand on to; data/standards/ngss-pes.txt (HS-LS lines and the HS-ESS and HS-ETS lines placed in Biology); `progression.py check science` (0 failures); the latest Codex read v93 and the fixes merged since.

Verdict: Biology owns all of HS-LS1 to HS-LS4 once each, plus HS-ESS2-7, HS-ESS3-3, -4 and HS-ETS1-1, -3, -4 where Appendix K places them, in a sound order (ecosystems, energy and matter, structure and function, heredity, evolution, design with simulation). Every middle school prerequisite is named with its skip reason, the grade 8 gene-to-protein model is built on rather than repeated, and boundaries match the assessment limits (provided data only, no diversity-index formulas, no Hardy-Weinberg). Every assumes resolves and every hands_on is picked up by Chemistry, Physics or Environmental Science.

Earlier findings: v93's four FIRM rows. Three touch row wording and are SOFT below: "biodiversity or a population" where the standard wants both, "is absorbed" where the standard says an ecosystem may change and recover, and "endangered" where the clarification says threatened or endangered. The fourth (the day 122 beaver case scoring HS-ESS2-7 with no evolution in it) is a Biology unit 8 fault, listed below.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/science.csv | bio-biodiversity-math | SOFT | standard wording | "what changed biodiversity or a population" lets a task skip population sizes; pooled totals can hide a species collapse | "what changed biodiversity and the size of at least one population" | biology s05.md:79 |
| data/progressions/science.csv | bio-ecosystem-stability-change | SOFT | content wording | "a modest one ... is absorbed" reads as no change; HS-LS2-6 allows a dip and recovery | "a modest one (a seasonal flood, moderate hunting) may cause a dip, and the ecosystem returns to similar numbers and kinds" | frame.md:116 |
| data/progressions/science.csv | bio-biodiversity-simulation | SOFT | standard wording | "an endangered species" is narrower than the HS-LS4-6 clarification | "a threatened or endangered species" | none (course already uses a threatened seabird) |

For the lower layers:
- docs/courses/biology/s08.md:79, :8 | day 122: the beaver dam case shows Earth systems and life changing together, not evolution; add a lineage case (oxygenation and aerobic life, or land plants and soil) to the scored argument, as the row names.
- docs/courses/biology/s05.md:79 | separate species counts in the quadrat data, so a population change can be seen.
- docs/courses/biology/s05.md | the windstorm record shows richness falling then recovering; let the key accept "dip and recover" for a modest disturbance.

Counts: FIRM 0. SOFT 3. Lower-layer items 3.

<!-- read-hashes {"prog:science:9": {"data/progressions/science.csv#9": "7493c17559232ad3"}} -->
