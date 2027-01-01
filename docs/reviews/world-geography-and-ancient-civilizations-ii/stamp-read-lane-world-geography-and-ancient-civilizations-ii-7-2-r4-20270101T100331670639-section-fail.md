STATUS: FAIL
Line: section world-geography-and-ancient-civilizations-ii 7.2

## Reader: clock (its own verdict: pass)

I read the complete section plan, all 12 non-day pieces, the unit plan and the relevant course rules and data. The section passes this timing, supervision, materials and safety read. Day 85 preserves the full assessment period on both calendars. The exchange of assessment papers is tight but feasible with simultaneous row passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u07-2.md:202 | SOFT | timing | The exchange allows 15 seconds to collect 30 numbered slips and 15 seconds to distribute S. With six rows of five, four adjacent passes at two seconds each leave seven seconds to confirm collection across all six rows. The plan requires every slip to be in before S moves, but leaves that confirmation implicit. | Specify six simultaneous row passes. Each monitor counts five face-down slips and signals completion. The teacher releases the prepared S packets only after all six signals. Carry the same instruction into d085.md:49. |

Counts: 0 FIRM, 1 SOFT

Data fixes for the lead: none

For the layer above: none

For the layers below: Day 85 has two SOFT findings concerning the materials register and assessment packet assembly. No FIRM findings.

Checked / not checked:
- Checked section timing against the unit plan, course defaults, scope and sequence, engine rules and relevant CSV rows.
- Checked the assessment sheets, detachable slip, source card, retained clock faces, private record and response materials.
- Checked the scheduled repair routes, including overlapping priorities and held day 84 errors.
- The 45-minute calendar preserves the full assessment and response periods. The 150-day calendar leaves this section intact. No once-a-week route is specified.
- Ran `dayshape.py shape`. Mechanical checks, question quality and independent handoff review belong to the other readers.
- Timing estimates are my own, untested. No outside factual claim or memory-based evidence was needed for this assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all 13 non-day pieces, the unit plan and the relevant assessment and source records. Two faults affect the day 85 assessment. The closing claim requires a settlement explanation that its directions leave implicit, and one geographical caption asserts more than its cited evidence establishes. The assessment should retain its existing demands with the following corrections.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u07-2.md:59, documents.md:41, items.csv:834 | FIRM | key | **s07-E5.** The question asks why Europe looks as it does on a map. The scoring rule specifically requires details from both P and R explaining settlement. A student could accurately explain how terrain and river access shape farming and trade, use all three sources and complete the Greenwich argument, yet lose the evidence mark for omitting settlement. Neither the printed question nor the spoken version at d085.md:43 names that requirement. This breaks lessons.txt:73 and 82. | Keep the compelling question. Replace the general source direction with “Use P and R to explain settlement. Use S and earlier navigation evidence to explain the Greenwich choice.” Retain the remaining reasoning demands. Make the same change in the section plan, printed stem and spoken directions. Keep the existing scoring requirements. |
| documents.md:31, sources.csv:286,288,305 | FIRM | content | **R, used by s07-E3 and s07-E5.** “Steep slopes fragment fields” asserts a particular effect on the arrangement of fields. The [European Environment Agency account](https://www.eea.europa.eu/en/analysis/publications/92-9157-202-0/page315.html) describes farming on accessible slopes and in valleys. The [Alpine Convention report, printed page 12](https://www.alpconv.org/fileadmin/user_upload/Publications/RSA/RSA2_summary_EN.pdf#page=22) establishes that steep slopes and difficult climatic conditions restrict suitable agricultural land. Neither establishes field fragmentation. This exceeds the source under lessons.txt:94. The Alpine source row also names only day 81. | Replace the sentence with “Steep slopes limit farmland.” Extend EU7alpine to day 85 and retain the requirement that students explain a human consequence beyond the caption. |

Counts: 2 FIRM, 0 SOFT

Data fixes for the lead:

- `items.csv`, `s07-E5`, `stem` → “Why does Europe’s map look this way? Why set clocks there? Explain settlement using P and R. Use S and navigation history. Contrast nature and choice. Infer purpose from wording. Weigh an alternative and an authority limit.”
- `sources.csv`, `EU7alpine`, `days` → `81 85`. Append to `why` the text “Support the assessment’s statement that steep slopes limit farmland.”

For the layer above:

- `s07.md:44` should say “steep highlands restrict suitable farmland” unless a source establishing the more specific restriction on large continuous fields is added.
- `s07.md:60` should explicitly direct students to explain settlement using P and R. This preserves the evidence requirement already stated at `s07.md:16` and the assessment goal at `days.csv:86`.

For the layers below:

- Carry the revised closing-claim direction into `d085.md:43`.
- Address the home instruction gap for `s07-E4a2` identified in the days report.

Checked / not checked:

- Read the section plan and pieces, including the assessment SVG code, against the unit plan, defaults, relevant course rules, item rows, wrong answers and source records.
- Verified the three reserved excerpts and their locations against the [1884 conference proceedings](https://www.gutenberg.org/cache/epub/17759/pg17759-images.html). The separate collection of 4a2 before S prevents the conference card from supplying the historical answer.
- Checked the basin population and water uses against the [2021 Danube basin plan](https://www.icpdr.org/sites/default/files/nodes/documents/ic231_drbmp_update_2021_final_clean.pdf#page=7), river connections against the [Rhine commission’s freight account](https://www.inland-navigation-market.org/chapitre/2-transport-fluvial-de-marchandises-2/?lang=en), and the Rhine outlet against the [estuary account](https://www.iksr.org/en/topics/rhine/sub-basins/delta-rhine/estuary).
- Checked the [European geography explanation](https://education.nationalgeographic.org/resource/europe-physical-geography/), [seasonal sunlight explanation](https://spaceplace.nasa.gov/seasons/en/) and [Eurostat grid description](https://ec.europa.eu/eurostat/web/interactive-publications/regions-2025).
- Independently confirmed that both P coordinates fall within their recorded population grid cells. The exact population counts and climate classifications agree with the unit plan and source records. I did not independently extract the two values from the [population download](https://ec.europa.eu/eurostat/cache/interactive-publications/regions/2025/vis/regl-animation/pop_5000m.csv) or [climate raster](https://doi.org/10.6084/m9.figshare.21789074.v2).
- No finding rests on memory. Mechanical checks, timing and handoffs were outside this reader’s assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

Read the complete section plan, all 13 non-day pieces, the unit plan, the applicable course rules and the assessment and response records. The assessment preserves all 18 item IDs, and the response materials provide repair routes for all 23 error letters attached to those items. Two explicit requirements for the printed assessment remain unmet.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| atlas.md:31 | FIRM | lost | `s07.md:42` requires the schematic measurement to be labeled as practice. `u07-2.md:39` explicitly requires a schematic label. The SVG supplies “Schematic practice” only through its accessibility attribute. The printed diagram says “120 km” and “segment.” A student using the paper receives no visible indication that the segment is schematic. | Replace the visible “segment” with “Schematic practice.” Remove “P/Q •” from the adaptation credit at line 55 to preserve the 86-word allocation. |
| documents.md:29–37 | FIRM | lost | `s07.md:44` expressly requires the caution that policy, infrastructure and migration also influence population and that a physical factor alone cannot establish the total. R ends with “Migration, infrastructure, policy?” without connecting those influences to population or stating the caution. Neither the accompanying assessment directions nor the other panels supply that missing connection. | Replace line 37 with “Population also reflects migration, infrastructure, policy.” Change line 29 to “Water → farms, drinking, energy, shipping.” Change line 33 to “Lower Rhine freight (2024) • Navigable channels connect industry, seaports.” Retain the requirement to explain a limit independently. These changes preserve R's 43-word allocation. |

Counts: 2 FIRM, 0 SOFT

Data fixes for the lead: none.

For the layer above: `s07.md:62` labels its closing example “Meets,” although the example gives no identifiable detail from either P or R. The prompt at line 60 requires both, and `items.csv:834` requires details from both for the evidence mark. Add a sentence such as “P's Rhine lowland and R's account of farmable plains help explain why farming households might settle there.” Keep the existing requirement for evidence from S.

For the layers below: Day 85's home printing instructions conflict with the assessment packet. See the days report.

Checked / not checked:

- Traced the assessment reservations, original map and document pieces, printed cues, response spaces, source-card exchange, scoring record, return materials and repair routes.
- Checked the day 84 handback, day 86 response arrangements and day 87 receiving page. The opener supplies distinct G and M repairs, the overlapping-needs sequence and a second case for each transfer letter.
- Verified the proposed assessment wording changes against the repository word counter. The combined allocation remains 400 words.
- Both `dayshape.py report` commands reported zero deviations. `frame.py check` reported zero failures.
- The full `lesson.py check` stopped because the sandbox had no usable temporary directory. The section-filtered `lesson_course.py` check with print rendering disabled reported zero failures across five days and all pieces. The full non-rendering retry remained unfinished.
- Printed pagination, independent timing and blind question solving were outside this read. No outside factual research was needed for the handoff findings. None rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-geography-and-ancient-civilizations-ii:7.2": {"courses/world-geography-and-ancient-civilizations-ii/u07-2/atlas.md": "3eafd91b03059296", "courses/world-geography-and-ancient-civilizations-ii/u07-2/boards-82.md": "1fff8e297b058185", "courses/world-geography-and-ancient-civilizations-ii/u07-2/boards-86.md": "80ffb197fd642d0c", "courses/world-geography-and-ancient-civilizations-ii/u07-2/case-82.md": "568b572512694ade", "courses/world-geography-and-ancient-civilizations-ii/u07-2/case-83.md": "25e330bc1d0a7bce", "courses/world-geography-and-ancient-civilizations-ii/u07-2/case-84.md": "d13aab7701ba0d40", "courses/world-geography-and-ancient-civilizations-ii/u07-2/documents.md": "a09a1b10c6dbec18", "courses/world-geography-and-ancient-civilizations-ii/u07-2/flaps-86.md": "c964b98d21503964", "courses/world-geography-and-ancient-civilizations-ii/u07-2/opener.md": "24364edd6365b914", "courses/world-geography-and-ancient-civilizations-ii/u07-2/transfer.md": "b6a5b53cd769eb09", "courses/world-geography-and-ancient-civilizations-ii/u07-2/work-82.md": "6e738a139060c727", "courses/world-geography-and-ancient-civilizations-ii/u07-2/work-83.md": "516101343c2759f5", "courses/world-geography-and-ancient-civilizations-ii/u07-2/work-84.md": "01cb9f7ebe1cbf4e", "docs/courses/world-geography-and-ancient-civilizations-ii/u07-2.md": "4fe62800f596ede7"}} -->
