STATUS: FAIL
Line: section world-geography-and-ancient-civilizations-ii 7.2

## Reader: clock (its own verdict: pass)

I read the section plan, all 13 non-day pieces, the unit plan and the supporting course and ledger entries for Day 85. The assessment can run with one adult and 30 students on both school calendars. The shorter calendar explicitly preserves 50 minutes. The marking allocation is substantial but correctly calculated. Two practical details need clarification.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u07-2.md:199` | SOFT | timing | The five assessment allocations total 7 + 6 + 14 + 12 + 6 = 45 minutes. Collection as students finish is feasible, but there is no explicit allowance for the last row if everyone uses the full writing time. | Include the final 20 seconds of the claim allocation for stacking both sheets face down and passing them to the row ends. Retain rolling collection for earlier finishers. |
| `materials.csv:202` | SOFT | other | The Europe question board row contains the opener, private record and teacher keys, but its `used_days` ends at 84. Day 85 requires all three. The pieces and key data exist, so this does not prevent teaching. | Extend the row through 86 and distinguish the retained teacher materials from the displayed question board, which stays covered during assessment. |

Counts: 0 FIRM, 2 SOFT

Data fixes for the lead: In `materials.csv`, row `Europe question board`, change `used_days` to `78 79 80 81 82 83 84 85 86`. Amend `note` to include the assessment key and specify that only the retained teacher materials are used on 85.

For the layer above: none

For the layers below: Day 85's home assessment requires an explicit allocation for private checking after the student's assessment. See the days report.

Checked / not checked:

- Checked the 50-minute requirement against `s07.md:40,128-130`, `days.csv:86` and `scope-and-sequence.md:148-153`.
- Checked assessment sheets, numbered folders, blank clocks, earlier slips, private record, recorder provision and response materials.
- Checked the marking calculation. The record has 14 + 8 + 11 + 10 + 6 + 6 = 55 decisions. At 15 seconds each plus 255 seconds, each paper takes 18 minutes. Thirty papers take 540 minutes.
- Checked the response allocation for held errors, overlapping repairs and makeups. The plan requires separate scheduling when the marking interval is unavailable.
- No unsafe action identified. No outside factual research was needed for this timing assignment. Timing estimates are desk estimates, untested in a classroom.
- Mechanical checks, question quality and general hand-off review were left to the other readers as directed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, its pieces, the unit plan, the relevant course rules and data rows, and the earlier instruction supporting Day 85. The assessment has two FIRM question-design faults. The physical locator repeats a teaching drawing, and the settlement question loses a requirement from the unit assessment. The remaining map and clock stimuli support their intended calculations and comparisons.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `atlas.md:25–27` | FIRM | content | `days.csv:86` requires an unseen keyed map. `u07-1.md:44` reserves P’s arrangement, and `lessons.txt:60` rules out reusing the guided drawing. The world locator is identical to `u07-1/work-78.md:13` after replacing “Europe” with “1”. The regional map also retains the earlier reference’s placement of the seas, mountain bands and four feature leaders (`work-81.md:13`). Students encountered the labeled versions during instruction. The new scale and thematic panels do not make the locator itself unseen. | Redraw the assessment locator with a different world-map center and a new leader. Change the regional map’s extent, label positions, leaders and symbol treatment sufficiently to require fresh identification. Preserve the nine required locations, order, geographic relationships and separate assessment panels. |
| `u07-2.md:37,47` | FIRM | lost | `s07.md:57` explicitly requires a cited latitude and its climatic influence. The section asks students to show how latitude matters, but its printed cue is only “Latitude effect.” The implemented question and scoring instructions (`documents.md:35`, `items.csv:827`) permit a generic consequence without citing either latitude or explaining its climatic effect. A student could earn the latitude component without demonstrating the absolute-location reading the unit requires. | Require “Cite one latitude from P. Explain how it affects climate and people.” Use “Latitude → climate → people” as the response cue. Require the cited reading, climatic connection and human consequence together for that component. Retain the other four influences, three outcomes, evidence and limit. |
| `u07-2.md:43` | SOFT | key | The direction permits choosing a country, but Q shows two countries and two capitals, while only Austria has a second labeled city. The planned answer specifies Austria throughout. The complete mapped trio is unique, but the separate country and capital marks leave uncertainty about a student who correctly identifies Hungary and Budapest. | Ask for the country containing the noncapital dot, its capital and the city at the dot. Preserve separate credit for each correctly identified role. |

Counts: 2 FIRM, 1 SOFT

Data fixes for the lead:

- `items.csv`, `s07-E3`, `stem`: add the explicit latitude, climate and human consequence requirement. In `steps`, require one correct P latitude linked through a climatic effect to a human consequence for the latitude component. Raise version 4 to 5.
- `items.csv`, `s07-E2a`, `stem`: if adopting the SOFT fix, use “Which country contains Q’s dot? Name its capital and the city at the dot.” Raise version 1 to 2.

For the layer above: none.

For the layers below: Day 85’s Greenwich and closing-claim scoring instructions need the corrections listed in the days report. Carry the section’s latitude correction into the spoken directions and printed question.

Checked / not checked:

- Read all section pieces, including the SVG drawing instructions, legends, captions, credits and reverse-side material. Compared the assessment with the earlier locator, physical maps, political-map practice and thematic panels.
- Checked the physical geography against [Europe’s physical geography](https://education.nationalgeographic.org/resource/europe-physical-geography/), the [Rhine estuary account](https://www.iksr.org/en/topics/rhine/sub-basins/delta-rhine/estuary), the [European mountain account](https://www.eea.europa.eu/en/analysis/publications/92-9157-202-0/page315.html) and [seasonal sunlight explanation](https://spaceplace.nasa.gov/seasons/en/).
- Checked the basin population and water uses against the indexed [2021 Danube management plan](https://www.icpdr.org/sites/default/files/nodes/documents/ic231_drbmp_update_2021_final_clean.pdf#page=7) and the freight context against the indexed [2024 Rhine report](https://inland-navigation-market.org/wp-content/uploads/2024/10/CCNR_annual_report_EN_2024_WEB.pdf#page=32). The original report pages did not open directly.
- Verified that both assessment coordinates fall within the population grid cells recorded in `sources.csv:293`. The exact [population values](https://ec.europa.eu/eurostat/cache/interactive-publications/regions/2025/vis/regl-animation/pop_5000m.csv) and [climate raster classifications](https://doi.org/10.6084/m9.figshare.21789074.v2) rest on the checked source rows and unit plan. The raw downloads were unavailable for independent extraction. The [Natural Earth physical](https://www.naturalearthdata.com/downloads/50m-physical-vectors/) and [political](https://www.naturalearthdata.com/download/downloads/50m-cultural-vectors/) datasets were not independently re-extracted.
- No finding rests solely on memory. Mechanical checks, timing and handoff review were excluded by the assigned division of work.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

Read the complete section plan, all 13 non-day pieces, unit 7 plan, applicable course rules and supporting ledger rows. Traced the day 85 assessment through its printed materials, scoring record and day 86 response. One scoring discrepancy prevents a pass. The closing claim's key permits less source evidence than the unit and section require.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `items.csv:834`, `u07-2.md:59`, `documents.md:49` | FIRM | key | The unit at `s07.md:60`, section plan at `u07-2.md:59` and printed `s07-E5` all require P, R and S. The key says “Link one P or R detail to where people settled.” A response using P and S alone can satisfy every listed scoring requirement while omitting R. The private record's evidence box at `u07-1/record.md:26` does not restore that requirement. | Require identifiable evidence from both P and R, allowing explicit references back to item 3, and use of S for the delegates' purpose and authority. Keep the six existing claim decisions. |
| `atlas.md:31` | SOFT | content | `u07-2.md:39` calls for labeling the measurement segment as schematic. The SVG accessibility label says “Schematic practice,” but its visible label says only “segment.” The spoken directions identify it as practice. | Replace the visible “segment” label with “Schematic” and retain the spoken practice direction. |

Counts: 1 FIRM, 1 SOFT

Data fixes for the lead: `items.csv`, row 834, `s07-E5`, replace the first requirement in `steps` with “Needed for has it: Link evidence from both P and R to where people settled. Accept explicit references to that evidence in item 3.” Retain the remaining requirements and raise the item version from 4 to 5.

For the layer above: none

For the layers below: Day 85's incoming hand-back allocation disagrees with the ledger. The days report counts that finding.

Checked / not checked:

- Matched all 18 assessment item IDs across `days.csv`, both assessment sheets, the day page and `handbacks.csv:156`.
- Confirmed the 55 component spaces on the private record, the two duplex sheets, reserved assessment material and the separate response period.
- Traced all 23 assessment error letters to distinct written repair rows in `opener.md:53-78`, with changed cases and subsequent transfer opportunities.
- Both verbose day-shape reports returned zero deviations. The fallback frame check returned zero failures.
- The original lesson check stopped because the sandbox had no writable temporary directory. The rerun with printing disabled exited 1 overall but reported zero failures in section 7.2. Printed sides remain unverified.
- This was the promises-between-pages read. Independent timing, blind solving and outside factual verification were outside this assignment. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-geography-and-ancient-civilizations-ii:7.2": {"courses/world-geography-and-ancient-civilizations-ii/u07-2/atlas.md": "80e81b814803ab45", "courses/world-geography-and-ancient-civilizations-ii/u07-2/boards-82.md": "1fff8e297b058185", "courses/world-geography-and-ancient-civilizations-ii/u07-2/boards-86.md": "80ffb197fd642d0c", "courses/world-geography-and-ancient-civilizations-ii/u07-2/case-82.md": "568b572512694ade", "courses/world-geography-and-ancient-civilizations-ii/u07-2/case-83.md": "25e330bc1d0a7bce", "courses/world-geography-and-ancient-civilizations-ii/u07-2/case-84.md": "d13aab7701ba0d40", "courses/world-geography-and-ancient-civilizations-ii/u07-2/documents.md": "300b6d7553633128", "courses/world-geography-and-ancient-civilizations-ii/u07-2/flaps-86.md": "c964b98d21503964", "courses/world-geography-and-ancient-civilizations-ii/u07-2/opener.md": "8c30fe131627db2d", "courses/world-geography-and-ancient-civilizations-ii/u07-2/transfer.md": "b6a5b53cd769eb09", "courses/world-geography-and-ancient-civilizations-ii/u07-2/work-82.md": "6e738a139060c727", "courses/world-geography-and-ancient-civilizations-ii/u07-2/work-83.md": "516101343c2759f5", "courses/world-geography-and-ancient-civilizations-ii/u07-2/work-84.md": "01cb9f7ebe1cbf4e", "docs/courses/world-geography-and-ancient-civilizations-ii/u07-2.md": "506deb5847e9a0d6"}} -->
