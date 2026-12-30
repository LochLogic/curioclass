STATUS: FAIL
Line: section biology 9.3

## Reader: clock (its own verdict: fail)

I read the full section plan, all ten supporting pieces, the unit plan and the applicable course rules and records. The ordinary 50-minute schedules and their 45-minute versions add up. The combined day has two unresolved timing problems. One adult cannot provide the offered paper scribing support during the scheduled draft checks, and the transition into the final ticket has no seconds assigned. The section needs a fix before final reading.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/biology/u09-3.md:228,242; courses/biology/u09-3/d137.md:86,92 | FIRM | one-adult | The combined route offers dictated responses and a scribe. During the 600-second draft the teacher coaches for 120 seconds, then checks 30 drafts at 15 seconds each, including movement. That occupies 570 seconds before the final 30 seconds for returns. A student needing the teacher to transcribe the draft cannot produce it before that student's feedback turn. The supplied report example is 113 words. Even using the entire final 30 seconds would require transcribing 226 words per minute and would miss the feedback deadline. | Specify independent accessible entry for the combined route where the student can use it. Where a human scribe is required and only one adult is available, retain the two teaching days and reserve the regular drafting interval after coaching for transcription. State this condition in the section plan, opener and combined instructions before the teacher chooses the calendar. |
| docs/courses/biology/u09-3.md:230; courses/biology/u09-3/d138.md:63,67 | FIRM | timing | The combined bid uses 225 + 15 + 90 + 30 + 60 = 420 seconds, all seven minutes. The preceding minute already uses 20 + 30 + 10 = 60 seconds. The regular route explicitly needs 15 seconds to close work, cover displays and reveal E138. The combined route still has the starting-count response open and permits one panel at a time. Including that switch takes 435 seconds, bringing the combined lesson to 50 minutes 15 seconds. | Use 15 seconds to close the starting comparison and reveal E138, 210 seconds for the independent bid, 15 to switch, 90 for the separate response, 30 to check and 60 to collect. This totals 420 seconds. Change the section plan and day 138 combined instructions together. |
| docs/courses/biology/u09-3.md:228; courses/biology/u09-3/report.md:17-23 | SOFT | other | The combined route names a reusable cue grid. No such grid appears in the pieces, day 137 materials or Combined packet row. The 450-second circuit consumes the entire 450-second allocation. Direct annotation could work, but the teacher should know what to mark before starting and how the draft stays available to its writer. | Replace the grid instruction with a direction to underline one evidence link and write one short cue directly in the draft margin at the student's desk. Have students draft that link first and leave the margin clear. State that the draft stays with its writer. |
| docs/courses/biology/u09-3.md:67,230; courses/biology/u09-3/d138.md:96 | SOFT | timing | Private filing before day 139 is required on both calendars. The ordinary marking allowance is fully occupied by 30 × 30 = 900 seconds. The combined allowance is fully occupied by 30 × (20 + 30) = 1,500 seconds. Neither route budgets the subsequent sorting into private folders and removal before transfer. The return can happen outside instructional time, so this does not establish a classroom overrun. | Add a separate three-minute preparation allowance before day 139 for 30 numbered returns at six seconds each. State where students privately file the papers before entry and where those papers remain during transfer. |

Counts: 2 FIRM, 2 SOFT

Data fixes for the lead: none. The proposed combined bid change preserves the correction interval recorded in `handbacks.csv`.

For the layer above: none. The 50-minute consolidation remains possible with the transition corrected and an explicit accommodation condition.

For the layers below: Day 136 has a separate timing fault in the search check. Days 134 and 138 have materials and timing clarifications below. The combined scheduling findings are counted here once.

Checked / not checked:

- Checked all six ordinary schedules, all six 45-minute schedules, the combined 137/138 schedule and the home schedules. No separate once-a-week schedule is specified.
- Checked preparation, repair branches, individual scans, simultaneous pairs, independent work, collection, marking and the availability of supporting materials for 30 students.
- Checked the paper-only safety arrangements. No unsafe physical procedure was found.
- Ran `python -B -X utf8 scripts/dayshape.py shape --course biology` to establish the course minutes and floors. Mechanical checks were assigned to the other readers.
- Timing estimates are desk calculations, untested in a classroom. No outside factual claims or memory-derived sources were needed for this assigned scope.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all ten non-day pieces, the unit plan and the relevant course rules and data rows. The questions generally preserve the distinction between invented trials and published evidence. One exit does not elicit everything its unit key requires. The searchable collection and its index agree on all 21 indexed terms.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/biology/u09-3.md:47-49` | FIRM | key | E137 asks for a formally cited recommendation using three ingredients. Unit plan `s09.md:121` additionally requires paraphrasing the access mechanism and acknowledging the comparison's causal limits. A student can quote the excerpt accurately, compare eight species with three, recognize the higher cost and recommend another trial without explaining what the comparison cannot establish. That satisfies the printed question but misses two unit requirements. The combined-day correction explicitly checks the causal limit at `u09-3.md:230`. | Replace the final instruction with “Write a formally cited recommendation. Explain the fisheries account’s habitat mechanism in your own words, compare the trial results, address the cost objection and explain what the comparison cannot establish.” Carry those requirements into the item key. |
| `courses/biology/u09-3/collection.md:15,25,33,57` | SOFT | content | The collection calls both federal web accounts undated. The [fisheries account](https://www.fisheries.noaa.gov/west-coast/science-data/dam-removals-elwha-river) displays a June 20, 2025 update and the [recycling account](https://www.epa.gov/recycle/recycling-basics-and-benefits) displays a June 22, 2026 update. Neither date necessarily identifies original publication. Students practicing citation cannot distinguish an unavailable publication date from an available revision date. | Retain “undated” for original publication if that is the chosen convention. Add the labeled update dates to the citation records and corresponding displays, then update the searchable date entries consistently. |
| `docs/courses/biology/u09-3.md:53-55` | SOFT | key | E138 asks students to address two omissions. The key specifies a common comparison period and a decision about whether access is mandatory. The question leaves those dimensions implicit. Earlier work establishes upkeep and constraint screening, so the underlying reasoning is available. | Ask “Rewrite the justification to explain how you would compare the complete costs and how fishing access would affect which bids qualify.” Retain the accepted equivalent lifetime comparison. |

Counts: 1 FIRM, 2 SOFT

Data fixes for the lead:

- `items.csv:854`, `s09-X137`, replace the final sentence of `stem` with the revised instruction above. In `steps` require an accurately credited paraphrase of the access mechanism, the species comparison, the cost objection, a causal limitation and a qualified recommendation. Retain alternative supported conclusions and consistent citation formats. Align `wrongs.csv:915` and `handbacks.csv:217` with those requirements.
- If adopting the citation clarification, add the labeled revision dates to `sources.csv:76,78`, B9-3 and B9-5, and synchronize the citations in the collection, passage index, habitat excerpt and relevant sample answers.
- If adopting the E138 clarification, synchronize `items.csv:855`, `s09-X138`, with the revised instruction.

For the layer above: At `docs/courses/biology/s09.md:121`, make the existing paraphrase and causal-limit requirements explicit in the printed E137 question. Preserve the existing performance requirements.

For the layers below: The days report identifies additional scoring and question faults on days 133, 135 and 138. Carry the revised E137 wording through both teaching calendars and the home version.

Checked / not checked:

- Checked the section's six exit questions against their unit requirements, source passages, teaching cases, reserved information and corresponding item rows.
- Verified B9-1, B9-2 and B9-6 against the [Tribe’s government account](https://www.elwha.org/departments/tribal-government/), [restoration overview](https://www.elwha.org/departments/natural-resources/river-restoration/) and [city water account](https://cityofpa.us/265/Water-Utility).
- Verified B9-3 through B9-5 against the fisheries and recycling accounts linked above and the [geological survey shoreline description](https://www.usgs.gov/media/images/evolution-shoreline-around-elwha-river-mouth). Verified the H2 editorial correction against [Public Law 102-495, section 1](https://www.govinfo.gov/content/pkg/STATUTE-106/pdf/STATUTE-106-Pg3173.pdf#page=1).
- Verified the conditional vegetation mechanism against [B9-18, Vegetated Filter Strip](https://www.epa.gov/system/files/documents/2021-11/bmp-vegetated-filter-strip.pdf#page=1) and runoff transport against [B9-10, Soak Up the Rain](https://www.epa.gov/soakuptherain/soak-rain-whats-problem).
- The error hypotheses are identified as from memory in the plan. Invented records were checked for internal agreement, without treating them as observed river conditions.
- Mechanical checks, general timing and handoffs were excluded by the assigned reader scope. No unsafe question found.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all ten supporting pieces, the unit plan, the relevant course rules and ledger rows, and the surrounding handoffs. The two design revisions, research trace, report and assessment submission have identifiable destinations. Two promises need repair before the final read, concerning persistent error B and written feedback on the combined calendar.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u09-3.md:65,148,151 | FIRM | handoff | The promised error B repair distinguishes individual abundance from species richness. Day 135's warm-up does that once. Its four-minute follow-up only pairs a claim with an outcome. A student who still counts individuals as species has no second task that checks that distinction. `wrongs.csv:912,1017` identifies precisely this miss. | Reserve the first minute of the existing four-minute comparison group for persistent B. Give a fresh pair of equal-sized samples containing different numbers of species. Require both totals and both richness counts before linking the priority to the measured result. Carry this into d135.md:55 and the item ledger. |
| u09-3.md:228 | FIRM | handoff | The combined route promises a reusable cue grid for written draft feedback before editing. No section piece supplies it. `materials.csv:209` omits it from the Combined packet, and `handbacks.csv:201` records only the ordinary next-day return. The assessment Component grid is reserved for day 139 under u09-3.md:21. | Supply a reusable teacher cue grid with short, actionable source-link and reasoning cues. Include it in combined preparation and specify how the cue reaches each draft by drafting minute ten. Record the alternate same-day return in the Report handback note. Preserve the ordinary next-day route. |
| u09-3.md:17,238 | SOFT | handoff | The plan still describes section 9.2 as planned only. Its written days and pieces now supply the original prediction, test, diagram and advice. The fallback remains useful, but the description obscures which records already exist. | Name the existing Version log, Feature tests, Reach plots and Feedback diagram. Retain the fallback for missing individual records. |
| opener.md:23-25 | SOFT | lost | The section supply list omits Ranked comparison and Passage index, both required for the instructional sequence. The day headers recover them. | Add both printed titles to the opener's supply list. |

Counts: 2 FIRM, 2 SOFT

Data fixes for the lead:

- `handbacks.csv:201`, Report, retain the ordinary return fields. Append to `note` that on the combined calendar the teacher marks drafts from drafting minute 2:00 to 9:30, returns them by 10:00 and students use the cue during the following two editing minutes.
- `materials.csv:209`, Combined packet, add the reusable teacher cue grid to the preparation note. If supplied as a separate master, add its own room-level materials row for day 137.
- Add `s09-P135-7` as a practice item for the persistent B comparison, with a matching `wrongs.csv` row coded B. For example, compare eight fish of two species with eight fish of five species. Require equal abundance and unequal richness.

For the layer above: none.

For the layers below: Day 134 separates the ranking from the promised Version log without specifying how the two records remain linked. Its time strip also lacks preparation instructions. See the days report. The two section-level FIRMs require corresponding day-page changes and are counted here only.

Checked / not checked:

- Checked all six plan blocks, 36 timed parts, exit references, practice references, named routines, supplies, retained work, repair destinations and both calendars.
- Checked the five indexed source selections against the supplied Offline collection. The indexed matches agree, and the reserved Habitat excerpt is absent from that collection.
- Both verbose day-shape reports returned no findings for section 9.3 or days 133-138.
- The ordinary lesson check stopped because the sandbox has no usable temporary directory. The print-disabled course check returned zero failures for all six days and ten pieces. `frame.py check biology` returned zero failures.
- Outside-source verification, independent question solving and classroom timing were outside this reader's assignment. No findings rely on outside knowledge or memory. The error hypotheses themselves are marked from memory in `errors.csv:91-95`.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:9.3": {"courses/biology/u09-3/accounts.md": "9677eafe1affdc8c", "courses/biology/u09-3/collection.md": "78354d6ffe93fe31", "courses/biology/u09-3/crossing.md": "fd0ad52ea810fc9c", "courses/biology/u09-3/habitat.md": "6be955c246daa925", "courses/biology/u09-3/opener.md": "1ba1b5b89f5497b6", "courses/biology/u09-3/passage-index.md": "758afb034de4bbe0", "courses/biology/u09-3/ranking.md": "08ba9f5f4736e947", "courses/biology/u09-3/report.md": "256a91aabd989947", "courses/biology/u09-3/trace.md": "71dacc15296bcdbb", "courses/biology/u09-3/trials.md": "218efba5f4445d98", "docs/courses/biology/u09-3.md": "d8a2d575ecf8721a"}} -->
