STATUS: PASS
Line: section statistics 1.2

I read the section plan in full, all ten non-day pieces, the unit plan, the relevant course rules and ledger rows, and the five receiving lessons. The section establishes a coherent progression from individual observations to comparisons of distributions. The checked calculations, plotted values and assessment reservations support CUR-ST.2. Two small issues remain in the section materials. Neither prevents the section from proceeding to final read. The day files have separate findings below.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/statistics/u01-2.md:174`, `audit.md:14` | SOFT | content | The planned response to students dropping repeated observations cannot be demonstrated on row A. Its eight source values are all distinct. The count check itself remains usable. | Change the response to “If many lose an observation, match each typed entry to one source entry, then reorder and recount all eight.” Carry that wording into `d008.md:42`. |
| `materials.csv:20,24`, `u01-2.md:90` | SOFT | other | Root strip and Fold-back checks are registered per student, while the day pages introduce them as retained room references. The room display works, but the supply record overstates the copies required and leaves their initial production unclear. | Register one room master of each. Name its initial preparation on days 6 and 9 and its retention for later days. Preserve the existing accessible-copy option. |

Counts: 0 FIRM, 2 SOFT

**Data fixes for the lead:** In `data/plans/statistics/materials.csv`, change `per` from `student` to `room` for `Root strip` and `Fold-back checks`. In each `note`, specify a reusable display master and accessible copies as needed. Retain the current made and used days.

**For the layer above:**

- `scope-and-sequence.md:128` prescribes a three-minute opening on the 45-minute path. This conflicts with the five-minute repairs in `handbacks.csv:12-13,16-17` and the ten-minute retrieval sequences in `s01.md:54-59`. Add an exception for protected retrieval and repair minutes. For days 5-9, retain the opening and remove the five-minute Partners part. Each resulting lesson is exactly 45 minutes.
- `scripts/plan.py:847-849,892-893` checks mathematics codes against the Common Core file alone. The supplementary course check consequently rejects CUR-ST.2 even though `data/standards/curio-math-electives.txt:23` explicitly defines it. Include the elective standards in the applicable code lookup. Keep the curriculum codes unchanged.

**For the layers below:** Repair the missing day 5 bin-width question record and the day 9 change of data between the strip and its promised quartile check. See the days report.

**Checked / not checked:**

- Read `u01-2.md`, `audit.md`, `feedback.md`, `opener.md`, `parks.md`, `pins.md`, `roots.md`, `seasons.md`, `station.md`, `strip.md` and `varnish.md` in full. Checked the relevant earlier-section evidence record and state tables.
- Checked the unit assessment ownership against `s01.md:68,76-78,87` and `items.csv:28-34`. The seven reserved parts cover individual displays, grouped displays, calculation, modified boxes, comparison and justified choice. Their packing data do not appear as worked cases in this section.
- Independently counted the 63 park dots and checked the stemplot and interval frequencies against [National Park Service, 2023 visitor spending effects, Table 5](https://irma.nps.gov/DataStore/FileSource/Get/2305351?filename=NPS_2023_Visitor_Spending_Effects.pdf#page=27). The rounded observations agree.
- Recomputed the station frequency totals and seasonal SVG data. The year contains 365 observations, sum 23,698 and sum of squares 1,624,288. Winter contains 90 observations with IQR 12°F. Summer contains 92 with IQR 9°F. Both seasonal flag decisions agree with the plots.
- Verified the [NOAA daily file format](https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt). The [original station file](https://www.ncei.noaa.gov/pub/data/ghcn/daily/all/USW00094728.dly) was inaccessible through the web tool. Browser check remains for the individual dated readings and quality flags.
- Verified the relevant [Census field definitions](https://api.census.gov/data/2023/acs/acs1/groups/B08134.html), [2023 state estimates and margins](https://www2.census.gov/programs-surveys/acs/summary_file/2023/table-based-SF/data/1YRData/acsdt1y2023-b08134.dat) and [90% interval calculation](https://www2.census.gov/programs-surveys/acs/tech_docs/accuracy/MultiyearACSAccuracyofData2023.pdf#page=14). The copied estimates and endpoints agree.
- The [2020 textbook catalog](https://nru.oer4pacific.org/id/eprint/177/) confirms the edition and attribution license. The archived textbook itself remains a browser check as recorded in `sources.csv:12`. I did not independently verify its complete adaptation history.
- Both verbose dayshape reports returned zero engine mismatches. `frame.py check statistics` returned zero failures.
- The initial lesson check could not obtain a writable temporary directory. Its non-rendering rerun completed with zero failures on all ten section pieces and all five days. The repository-wide command exited 1 on findings outside the requested path filter. Printed pagination and slip fit remain unchecked.
- Error predictions are marked from memory in the plan. The arithmetic and data comparisons above were independently calculated. No external facts in this verdict rely solely on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:statistics:1.2": {"courses/statistics/u01-2/audit.md": "d5ac643f3d696ad7", "courses/statistics/u01-2/feedback.md": "822c5d09f43c9a3f", "courses/statistics/u01-2/opener.md": "65c316fea71c779a", "courses/statistics/u01-2/parks.md": "ef9f1e4660505ffb", "courses/statistics/u01-2/pins.md": "a8f348e45cbca434", "courses/statistics/u01-2/roots.md": "8723507d8246c14d", "courses/statistics/u01-2/seasons.md": "959730df997f6866", "courses/statistics/u01-2/station.md": "c716f01e0bf2cc2d", "courses/statistics/u01-2/strip.md": "8af55dc7a2247e76", "courses/statistics/u01-2/varnish.md": "ae1bed3490c95df9", "docs/courses/statistics/u01-2.md": "5424e886a99ba640"}} -->
