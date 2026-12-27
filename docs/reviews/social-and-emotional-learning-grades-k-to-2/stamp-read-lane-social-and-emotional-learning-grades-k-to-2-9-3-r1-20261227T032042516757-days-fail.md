STATUS: FAIL  
Line: days social-and-emotional-learning-grades-k-to-2 89-93

I read days 89 through 93 in order, including their headers, teacher and student pages, home blocks, shorter paths and hand-offs. I traced each scored question to instruction and checked the material available when it is asked. Three additional FIRM findings stand on the day pages. The home versions of the assessment and retry lose necessary scene information, and the final paper return has no counted time. The four faults originating in the section plan are counted there only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d092.md:77,106–110`, `read92.md:26–34` | FIRM | content | The home adult follows the numbered reading order. Row 3 presents spreading water. Row 4 is blank and asks only “What fix can Ren start?” Neither the home block nor the adult reading order tells the parent to reopen the paper-square picture. The key at `key4.md:17` requires recovering the square. The classroom instructions at `d092.md:50` contain the missing direction. A child answering the apparent water question could give a sensible answer that fails the intended item. | Add an adult-only direction immediately before row 4 to cover the water and reopen only the paper-square picture from row 1, hiding its size mark. Before row 5 reopen only the water picture. Carry both directions in the home block or its named adult reading order. Keep the item stems unchanged. |
| `d093.md:79–87` | FIRM | lost | Section field 3 at `u09-3.md:57–71` requires one fresh scene and one matching prompt. The home block says to read a matching scene but supplies no scene descriptions. The home generator at `scripts/lesson.py:2539–2543,2579–2586` supplies named item stems and answers, not the classroom scene introductions at `d093.md:63–69`. For example, X93a asks only “How big is this problem?” and X93i asks for a refusal without supplying the badge request. `exit: master` also suppresses the generated ticket at `scripts/lesson.py:2708`. | Tell the parent to use the assigned picture from View retry with blank scrap. Supply the six short scene introductions in an adult-only reading list referenced by the home block, including the exact adult-only badge request. Identify the corresponding question numbers and tell the adult to use just one. Retain the hidden models and independent response. |
| `d093.md:19,69,71–73` | FIRM | handoff | The page promises to mark and return every retry privately later that day before disposal. `handbacks.csv:93` gives the return zero minutes. Thirty slips × 20 seconds = 600 seconds, exactly the stated ten minutes for marking. The 20-minute lesson is also fully allocated. Neither allowance includes returning the marked slip, locating the cue and acting on it. This breaks `lessons.txt` point 27. | Name a separate same-day two-minute return before disposal. Preload the marked slips in private folders after marking. Give everyone 30 seconds to open and find the cue, 60 seconds to replay the step privately and 30 seconds to close and return the slips. Record the separate return in the hand-back row. |
| `d089.md:18,31,41` | SOFT | other | The opening names day 42's refusal card, while the materials provide the new Refusal and puzzle roles sheet. The old card is recorded as planned only in `ledger.csv:923`. The available no symbol and spoken model can support the retrieval. | Specify that the teacher covers the other panels and uses the first “No” panel of Refusal and puzzle roles when the older card is unavailable. |
| `d090.md:18,20,39` | SOFT | other | The teacher uses the talk turn card, but the materials and dependencies omit it. The adult can still demonstrate waiting through the final word orally. | Add Talk turn and I-statement to the materials and its `u09-2/talk.md` dependency. Use only the separated talk turn panel. |
| `d090.md:20,37–39` | SOFT | timing | The four-sessions-short print direction assigns the second opening exchange to the bow offer, while the body still directs two road exchanges. Taken cumulatively this would require 60 + 3 × 90 = 330 seconds before the shelf and listening prompts, exceeding the 300-second opening. The print direction supplies a workable replacement. | Say explicitly in the body that the bow exchange replaces the second road exchange on this path. Keep one road exchange and one offer exchange. |
| `d091.md:57,105–106` | SOFT | one-adult | The student page gives only “Make shapes. Try another way.” The nine-minute waiting task would be easier to sustain with a visible sequence. | Include the three independent design challenges proposed in the section report, using the existing work space and pieces. |
| `d091.md:78–80` | SOFT | key | The home adult gets the observation prompts as ordinary prose. Only the arch exit uses item references, so the generated question-and-answer table omits the observation criteria for items 1, 2 and 3. The classroom key does contain them. | Direct the adult to the private Problem key 3 for the observation criteria, or reference the existing item IDs in the home block so the answer table includes them. Keep the answers from the child. |
| `d092.md:19,42–44` | SOFT | one-adult | The six-child tape cohort has the correct three-minute allocation. The other 24 children have picture preview only, with no sequence for keeping earlier responses concealed or sustaining the full interval. | Have the 24 silently locate the numbered pictures in order, using their covers and leaving every response space untouched. Return to row 1 when called. |
| `d093.md:38–40,46–51` | SOFT | handoff | The display repair covers both artists' space, but the day does not expressly model a consequence for each artist before the choice, as the G repair at `u09-3.md:79` specifies. The display and the telescope retry still give this group a repair opportunity. | At the board example say that one artist gains room and the other loses room if the first takes the whole board. Have both results named before dividing the space. |

**Counts:** 3 FIRM, 7 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 89 | 0 | 1 |
| 90 | 0 | 2 |
| 91 | 0 | 2 |
| 92 | 1 | 1 |
| 93 | 2 | 1 |

**Data fixes for the lead:**

- `days.csv`, day 90, append `Talk turn and I-statement` to `supplies` and `courses/social-and-emotional-learning-grades-k-to-2/u09-2/talk.md` to `leans_on`. Add `90` to the corresponding `materials.csv` row 377 `used_days` and `sources.csv` row 285 `days`.
- `handbacks.csv:93`, retain the retry IDs and same-day destination. Change `minutes` from `0` to `2` and describe the private return after marking, with the 30/60/30-second split. Use the repository's supported placement for a separate return and distinguish it from the five-minute independent task.
- No scored stem, key, wrong-answer or standard changes are needed.

**For the layer above:** The four section-level findings apply to the corresponding day pages. The unit's day 91 allocation can be preserved by subdividing the existing headings as described in the section report.

**Checked / not checked:**

- **Engines.** Day 89 uses a listening-card scan and reset at line 49. Day 90 scans alternatives and retries misses at line 45. Day 91 checks every speaker switch at line 43. Day 92 is the Check exception and additionally checks sight lines at line 38. Day 93 scans and redirects each private match at line 40. All five have a teacher move. The early partner release on days 89 and 90 remains the section-level I2 finding.
- **Minutes.** The printed totals are 5 + 4 + 3 + 2 + 3 + 3 on day 89, 5 + 1 + 7 + 2 + 3 + 2 on day 90, 1 + 1 + 2 + 4 + 9 + 3 on day 91, 3 + 3 + 13 + 1 on day 92 and 3 + 4 + 4 + 2 + 5 + 2 on day 93. Each totals 20. The home blocks total 15, 15, 20, 20 and 17 minutes respectively.
- **One adult.** Day 90's main partner work uses 90 + 30 + 270 + 30 = 420 seconds. Item 3 uses 30 + 60 + 15 + 45 + 30 = 180 seconds per cohort. Three cohorts of eight on day 91 and one of six on day 92 account for all 30 children. The independent retained records make parallel responses possible. Day 92's pictured page uses 2 + 2 + 1 + 1 + 2 + 2 + 3 = 13 minutes. Its marking allowance is 30 × 2 = 60 minutes over two evenings.
- **Short paths.** The combined teaching session totals 5 + 4 + 5 + 3 + 3 = 20 minutes. The shared Application totals 2 + 4 + 2 + 10 + 2 = 20, with three groups of ten taking nine minutes and one minute for changes. The shared Check and Respond totals 2 + 12 + 5 + 1 = 20. The shortened day 93 observation conflict is counted in the section report.
- **Hand-offs.** Checked day 88's search strips into 89, both tile bubbles into 90, the delayed gate and arch responses into 93, the remaining six exchanges into 92, the assessment into 93 and the day 94 goal in `days.csv`. Day 94's lesson file is unwritten, so its receiving page could not be checked.
- **Safety and access.** Checked adult-only pressure, pictured food and hazards, movement through figures, private responses, passing, disclosure instructions, the three-mark scale, bilingual family note and disposal directions. No scored task requires personal disclosure. The teacher reads or signs all student text. No independent reading assignment exceeds the course limit.
- **Checks.** Both engine reports had no finding in scope. The full lesson check stopped on the unavailable temporary directory. The read-only course-scoped check found zero failures, with NOTES on numerical references, the separate response day and unwritten day 94. The frame check passed. Printed dimensions and classroom performance were not tested.

**Question-by-question teaching and answer check**

The references below identify the teaching move and the materials examined for a supplied answer. All day references are within this course. The teacher keys were treated as private.

| Scored question | Where taught | Where the answer was checked |
|---|---|---|
| X89a | `d089.md:47–53` | Tile and Kit panels, leader token, spoken model and student page. The road model supplies a general invitation on a different puzzle. |
| X89b | `d089.md:49–61` | Min panel, tile gap, second bubble and loose signs. No placement is supplied. |
| X90 | `d089.md:45,53`, `d090.md:43–49` | Gate picture, adult pressure line and drawing prompt. The child still has to show distance, reporting and the trusted listener. |
| E1 | `d089.md:47–57`, `d090.md:39,51` | Blank boat outline, pieces and spoken leader direction. No invitation or listening step is supplied. |
| E1b | `d089.md:49–57`, `d090.md:51–59` | Boat pieces and switched token. The child supplies the suggestion. |
| E2 | `d089.md:45,53`, `d090.md:43–49` | Marker tray and adult request. No refusal or alternative is given. |
| E2b | `d089.md:45,53`, `d090.md:49` | Tray and second action prompt. No destination or report is supplied. |
| E3 | `d083.md:43–45`, `d086.md:43` | Pencil, ruler, punch and tape views, neutral size spaces. No matched helper or size is printed. |
| E3b | `d086.md:43–45`, `d087.md:49–55`, `d088.md:49–53` | All four object views, blank exchange record, mixed signs and hidden reply. No completed I-statement is supplied. |
| E3c | `d086.md:45,53`, `d088.md:49–53` | Each live reply and the final blank row. Each reply adds a constraint while leaving a fair ending to the child. |
| X91a | `d089.md:47–53`, `d090.md:51` | Arch, lead token, loose block and blank response. No invitation is given. |
| X91b | `d089.md:49–57`, `d090.md:51–59` | Changed token and loose block. The picture is the stimulus for a placement idea. |
| E4 | `d083.md:43–45` | Paper square, chair and neutral size strip. |
| E4b | `d083.md:45`, `d086.md:43` | Two artist views, spoken shared-marker fact and neutral size strip. |
| E4c | `d083.md:45`, `d084.md:47–53` | Water picture, spoken walkway fact and neutral size strip. |
| E4d | `d083.md:39–45`, `d084.md:41` | Square view and blank fourth row. The classroom reopens the right scene. The home routing defect is reported above. |
| E5 | `d083.md:45,49`, `d084.md:39–43,53` | Reopened water picture and blank bubble. The adult helper and actual request remain to be supplied. |
| E5b | `d083.md:49–55`, `d084.md:55–57` | Puppet and paper shapes. No offer is printed or spoken for the child. |
| E6 | `d083.md:47,55`, `d085.md:47–53` | Scraps and tray. The unfinished job is pictured without its first action. |
| E7 | `d086.md:45,53`, `d088.md:49–53` | Two stencil views and blank ending. Both artists' access must be composed. |
| E8 | `d086.md:47–49`, `d088.md:43–53` | Initial label distribution and hypothetical choice. No result for Sol is shown. |
| E8b | `d086.md:47–49`, `d088.md:49–53`, `d089.md:37–39` | Ren's empty view and second response space. The child gives Ren's result. |
| E8c | `d086.md:47–49,61`, `d088.md:51–61` | Two possible choices and covered predictions. Either decision is permitted after predicting. |
| E9 | `d089.md:45,53`, `d090.md:43–49` | Closed cubby, sticker picture and adult request. No refusal or alternative is provided. |
| E9b | `d089.md:45,53`, `d090.md:49` | Covered first answer and blank action space. No departure or report is supplied. |
| E10 | `d089.md:47–53`, `d090.md:51` | Sun puzzle and leader token. No invitation is provided. |
| E10b | `d089.md:49,53`, `d090.md:39,51–55` | Blank next-move space and covered invitation. No listening mark is given. |
| E10c | `d089.md:49–61`, `d090.md:51–59` | Follower token and sun gap. The child gives a fitting suggestion. |
| X93a | `d083.md:43–45`, `d093.md:38,46` | Loose railing view and size prompt. The ceiling model is a different case. |
| X93b | `d084.md:39–43`, `d085.md:37–39`, `d093.md:46` | Railing picture and request prompt. No complete railing call is supplied. |
| X93c | `d083.md:39–47`, `d093.md:46` | Open book and empty mat. The child supplies the fix. |
| X93d | `d085.md:47–49`, `d093.md:46` | Open-book situation and unaided-start prompt. No action is given. |
| X93e | `d083.md:49–55`, `d093.md:46` | Puppet and knot. No offer is supplied. |
| X93f | `d086.md:45,53`, `d093.md:47` | Two telescope panels. The child supplies a fair arrangement. |
| X93g | `d086.md:47–49`, `d088.md:51–53` | Telescope panels and Jo-first condition. Both results remain open. |
| X93h | `d086.md:43–45`, `d093.md:47` | Telescope scene and Min prompt. The board-space model concerns a different need. |
| X93i | `d089.md:45,53`, `d093.md:47` | Badge picture and adult request. No safe alternative is supplied. |
| X93j | `d089.md:45,53`, `d093.md:47` | The prompt supplies the earlier refusal and departure only. The report remains to be given. |
| X93k | `d089.md:47–53`, `d090.md:51` | Split river map and leader prompt. No complete invitation appears on the retry piece. |
| X93l | `d089.md:49–57`, `d090.md:51–59` | Split river and follower prompt. No matching suggestion is printed. |

No scored question lacked prior instruction. I found no same-question answer giveaway or key that rejected a correct response. The missing home scene introductions affect administration of the retries and are counted once above. All teaching and answer checks rest on the current files.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:social-and-emotional-learning-grades-k-to-2:89": {"courses/social-and-emotional-learning-grades-k-to-2/u09-3/d089.md": "96b461a7a62998ce"}, "day:social-and-emotional-learning-grades-k-to-2:90": {"courses/social-and-emotional-learning-grades-k-to-2/u09-3/d090.md": "ba82c6ba1e9b6ee3"}, "day:social-and-emotional-learning-grades-k-to-2:91": {"courses/social-and-emotional-learning-grades-k-to-2/u09-3/d091.md": "a1f4bf89075c8f3e"}, "day:social-and-emotional-learning-grades-k-to-2:92": {"courses/social-and-emotional-learning-grades-k-to-2/u09-3/d092.md": "d85ff1f186369704"}, "day:social-and-emotional-learning-grades-k-to-2:93": {"courses/social-and-emotional-learning-grades-k-to-2/u09-3/d093.md": "e3f5466bca186fb6"}} -->
