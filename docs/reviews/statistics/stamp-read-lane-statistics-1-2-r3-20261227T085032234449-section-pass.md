STATUS: PASS  
Line: section statistics 1.2

I read `docs/courses/statistics/u01-2.md` in full, all ten accompanying pieces, the complete unit plan, the relevant course rules and ledger rows, and the five receiving lesson pages. The section covers CUR-ST.2, preserves the distinction between practice and assessment, and gives the expected errors separate repair slots. The supplied numerical summaries and plotted observations agree with their records. I found no section-level FIRM. The section is ready for the final read, subject to the separate day finding below.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u01-2.md:5,201,209` | SOFT | content | The language task and sentence frame are present, but the section never states its language goal beside the content goal as `scope-and-sequence.md:34` requests. | Add “I can compare two distributions in writing, naming the groups, units, shape, center, spread and unusual values.” Keep the existing frame and day 9 look-fors. |
| `u01-2.md:75–78` | SOFT | handoff | The D, F and G examples are labeled for days 5, 6 and 7 respectively. The actual numerical examples first appear in the following day's repair. The errors themselves are taught, and the repairs have their promised slots. | Distinguish the day the error is introduced from the day its numerical repair example is used. Label the examples D on day 6, F on day 7 and G on day 8, retaining the original introduction days. |
| `u01-2.md:174`, `audit.md:14` | SOFT | engine | The day 8 board contingency targets students dropping repeats, but neither version of row A contains a repeated observation. A missed entry is possible, while this particular diagnosis is unsupported. | Change the contingency to “If many report seven, match each source entry to one typed entry. Replace the incorrect value and recount all eight.” Carry the same wording into `d008.md:42`. |
| `opener.md:10–20` | SOFT | content | The opener explains the sequence and access arrangements but omits the concise error register and supply list expected by `LESSON-DAY.md:32–33`. Teachers must reconstruct both from the individual days. | Add four short D–G diagnostic cues and a consolidated list of the paper records, blank grids, calculators, display, folders and pair devices, including the paper substitutes. |
| `u01-2.md:193–195`, `feedback.md:10–22` | SOFT | content | The feedback master includes later days' questions and answers. Folding the answer column protects the current attempt, but displaying the whole master also exposes future retrieval prompts. | Display only the current day's row, with its answer covered until the attempt. Keep the remaining rows in the teacher's folder. |

Counts: 0 FIRM, 5 SOFT

Data fixes for the lead: none.

For the layer above: none. The unit plan's retrieval allocations, assessment ownership, model withdrawal and D–G response routes can be carried out without changing the higher layer.

For the layers below: Day 7 uses its completed teaching example for the required board check. See the days report. The smaller day-level concerns are listed there too.

Checked / not checked:

- Read all eleven section-plan fields and every file other than the five day files in `courses/statistics/u01-2/`. Checked the relevant rows of `days.csv`, `items.csv`, `wrongs.csv`, `parts.csv`, `errors.csv`, `handbacks.csv`, `materials.csv`, `hard-to-see.csv`, `ledger.csv`, `sources.csv` and `source-map.csv`.
- Checked the seven owned assessment components, 2a.1 through 2c.2, against `s01.md:68,76–78,87`. The three displays, complete summary, modified plot, contextual comparison and justified summary choices have teaching opportunities in the section.
- Recounted the dots and checked the scale coordinates in the park, seasonal and varnish figures. The park distribution has 63 observations, median 7 and range 133 in the stated units. Its histogram heights agree with its leaves and dots. The 63 rounded observations match the recreation counts in [National Park Service, 2023 Visitor Spending Effects, Table 5](https://irma.nps.gov/DataStore/FileSource/Get/2305351?filename=NPS_2023_Visitor_Spending_Effects.pdf).
- Recomputed the station frequency totals, ordered ranks and population deviation. The 365 observations give sum 23,698, sum of squares 1,624,288, quartiles 52.5 and 78.5, median 64 and population deviation approximately 15.32°F. The seasonal plots contain 90 and 92 observations and produce the printed summaries.
- Confirmed the temperature field definition in the [NOAA daily file documentation](https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt). The monthly averages in the [2023 NOAA annual summary for station 94728](https://www.ncei.noaa.gov/pub/access/cebrequests/2023lcdannual/01202313NYC.pdf#page=2) support the calculated annual and seasonal means. **Browser check remains** for an independent observation-by-observation comparison with the [raw daily station file](https://www.ncei.noaa.gov/pub/data/ghcn/daily/all/USW00094728.dly), which the web tool could not open.
- Checked the state estimates, margins, endpoints and exclusions against the [2023 Census B08134 variable definitions](https://api.census.gov/data/2023/acs/acs1/groups/B08134.html), [one-year statewide data](https://www2.census.gov/programs-surveys/acs/summary_file/2023/table-based-SF/data/1YRData/acsdt1y2023-b08134.dat) and [confidence-interval guidance, page 14](https://www2.census.gov/programs-surveys/acs/tech_docs/accuracy/MultiyearACSAccuracyofData2023.pdf#page=14).
- Checked the mapped textbook sections and daily credit wording against the unit plan and source ledger. The [2020 catalog record](https://nru.oer4pacific.org/id/eprint/177/) corroborates the edition and attribution license. The [archived textbook](https://d3bxy9euw4e147.cloudfront.net/oscms-prodcms/media/documents/Statistics-WEB.pdf) remains a browser check as recorded in `sources.csv:12`. I did not independently verify its full contents.
- Both requested day-shape reports found zero plans off their engine. `frame.py check statistics` reported zero failures. The scoped lesson check without print rendering reported zero failures for all ten pieces.
- No outside factual finding rests on memory. The anticipated student errors are the plan's stated predictions from memory. Classroom pacing is a desk estimate, with no taught trial.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:statistics:1.2": {"courses/statistics/u01-2/audit.md": "d5ac643f3d696ad7", "courses/statistics/u01-2/feedback.md": "822c5d09f43c9a3f", "courses/statistics/u01-2/opener.md": "65c316fea71c779a", "courses/statistics/u01-2/parks.md": "ef9f1e4660505ffb", "courses/statistics/u01-2/pins.md": "a8f348e45cbca434", "courses/statistics/u01-2/roots.md": "8723507d8246c14d", "courses/statistics/u01-2/seasons.md": "959730df997f6866", "courses/statistics/u01-2/station.md": "c716f01e0bf2cc2d", "courses/statistics/u01-2/strip.md": "8af55dc7a2247e76", "courses/statistics/u01-2/varnish.md": "ae1bed3490c95df9", "docs/courses/statistics/u01-2.md": "d1dc693ffae56ab5"}} -->
