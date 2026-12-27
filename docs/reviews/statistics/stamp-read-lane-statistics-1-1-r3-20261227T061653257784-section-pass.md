STATUS: PASS  
Line: section statistics 1.1

I read the complete section plan, all six non-day pieces, the unit plan, the applicable course rules and the relevant ledger rows. The section covers CUR-ST.1, reserves appropriate independent evidence, and connects the readiness check to the later work on denominators and pooling. The published numerical records agree with their sources. The section is ready for the next read, with the day-level faults below kept separate.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/statistics/u01-1.md:5` | SOFT | other | The header omits the day range and counts by kind required by `UNIT-PLAN.md:237-238`. The information is recoverable from the day blocks. | Add “Days 1 to 4. Three Understanding days and one Application day.” |
| `courses/statistics/u01-1/opener.md:10-22` | SOFT | content | The opener explains the sequence but omits the plain-language error register and supply list specified in `LESSON-DAY.md:32-35`. Teachers must reconstruct these from individual pages. | Add a short paragraph contrasting A, B and C with their repairs. List the state and visit sheets, seed check, private folders, paper masks, grids, calculators and evidence record. |
| `docs/courses/statistics/u01-1.md:114-115` | SOFT | engine | The population exchange precedes independent practice without the reason requested by `ENGINES.md:72`. It follows an individual board check, so the exchange does not replace individual evidence. | Explain that students rehearse the eligible population immediately after showing their own classifications, before applying the distinction independently. |
| `docs/courses/statistics/u01-1.md:198` | SOFT | other | The list of work still to make includes the state and park extracts and readiness check already present in this section. | Replace the list with the remaining production work and distinguish existing pieces from any outstanding source or printing checks. |

Counts: 0 FIRM, 4 SOFT

Data fixes for the lead: none.

For the layer above:

- `docs/courses/statistics/scope-and-sequence.md:128` prescribes a three-minute opening on the 45-minute path, while `s01.md:52` requires five opening minutes for the first half of the day 3 readiness repair. Amend the shorter-period rule to preserve explicitly timed readiness repairs and handbacks, taking the reduction from other practice or partner minutes. The day 3 repair needs all five opening minutes for its two-minute intersection step and three-minute margins step.

For the layers below:

- Day 1 places the folded readiness check on a different sheet from the section's printing instruction.
- Day 3 needs to protect independent minutes when many students require the chart repair.
- Day 4 omits the section's specified worked comparison for error C.
- The days report gives the corrections and additional SOFT observations.

Checked / not checked:

- Read `family.md`, `opener.md`, `readiness.md`, `record.md`, `states.md` and `visits.md` in full. Checked the English and Spanish note, adult-student handling, privacy, materials, assessment ownership, record instructions and handbacks.
- Confirmed all eight estimates and all sixteen interval endpoints against the [2023 ACS statewide data](https://www2.census.gov/programs-surveys/acs/summary_file/2023/table-based-SF/data/1YRData/acsdt1y2023-b08134.dat), [B08134 field definitions](https://api.census.gov/data/2023/acs/acs1/groups/B08134.html), [table population](https://data.census.gov/table/ACSDT1Y2023.B08134?q=travel+work) and [ACS margin-of-error guidance](https://www2.census.gov/programs-surveys/acs/tech_docs/accuracy/MultiyearACSAccuracyofData2023.pdf#page=14).
- Confirmed all four recreation-visit counts against table 5 of the [2023 visitor spending effects report](https://irma.nps.gov/DataStore/FileSource/Get/2305351?filename=NPS_2023_Visitor_Spending_Effects.pdf). The selected national parks total 5,361,935 visits and the monuments total 56,379, giving 5,418,314 together.
- Checked the [2020 textbook catalog record](https://nru.oer4pacific.org/id/eprint/177/), [section 1.1](https://openstax.org/books/statistics/pages/1-1-definitions-of-statistics-probability-and-key-terms), [section 1.2](https://openstax.org/books/statistics/pages/1-2-data-sampling-and-variation-in-data-and-sampling), [section 1.3](https://openstax.org/books/statistics/pages/1-3-frequency-frequency-tables-and-levels-of-measurement), [section 2.1](https://openstax.org/books/statistics/pages/2-1-stem-and-leaf-graphs-stemplots-line-graphs-and-bar-graphs) and the [prerequisite standards](https://www.thecorestandards.org/assets/CCSSI_Math%20Standards.pdf#page=81). The days identify original work informed by these references.
- The [archived textbook](https://d3bxy9euw4e147.cloudfront.net/oscms-prodcms/media/documents/Statistics-WEB.pdf) and [Progressions document](https://mathematicalmusings.org/wp-content/uploads/2023/05/Progressions.pdf) remain browser checks as recorded in `sources.csv`. I did not retry the refused sources.
- The predicted errors A, B and C are marked from memory in the unit register. Their numerical examples check out independently. Classroom effectiveness and actual completion times remain untested.
- Both verbose day-shape reports passed with zero off-engine plans or days. The interleaving summary is informational.
- The filtered `lesson.py check` stopped because the read-only sandbox had no usable temporary directory. `frame.py check statistics` returned zero failures. Direct read-only lesson checks found no failures in the six pieces.
- No rendered-page or artwork review, independent blind key read, file changes or stamps.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:statistics:1.1": {"courses/statistics/u01-1/family.md": "1e8dd177213f4038", "courses/statistics/u01-1/opener.md": "ef7832300fc292e6", "courses/statistics/u01-1/readiness.md": "e22d67ddaa876a83", "courses/statistics/u01-1/record.md": "9bef9f89516983d9", "courses/statistics/u01-1/states.md": "a55d42bafdf4c977", "courses/statistics/u01-1/visits.md": "d37f2db90340380f", "docs/courses/statistics/u01-1.md": "e728449de87c9357"}} -->
