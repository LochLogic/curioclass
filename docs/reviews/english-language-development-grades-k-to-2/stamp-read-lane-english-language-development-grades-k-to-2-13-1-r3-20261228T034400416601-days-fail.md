STATUS: FAIL  
Line: days english-language-development-grades-k-to-2 299-320

I read all 22 day files in order, including their teacher, home and student pages, and checked all 77 associated item rows and their wrong-answer rows. The regular part headings, minutes and Show lines agree with the section plan. The assessment cases are distinct from the teaching cases, and the regular conference schedule can accommodate 30 students. The day 316 alternate assessment directions and the day 301 credit need correction. Findings originating in the section report are counted there only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d316.md:14-16,78-80`, `visit317.md:8-12` | FIRM | lost | The 20-minute and combined-calendar paths require two scored visits using the 317 card and prompts. The card contains only the picture, and day 316 neither supplies the two prompts nor lists the day 317 teacher script as a dependency. The opener gives timing but no invitation or preference. A teacher working from this day and opener cannot administer the required `s13-I3a` and `s13-I4a` verbatim. This breaks LESSON-DAY.md:108-112,313-314 and the section's line 163. | Supply the exact screened teacher script with the 317 card through its teacher note or a separate teacher-only piece. Include neutral picture names, the popularity explanation, the side-count invitation, the triangle preference and question, the flip and restore instruction and the two separate judgments. Reference that script on 316 and 317. Provide the corresponding 319 script explicitly for short 320 as well. Keep the learner-facing charts unmarked. |
| `d301.md:17,90` | FIRM | content | The header declares `credit: ours`, while the Credit paragraph identifies the adapted sentence-study routine. `days.csv:302` and `s13.md:146` explicitly require the adaptation credit. LESSON-DAY.md:298-310 requires the header attribution for an adapted day. `lesson.py:2643-2644` omits an `ours` header from the generated footer, and none of the 301 item rows carries the adaptation credit. | Set the header to `credit: Adapted from EL Education K-5 Language Arts Curriculum (2017), Language Dive, CC BY 4.0, https://creativecommons.org/licenses/by/4.0/. Math sentences and pictures by Curio Class.` Keep the same attribution in the Credit paragraph. |
| `d306.md:42,50` | SOFT | content | The listener draws three connected edges of a rectangle or square. This supports the length and corner language, but the practice never explicitly closes the described outline before asking for a complete drawing clue. | Have the listener close the outline after the two guided corner turns, then verify its opposite edges against the original. Use the existing comparison time. |
| `d310.md:54,86`, `items.csv:859` | SOFT | key | The exit asks for a named group with the original rank. The simultaneous board records only the replacement stamp picture. It can establish which group was intended, but cannot distinguish a complete report from a child who named the picture and lost the rank. | Have each child secure the chosen stamp beside a mixed rank symbol or word. Continue to leave unheard speech blank and judge spoken wording only when heard privately. |
| `d313.md:54,86` | SOFT | handoff | The page scans all 30 children's first and intended towers but records only the six spoken reflections. The teacher can use the gestures to identify a reversal, yet Tomorrow does not distinguish those observations from the six individual reflections when selecting the next group. | State that the two-finger comparison supplies the rank observation for everyone. Record the explanation separately for the six heard. Route a reversed intended minimum to the existing day 314 rank repair. |
| `d320.md:95` | SOFT | handoff | “Guide pointing on day 321” leaves the receiving purpose implicit. `handbacks.csv:342` and `u14-1.md:141` make this optional use of the record during the art-shelf recall. All retry papers and repairs already finish on 320. | Replace the final sentence with “The grade 2 teacher may use these observations during day 321’s art-shelf recall. Return every retry today.” |

**Counts: 2 FIRM, 4 SOFT.**

| Day | FIRM | SOFT | Day | FIRM | SOFT |
|---|---:|---:|---|---:|---:|
| 299 | 0 | 0 | 310 | 0 | 1 |
| 300 | 0 | 0 | 311 | 0 | 0 |
| 301 | 1 | 0 | 312 | 0 | 0 |
| 302 | 0 | 0 | 313 | 0 | 1 |
| 303 | 0 | 0 | 314 | 0 | 0 |
| 304 | 0 | 0 | 315 | 0 | 0 |
| 305 | 0 | 0 | 316 | 1 | 0 |
| 306 | 0 | 1 | 317 | 0 | 0 |
| 307 | 0 | 0 | 318 | 0 | 0 |
| 308 | 0 | 0 | 319 | 0 | 0 |
| 309 | 0 | 0 | 320 | 0 | 1 |

**Data fixes for the lead:** The changes are listed in the section report. No additional item answer, wrong-answer or handback changes are required by the independent day findings.

**For the layer above:** The combined-calendar check, shortened exchanges, printing schedule and unit-plan timing discrepancies are listed in the section report. The day 317 Argue item is present and should remain.

**Checked / not checked:**

- All 22 regular schedules sum to 30 minutes. All corresponding section and day part headings and Show lines match. The 19 teaching days use the language engine with at least five independent minutes. The two Check days use their assessment exception. Day 320 supplies six independent minutes on the regular schedule and four on the 20-minute schedule, meeting the grade 1 percentage floor.
- The regular visit schedule accommodates 8 × 120 = 960 seconds on 317, 10 × 120 = 1,200 seconds on 318 and 12 × 120 = 1,440 seconds on 319, including four minutes during revision. The short visit counts total 2 + 6 + 8 + 9 + 5 = 30. The assessment access and absence appointments are separate from the regular period.
- The usual six-minute oral exit fits its stated sequence of 90 + 90 + 30 + 60 + 90 = 360 seconds. The standard five-minute return fits 30 + 90 + 60 + 120 = 300 seconds. The unfinished-paper path also fits 120 + 15 + 90 + 25 + 50 = 300 seconds. The exceptions requiring changes appear in the section report.
- Checked the day 298 return, every scheduled handback through 320, and the receiving day 321 plan. The day 321 lesson itself is unwritten. The receiving plan explicitly preserves the optional record use and requires no further repair.
- The scoped mechanical check returned zero failures. The sandbox prevented print rendering. The reported strip note on 302 is covered by the length strips in `materials.csv:624`.
- Student-page counts range from 15 to 22 words, and home blocks from 113 to 168 words. The opener and day directions require adult reading of the additional words and prompts. No required independent reading over 60 words was identified. Kit 21's teacher-prose ceiling applies under `voice.txt:1-4` and `lesson.py:602-608`.
- Checked adult cutting, seated pretend choices, personal-disclosure safeguards, private responses, language access and removal of supports. No separate safety FIRM found.

### Exit and assessment evidence

Each row identifies the teaching and the material searched for a same-question answer. The daily picture cards are in `u13-1/`. The suffix on each X item identifies its corresponding card.

| Item | Where taught | Answer and exposure check |
|---|---|---|
| X299 | `d299.md:32-44` | `x299.md:14` has three unmarked outlines. The triangle model teaches sides. The child selects the square independently. |
| X300 | `d300.md:32-42` | `x300.md:14` supplies a new strip. The fence and rectangle teach joins. No selection is marked. |
| X301 | `d301.md:36-50` | `study.md:12` uses tile rows. `x301.md:14` has fresh vehicle counts and six mixed parts. The true boat/bus order is not supplied. |
| X302 | `d302.md:36-50` | The rectangle and fence teach endpoints, joins and length. `x302.md:12` supplies an unmarked inward-corner patch. |
| X303 | `d303.md:36-50` | `models.md:19` and `art.md:12` give shelf facts. `x303.md:14` gives different button groups and empty response space. |
| X304 | `d304.md:36-52` | The chalk comparison teaches matching and extras. `x304.md:12` gives 10, 7 and 3. The four-mark gap between the shorter rows is unmarked. |
| X305 | `d305.md:36-50` | Shelf ranks are practiced across voices. `x305.md:12` supplies pears 3, plums 6 and apples 1. The two ranks are unsupplied. |
| X306 | `d306.md:36-50` | The drawing exchanges teach length and outline clues. `x306.md:12` supplies a fresh thin triangle behind the screen. Reading its proportions is the task. |
| X307 | `d307.md:32-50` | Club badges teach answering a choice with votes. `x307.md:12` uses flag patterns. The visibility preference supplies the proposition to answer, without prescribing the reply. |
| X308 | `d308.md:36-50` | The badge exchanges teach agreement and evidence. `x308.md:12` uses three different ribbon textures and counts. The speaker's reason leaves the reply open. |
| X309 | `d309.md:36-50` | The shared music map and independent bell label teach group-linked facts. `x309.md:14` provides blocks, rings and rods with blank spaces for two distinct facts. |
| X310 | `d310.md:36-50` | The hidden-listener report teaches replacing gestures with names. `x310.md:12` and the pointing statement intentionally supply the original rank. The child must repair its reference. See the SOFT evidence finding. |
| X311 | `d311.md:36-50` | The garden vote teaches replying and citing support. `x311.md:12` gives a new game vote. The hopscotch preference does not supply a chart-backed reply. |
| X312 | `d312.md:36-50` | The math cards and `dots.md:12` teach retaining two heard facts. `x312.md:13` is a teacher-only, fresh sign description. Retelling the heard facts is the assessed skill. |
| X313 | `d313.md:36-50` | The shelf examples teach the job of rank words. `self.md:12-14` asks for reflection. `x313.md:12` supplies new towers of 9, 5 and 2 without a marked minimum or model reflection. |
| X314 | `d304.md:38-52`, `d314.md:32-50` | Matching and labeling are established separately. `x314.md:14` shows cups 3, bowls 5 and plates 4. No particular comparison is supplied. |
| X315 | `d301.md:36-50`, `d315.md:36-50` | The earlier ordered strips and word swaps teach construction. `x315.md:12` gives six edges and nine mixed choices. No complete answer is printed. |
| X316 | `d306.md:36-42`, `d316.md:36-50` | Earlier length and position questions support the new question. `x316.md:8-12` hides the top edge and endpoints. A useful question remains for the child to formulate. |
| X317 | `d302.md:36-50`, `d305.md:36-50`, `d317.md:36-52` | Separate attribute and rank practice precedes `x317.md:12`. Its 5/2/4 tile display requires selecting the minimum and giving a drawable feature. |
| I1 | `d299.md:36-48`, `d300.md:38-50`, `d302.md:36-42` | `listen.md:14` has the four intended pairs. The lower-left big pentagon uniquely meets both clues. The clue is read twice without gestures. |
| I2 | `d301.md:36-42`, `d304.md:38-52`, `d314.md:36-54` | `mural.md:12-14` supplies 7 kite votes, 4 drum votes and 2 hat votes, with no completed comparison. The label remains unmarked for revision on 319. |
| I3a | `d302.md:36-50`, `d305.md:36-50`, `d310.md:36-42` | `visit317.md:12` gives hexagon 7, triangle 3, square 5. Six sides most and three least. The screened picture contains no rank labels. |
| I4a | `d307.md:36-46`, `d308.md:36-46`, `d311.md:36-46` | The triangle preference supplies no vote evidence. The child must answer it using `visit317.md:12`. The short 316 administration needs the missing script. |
| I3b | Same attribute, rank and audience teaching as I3a | `visit318.md:12` reverses the extremes with triangle 8, square 5, hexagon 2. Three sides most and six least. No model labels appear. |
| I4b | `d307.md:36-46`, `d308.md:36-46`, `d311.md:36-46` | The square preference is distinct from the evidence required on `visit318.md:12`. Agreement and disagreement remain possible. |
| I3c | Same attribute, rank and audience teaching as I3a | `visit319.md:12` gives square 6, pentagon 3, triangle 9. Three sides most and five least. No rank labels appear. |
| I4c | `d307.md:36-46`, `d308.md:36-46`, `d311.md:36-46` | The pentagon preference leaves the vote-supported reply open on `visit319.md:12`. |
| R320a | `d299.md:44-48`, `d320.md:37` | The moved-dot repair precedes `retrya.md:12`. The large oval beside the pocket is unmarked. |
| R320b | `d304.md:38-52`, `d320.md:38` | The chalk repair precedes the separate 12-note and 8-photo display in `retryb.md:12`. The gap of four is unmarked. |
| R320c | `d305.md:36-50`, `d320.md:39` | The changed shelf rows precede `retryc.md:12`. Its strings contain 7, 11 and 6 lights. Pointing to the first string does not reveal the correct middle string. |
| R320d | `d307.md:36-46`, `d311.md:36-46`, `d320.md:40` | The badge repair precedes the waves, zigzags and loops vote in `retryd.md:12`. The loops suggestion supplies no supporting vote fact. |

### Late leans

None within days 299-320. The listed grade 1 Argue warning belongs to unit 9. Here that form is retrieved subsequently in unit 13.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:english-language-development-grades-k-to-2:299": {"courses/english-language-development-grades-k-to-2/u13-1/d299.md": "b6d853df70c289ae"}, "day:english-language-development-grades-k-to-2:300": {"courses/english-language-development-grades-k-to-2/u13-1/d300.md": "7c1a204f429e1a52"}, "day:english-language-development-grades-k-to-2:301": {"courses/english-language-development-grades-k-to-2/u13-1/d301.md": "922784003790fabe"}, "day:english-language-development-grades-k-to-2:302": {"courses/english-language-development-grades-k-to-2/u13-1/d302.md": "4b4ce71946aa6809"}, "day:english-language-development-grades-k-to-2:303": {"courses/english-language-development-grades-k-to-2/u13-1/d303.md": "b841f66d04beb54d"}, "day:english-language-development-grades-k-to-2:304": {"courses/english-language-development-grades-k-to-2/u13-1/d304.md": "505b8f83437a8752"}, "day:english-language-development-grades-k-to-2:305": {"courses/english-language-development-grades-k-to-2/u13-1/d305.md": "fb4eb67531f4494a"}, "day:english-language-development-grades-k-to-2:306": {"courses/english-language-development-grades-k-to-2/u13-1/d306.md": "460d489920e17a45"}, "day:english-language-development-grades-k-to-2:307": {"courses/english-language-development-grades-k-to-2/u13-1/d307.md": "dd5d556c2e282301"}, "day:english-language-development-grades-k-to-2:308": {"courses/english-language-development-grades-k-to-2/u13-1/d308.md": "7048f0513e29eb2c"}, "day:english-language-development-grades-k-to-2:309": {"courses/english-language-development-grades-k-to-2/u13-1/d309.md": "93b118ac02448604"}, "day:english-language-development-grades-k-to-2:310": {"courses/english-language-development-grades-k-to-2/u13-1/d310.md": "7686274ba58467b9"}, "day:english-language-development-grades-k-to-2:311": {"courses/english-language-development-grades-k-to-2/u13-1/d311.md": "cbcc9728e8d99ff4"}, "day:english-language-development-grades-k-to-2:312": {"courses/english-language-development-grades-k-to-2/u13-1/d312.md": "a8cbc31d642aab73"}, "day:english-language-development-grades-k-to-2:313": {"courses/english-language-development-grades-k-to-2/u13-1/d313.md": "cc511a6ba32f90a3"}, "day:english-language-development-grades-k-to-2:314": {"courses/english-language-development-grades-k-to-2/u13-1/d314.md": "e24fd71472756c19"}, "day:english-language-development-grades-k-to-2:315": {"courses/english-language-development-grades-k-to-2/u13-1/d315.md": "8aac3a40cf0656d9"}, "day:english-language-development-grades-k-to-2:316": {"courses/english-language-development-grades-k-to-2/u13-1/d316.md": "e55b2530a3463ad2"}, "day:english-language-development-grades-k-to-2:317": {"courses/english-language-development-grades-k-to-2/u13-1/d317.md": "ea4d35e6013fa177"}, "day:english-language-development-grades-k-to-2:318": {"courses/english-language-development-grades-k-to-2/u13-1/d318.md": "ecf38671cb39ed6b"}, "day:english-language-development-grades-k-to-2:319": {"courses/english-language-development-grades-k-to-2/u13-1/d319.md": "dd42ba2f5de512c2"}, "day:english-language-development-grades-k-to-2:320": {"courses/english-language-development-grades-k-to-2/u13-1/d320.md": "d66547e94fff98f4"}} -->
