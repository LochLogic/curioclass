STATUS: FAIL
Line: section world-geography-and-ancient-civilizations-ii 7.2

## Reader: clock (its own verdict: fail)

I read the section plan, all nine supporting pieces, the unit plan, the relevant course rules and ledger rows, and the four assigned days. The section needs another timing pass before Claude's final read. The main problems are the board checks on day 84, the shortened assessment and response schedules, and the lack of sustained student work during day 86's final marking period.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u07-2.md:108,116; opener.md:12 | FIRM | timing | The plan allows 10 minutes to mark E82. The opener requires another 10 minutes for its evidence links. The day confirms 30 × 40 seconds = 1,200 seconds, or 20 minutes. The plan budgets only 600 seconds. | Set day 82 `mark_min` to 20 and add its `mark_why` from d082.md:9. State the 40-second exception alongside the general 20-second rule in field 6. |
| u07-2.md:106,167-169; d084.md:42-46 | FIRM | timing | Day 84 needs two one-minute partner turns followed by three successive whole-class board checks. Even treating each reading as a single mark gives 120 + 3 × 30 × 3 = 390 seconds against 360, before writing, correction or verification. Reading the actual written times takes at least 120 + 3 × 30 × 5 = 570 seconds. Both paths retain this block. | Use 7 minutes Warm-up, 6 Teach and 9 Together. Keep the five-minute retry. Rehearse the supplied clock during the two partner turns. Have students record each full time but show one large hour-hand mark on a blank face with minutes fixed at 20. Allow 15 seconds to mark, 90 to scan and 15 to correct per step, then 60 seconds to verify. Total 120 + 3 × 120 + 60 = 540 seconds. Update the day as well. |
| u07-2.md:185,190-191; handbacks.csv:155 | FIRM | timing | Dropping Share on day 85 removes the only five minutes assigned to returning E84, distributing the two assessment sheets and giving directions. The independent allocations already total 7 + 6 + 14 + 12 + 6 = 45 minutes. Even a 30-second issue of prepared row packets would take the shortened sitting past 45 minutes. The scope and sequence, line 152, keeps assessment days whole. | Protect the five-minute issue, return and directions period and all 45 independent minutes. State that the school must reserve a full 50-minute sitting. Permit omission of the oral tour only within the protected opening. Keep an owed E84 sitting separate. |
| u07-2.md:201,208-209; d086.md:122 | FIRM | timing | Dropping Partners reduces day 86 revision from the 20 minutes assigned in s07.md:130 to 15. The required response sequence is 5 + 15 + 20 + 10 = 50 minutes, which exceeds the proposed 45-minute route by five minutes. The scope and sequence, line 152, explicitly keeps respond days whole. | Protect the full response period on the shorter timetable. If partner exchange is omitted, give its five minutes to a second individual revision. Change the day and section instructions together. |
| u07-2.md:210; opener.md:20; d086.md:62,102 | FIRM | one-adult | The teacher's final scan takes exactly 30 × 10 = 300 seconds. A student can file the two returned sheets and a revision in 60 seconds even allowing 20 seconds per piece. With another 10 seconds for the desk return, that leaves 230 seconds without work. The last student waits nearly five minutes for the teacher. Underlining a clue is assigned to early finishers during the preceding response period. Both paths retain this gap. | Keep the five-minute independent response and five-minute desk scan. Have everyone close the completed response and spend the scan period independently making a before-and-after revision record in the notebook, identifying the original error, corrected reasoning and supporting evidence. Give students receiving their cue early a final written application of that cue. File papers at the end. |
| u07-2.md:108; opener.md:12 | SOFT | one-adult | The plan allows an owed slip during the first five class minutes while the teacher leads the five-minute contrast. The opener permits supervision beforehand. In the classroom version the student misses 300 seconds of the contrast and the teacher still needs time to inspect the new response before assigning feedback. | State which route applies. Reserve the separate supervised sitting already used on the day pages, or give the student a private written contrast after retrieval and explicitly reserve a check during the independent annotation period. |
| transfer.md:7; materials.csv:219; d086.md:14,24 | SOFT | other | The transfer piece and materials row put the assigned question outside. The day's assembly instructions put it inside beside the response line. These produce different folded packets for the same four-minute folding and stacking allowance, which is eight seconds per packet. | Use the day's inward fold consistently. Put the numbered student page outside and the assigned prompt, evidence and response space inside. Update the piece note and materials row. |

**Counts: 5 FIRM, 2 SOFT.**

**Data fixes for the lead:** In `materials.csv`, change the `Folded transfer` note on row 219 to `transfer.md and assigned question inside. Numbered student page outside. Board routes for revision.` Retain the five-minute return in `handbacks.csv:155` and the existing assessment allocation in `days.csv:86`.

**For the layer above:** None. The existing course and unit allocations support the protected assessment and response periods.

**For the layers below:** Correct the day 84 board schedule and day 86 shortened schedule and closing work alongside the section changes. Additional day-specific faults follow in the days report.

**Checked / not checked:**

- Checked all section pieces, including the assessment maps, source sheets, practice sheets, exit cases and folded transfer.
- Checked the full and shortened schedules, repair branches, handbacks, materials and marking arithmetic for 30 students.
- The assessment marking calculation itself holds at 30 × (55 × 15 + 255) seconds = 540 minutes, subject to the stated scheduling condition.
- No once-a-week route applies. The approximately 150-day course route does not combine these days.
- Ran the read-only course shape query. Mechanical gates, question quality and historical source verification were assigned to the other readers.
- Timing estimates beyond the brief's specified rates are walkthrough estimates, untested in a classroom. No outside factual claims or memory-derived evidence were used.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all nine supporting pieces, the unit plan, the relevant course rules and data rows, and the four assigned days. I checked the questions against their teaching, student evidence and keys. Five FIRM findings remain. The most consequential are on the folded transfer sheet, where students can obtain several required answers without performing the intended map reading or source interpretation.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `transfer.md:17`, `items.csv:836` | FIRM | key | **s07-X86b.** The SVG prints `26°S 34°E at ◇`. This is the complete keyed answer beside the capital symbol. There is no coordinate grid to read. Section plan lines 65–67 reserve a rotated grid, and unit plan line 135 calls for tracing the axes. A student who reverses latitude and longitude can copy the correct pair without doing either. | Remove the coordinate caption. Draw separate labeled latitude and longitude guides passing through Vale, with neighboring ticks and the existing rotated compass. Put 26° S and 34° E on their respective margins. Retain both required coordinates in the key. |
| `transfer.md:17`, `items.csv:841` | FIRM | key | **s07-X86g.** The question requires both layers. The crop layer already contains the double ridge and the words `Valley crops` directly below it. The complete accepted addition, crops in the valley below the ridge, is available on that layer alone. This defeats the two-layer requirement in `u07-2.md:65` and error X in `s07.md:121`. | Remove the ridge from the crop layer. Keep identical frame registration and shade the crop area with a separate crop legend. Require a spatial relationship between that area and a feature found only on the physical layer. |
| `transfer.md:27`, `items.csv:850` | FIRM | key | **s07-X86p.** The question asks students to infer the committee's aim and power. The evidence supplies the aim verbatim in “to coordinate departures.” Section plan line 77 calls for a recommendation and objections from which students draw the conclusion. The printed purpose gives away one of the two required conclusions. | Replace the passage with “The port committee recommends that all ferries use one clock. Its notice lists missed connections between boats. Inland towns object. An island adopts one clock across two ideal strips.” Retain the inference about coordination and the limit on authority. |
| `u07-2.md:21–23`, `items.csv:814` | FIRM | key | **s07-X82.** The question asks how the outlines and testimony show human choices. The required look-for additionally demands that rotation produces the ideal 15° width. A student can fully answer the stated question by explaining the district bend and the cost of changing established charts, yet miss that required physical explanation. The rotation requirement belongs in the question under `s07.md:76` and `days.csv:83`. | Use “Why are the ideal strips 15° wide? How does the civil boundary differ, and why might people choose it? Use Sampson’s evidence to explain the choice of Greenwich.” Keep the three existing requirements. Update the section's quoted prompt. |
| `u07-2.md:77`, `items.csv:849` | FIRM | key | **s07-X86o.** “How does Greenwich differ from the Pacific line?” permits the accurate answer that one is the longitude reference and the other changes calendar dates. The required look-for also demands the London observatory and approximately 180°. The question never requests locations. A correct functional comparison can therefore fail. | Ask “Where are the historic Greenwich reference and the International Date Line? Explain the different job of each.” Keep the required locations and functions. Update the section's quoted prompt. |
| `transfer.md:15–17`, `items.csv:838` | SOFT | key | **s07-X86d.** The question uses the same verbal description as the legend, “double mark” beside “Double line ridge.” Reading a legend is itself a legitimate map skill, so this does not establish a separate hard fault. It is a weak test of whether the student can match an actual map feature to the key. | Point to an unlabeled section of the double line with a small numbered leader. Ask “What feature does the mark at 1 show?” Keep the key available. |
| `case-83.md:15–17`, `d083.md:62` | SOFT | other | **s07-X83.** The log provides a short inline blank for the calculation and explanation and a second short blank for the crossing. The day confines answers to those spaces. The expected reasoning includes the reference, two-hour comparison, conversion and direction. The source file provides less explicit writing space than `LESSON-DAY.md:222–226` recommends. No rendered measurement was made in this read. | Give the position and reasoning a full-width calculation line and two explanation lines. Give the crossing its own full-width line. Keep the observation and question together. |

Counts: 5 FIRM, 2 SOFT.

Data fixes for the lead:

- `items.csv`, `s07-X82`, replace `stem` with the three-part prompt above. Keep the rotation, boundary and chart requirements.
- `items.csv`, `s07-X86o`, replace `stem` with the location-and-function prompt above. Keep the existing answer and required evidence.
- If adopting the optional symbol change, update `s07-X86d.stem` to match the numbered leader.
- Retain item IDs and increment the versions of changed items. The coordinate, layer and committee fixes belong on the evidence sheet itself.

For the layer above: none. The unit's required knowledge and reasoning can be preserved by repairing the questions and evidence.

For the layers below: The days report records additional question and key faults. The five section findings above also affect the corresponding day 82 and day 86 exits and are counted only here.

Checked / not checked:

- Read `u07-2.md`, `s07.md`, `DEFAULTS.md`, the relevant frame and scope lines, and the question-related rules in the kit, `ENGINES.md`, `LESSON-DAY.md` and `UNIT-PLAN.md`.
- Read `opener.md`, all three workshops, all three exit cases, `transfer.md`, `documents.md` and `atlas.md`. Inspected the SVG structure, coordinates, labels, paths, scale lengths and layer contents. Checked the returned assessment materials as evidence available on day 86. Day 85 itself was outside the assigned days.
- Checked the relevant `days.csv`, `items.csv`, `wrongs.csv`, `parts.csv`, `materials.csv`, `ledger.csv`, `errors.csv`, `source-map.csv` and `sources.csv` rows.
- Verified the historical statements against the [1884 conference proceedings](https://www.gutenberg.org/cache/epub/17759/pg17759-images.html), the [French mapping institute's account](https://geodesie.ign.fr/quelle-est-la-difference-entre-le-meridien-de-greenwich-et-le-meridien-de-paris), the [Greenwich observatory history](https://www.rmg.co.uk/stories/time/what-prime-meridian-why-it-greenwich) and the [Harrison H4 collection record](https://www.rmg.co.uk/collections/objects/rmgc-object-79142). The Evans and Sampson summaries and the reserved conference excerpts are supported.
- Checked navigation and civil time against [Royal Museums Greenwich on longitude](https://www.rmg.co.uk/stories/time/what-longitude), [BIPM on international time](https://www.bipm.org/en/time-metrology), [NIST on local time](https://www.nist.gov/pml/time-and-frequency-division/local-time-faqs) and the [date-line explanation](https://www.timeanddate.com/time/dateline.html).
- Checked the indexed [2021 Danube plan summary](https://www.icpdr.org/sites/default/files/nodes/documents/ic231_drbmp_update_2021_final_clean.pdf#page=7) and [2024 Rhine freight report](https://inland-navigation-market.org/wp-content/uploads/2024/10/CCNR_annual_report_EN_2024_WEB.pdf#page=32). Direct opening of the two recorded water-source URLs did not finish successfully. The indexed passages support the basin population, water uses and lower Rhine connections.
- Compared the returned atlas selections with unit field 5 and source rows EU7land through EU7rights. Did not independently reconstruct the [Natural Earth outlines](https://www.naturalearthdata.com/about/terms-of-use/), [climate raster](https://doi.org/10.6084/m9.figshare.21789074.v2) or [population grid](https://ec.europa.eu/eurostat/cache/interactive-publications/regions/2025/vis/regl-animation/pop_5000m.csv).
- Mechanical checks, engine compliance, timing and handoffs were left to the other readers as directed. No unsafe question was found. No finding depends on an unverified recollection. Predicted student errors remain the plan's memory-based expectations.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the section plan, all ten non-day pieces, the unit plan, the relevant course rules and the supporting ledger rows. I traced the promises from section 7.1 through the planned opening of section 8.1. The section preserves the main teaching sequence and the assessment evidence, but several instructions conflict with the calendar, the unit plan, the printed pieces or the records teachers would use. It needs a fix round before final reading.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u07-2.md:185,190,201,209 | FIRM | lost | `scope-and-sequence.md:152` keeps assessment and respond days whole on the 45-minute calendar. The section makes Share disposable on 85 and the last five revision minutes optional on 86. Share holds the E84 return promised in `handbacks.csv:155`. The unit requires twenty minutes of revision on 86 at `s07.md:130`. | Protect the full assessment and response allocations on the shorter calendar. Remove the instruction to drop Share on 85 and Partners on 86. State how the school provides the full blocks, retaining the E84 return and all twenty revision minutes. |
| u07-2.md:147-149 | FIRM | lost | The unit's practice specification at `s07.md:91` says pairs work longitude from local noon against Greenwich time. Here they receive longitude and reconstruct a clock reading. Partners then identifies which place reaches noon first. Neither task asks pairs to obtain longitude from two times. | Retain the reverse calculation and add a paired forward comparison using a different corrected reference reading at an invented land station. Require the angular distance and direction. Keep the ship's 10:00 observation and crossing together for E83 alone. |
| u07-2.md:207,210 | FIRM | handoff | `wrongs.csv:971-988` identifies the errors on the eighteen transfer alternatives. After this exit the only specified response is a private cue and a record. `u08-1.md:85` provides one brief contrast within a settlement hook. That cannot supply the promised repair and second opportunity for the full range of transfer misses, particularly a retained-clock, crossing or offset error. | Give each transfer route a matching correction and a second attempt on fresh evidence, with a named slot and delivery method. Preserve the independent transfer and the Day 87 opening. If the existing response allocation cannot hold that follow-up, refer the allocation to the lead instead of assuming the next unit supplies it. |
| transfer.md:7; materials.csv:219 | FIRM | handoff | Both tell the teacher to put the assigned question outside. `d086.md:14,24,30,62` puts it inside with the evidence and opens it only at transfer. These produce different student sheets. | Change the piece note and materials note to put the assigned question on the inward-facing flap beside the response space. Keep only the name and revision work outside. |
| u07-2.md:108,116; opener.md:12 | FIRM | other | The plan budgets ten minutes for marking E82. The opener adds ten minutes for that exit and `d082.md:8-9,63` explicitly uses thirty times forty seconds, or twenty minutes. | Set Day 82 `mark_min` to 20, add the evidence-link and private-cue explanation, and distinguish its forty-second marking rate from the twenty-second rate for E83 and E84 in field 6. |
| u07-2.md:108; opener.md:12 | FIRM | handoff | The plan puts an owed slip in the first five minutes, followed by retrieval and group feedback. The opener permits a before-class sitting. All three teaching days instead require that sitting before class. The route for a student arriving at the ordinary start has disappeared. | Keep the plan's in-class route in the opener and all three days. Specify the covered paper, the first five-minute sitting, the next retrieval and the later feedback slot. Preserve the separate pre-directions arrangement for E84. |
| u07-2.md:63,73,77; opener.md:20 | FIRM | handoff | The plan assigns the last cue to a student without a miss. In the actual master, the last cue is `s07-X86r`, a coordinate question. The opener assigns `p`, the committee question. The plan also omits the separate calculation and axis alternatives `q` and `r` listed in `days.csv:87`. | List `q` and `r` as separate alternatives under Clocks with their answers. Replace “last cue” with “p, the committee's aim and power” throughout the plan and Day 86. |
| ledger.csv:1269,1273; work-83.md:17,27 | FIRM | content | The written ledger promises a federal navigation explanation and a Thursday rollback. The workshop supplies a museum navigation account and a Tuesday-to-Wednesday westward crossing. `items.csv:895` confirms the latter. The ledger would cause a later writer to reserve or retrieve the wrong example and source. | Reconcile the ledger with the actual museum comparison and Tuesday westward crossing. Identify the actual date-line source in the credits. Use the same account descriptions in the piece, ledger and day credits. |
| materials.csv:203; u07-2.md:102 | FIRM | handoff | The Clock kit's note and `d084.md:86` retain blank clock faces for 85, but `used_days` ends at 84. A supply list made from the ledger would omit the promised assessment support. | Add 85 to the kit's `used_days` and specify blank faces only for that day. Include the same support in the Day 85 materials and directions when that page is written. |
| u07-2.md:21,27,33,73 | SOFT | other | Several quoted exit stems differ from the actual question rows at `items.csv:814-816,844`. The changes preserve the central task, but leave two versions of supposedly exact wording. | Copy the live stems into field 3, retaining the separate stimulus and answer descriptions. |
| materials.csv:202 | SOFT | handoff | The question-board row includes the private record and says to retain it through 86, but its usage ends at 84. The Day 86 materials independently name the record, so a teacher still has a route to it. | Give the private assessment record its own materials entry through 86, leaving the question board's teaching dates unchanged. |

**Counts: 9 FIRM, 2 SOFT.**

**Data fixes for the lead**

- `materials.csv:203`, Clock kit, set `used_days` to `82 83 84 85`. Keep the restriction to blank faces on 85.
- `materials.csv:219`, Folded transfer, set `note` to “Fresh evidence and assigned question folded inside. Student revision page outside. Board routes for revision.”
- `materials.csv:202`, separate the private record from the question board and give the record its actual usage through 86.
- `ledger.csv:1269`, replace the federal navigation attribution with the museum navigation explanation actually used. `ledger.csv:1273`, replace the Thursday rollback with the Tuesday-to-Wednesday westward crossing.
- Record any additional repair handback only after its receiving day and occupied minutes have been settled. Keep the existing E84 filing row.

**For the layer above**

The shorter-calendar directions in `scope-and-sequence.md:152` and the full allocations at `s07.md:40,130` agree. Preserve them. If fresh follow-up for unresolved E86 errors cannot fit the protected response block, the lead needs to allocate that follow-up explicitly. No change to the assessed goals is warranted.

**For the layers below**

The day report identifies missing or incomplete repair routes, the missing Day 83 claim routine, omitted home materials and conflicting transfer preparation. Day 85 is unwritten. Its eventual page must receive E84, preserve the full assessment, collect both sheets and hand them to Day 86 with the component record.

**Checked / not checked**

- Checked the section plan, opener, three workshops, three exit cases, atlas, documents and folded transfer against the unit, relevant CSV rows and neighboring handoffs.
- Both verbose day-shape reports passed, with zero teaching days or plans off their engine.
- The full filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. The in-memory lesson checks for all ten pieces found no failures. `frame.py check` reported zero failures.
- Checked source identity and promised use against the local records. No external factual or rights review was undertaken in this handoff assignment. `sources.csv:290` still records the Danube plan as `browser check`.
- Did not assess rendered appearance, independently solve the questions or audit classroom pacing. No finding rests on outside factual memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-geography-and-ancient-civilizations-ii:7.2": {"courses/world-geography-and-ancient-civilizations-ii/u07-2/atlas.md": "d8e9de3bbf7d715d", "courses/world-geography-and-ancient-civilizations-ii/u07-2/case-82.md": "fca8423e0e58289b", "courses/world-geography-and-ancient-civilizations-ii/u07-2/case-83.md": "b0eae6900550c3e4", "courses/world-geography-and-ancient-civilizations-ii/u07-2/case-84.md": "ff29303eb1f4c575", "courses/world-geography-and-ancient-civilizations-ii/u07-2/documents.md": "852ad769cb9b155f", "courses/world-geography-and-ancient-civilizations-ii/u07-2/opener.md": "bfea73f2280eb679", "courses/world-geography-and-ancient-civilizations-ii/u07-2/transfer.md": "43f5bbaa98ed6e14", "courses/world-geography-and-ancient-civilizations-ii/u07-2/work-82.md": "2127244d8b891822", "courses/world-geography-and-ancient-civilizations-ii/u07-2/work-83.md": "4553f02cd3c85890", "courses/world-geography-and-ancient-civilizations-ii/u07-2/work-84.md": "554319ca000e886e", "docs/courses/world-geography-and-ancient-civilizations-ii/u07-2.md": "d8d8eca8c1418e92"}} -->
