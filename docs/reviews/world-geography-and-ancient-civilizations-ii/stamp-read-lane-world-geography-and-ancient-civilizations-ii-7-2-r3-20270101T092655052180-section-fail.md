STATUS: FAIL
Line: section world-geography-and-ancient-civilizations-ii 7.2

I read the complete section plan, all 13 non-day pieces, the unit plan, the applicable course rules and the supporting CSV rows. I cross-checked days 82 through 86 and the preceding map instruction for alignment and handoffs. The teaching sequence, clock calculations and map-reading tasks are substantially sound. Three FIRM findings remain before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `documents.md:37–45,55`, `u07-2.md:51,198–199` | FIRM | content | The assessment supplies an answer to its own historical question. Item 4a2 asks when and how Greenwich's meridian became the longitude reference. Students already hold S, which identifies the government delegates, the 1884 conference and the adoption of Greenwich as the initial longitude meridian. They encounter S directly below R before turning to T. This breaks the same-question copying rule in `AGENTS.md:114–119`. The independent astronomy and modern-reference requirements do not remove the disclosed historical answer. | Separate S from R at preparation. Put the answer to 4a2 on a numbered response slip collected before releasing S for the closing claim. Keep P and R available for the claim. Preserve all ten navigation components, all three source excerpts and the existing scoring demands. Update the print, collection and home directions together and budget the exchange within the assessment. |
| `u07-2.md:218–220`, `opener.md:47–49` | FIRM | one-adult | The overlap route promises to lead every widespread row together, but reserves only three five-minute sequences. For example, in a class of 30, 11 students can have assessment priority A and another 11 priority I, with 11 students also carrying both G and M from day 84. Each exceeds one third. The stated sequence costs 30 + 60 + 60 + 120 + 30 = 300 seconds per row. Four teacher-led rows require 1,200 seconds against 900 available. Parallel written work leaves one promised common repair without the teacher. `s07.md:130` requires widespread repair within the fifteen minutes. | Provide an explicit four-row branch. Give each assessment priority five minutes and split the remaining five between the two depot errors. For each depot error allow 15 seconds to switch, 30 to contrast, 30 to correct, 60 for the fresh retry and 15 to check. Keep both depot prompts and checks separately covered. Specify the parallel written work for students outside each turn. Carry this branch into the opener and day 86. |
| `u07-2.md:9–10` | FIRM | content | The quoted standard verbs do not match the anchor. `UNIT-PLAN.md:137` requires the exact verb. The [Massachusetts framework, page 100](https://www.doe.mass.edu/frameworks/hss/2018-12.pdf#page=100) uses “Identify” and “give” for T4a.4 and “demonstrate,” “distinguish,” “describe” and “use” for T4a.2. “Explain” and “Read” come from the repository's paraphrases, explicitly identified as original wording in `data/standards/ma-hss-2018.txt:5`. | Quote “Identify” and “give” for T4a.4. Quote “demonstrate,” “distinguish,” “describe” and “use” for T4a.2. Retain the stronger explanatory tasks and the existing course goals. |
| `atlas.md:31` | SOFT | content | The scale diagram's accessible label identifies schematic practice, but the visible SVG labels give only the bar distance and “segment.” `s07.md:42` asks that the schematic measurement be identified as practice. The spoken directions do supply this distinction. | Label the visible segment “Practice” and retain the spoken direction identifying the separate practice segment. This preserves the reading count. |
| `opener.md:78`, `items.csv:957` | SOFT | content | The park-petition case asserts that everyone agrees, then expects students to reject that assertion as unsupported. The correction routine supplies context, but the wording blurs the difference between a reported claim and an established observation. | Change the second sentence of `s07-P86-35` to “One runner claims everyone agrees.” Retain the refusal and the existing distinction between a request, a decision and public consent. |
| `u07-2.md:246` | SOFT | other | The outstanding-work list still calls for preparation of pieces now present, checking of offsets already recorded in `sources.csv:301`, and completion of a sensitivity study recorded as done in `s07.md:171`. | Distinguish completed source registration and prepared pieces from the remaining print, writing-time and classroom checks. Retain the untested timing qualification. |

Counts: 3 FIRM, 3 SOFT

**Data fixes for the lead**

- `materials.csv:218`, `Europe assessment`, replace the note with “Two large duplex sheets with P, Q, R and T. Prepare a numbered 4a2 response slip and a separate S card. Collect the slip before issuing S. Collect and return both sheets and the slip.”
- `handbacks.csv:156`, from 85 to 86, include the numbered 4a2 response slip in the returned assessment materials. Keep the original component marks and five-minute return.
- `items.csv:957`, `s07-P86-35`, change the stem to “Three runners request later park hours. One runner claims everyone agrees. Retry after the park office refuses. What does each voice establish?” Raise its version from 1 to 2.
- No changes to standards coverage, scored answers, day goals or progression rows.

**For the layer above:** none. The unit's prescribed assessment content and fifteen-minute response allocation can be retained. The section needs different handling of the evidence and overlapping repairs.

**For the layers below**

- `d085.md:14,24–48,56–60,77` needs the revised issue, collection and return sequence for S and 4a2. Include preparation and exchange time and preserve access to P and R.
- `d086.md:39–43` needs the four-row branch above. Also clarify the two-need branch. It currently assigns two minutes to verification and one to comparison, accounting for 180 of the final 300 seconds. Specify two minutes **per correction** and one minute to compare, matching the section plan.
- `d086.md:51` refers to day 82's plan for the response to slurs. Put the immediate stop and private follow-up on the teacher page or opener, consistent with `LESSON-DAY.md:313–314`.

**Checked / not checked**

- Both required `dayshape.py report` runs returned zero deviations. The reports covered 124 teaching plans and 81 teaching days. Check and Respond retain their separate shapes.
- The requested filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. A second run without browser printing had not finished at reporting time. Direct read-only checks using `lesson.py`'s day and piece checking functions found zero failures across the five days and thirteen pieces. The fallback `frame.py check` returned zero failures.
- **Engines and time.** Days 82 and 83 total 8 + 9 + 5 + 18 + 5 + 5 = 50 minutes. Day 84 totals 7 + 6 + 9 + 18 + 5 + 5 = 50. Removing the five-minute share leaves 45 on each. The first five independent minutes accommodate the repair group and leave thirteen solo minutes. Day 82's opening totals 60 + 40 + 180 + 20 + 30 + 30 + 90 + 30 = 480 seconds. The three board rounds on 84 take 3 × (15 + 90 + 15) = 360 seconds, leaving three minutes for paired reversal and verification. Each teaching day has retrieval, a named show and teacher response, independent evidence and an exit.
- **Assessment and response.** Day 85 allocates 5 + 45 minutes, with 7 + 6 + 14 + 12 + 6 = 45 for the assessment. Day 86 allocates 5 + 15 + 20 + 10. Ordinary Groups takes 60 + 3 × (120 + 160) = 900 seconds. The transfer scan takes 30 × 10 = 300 seconds alongside 60 + 120 + 30 + 60 + 30 = 300 seconds of student work. Both days require the full period.
- **Marking.** Day 82 takes 30 × 40 seconds = 20 minutes. Days 83 and 84 take 30 × 30 seconds = 15 minutes each. Day 85 takes 30 × (55 × 15 + 255) seconds = 540 minutes. The nine evening blocks are explicit. Classroom feasibility and marking speed remain untested.
- **Reading and print.** Using `lesson.words()` after inserting the item stems, the two assessment pieces count 130 and 270 words, exactly 400 together. Checked assigned practice and transfer routes, visible response spaces, source credits and the three principal atlas SVGs. Browser pagination, physical handwriting fit, actual copier throughput and classroom delivery were not verified.
- **Safety and access.** Checked the paper cylinder, strips, teacher preparation of cut slips, independent recording, dictation, private feedback, written alternatives and restrictions on personal disclosure. No additional safety finding.

**Question-by-question teaching and disclosure check**

| Evidence | Teaching lines | Where the answer was checked |
|---|---|---|
| X82 | `u07-2.md:130–132` | `work-82.md:13–47`, `boards-82.md:15–19`, `case-82.md:13–19`. The district and shipping testimony are fresh. |
| X83 | `u07-2.md:153–155` | `work-83.md:15–33`, `case-83.md:13–23`. The retained reading gives 30° east. The separate crossing subtracts one day. |
| X84 | `u07-2.md:176–178` | `work-84.md:17–39`, `case-84.md:13–22`. Wednesday 13:00 and Tuesday 23:00 are correct. |
| E1a | `u07-1.md:92–94,164` | `atlas.md:25–39`. Checked the nine leaders against the locator, relief map and key. |
| E1b | `u07-1.md:92–94,115–118` | `atlas.md:27,41`. The supported southerly direction is accepted. |
| E1c | `u07-1.md:22,92–96,114–115,164` | `atlas.md:27,41`. Traced the Rhine to the North Sea. |
| E1d | `u07-1.md:92,164` | `atlas.md:27,41`. Traced the Danube to the Black Sea. |
| E1e | `u07-1.md:92,95,114–115` | `atlas.md:31,41`. Three 120-kilometer lengths give 360 kilometers. |
| E1f | `u07-1.md:141,162–165` | `atlas.md:33–43`. Checked the matched terrain, climate and population cells. |
| E2a | `u07-1.md:115–117` | `atlas.md:47–53`. Austria, Vienna and Graz have the required roles. |
| E2d | `u07-1.md:114–117` | `atlas.md:47–53`. Vienna reads approximately 48° N, 16° E. |
| E2f | `u07-1.md:115–118` | `atlas.md:47–53`. The Vienna to Budapest relationship supports northwest from Budapest. |
| E2g | `u07-1.md:115–117` | `atlas.md:47–53`. The supplied sentence leaves two new map facts to the student. |
| E3 | `u07-1.md:138–142,161–165` | `atlas.md:27–37`, `documents.md:25–35`. The captions provide evidence. The student must supply the causal links, distinct outcomes and limit. |
| E4a | `u07-2.md:130–132` | `documents.md:51–55`. The rotation explanation and civil exception must be supplied. |
| E4a2 | `u07-2.md:130,153` | `documents.md:37–45,55`. Historical selection answer disclosed as reported above. |
| E4a3 | `u07-2.md:153–155` | `work-83.md:15–19`, `documents.md:51–55`. Harrison's example and the retained-time method are taught. |
| E4a4 | `u07-2.md:153–155` | `documents.md:51–55`. The fresh four-hour difference gives 60° west. |
| E4a5 | `u07-2.md:153–155` | `documents.md:53–55`. The Pacific sketch supports location. Both crossing rules must be supplied. |
| E4b | `u07-2.md:176–178` | `documents.md:57–67`. Independently calculated Tokyo Monday 07:00, Cairo Monday 00:00 and Mexico City Sunday 16:00. |
| E5 | `u07-1.md:139–142,162–165`, `u07-2.md:130–132,230` | `atlas.md:27–37`, `documents.md:25–49`. The student must connect physical evidence, prior use, purpose, an alternative and authority limits. |
| X86a–g | `u07-1.md:92–95,114–118,162–165`, `opener.md:53–61` | Checked each assigned slip against `transfer.md:15–17`. North, both coordinates, three roles, ridge, Reed Bay, 90 kilometers and the cross-layer relationship are supported. |
| X86h–i | `u07-1.md:138–142`, `opener.md:62–63` | `transfer.md:19`. Checked the orchard explanation and 85 versus 30 residents per equal square. |
| X86j–m | `u07-2.md:153–155,176–178`, `opener.md:65–72` | `transfer.md:21–25`. Checked retained time, westward advancement, Saturday 01:30 and the historical timekeeper. |
| X86n–p | `u07-2.md:130–132,153`, `opener.md:71–78` | `transfer.md:27–29`. Checked shared civil time, the deliberately incorrect ferry chart and the committee's limited authority. |
| X86q–r | `u07-2.md:153–155`, `opener.md:67–70` | `transfer.md:21`. The retained reading gives 15° east and identifies longitude. |
| X86s–u | `u07-2.md:130–132,153`, `opener.md:74–77` | `flaps-86.md:24–26` and their individual item rows. Checked international timekeeping, agreement on zero and cultural rank. |
| X86v | `u07-1.md:139,161–162`, `opener.md:64` | `flaps-86.md:27`, `items.csv:1117`. The separate road closure leaves East Pass available and requires a consequence of the detour. |

**Outside evidence**

- The [1884 conference proceedings](https://www.gutenberg.org/cache/epub/17759/pg17759-images.html) support Evans's alternatives, Sampson's shipping and chart account, Fleming's representation of Canada, Janssen's proposal and the two Final Act excerpts. The [French mapping institute's historical account](https://geodesie.ign.fr/quelle-est-la-difference-entre-le-meridien-de-greenwich-et-le-meridien-de-paris) supports the Paris mapping and transport summary.
- Checked the historical and physical explanations against [Greenwich's prime meridian account](https://www.rmg.co.uk/stories/time/what-prime-meridian-why-it-greenwich), [Harrison's H4 collection entry](https://www.rmg.co.uk/collections/objects/rmgc-object-79142), [longitude and solar noon](https://www.rmg.co.uk/stories/time/what-longitude), [international time metrology](https://www.bipm.org/en/time-metrology), [civil time boundaries](https://www.nist.gov/pml/time-and-frequency-division/local-time-faqs), [date-line crossings](https://www.timeanddate.com/time/dateline.html) and [Polynesian wayfinding](https://hokulea.com/polynesian-wayfinding/).
- Recalculated both dated city sets with the installed time-zone database. The cited [2025b archive](https://data.iana.org/time-zones/releases/tzdata2025b.tar.gz) was not independently unpacked.
- The indexed [Danube basin management plan](https://www.icpdr.org/sites/default/files/nodes/documents/ic231_drbmp_update_2021_final_clean.pdf#page=7) supports the population and water-use summary. Direct PDF access failed. The [basin commission's separate account](https://www.icpdr.org/tasks-topics/tasks/river-basin-management/joint-programme-measures/danube-watch-1-2016-new-plan) corroborates it. The [Rhine freight report](https://www.inland-navigation-market.org/chapitre/2-transport-fluvial-de-marchandises/?lang=en) supports the industry and transport relationship.
- Compared the selected population and climate values with unit field 5 and the source ledger. I did not independently extract the [population grid](https://ec.europa.eu/eurostat/cache/interactive-publications/regions/2025/vis/regl-animation/pop_5000m.csv) or [climate raster](https://doi.org/10.6084/m9.figshare.21789074.v2).
- Anticipated student errors remain predictions from memory, as the plan states. No FIRM finding rests on a remembered classroom outcome.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-geography-and-ancient-civilizations-ii:7.2": {"courses/world-geography-and-ancient-civilizations-ii/u07-2/atlas.md": "3eafd91b03059296", "courses/world-geography-and-ancient-civilizations-ii/u07-2/boards-82.md": "1fff8e297b058185", "courses/world-geography-and-ancient-civilizations-ii/u07-2/boards-86.md": "80ffb197fd642d0c", "courses/world-geography-and-ancient-civilizations-ii/u07-2/case-82.md": "568b572512694ade", "courses/world-geography-and-ancient-civilizations-ii/u07-2/case-83.md": "25e330bc1d0a7bce", "courses/world-geography-and-ancient-civilizations-ii/u07-2/case-84.md": "d13aab7701ba0d40", "courses/world-geography-and-ancient-civilizations-ii/u07-2/documents.md": "d4fb1c826153399b", "courses/world-geography-and-ancient-civilizations-ii/u07-2/flaps-86.md": "c964b98d21503964", "courses/world-geography-and-ancient-civilizations-ii/u07-2/opener.md": "8c30fe131627db2d", "courses/world-geography-and-ancient-civilizations-ii/u07-2/transfer.md": "b6a5b53cd769eb09", "courses/world-geography-and-ancient-civilizations-ii/u07-2/work-82.md": "6e738a139060c727", "courses/world-geography-and-ancient-civilizations-ii/u07-2/work-83.md": "516101343c2759f5", "courses/world-geography-and-ancient-civilizations-ii/u07-2/work-84.md": "01cb9f7ebe1cbf4e", "docs/courses/world-geography-and-ancient-civilizations-ii/u07-2.md": "c4e2a76ba4cb0076"}} -->
