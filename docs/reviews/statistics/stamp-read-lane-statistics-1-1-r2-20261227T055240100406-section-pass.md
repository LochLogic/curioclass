STATUS: PASS  
Line: section statistics 1.1

I read `u01-1.md` in full, all six non-day pieces, the complete unit plan, the relevant course rules and ledger rows, and the four days for agreement. The section carries CUR-ST.1 through the intended sequence, reserves distinct assessment cases, and assigns separate repair slots for errors A, B and C. The published data and calculated comparisons check out. I found no section-level hard fault. The day pages need fixes before the combined package goes to final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/statistics/u01-1.md:5` | SOFT | other | The section header omits the day range and counts by kind required by `UNIT-PLAN.md:237-238`. Both are recoverable from field 6. | Add “Days 1 to 4. Three Understanding days and one Application day.” |
| `docs/courses/statistics/u01-1.md:79` | SOFT | handoff | The error register places the unequal-strip example on day 4. `ledger.csv:40` places that case on day 5, where `d005.md:50` actually uses it. The repair itself is present. | Identify day 4 as the first opportunity to detect C and day 5 as the day the teacher shows the 3/4 and 1/16 repair. |
| `courses/statistics/u01-1/opener.md:10-22` | SOFT | content | The opener gives the order of activities but little of the adult explanation, error register and supply inventory requested by `LESSON-DAY.md:32-34`. In particular, it leaves the teacher to reconstruct why the pooled percentage moves. | Add a short explanation that each mode weights the states by their contributions to that mode, the three denominator and weighting mistakes, and a list of the reusable sheets, masks, folders and calculators. |
| `docs/courses/statistics/u01-1.md:47,89,116` | SOFT | timing | The section ties the readiness opening to minute 40 even though the course also has a 45-minute path. The full lesson arithmetic is correct. The resulting short-path fault is counted on day 1 below. | Describe readiness as the final ten minutes, starting at minute 40 in a 50-minute lesson or minute 35 in a 45-minute lesson. |

Counts: 0 FIRM, 4 SOFT

Data fixes for the lead: In `materials.csv`, row `Seed tray`, replace “Keep folded until minute 40” with “Keep folded until the final ten minutes.” Preserve its day 3 return.

For the layer above: none.

For the layers below: Day 1 needs a runnable shorter path. Days 1 and 2 need credits consistent with the source ledger. Day 3 needs the full readiness grouping and a repair of its shorter path. See the days report.

Checked / not checked:

- Read `family.md`, `opener.md`, `readiness.md`, `record.md`, `states.md` and `visits.md` in full. Checked the unit's ownership of assessment parts 1a and 1b against `parts.csv` and `items.csv` rows `s01-E1` through `s01-E7`.
- Verified the eight estimates and their margins against the [2023 ACS one-year data](https://www2.census.gov/programs-surveys/acs/summary_file/2023/table-based-SF/data/1YRData/acsdt1y2023-b08134.dat), the [B08134 field definitions](https://api.census.gov/data/2023/acs/acs1/groups/B08134.html) and the [worker population definition](https://data.census.gov/table/ACSDT1Y2023.B08134?q=travel+work). All 16 endpoints agree with the [published 90% interval rule, page 14](https://www2.census.gov/programs-surveys/acs/tech_docs/accuracy/MultiyearACSAccuracyofData2023.pdf#page=14).
- Verified all four visit counts against [National Park Service Table 5](https://irma.nps.gov/DataStore/FileSource/Get/2305351?filename=NPS_2023_Visitor_Spending_Effects.pdf#page=27). The two type totals are 5,361,935 and 56,379, with 5,418,314 visits overall.
- Checked the prerequisite against [S-ID.B.5, page 81](https://www.thecorestandards.org/assets/CCSSI_Math%20Standards.pdf#page=81). The original [Progressions reference](https://mathematicalmusings.org/wp-content/uploads/2023/05/Progressions.pdf) remains a browser check as recorded in the source ledger.
- Both requested day-shape reports returned zero off-engine plans. The frame check returned zero failures. The full lesson check could not create a temporary directory in the read-only sandbox. The scoped nonprinting check returned zero failures on all six pieces.
- Error predictions A through C are marked from memory in the plan and ledger. I did not treat them as measured classroom frequencies. No outside numerical claim here rests on memory.
- No rendered-art judgment, physical print test or classroom trial.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:statistics:1.1": {"courses/statistics/u01-1/family.md": "1e8dd177213f4038", "courses/statistics/u01-1/opener.md": "ef7832300fc292e6", "courses/statistics/u01-1/readiness.md": "e22d67ddaa876a83", "courses/statistics/u01-1/record.md": "9bef9f89516983d9", "courses/statistics/u01-1/states.md": "a55d42bafdf4c977", "courses/statistics/u01-1/visits.md": "d37f2db90340380f", "docs/courses/statistics/u01-1.md": "cd3098ef7d82c397"}} -->
