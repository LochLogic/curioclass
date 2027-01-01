STATUS: FAIL
Line: section biology 10.3

I read the complete section plan, all six accompanying pieces, the unit plan, the applicable frame and scope provisions, and the relevant curriculum and assessment records. The simulation calculations hold up, and the five exits require distinct applications. Two discrepancies prevent a pass. The section omits a registered error that its own practice produces and contradicts the authoritative tool assignment.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/biology/u10-3.md:59-68` | FIRM | lost | UNIT-PLAN.md:255-257 requires a contrast and response for every error letter the section meets. `wrongs.csv:1151,1159` assigns A to both the urban calculation and the independent build. The register covers F, E, G and B only. The opener also omits A. | Add A on days 150 and 151. Contrast repeating the initial stock with carrying forward the preceding close. During the existing hand-check turns, have everyone trace the second start to its source cell if more than a third miss. Otherwise correct affected references privately. Add the same watch-for to `opener.md:21`. |
| `docs/courses/biology/u10-3.md:210` | FIRM | content | The statement that the day list leaves the tool blank contradicts `days.csv:154`, which explicitly assigns `fishery-and-species-protection` to day 153. The unit plan also assigns it at `s10.md:169`. | Replace the opening sentence with “Use the existing local files for the day 153 revisions and retests.” Keep the combined-calendar instructions. |
| `courses/biology/u10-3/key-trials.md:17-27` | SOFT | key | “Use the first pair of outputs for 42 orders” can be read as directing the teacher to the first pair labeled 42, which has full fleet capacity. The intended pair is the one labeled 33 orders. | Give the 17-boat case its own two rows labeled 42 orders and 11 available trips. Both supply 33 and miss nine. Booking costs 26 and leaves 68 whales. Retrieval costs 30 and leaves 73. |
| `docs/courses/biology/u10-3.md:17,220` | SOFT | other | The plan still describes sections 10.2, 4.1, 9.2 and 9.3 as planned only. The prerequisite records and lessons are now present. The fallback is useful, but the status description is stale. | Name the earlier day records directly and retain the instruction to supply a replacement record when one is unavailable. |
| `docs/courses/biology/u10-3.md:43` | SOFT | content | E152 is labeled with two standards here. Its item row at `items.csv:1007` carries only HS-LS4-6. The lesson itself addresses both. | Identify HS-LS4-6 as the item's recorded code and describe the resource-model connection separately. |
| `docs/courses/biology/u10-3.md:74,210` | SOFT | timing | The combined route depends on opening and navigating three flagged entries without losing revision time. Four minutes for three entries gives 80 seconds per entry, including its correction and retest. The plan appropriately requires rehearsal, but the local file arrangement remains unspecified. | Specify three prepositioned tabs per student, with original versions protected and flagged cells selected. Retain the timed rehearsal and the instruction to preserve day 153 if it fails. |

**Counts: 2 FIRM, 4 SOFT**

**Data fixes for the lead:** none. The error designations and day 153 tool assignment already exist in the data.

**For the layer above:** `frame.md:132` requires an evidence-based relationship between fishing effort and persistence for the urban comparison. `s10.md:126` supplies five invented thresholds without identifying evidence for the underlying relationship. Add a teacher-background explanation and source for differential vulnerability to shared fishing effort. Keep the five thresholds explicitly fictional. [Predicting overfishing and extinction threats in multispecies fisheries](https://pmc.ncbi.nlm.nih.gov/articles/PMC3791778/) supports the underlying distinction in vulnerability. Its research text was accessible in search, but a subsequent page request encountered a browser check. [NOAA Fisheries’ multispecies closure study](https://cd1-www.fisheries.noaa.gov/resource/peer-reviewed-research/hawaiis-pelagic-longline-fishery-demonstrates-need-consider) independently documents differing exposure risks following displaced fishing effort. Neither establishes the classroom thresholds.

**For the layers below:** The receiving lesson on day 155 omits the combined-calendar E152 repair and the separate E153 retry sequence. These are counted in the days report. The day 152 guided check and day 153 file setup also warrant attention.

**Checked / not checked:**

- Read `lessons.txt` first, then the section plan, `build.md`, `dock.md`, `key-trials.md`, `log.md`, `opener.md` and `urban.md`. Checked the unit plan, applicable course rules, engine requirements and relevant CSV rows.
- Both verbose day-shape reports completed. Neither identified a fault in section 10.3. The biology frame check returned zero failures.
- The full lesson check stopped because the sandbox had no usable temporary directory. Direct non-rendering lesson and piece checks returned no failures for the eleven files. Print rendering remains unchecked.
- Independently recalculated both urban trajectories, all auction and fleet comparisons, the dock model, the conditional build and the zero floor. The stated numerical results agree with the supplied assumptions.
- Verified copepod feeding against [NOAA Fisheries, North Atlantic Right Whale](https://www.fisheries.noaa.gov/species/north-atlantic-right-whale) and the retrieval mechanism against [NOAA Fisheries, Developing Viable On-Demand Gear Systems](https://www.fisheries.noaa.gov/new-england-mid-atlantic/marine-mammal-protection/developing-viable-demand-gear-systems). The remaining retrieval exposure is a reasonable inference from the described mechanism. The classroom mortality rates are invented.
- The error hypotheses rest on memory, as identified in the plan. No independent classroom trial, equipment rehearsal or instrument validation was performed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:10.3": {"courses/biology/u10-3/build.md": "10dbcf4439d50f48", "courses/biology/u10-3/dock.md": "7c73c46d3759a871", "courses/biology/u10-3/key-trials.md": "c5b472ecb776c483", "courses/biology/u10-3/log.md": "272f304254790d89", "courses/biology/u10-3/opener.md": "bf52f4fa213008b4", "courses/biology/u10-3/urban.md": "74564ce1b6deda60", "docs/courses/biology/u10-3.md": "a806cbc4ac9f60c9"}} -->
