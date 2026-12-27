STATUS: FAIL
Line: days physical-education-grades-k-to-2 151-160

I read days 151 through 160 in order, the complete unit and section plans, all 15 accompanying pieces, the relevant course records, and the applicable teaching and assessment rules. The movement sequence builds coherently, the two games retain their distinguishing features, and the assessment covers the planned skills. Three FIRM findings remain concerning shortened periods, the time available for private dictation, and the order of unfinished assessment work and feedback. The days need a fix round before final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d151.md:35-65,87; recurring through d160.md | FIRM | timing | `scope-and-sequence.md:331-332` promises a 20 to 25 minute version retaining every day and the closure watch. The three-minute cuts do not deliver that version. Even allowing the entire opening to shrink to two minutes, day 151 needs 2 + 2 + 4 + 8 + 2 + 3 = 21 minutes after dropping longer calls. On day 152 the six-minute handback alone exceeds the shortened two-minute opening. Day 159 needs at least 2 + 18 + 2 + 2 + 2 = 26 minutes even if setup and prompts share two minutes. Its assessment has no optional part. | Resolve the shorter-period rule above the days. Provide a counted alternative for the shorter timetable that preserves feedback, independent work and every assessment response. For day 159, retain the full assessment sitting or authorize a split sitting. Carry the approved timing into each affected day. |
| d157.md:67-75; d158.md:47-51 | FIRM | one-adult | The two-child dictation route consumes 2 children × 2 panels × 45 seconds = 180 seconds of the available 180 seconds on both days. On 157 the teacher must also give the second prompt after the first panel and clarify unclear marks. On 158 the three minutes must end with folded cards collected before two full minutes of play. The latter already fills the five-minute independent block, including six 20-second lane visits in the cleared room. The same conflict remains after dropping the optional round. This breaks `lessons.txt` points 8, 12 and 22. | Guarantee one two-panel dictation in the three-minute block, using 90 seconds. Reserve the remainder for prompts, clarification and collection while other children work independently. Name a separate private sitting of 90 seconds per additional child before feedback on 157 and before scoring on 158. Preserve the full independent practice block. |
| d159.md:97; d160.md:30-44 | FIRM | handoff | Day 159 promises unfinished responses before individual feedback. Day 160 gives the six children from 158 their freeze feedback in minute one, then takes the first open answer in minute two. A child among those six who still owes the travel performance or cue recall can hear the very cue being assessed. Covering their paper does not protect the spoken response. | Check for unfinished responses before giving any relevant cue. Use the first minute for an outstanding response, then give the six private cues in a reserved minute after those children have finished. Keep the remaining four minutes for up to four 45-second responses, with unrelated movement for everyone else. Complete additional open responses separately before releasing relevant pictures or feedback. |
| d154.md:41; d157.md:41 | SOFT | ladder | The two look-backs name days 76 and 142, both omitted on the 64-session path (`scope-and-sequence.md:320-321`). The underlying skills have other practice opportunities, so this does not leave a missing skill. | Add a short-path reminder to demonstrate choosing and signaling a feeling on 154 and yielding the lead on 157. Refer to the retained practice on 151 and 153 respectively. |
| d159.md:97; d160.md:38,60 | SOFT | handoff | `materials.csv:163` specifies private picture feedback on the back of the movement slip. Day 159 tells the teacher to write a strength and priority without specifying the picture. Day 160 supplies a private return and practice, but a beginning reader may need the teacher to interpret the written cue. | Specify a small picture or familiar cue symbol beside the written priority on the reverse. Keep movement and welcome feedback separate as required by `handbacks.csv:275`. |
| d159.md:107 | SOFT | content | The student goal drops the recall half of the section plan's day 159 goal at `u14-1.md:270`. The actual assessment still checks recall. | Use “I can show my play and recall my cues.” Trim the separate space reminder if needed to retain the student-page word ceiling. |

**Counts: 3 FIRM, 3 SOFT.**

Recurring findings are counted once, on the first affected day.

| Day | FIRM | SOFT |
|---|---:|---:|
| 151 | 1 | 0 |
| 152 | 0 | 0 |
| 153 | 0 | 0 |
| 154 | 0 | 1 |
| 155 | 0 | 0 |
| 156 | 0 | 0 |
| 157 | 1 | 0 |
| 158 | 0 | 0 |
| 159 | 1 | 2 |
| 160 | 0 | 0 |

**Data fixes for the lead:** In `handbacks.csv:274`, retain the 158 to 160 handback and its one minute. Amend the note to “Give six private cues of ten seconds while all step, after each recipient has completed related assessment responses. Keep open work covered.” No assessment item, key or standard change is indicated.

**For the layer above:**

- `scope-and-sequence.md:331-332` needs an explicit shorter-period arrangement for this unit. The 18-minute check rotation plus two minutes each for opening, water, cool-down and closure already totals 26 minutes. A 20-minute period cannot preserve that assessment by shortening the warm-up and cool-down alone. The timetable or split-sitting decision belongs to the lead.
- `u14-1.md:239,255` should carry the revised dictation capacity and additional sitting described above. Preserve the card revision and single scoring opportunity.
- `u14-1.md:308` should put completion of outstanding responses ahead of related personal feedback. Its current order creates the same conflict as day 160.

**Checked / not checked:**

- Both requested `dayshape.py report` commands completed. No finding named section 14.1 or days 151 to 160. The three reported day faults concern days 73, 75 and 76.
- `lesson.py check` could not finish because the read-only sandbox supplied no writable temporary directory. `frame.py check physical-education-grades-k-to-2` returned zero failures. Direct read-only calls to `lesson.check_day` returned zero failures across these ten days, with one NOTE about unwritten day 161. Printed page and slip fit remain unverified.
- All ten day files match their section blocks for timed headings, role order, `Show:` counts, `drop_first` and `look_back`. All total 30 minutes. The teaching days provide retrieval, a whole-class signal check with a teacher response, and movement or station practice. Check and Respond days use their respective exceptions.
- The ordinary 159 rotation balances at 35 + (5 × 25) + 6 + 14 = 180 seconds per five, six times. The cue-sign interval overlaps individual confirmations as specified. The paper sequence gives 60 + 3 + 50 + 3 + 50 + 14 = 180 seconds. The 158 circle watch gives 6 × (100 + 20) = 720 seconds. The 64-session route transfers day 154 feedback to 156 and the omitted resets to 158.
- All referenced pieces exist. The day headers match the corresponding `days.csv` safety, supplies, kind, school day and section fields. Every section item ID appears on its assigned day. Student-page counts range from 12 to 58 words, with shared reading specified. Home blocks run 17 to 19 minutes. Teacher prose fits the applicable Kit 21 ceiling.
- The incoming day 150 reminder is retrieved on 151. The outgoing six-child reminder is present in `u15-1.md:125`. Day 161 itself is unwritten.
- Checked the map pointers, rule pictures, blank reflection panels, blank assessment slip and private record for factual agreement and exposed answers. No art-quality judgment was made. No same-question answer was found in the ordinary student materials or demonstrations. The unfinished-response exception is reported above.

**Exit and assessment evidence**

| Item | Teaching evidence and answer-exposure check |
|---|---|
| X151 | d151:39-53 teaches changes and stopping. The exit moves the caller left and removes the travel picture. |
| X152 | d152:37-53 practices pace changes and controlled stops. The shortened single-switch call is reserved. |
| X153 | d153:43-55 teaches the exchange. The isolated chaser picture supplies no return route. |
| X154a, X154b, X154c | d154:39-55 teaches settling, preference and play mode. The rhythm corner and extra round are fresh, with pictures covered. |
| X155 | d154:39 and d155:37-53 teach settling and reentry. The double knock is reserved. |
| X156a, X156b | d156:43-59 teaches the two observations separately. The changing side-touch task supplies a new experience. |
| X157a, X157b | d156:43-59 and d157:39-63 establish movement details and the chosen turn. The blank card contains no completed example. |
| E1a, E6 | d153:43-55 and d155:53 teach the outside route, continuing play and welcoming. Day 158 moves the mark and withholds greeting prompts. |
| X158 | d151:43-53 and d152:45-53 teach the pace change and stop. Day 158 reserves the unexpectedly early turn. |
| E1b, E1c | d151:39-53 and d152:37-49 teach travel and recalling a cue. Day 159 changes caller position and order, counts without the game name and hides practice aids. |
| E2a, E2b | d151:39-43, d153:39 and d157:41 teach the game-place connections. Day 159 removes the map and matched choices. |
| E3 | d154:45-59 and d157:53 teach shared movement. The first slip panel is blank. |
| E4a, E4b | d154:45-55 and d158:45,67 teach preference and play mode. The second panel and adjacent response space contain no model. |
| E5a, E5b | d156:43-59, d157:63-75 and d158:37-49 establish the original evidence and revision. Day 159 scores that same card once. |
| X160 | d160:48-64 rehearses the movement priorities. The new starting spot and removal of reminders preserve the independent retry. |

**External source checks**

- The [Incheon school play guide, p. 141](https://www.ice.go.kr/upload/board/1198/2022/02/1644821364084.pdf#page=141) supports advancing during the spoken phrase and stopping at the caller's turn. The [Mexican education ministry's school songbook, p. 39](https://bdchamakes.sep.gob.mx/dgme/vigente/preescolar/PREE-CANTOS-JUEGOS-CANCIONERO-P-001-054%20BAJA%20SG.pdf#page=39) supports the circle, pursuit and role changes. The pages distinguish their classroom variations.
- The exact [National Folk Museum entry](https://folkency.nfm.go.kr/en/topic/detail/11956) and [Mexican primary PE guide](https://www.gob.mx/cms/uploads/attachment/file/106812/guia-edu-primaria.pdf#page=76) were inaccessible through the web tool. Browser check remains for those citations. The separate sensitivity read was not inspected.
- Checked the [2024 PE indicators](https://shapeamerica.org/standards/pe/new-pe-standards/), [Natural Earth outlines](https://www.naturalearthdata.com/downloads/110m-cultural-vectors/110m-admin-0-countries/) and [reuse terms](https://www.naturalearthdata.com/about/terms-of-use/), [Nova Scotia safety guidance](https://curriculum.novascotia.ca/sites/default/files/documents/resource-files/Physical%20Education%20Safety%20Guidelines%20%282021%29%20EN.pdf#page=60), including its activity-room appendix, and [CDC heat guidance](https://www.cdc.gov/heat-health/risk-factors/heat-and-athletes.html).
- The anticipated errors are marked from memory in the supplied records. Timing judgments here use the written allocations and arithmetic. Classroom performance and actual preparation times remain untested.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:physical-education-grades-k-to-2:151": {"courses/physical-education-grades-k-to-2/u14-1/d151.md": "e9d615853a68f8d1"}, "day:physical-education-grades-k-to-2:152": {"courses/physical-education-grades-k-to-2/u14-1/d152.md": "eb0abdef375c7c93"}, "day:physical-education-grades-k-to-2:153": {"courses/physical-education-grades-k-to-2/u14-1/d153.md": "b33ae938cd7f5a45"}, "day:physical-education-grades-k-to-2:154": {"courses/physical-education-grades-k-to-2/u14-1/d154.md": "4cd2bc1fe3c4a7a1"}, "day:physical-education-grades-k-to-2:155": {"courses/physical-education-grades-k-to-2/u14-1/d155.md": "4347b98c40befb70"}, "day:physical-education-grades-k-to-2:156": {"courses/physical-education-grades-k-to-2/u14-1/d156.md": "400fe33bc4fe0c5a"}, "day:physical-education-grades-k-to-2:157": {"courses/physical-education-grades-k-to-2/u14-1/d157.md": "55102126fd63d982"}, "day:physical-education-grades-k-to-2:158": {"courses/physical-education-grades-k-to-2/u14-1/d158.md": "3165243aef5afa69"}, "day:physical-education-grades-k-to-2:159": {"courses/physical-education-grades-k-to-2/u14-1/d159.md": "e5f51c8e68573f1b"}, "day:physical-education-grades-k-to-2:160": {"courses/physical-education-grades-k-to-2/u14-1/d160.md": "1a5b058074cb05c0"}} -->
