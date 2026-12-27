STATUS: FAIL  
Line: section statistics 1.1

I read the complete section plan, its six pieces, the unit plan, the applicable course rules and data rows, and the four days against them. The progression from choosing a denominator to explaining pooled comparisons is coherent. The section is not ready for final reading. Its principal public data set uses rural estimates as statewide estimates, and its first guided check does not establish the evidence needed for the first independent group.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/statistics/u01-1/states.md:10-26` | FIRM | content | All eight estimates and their margins match Census geographic identifiers `040C243US06` and `040C243US36`. The [2023 geography file](https://www2.census.gov/programs-surveys/acs/summary_file/2023/table-based-SF/documentation/Geos20231YR.txt) identifies these as rural California and rural New York. The [published B08134 data](https://www2.census.gov/programs-surveys/acs/summary_file/2023/table-based-SF/data/1YRData/acsdt1y2023-b08134.dat) give different statewide figures. This breaks `s01.md:143`, `frame.md:88` and the section's own line 93 requiring state aggregates. The error changes numerical answers and comparison directions. | Replace the eight cells with the statewide extract below. Use geographic identifiers `0400000US06` and `0400000US36` exactly. Update the dependent keys, models and source record listed below. Keep the same two bands, modes and privacy restrictions. |
| `docs/courses/statistics/u01-1.md:114-115` | FIRM | engine | Day 1 sends students into pairs before the individual board check. It then selects a group that confused codes and counts on boards. The only guided row, `s01-P1-2`, asks for a population and estimated size. It never asks anyone to distinguish a numeric label from a quantity. The proposed group therefore has no observable selection signal. This breaks I2 at `ENGINES.md:53` and the plan's own group instruction. | Before pairing, have everyone independently show the eligible total and classify a numeric state identifier and the worker estimate. Scan all boards, reteach excluded workers or meaningless subtraction as indicated, then have pairs name the population. Use those classification responses to select the group. Carry this order into day 1. |
| `courses/statistics/u01-1/opener.md:10-22` | SOFT | content | The opener gives the activity sequence but little of the adult explanation, error register or supply list required by `LESSON-DAY.md:32-35`. In particular, it never explains why pooling changes a comparison. | Add a short explanation of weighting by each mode's state totals, the three denominator and weighting errors with their repairs, and a consolidated list of the printed records, masks, grid paper, folders and calculators. |
| `docs/courses/statistics/u01-1.md:47` | SOFT | other | The readiness shape specifies the back of the second sheet. Day 1 puts it on the back of the first. Both preserve the fold and minute-40 release, so the actual reserve survives. | Align the day 1 print order with the plan by numbering the slip and family note sheet first and the practice, state and folded readiness sheet second. |

**Counts: 2 FIRM, 2 SOFT.**

### Data fixes for the lead

Replace the state cells with the following values. These are the statewide estimates and calculated 90% endpoints from the [Census file](https://www2.census.gov/programs-surveys/acs/summary_file/2023/table-based-SF/data/1YRData/acsdt1y2023-b08134.dat), using the [B08134 variable definitions](https://api.census.gov/data/2023/acs/acs1/groups/B08134.html) and [published margin calculation, page 14](https://www2.census.gov/programs-surveys/acs/tech_docs/accuracy/MultiyearACSAccuracyofData2023.pdf#page=14).

| State and mode | Under 10 minutes | 60 minutes or longer |
|---|---|---|
| California, drove alone | 1,061,456 (1,041,084 to 1,081,828) | 1,332,223 (1,311,937 to 1,352,509) |
| California, carpooled | 166,047 (156,754 to 175,340) | 252,297 (241,474 to 263,120) |
| New York, drove alone | 531,569 (518,800 to 544,338) | 459,940 (444,579 to 475,301) |
| New York, carpooled | 66,554 (61,476 to 71,632) | 78,937 (73,821 to 84,053) |

In `data/plans/statistics/` make the following changes. For each affected `items.csv` row, synchronize `answer`, `steps` and the successful `samples` entry. Retain the IDs and raise versions as required by `LESSON-DAY.md:320-321`.

| CSV row | Exact change |
|---|---|
| `sources.csv:3`, `s01-bulk` | In `citation` and `why`, specify statewide GEO_ID `0400000US06` and `0400000US36`, estimate and margin fields 022, 030, 032 and 040. Add the geography-file link to `note`. |
| `items.csv:58`, `s01-P1-2` | Add to the stem, “California's state code is 06. Classify the code and the estimated worker count.” Key the population as eligible California carpool workers in the two bands, estimated size 418,344. State code is categorical, worker count quantitative. |
| `items.csv:66`, `s01-P3-3` | California carpool share `418,344/2,812,023 ≈ 14.88%`. Joint base `3,949,023`. |
| `items.csv:67`, `s01-P3-4` | Truth values become true, false, true, true. Shares approximately 14.88%, 12.80%, 74.20% and 70.71%. |
| `items.csv:68`, `s01-P3-5` | Pooled carpool share `563,835/3,949,023 ≈ 14.28%`. California pulls harder, contributing 2,812,023 versus 1,137,000. |
| `items.csv:71`, `s01-P4-3` | California solo 55.66%, carpool 60.31%. New York solo 46.39%, carpool 54.26%. Carpool leads in both. Pooled long counts 1,792,163 and 331,234. |
| `items.csv:72`, `s01-P4-4` | Solo `1,792,163/3,385,188 ≈ 52.94%`. Carpool `331,234/563,835 ≈ 58.75%`. California's carpool weight falls from `418,344/563,835` to `145,491/563,835`. The hypothetical carpool rate falls to approximately 55.82%. |

The direction keyed in `s01-P4-2` remains correct. The later `s01-P9-5` comparison also retains its direction. No change to the fictional unit assessment is needed.

**For the layer above:** none. The statewide source exists and supports the required work. The corrected real example still supports a weight swap and comparison of associations. The unseen kiln exit and fictional unit assessment supply reversals.

**For the layers below:** Update `d001.md:46` to model `1,332,223/2,393,679 ≈ 55.66%`, correct the board sequence and first group selection, and address the independent day findings below.

### Checked / not checked

- Read `u01-1.md`, `family.md`, `opener.md`, `readiness.md`, `record.md`, `states.md` and `visits.md` in full. Checked the applicable unit, scope, frame, defaults, engine, lesson, section-plan and CSV requirements.
- Both requested day-shape reports completed. Zero days or plans were off their engine. The six in-memory piece checks and additional piece gates returned no failures.
- The full filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. The fallback `frame.py check statistics` returned zero failures. Printed page fit remains unverified.
- Verified all four visit counts against the [National Park Service report, Table 5](https://irma.nps.gov/DataStore/FileSource/Get/2305351?filename=NPS_2023_Visitor_Spending_Effects.pdf). The park and monument totals and the day 2 fractions agree.
- Checked the [2020 textbook catalog](https://nru.oer4pacific.org/id/eprint/177/), the current reference pages for [1.1](https://openstax.org/books/statistics/pages/1-1-definitions-of-statistics-probability-and-key-terms), [1.2](https://openstax.org/books/statistics/pages/1-2-data-sampling-and-variation-in-data-and-sampling), [1.3](https://openstax.org/books/statistics/pages/1-3-frequency-frequency-tables-and-levels-of-measurement) and [2.1](https://openstax.org/books/statistics/pages/2-1-stem-and-leaf-graphs-stemplots-line-graphs-and-bar-graphs), and the [S-ID prerequisite standard](https://www.thecorestandards.org/assets/CCSSI_Math%20Standards.pdf#page=81). The [archived textbook](https://d3bxy9euw4e147.cloudfront.net/oscms-prodcms/media/documents/Statistics-WEB.pdf) and [Progressions](https://mathematicalmusings.org/wp-content/uploads/2023/05/Progressions.pdf) retain their recorded browser-check status. I did not retry refused sources.
- Error predictions A, B and C are explicitly identified as from memory in the register. Their arithmetic was checked independently. Classroom uptake and instructional effectiveness remain untested.
- No files changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:statistics:1.1": {"courses/statistics/u01-1/family.md": "1e8dd177213f4038", "courses/statistics/u01-1/opener.md": "ef7832300fc292e6", "courses/statistics/u01-1/readiness.md": "e22d67ddaa876a83", "courses/statistics/u01-1/record.md": "9bef9f89516983d9", "courses/statistics/u01-1/states.md": "640fc31d0ba4c5a7", "courses/statistics/u01-1/visits.md": "d37f2db90340380f", "docs/courses/statistics/u01-1.md": "c56f240829f19ba4"}} -->
