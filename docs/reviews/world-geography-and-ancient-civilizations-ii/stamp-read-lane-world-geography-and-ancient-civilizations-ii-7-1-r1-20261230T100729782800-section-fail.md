STATUS: FAIL
Line: section world-geography-and-ancient-civilizations-ii 7.1

## Reader: clock (its own verdict: fail)

I read the complete section plan, all eleven accompanying pieces, the unit plan and the relevant course rules and ledger rows. The classroom blocks total 50 minutes, with a 45-minute route that removes Partners. The section fails on its marking allowance for days 80 and 81. The day pages also contain classroom timing faults detailed in the second report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u07-1.md:75,127,149`, `opener.md:14` | FIRM | timing | The section budgets ten minutes of marking on both 80 and 81. The opener requires another ten minutes for checking the evidence links. Each corresponding day actually requires 30 × 40 seconds = 1,200 seconds, exceeding the section allowance of 600 seconds by ten minutes each evening. This breaks lesson 73's requirement that marking totals agree across layers. | Change both `mark_min` entries to 20. Add the corresponding `mark_why` from the day headers. At line 75 distinguish the twenty-second slips on 78 and 79 from the forty-second explanations on 80 and 81. |
| `opener.md:14`, `u07-1.md:73,75` | SOFT | timing | The nine preparation minutes are fully assigned to copying and stacking. Supervising an owed slip requires another five minutes before class. On that branch the adult needs at least 6 + 3 + 5 = 14 minutes, before any additional source logging. The separate supervision slot makes the lesson possible, but its total workload is easy to underestimate. | State that preparation is nine minutes ordinarily, with five additional supervised minutes when a slip is owed. Set out the private returns before that supervision begins. |
| `opener.md:12-16`, `materials.csv:202` | SOFT | other | The room supply row includes the board, record and covered prompts, but omits the marker and generated teacher answer key named by all four day headers. The actual supplies are named on the pages, so this does not prevent teaching. | Add the board marker and private generated answer key to the existing Europe question board row. |

**Counts: 1 FIRM, 2 SOFT.**

**Data fixes for the lead:** In `materials.csv`, retain the existing `Europe question board` row and append `Board marker and private generated teacher answer key.` to its `note` cell. No changes to the day goals, assessment items or handback durations.

**For the layer above:** None. The unit's linked repair requirements can be preserved within the existing blocks by changing how the checks are conducted.

**For the layers below:** The individual scan allowances and exit transitions on days 78-81 need the corrections in the days report. Clarify the day 79 retry branch and identify the retained day 77 cue.

**Checked / not checked:**

- Checked the four classroom schedules against the 50-minute course day, the 45-minute route, the thirteen-minute individual-work floor and the five-minute repair allocations.
- Checked all four workshop sheets, four reverse-side exit cases, opener, record and family note against classroom use and the materials ledger.
- Checked the fifteen simultaneous pairs, private returns, makeup supervision, evening marking and the available supplies for written alternatives.
- The course meets daily. No once-a-week version applies, and the 150-day route does not combine these four days.
- Ran `dayshape.py shape --course world-geography-and-ancient-civilizations-ii` successfully. Mechanical reports, question quality, factual sourcing and substantive handoffs were assigned to the other readers. No external sources or memory-derived factual claims were needed for this timing read.
- Timing estimates are desk calculations for thirty students. Classroom performance and rendered print layouts were not tested.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all eleven non-day pieces, the unit plan, the relevant course rules and data rows, and the student questions against their supplied evidence. The section needs correction before final read. Two maps misrepresent geographical features, one practice caption supplies part of the independent answer, and one attributed claim exceeds its cited source.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `work-78.md:15,17` | FIRM | content | The polygon identified as the North European Plain covers open water, including part of the Baltic whose shore students must use in `s07-P78-5`. Intersecting the actual SVG paths shows 1,200 of the polygon's 8,093 square drawing units outside the land outlines. At x=330, the shading begins around y=144.5, while the southern Baltic shore is at y=153.7. This contradicts identified land and water and the inland location required by `items.csv:857`. | Clip the plain polygon to the European mainland outline and preserve the visible Baltic coastline. Verify the southern shore and inland belt against the corrected map before using the locator question. |
| `work-79.md:13,17,23` | FIRM | key | “Road crosses a district border” gives students the district-boundary finding required by `s07-P79-7`, `items.csv:865`. The section plan at `u07-1.md:115` specifically requires students to add that fact from the map. They can copy it without tracing the crossing. | Delete “Road crosses a district border.” Keep the invented-country notice, rotation instruction, road, boundaries, legend and incomplete road note. |
| `work-80.md:13` | FIRM | content | The paragraph attributed to `EU7mt` adds “Steep slopes leave less room for broad fields.” The [European Environment Agency mountain account](https://www.eea.europa.eu/en/analysis/publications/92-9157-202-0/page315.html) documents intensified grazing and irrigation in valleys and on accessible slopes. It does not establish the stated field-width comparison. This exceeds the attributed evidence and supplies a link students are supposed to reason through. | End the attributed account after the irrigation and grazing sentence. Supply the slope contrast through the invented relief panels. Have students infer its effect on field space. |
| `work-81.md:13`, `case-81.md:13` | FIRM | content | Both maps carry the Rhine's channel beyond the coastline into the open North Sea. The last segment ends at `(193,171)`, about seven drawing units offshore, and approximately 7.1 units of channel lie outside the land polygon. The reference is copied in `s07-P81-6` and the same trace is identified in `s07-X81`. The [International Commission for the Protection of the Rhine](https://www.iksr.org/en/topics/rhine/sub-basins/delta-rhine/estuary) describes the river's actual outlets. | Correct the lower course on both maps using the same supported generalized delta route, ending at the coastline. Retain the distinct exit line styles. |
| `work-81.md:17`, `d081.md:76-77` | FIRM | key | The sheet states “The bend stays fixed.” The home adult then directs the child to put a finger on each bend before asking which clue survives a change of shading. The expected answer is the bend. This gives the answer to that same question twice. | Reduce the caption to “Made-up valley windows.” Ask the home question before naming or pointing to the bend. After the response, have the child verify the answer by aligning the two windows. |
| `work-78.md:17,27`, `items.csv:856` | SOFT | key | The legend supplies the two symbol meanings almost verbatim. The day's requirement to mark an actual range makes this a legitimate map-reading task, but the printed question alone permits a recital of the legend. | Ask students to mark one range and the inland Rhine reach and identify the noncolor clue used for each mark. Retain the legend. |
| `work-81.md:13`, `case-81.md:13,15` | SOFT | content | Practice and exit reuse the same geographical traces and the same solid Rhine and triangular Alps symbols. The practice sheet uses those symbols for both rivers and both ranges, so it does not supply the complete four-entry exit answer. The overlap nevertheless weakens the reservation at `u07-1.md:40`. | Use different practice line and mountain styles. Preserve the geographical positions and reserve the four exit swatches as a set. |

Counts: 5 FIRM, 2 SOFT

Data fixes for the lead: In `items.csv`, `s07-P78-4`, replace `stem` with “Mark one mountain range and the inland Rhine reach. Which clue identifies each one without color?” Retain the existing symbol distinctions in the key and require the two corresponding marks. No change to the real population values or climate class is supported by this read.

For the layer above: none.

For the layers below: Day 78's repair directions and key disagree. Day 80 reuses its modeled valley comparison and has two practice keys requiring unasked details. Day 81 has two overextended practice keys. See the days report.

Checked / not checked:

- Read the section plan and all pieces in full, including the embedded SVG geometry, labels, legends, map reverses, family note, opener and assessment record. Checked the question-related requirements against `s07.md`, the course defaults, frame, scope and sequence, applicable lesson rules and relevant CSV rows.
- Checked the mapping sources against [Natural Earth physical vectors](https://www.naturalearthdata.com/downloads/50m-physical-vectors/), [country outlines](https://www.naturalearthdata.com/downloads/50m-cultural-vectors/), [populated places](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-populated-places/) and [European physical geography](https://education.nationalgeographic.org/resource/europe-physical-geography/). Checked Lisbon's status against the [European Union country profile](https://european-union.europa.eu/principles-countries-history/eu-countries/portugal_en). The original vector archives were not independently extracted.
- Checked the seasonal explanation against [NASA](https://spaceplace.nasa.gov/seasons/en/), the agreed longitude reference against [Royal Museums Greenwich](https://www.rmg.co.uk/stories/time/what-prime-meridian-why-it-greenwich), and the crossing caption against the [1993 route evaluation, page 3](https://whc.unesco.org/document/153996#page=3).
- The original [2024 freight report link](https://inland-navigation-market.org/annees/2024-en/?lang=en) was inaccessible. The commission's [subsequent annual report](https://www.inland-navigation-market.org/annees/2025-en/?lang=en) corroborates the water-level and cargo relationship.
- Verified the [Eurostat grid unit and year](https://ec.europa.eu/eurostat/cache/interactive-publications/regions/2025/vis/regl-animation/index.html). Independently projected the Nantes and Pyrenees coordinates into EPSG:3035 and confirmed the two five-kilometer cells named in `EU7csv`. The [raw population CSV](https://ec.europa.eu/eurostat/cache/interactive-publications/regions/2025/vis/regl-animation/pop_5000m.csv) and [climate archive](https://ndownloader.figshare.com/files/61012822) were inaccessible. The exact point values therefore rest on the repository's checked selections. [Beck's climate dataset description](https://www.gloh2o.org/koppen/) and [the Nantes climate classification](https://infoterre.brgm.fr/rapports/RP-65531-FR.pdf#page=61) support the period and regional classification.
- No FIRM finding rests on memory. Ordinary causal possibilities in invented scenarios were assessed as reasoning examples, not independently established historical facts.
- Mechanical checks, timing, handoffs and rendered-art quality were outside this reader's assignment. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the section plan, all eleven pieces, the unit plan, the relevant course rules and ledger rows, and the receiving and sending pages. The section is not ready for final read. Five promises break across the files, including the alternate calendar, the student map product and the reservation of the final map symbols.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u07-1.md:16,90,93; s06.md:125; u06-3.md:207 | FIRM | handoff | The preceding unit explicitly permits teaching day 78 before day 77 if marking runs late. The section requires day 77's private cues and a group identified on 77. Neither exists on that calendar. | Add the alternate opening to the section plan and opener. When 78 precedes 77, use the invented trail as an independent diagnostic, form the group from its answers and preserve the thirteen solo minutes. Keep the unopened assessment feedback for 77. Carry the day 78 slip to 79 even when 77 intervenes. |
| u07-1.md:159,163; work-81.md:13-29; days.csv:82; ledger.csv:1230 | FIRM | lost | The day 81 goal requires students to make a keyed map and explain a pattern **it shows**. The plan separates the student-made European map from the explanation of fields on two supplied valley windows. The outline has no field or valley evidence. The ledger nevertheless records valley fields on a student map. | Give the student map a small blank valley inset. Have students transfer the bend, level and steep areas, and field distribution from the windows, key those marks and explain the pattern on their own inset using the farming account. Retain both rivers and both ranges on the main map. |
| u07-1.md:36-40; work-81.md:13; case-81.md:13-15 | FIRM | handoff | Field 3 explicitly withholds the exit swatches from practice. The labeled practice map and the exit use the identical solid Rhine path and all ten identical Alpine triangle marks. The day therefore supplies two of the reserved symbol-to-feature matches in advance. | Change the practice reference to a different river and range convention, including the legend at work-81.md:15. Preserve the four reserved exit marks and their key. Check the retained map card for the same reserved combinations. |
| u07-1.md:65,158; work-81.md:17-21 | FIRM | lost | The plan promises a comparison using two keys, with a correction that reads each key separately. The two valley windows have direct labels only. There are no layer keys to consult or reread. | Give the relief and land-use windows distinct patterns and a separate short key for each. Keep the common bend and the single slope field. Make the correction require identification from both keys. |
| u07-1.md:75,127,149; opener.md:14; d080.md:8-9,63; d081.md:8-9,63 | FIRM | handoff | The section budgets ten marking minutes on both 80 and 81. The opener and both days require twenty. Thirty slips at 20 seconds take 10 minutes, while thirty at 40 seconds take 20. A teacher scheduling from the plan loses ten minutes each evening. | Set both section `mark_min` entries to 20. Amend line 75 to distinguish 30 × 20 seconds on 78 and 79 from 30 × 40 seconds on 80 and 81, including the evidence checks and private cues. |
| work-81.md:21; sources.csv:288; d081.md:95 | SOFT | other | The practice sheet calls the mountain account an adaptation. Its source row allows paraphrase only, and the day calls it a summary. The descriptions of what was done differ. | Call it an original summary informed by the European Environment Agency mountain account, consistently with the source row. |

**Counts:** 5 FIRM, 1 SOFT.

**Data fixes for the lead:** None required if the day 81 map is brought into agreement with `days.csv:82` and `ledger.csv:1230`. Keep those requirements intact.

**For the layer above:** None. The alternate order is already authorized in `s06.md:125`. The section needs to accommodate it.

**For the layers below:** Carry the alternate opening into day 78 and the revised map product into day 81 and its practice rows. The days report identifies the remaining repair, access and home-page faults.

**Checked / not checked:**

- Read every section piece, including the embedded map labels, feature marks and adjoining evidence. Compared the family note, record, workshop sheets, slips, reservations and assessment components with the plans and data.
- Both verbose day-shape reports found zero engine mismatches. The scoped lesson check found zero failures in the eleven pieces.
- The full `lesson.py check` stopped because the sandbox had no usable temporary directory. The scoped check ran without print rendering. `frame.py check` reported zero failures.
- This was the promises read. Independent timing, blind solving, external fact verification and rendered image quality were outside its assignment. No finding rests on memory or an outside source. No files changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-geography-and-ancient-civilizations-ii:7.1": {"courses/world-geography-and-ancient-civilizations-ii/u07-1/case-78.md": "fc9a9c5fa506d058", "courses/world-geography-and-ancient-civilizations-ii/u07-1/case-79.md": "5a843d6fece86fd5", "courses/world-geography-and-ancient-civilizations-ii/u07-1/case-80.md": "81e16f3b5a300d0b", "courses/world-geography-and-ancient-civilizations-ii/u07-1/case-81.md": "2b6b950a373f581d", "courses/world-geography-and-ancient-civilizations-ii/u07-1/family.md": "029281ddef9e893c", "courses/world-geography-and-ancient-civilizations-ii/u07-1/opener.md": "f95e0fb39142e116", "courses/world-geography-and-ancient-civilizations-ii/u07-1/record.md": "c36195d58c11884e", "courses/world-geography-and-ancient-civilizations-ii/u07-1/work-78.md": "2cda2414526fb3ab", "courses/world-geography-and-ancient-civilizations-ii/u07-1/work-79.md": "d57f5f6b10052508", "courses/world-geography-and-ancient-civilizations-ii/u07-1/work-80.md": "7b3d4eb3a9a89dff", "courses/world-geography-and-ancient-civilizations-ii/u07-1/work-81.md": "1d25b61953c52990", "docs/courses/world-geography-and-ancient-civilizations-ii/u07-1.md": "be33fb7c5a8c850f"}} -->
