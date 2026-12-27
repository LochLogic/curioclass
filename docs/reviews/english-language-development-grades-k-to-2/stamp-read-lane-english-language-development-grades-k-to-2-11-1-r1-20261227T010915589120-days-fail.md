STATUS: FAIL  
Line: days english-language-development-grades-k-to-2 249-272

I read all 24 day files in order, including their headers, teacher instructions, home versions, student pages and Tomorrow sections. All 24 ordinary schedules total 30 minutes and match the section’s part headings, minutes and Show lines. The teaching days contain visible retrieval and teacher action on the class response. Four additional FIRM findings remain at the day layer. The section-level faults are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d254.md:14-15,26,38,42`, `d255.md:14-15,26,50` | FIRM | lost | The teacher must set out cups, cloths and books and demonstrate passing, returning and gathering. The return also uses a mat. Neither day’s materials nor `materials.csv:508` supplies those objects. The job pictures do not supply the physical objects the instructions require. | Add the reusable objects and a paper mat to the kit, with a quantity for the teacher and any handling pairs. Alternatively, explicitly use the existing card pictures and mimed movements throughout, including the teacher demonstration and repair. |
| `d258.md:56,74` | FIRM | content | The classroom and home demonstrations write and say “Our Town.” `items.csv:722`, `s11-X258`, specifies “Town Walk.” The assessed demonstration consequently has two different scripts in the day and key. This breaks the required agreement of copied data. | Change both day-page occurrences to “Town Walk.” Retain road, houses, park and naming in that order. Keep the existing item and key. |
| `d263.md:40-46` | FIRM | timing | The seven-minute main round tells partners to do Tell and Ask, switch, then repeat the exchange with the park. Each complete exchange costs 2 children × 3 turns × 45 seconds = 270 seconds. Two cost 540 seconds, exceeding 420 by 120 seconds before changing pictures. Dropping the extra round leaves the same overrun. | Run one six-turn exchange using the lake or mountain for the first teller and the park for the second. Allow 4½ minutes for turns, 30 seconds to switch views and two minutes to point to evidence, hear questions and reset. Keep the separate optional round. |
| `d272.md:51-53,81-83` | FIRM | handoff | The page collects and immediately returns the plans. The section requires collection and after-class inspection. `handbacks.csv:295` assigns the flag map or private cue to day 273’s first minute. Tomorrow omits that return. Thirty marks × 10 seconds = five minutes after class, so the papers must remain available. | Collect the flag plans, keep them for marking and place them or the appropriate private cue in folders. Name the day 273 first-minute return in Tomorrow. Keep the instruction that no further repair is owed. |
| `d250.md:66-70`, `d251.md:68-72`, `d258.md:68-72` | SOFT | ladder | The home Say prompts precede the model or demonstration they ask about. The expected responses identify the intended moment, but the written order invites the parent to ask too early. | Move each Say line inside Try immediately after its relevant model sentence or drawing move. |
| `d252.md:54,72` | SOFT | content | The key’s directions explain that the lower panel is the same water seen from far above. The day calls it an inset without delivering that orientation. A child unfamiliar with map insets could treat the two drawings as different places. | Say the neutral orientation from `s11-X252` before asking the water-name question, in both rooms. |
| `d258.md:82`, `d259.md:80` | SOFT | engine | The Words and supports paragraphs offer place-description frames during the two recount lessons. The actual demonstrations and time cards provide the necessary sequence language. | Give the four time links and the next-event question as the practice supports. Keep the specified withdrawal before independent recounting. |
| `d263.md:50` | SOFT | engine | The independent drawing refers to a partner asking what guards the entrance. It is unclear whether that question has already been asked when the five solo minutes begin. | Pose it at the end of Partners, then require the drawing and link without further partner assistance. |
| `d269.md:44-54` | SOFT | one-adult | The visiting pairs are told to practice when free, but the three complete rounds are specified only for the other ten pairs. The visiting pairs have enough time for one complete round, with interruptions. | Give each visiting pair a six-turn sequence to resume after its visit, followed by a changed picture and detail question if time remains. |
| `d271.md:62-66` | SOFT | other | The home visit includes the two oral prompts, but it gives the parent no concise description look-for. Item 3 belongs to day 269 in the ledger, so the home assessment’s automatically included day 271 item is the recount. | Add the place-first, visible-detail and higher-entry comparison look-fors to the parent’s private instructions. Include a reminder to judge the recount against the actual four moves. |

**Counts: 4 FIRM, 6 SOFT**

The following counts assign each repeated finding to its first affected day.

| Day | FIRM | SOFT | Day | FIRM | SOFT |
|---|---:|---:|---|---:|---:|
| 249 | 0 | 0 | 261 | 0 | 0 |
| 250 | 0 | 1 | 262 | 0 | 0 |
| 251 | 0 | 0 | 263 | 1 | 1 |
| 252 | 0 | 1 | 264 | 0 | 0 |
| 253 | 0 | 0 | 265 | 0 | 0 |
| 254 | 1 | 0 | 266 | 0 | 0 |
| 255 | 0 | 0 | 267 | 0 | 0 |
| 256 | 0 | 0 | 268 | 0 | 0 |
| 257 | 0 | 0 | 269 | 0 | 1 |
| 258 | 1 | 1 | 270 | 0 | 0 |
| 259 | 0 | 0 | 271 | 0 | 1 |
| 260 | 0 | 0 | 272 | 1 | 0 |

**Data fixes for the lead**

- `materials.csv:508`, `atlas kit` — if retaining physical props, append “Days 254 and 255. One reusable cup, two cloths, one book and one paper mat per handling pair, plus the teacher demonstration set.” The current `days.csv` supply cells already reference the kit.
- No change to `s11-X258` or `handbacks.csv:295`. The day files should follow those rows.
- Apply the section report’s separate materials and item changes once.

**For the layer above**

The shorter schedule and Respond allocation require the section and unit decisions recorded in the section report. The absent day 273 page is future work. Its absence itself was not counted as a failure.

### Exit and assessment evidence

I checked each prompt against its teaching, the day’s spoken examples, student-facing print, available cards, and the relevant source or demonstration. The table records the teaching location and the particular material checked for an answer.

| Item | Teaching evidence | Answer exposure and key check |
|---|---|---|
| X249 | `d249:36-42` | Garden edge and park route differ from `view249`. The lower-left bend surrounds the hill. |
| X250 | `d250:36-42`, social studies `d051:28-34` | Hill model and separate boat and position cues precede the new lake message. `view250` has blank spaces. |
| X251 | `d251:36-44` | Hill and river substitutions teach the relation. `view251` and shuffled speech require reconstruction. |
| X252 | `d251:38`, `d252:36-42` | The six-card practice teaches the names. `view252` has no printed answer. See the orientation note. |
| X253 | `d253:36-44` | Fence, seed and watering practice differs from the guide-and-tents message. `view253` supplies category icons. |
| X254 | `d254:36-42` | Passing and returning are contrasted. `view254` upper left depicts moving supplies onto the shelf. |
| X255 | `d255:36-42` | The cloth and garden actions teach the job form. `view255` shows the fresh marker action. |
| X256 | `d256:36-42` | Park and rake strips teach both page parts. `view256` leaves both hill-page spaces empty. |
| X257 | `d257:36-42` | Cliff captions precede the unseen road photograph. The key accepts other visible facts, including the broken road. |
| X258 | `d258:36-44` | The gate build teaches four links and asking back. The new demonstration and mixed icons require retelling. Correct the title discrepancy. |
| X259 | `d258:38-44`, `d259:36-42` | The park sequence teaches the links. Separate symbols are recalled before the fresh drawing. `view259` has no order numbers. |
| X260 | `d260:36-42` | Hidden tents teach usable location clues. `view260` supplies a different riverbank scene. |
| X261 | `d261:36-42` | The tent label models the audience change. `view261` requires explaining the child’s own new label. |
| X262 | `d256:36-42`, `d262:36-42` | The shared garden page teaches heading and caption placement. `view262` leaves the visitor’s heading and two captions empty. |
| X263 | `d263:36-42` | Fence endpoint and location questions teach the distinction. `view263` shows the walker facing the water. |
| X264 | `d264:36-42` | The shop and shovel model differs from the fruit stall. The host descriptions support both isolated views. |
| X265 | `d265:32-50` | The garden openings teach the effect of a named topic. The lake telling and private judgment are new. |
| X266 | `d256:36-42`, `d262:36-42`, `d266:36-42` | Both mountain compositions support a heading, label and descriptive detail. The completed practice material is cleared. |
| X267 | `d255:36-42`, `d267:36-42` | Separate place and action practice precedes the new combined picture message. |
| X268 | `d258:38-44`, `d268:36-52` | The child’s own order governs the answer. The witness evidence needs the additional sets identified above. |
| X269 | `d264:36-42`, `d269:36-44` | The bank supplies isolated pictures. The tower-island composition is fresh. |
| I1 | `d249:36-38`, `d251:38` | Checked all four `listen.md` panels. Only upper right satisfies both heard clues. |
| I2 | `d254:36-42`, `d255:36-42`, `d256:36-42`, `d262:36-42`, `d266:50-52` | `map.md` contains the two streams, one bridge and separate actions. It supplies no completed labels. Both observations have teaching. |
| I3 | `d253:44`, `d255:42`, `d264:36-42`, `d269:36-44` | Checked both rows of all three private card sheets. Each pair supports a visible difference. The exact comparisons are absent from classroom models. |
| I4 | `d258:38-44`, `d259:36-42`, `d268:36-52` | All three classroom builds match the keyed orders. The teacher guide must remain private. The finished sketches do not encode order. |
| R272a | `d249:36-38`, `d272:37` | The separate garden plan has two gates. The right gate is far from the shed. |
| R272b | `d265:36-42`, `d272:37` | The spoken fact leaves the mountain topic to supply. |
| R272c | `d255:36-42`, `d272:37` | The winding action differs from the modeled seed job. |
| R272d | `d258:38-44`, `d272:37` | The garden build teaches linking actions. The fresh sequence includes the transient bell tap. |

### Late leans

None applies to days 249-272.

**Checked / not checked**

- All 24 ordinary part totals are 30 minutes. The main partner exchange costs six × 45 seconds = 4½ minutes in parallel. Day 260’s two one-minute drawings and half-minute comparison bring that round to exactly seven minutes.
- On 269, ten visits cost 16 minutes 40 seconds. With the two-minute build they use 18 minutes 40 seconds of the 19-minute rotation. Each visiting pair retains 19 minutes minus two minutes, two 100-second visits and five solo minutes, or 8 minutes 40 seconds together. The specified stagger avoids the visits. Days 270 and 271 provide 18 and 17 minutes respectively for the same ten visits.
- The assessment paper marking estimate is accurate at 30 × 40 seconds = 20 minutes. Day 271 names the longer marking load.
- Checked retrieval, Show responses and teacher moves, individual tasks, public-pass and communication supports, frame withdrawal, exit participation, handbacks, home routes and the student reading requirement. The adult-read directions and picture responses do not require independent reading over the course limit.
- Checked the incoming day 248 return against day 249 and the outgoing day 272 ledger obligation. The assessment repair groups A-D appear on day 272 despite the informational notes on 270 and 271.
- Both requested day-shape reports contain no finding for these days. The frame check returned zero failures. The ordinary lesson check could not create temporary print files. The print-disabled course-range check returned zero failures in 24 days, and the filtered repository rerun reported zero failures on all 70 in-scope files. Physical print fit remains unverified.
- Checked the [cliff photograph](https://www.usgs.gov/programs/cmhrp/news/photo-roundup-coastal-change-hazards), [road photograph](https://www.usgs.gov/media/images/damage-yellowstone-national-park-north-entrance-road-due-june-2022-flooding) and [sentence-study reference](https://el-education-production.s3.amazonaws.com/media/documents/CurriculumTools_SupportingEnglishLanguageLearners_0119.pdf#page=6). No classroom trial, independent language review or full blind key read was performed. No finding relies solely on memory.

**Fixed and re-checked: none** (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:english-language-development-grades-k-to-2:249": {"courses/english-language-development-grades-k-to-2/u11-1/d249.md": "6c43e1e3dc05299c"}, "day:english-language-development-grades-k-to-2:250": {"courses/english-language-development-grades-k-to-2/u11-1/d250.md": "6cd272f3e0165106"}, "day:english-language-development-grades-k-to-2:251": {"courses/english-language-development-grades-k-to-2/u11-1/d251.md": "d4ae52a55ed81fe3"}, "day:english-language-development-grades-k-to-2:252": {"courses/english-language-development-grades-k-to-2/u11-1/d252.md": "41c0fcc8ef71b19e"}, "day:english-language-development-grades-k-to-2:253": {"courses/english-language-development-grades-k-to-2/u11-1/d253.md": "4644b86b1b67c608"}, "day:english-language-development-grades-k-to-2:254": {"courses/english-language-development-grades-k-to-2/u11-1/d254.md": "6f593b716688133c"}, "day:english-language-development-grades-k-to-2:255": {"courses/english-language-development-grades-k-to-2/u11-1/d255.md": "379f005534fbef8b"}, "day:english-language-development-grades-k-to-2:256": {"courses/english-language-development-grades-k-to-2/u11-1/d256.md": "844d9ccc2a9f32cb"}, "day:english-language-development-grades-k-to-2:257": {"courses/english-language-development-grades-k-to-2/u11-1/d257.md": "b488a54b597b8e68"}, "day:english-language-development-grades-k-to-2:258": {"courses/english-language-development-grades-k-to-2/u11-1/d258.md": "1f7dffce92491ebb"}, "day:english-language-development-grades-k-to-2:259": {"courses/english-language-development-grades-k-to-2/u11-1/d259.md": "54bb14d08585db2e"}, "day:english-language-development-grades-k-to-2:260": {"courses/english-language-development-grades-k-to-2/u11-1/d260.md": "71d97abdcb252b9b"}, "day:english-language-development-grades-k-to-2:261": {"courses/english-language-development-grades-k-to-2/u11-1/d261.md": "9d1dfad331165099"}, "day:english-language-development-grades-k-to-2:262": {"courses/english-language-development-grades-k-to-2/u11-1/d262.md": "d5d1b3471a3669af"}, "day:english-language-development-grades-k-to-2:263": {"courses/english-language-development-grades-k-to-2/u11-1/d263.md": "cc91e18a5d603a4b"}, "day:english-language-development-grades-k-to-2:264": {"courses/english-language-development-grades-k-to-2/u11-1/d264.md": "e44792ad37b73de1"}, "day:english-language-development-grades-k-to-2:265": {"courses/english-language-development-grades-k-to-2/u11-1/d265.md": "26827d8690115fba"}, "day:english-language-development-grades-k-to-2:266": {"courses/english-language-development-grades-k-to-2/u11-1/d266.md": "a7cca4d596a4a59b"}, "day:english-language-development-grades-k-to-2:267": {"courses/english-language-development-grades-k-to-2/u11-1/d267.md": "93db0e65afd044e6"}, "day:english-language-development-grades-k-to-2:268": {"courses/english-language-development-grades-k-to-2/u11-1/d268.md": "e871ae6959403c18"}, "day:english-language-development-grades-k-to-2:269": {"courses/english-language-development-grades-k-to-2/u11-1/d269.md": "eec7e99fbe062c09"}, "day:english-language-development-grades-k-to-2:270": {"courses/english-language-development-grades-k-to-2/u11-1/d270.md": "e615a9a3fc0f47b6"}, "day:english-language-development-grades-k-to-2:271": {"courses/english-language-development-grades-k-to-2/u11-1/d271.md": "e3232d521353993e"}, "day:english-language-development-grades-k-to-2:272": {"courses/english-language-development-grades-k-to-2/u11-1/d272.md": "8eb803766ca03e78"}} -->
