STATUS: FAIL  
Line: days english-language-development-grades-k-to-2 273-295

I read all 23 day files in order, including the teacher, home and student material. All 23 blocks total 30 minutes. Their headings, timed parts, supplies and `Show:` entries agree with the section plan and day ledger. The pages generally teach the intended language and use the named earlier work. Six additional hard faults remain, including one mechanical failure. Findings originating in the section plan are counted in the preceding report only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d294.md:83; d295.md:35 | FIRM | mechanical | The scoped lesson check reports `FAIL courses/english-language-development-grades-k-to-2/u12-1/d294.md: items 7 and 8 are judged after class, but day 295 never hands back "day 294's assessment"`. Day 295 says “day 294 feedback.” The handback requirement in LESSON-DAY.md:357-360 and lesson.py:547 requires the assessment or its items to be named. | On d295.md:35 write “Return the private feedback on day 294's assessment during the first retry minute.” Include the witnessed order and reader reason. Retain the existing handback row and rerun the check. |
| d274.md:48 | FIRM | engine | On the many-miss branch everyone joins the two-minute model, two-minute retrace and one-minute check. That uses all five minutes of On your own. The independent plant drawing is explicitly for the other children. With everyone in the repair there are no other children and no independent plant work. This breaks I3 and the five-minute floor. | Make the common two-date demonstration during Together, incorporating it into the existing model. Have everyone independently trace two occurrences on a changed row, then sketch and label the shared plant feature during the five-minute block. Inspect targeted children while the rest continue independently. Preserve the day 273 paper return. |
| d291.md:48,52,82; d292.md:14-16,32 | FIRM | handoff | Day 291 requires loose witness icons, no writing and clearing after comparison. Day 292 promises to compare a doubtful order with yesterday's witness record. No retained record is specified, and `sky witness` is supplied on 291 only in materials.csv:584. The receiving teacher cannot perform the promised comparison. | At the private comparison on 291, preserve the three icons in actual order under a clip on a numbered scrap for each doubtful case. Retain it in the teacher's folder. List those retained records on 292 and compare them during the private return. Keep the maker's view screened. |
| d295.md:37 | FIRM | content | The E/H repair directs children to dated **sunrise** cells on the saved map. The retained E277 map is of **sunset** behind the mill, as required by s12.md:80 and d277.md:52. The named evidence cannot show what the repair asks pupils to trace. | Sweep sunrise cells on the supplied school chart. Then have children locate repeated sunset on their retained maps and add the repeat words. Name the two records separately. |
| d290.md:26,52 | FIRM | content | The uncut-grid path permits children to point to the two chosen actors. The teacher must then scan those points for linked actions and a shared part. The same two actor choices can represent either the correct feeding report or a sleeping response, and they show no likeness. This loses the section's required observable arrangement at u12-1.md:418. | Use the supplied markers to retain a sequence of actor and action selections and a separate shared-feature selection. Give a simultaneous signal to show those selections. Continue to judge speech only from heard reports. List the reusable markers explicitly or specify numbered scrap markers from the existing kit. |
| d289.md:70 | FIRM | timing | The home exit is ten minutes and promises ten minutes alone after the adult names the bird and tunnel, reads the 23-word account twice and gives the separate prompts. Even at 120 words per minute, the two readings take about 23 seconds before the setup and prompts. The full ten independent minutes cannot fit. | Make the home exit 12 minutes, with two minutes for naming, reading and cues and ten for independent work. The new home total is 5 + 10 + 12 = 27 minutes, within DEFAULTS.md:13. |
| d285.md:40 | SOFT | other | “Ask which adds an action” is a distinct teacher-set comparison between the two deer captions. The two practice rows on this day cover finding the caption and explaining the wheelbarrow caption. Neither records this particular comparison. | Add a spoken practice row for the two deer lines, or explicitly model the contrast before the partners generate their own questions. Keep the new chick portrait untouched. |
| d290.md:32,48 | SOFT | handoff | Day 289's Tomorrow promises a revisit of a one-sided comparison. Day 290 checks both dogs, but the explicit retry with children who missed the likeness is less clear than the repair of the wrong response. A slot exists. | During the dog comparison say that children who named only one bird yesterday trace the same part on both dogs and retry with “both.” |
| d292.md:54 | SOFT | one-adult | The sentence covering the remaining ten pairs is followed by the yesterday group’s caption match. The schedule could be read as giving that repair only to the twenty outside the screened group. The section plan explicitly includes the first ten during their staggered sorts. | Say that the caption match travels with each child's scheduled sort, including minutes zero to five and eight to thirteen at the screened table. |

**Counts: 6 FIRM, 3 SOFT.**

| Day | FIRM | SOFT | Day | FIRM | SOFT |
|---|---:|---:|---|---:|---:|
| 273 | 0 | 0 | 285 | 0 | 1 |
| 274 | 1 | 0 | 286 | 0 | 0 |
| 275 | 0 | 0 | 287 | 0 | 0 |
| 276 | 0 | 0 | 288 | 0 | 0 |
| 277 | 0 | 0 | 289 | 1 | 0 |
| 278 | 0 | 0 | 290 | 1 | 1 |
| 279 | 0 | 0 | 291 | 1 | 0 |
| 280 | 0 | 0 | 292 | 0 | 1 |
| 281 | 0 | 0 | 293 | 0 | 0 |
| 282 | 0 | 0 | 294 | 1 | 0 |
| 283 | 0 | 0 | 295 | 1 | 0 |
| 284 | 0 | 0 | | | |

The mechanical finding is charged to day 294, the file named by the check. The witness-record finding is charged to day 291, where the record needs to be retained.

**Data fixes for the lead**

- `materials.csv:584`, `sky witness`, change `used_days` from `291` to `291 292`. Add “Clip uncertain sequences in actual order to numbered scraps. Retain privately for the next opening.” Add `sky witness` to day 292's supplies and the witness piece to its dependencies.
- For day 290, specify reusable numbered scrap markers in the `sky kit` note, or add a separate `sky word markers` material made and used on 290, one set per child. Preserve the complete action and likeness selection.
- If retaining the teacher-set deer comparison on 285, add `s12-P285-3`, practice 3, spoken, `WIDA.ELD-SC.1.Inform.Expressive`, part `report`, stem “Which caption tells what the adult does?” Accept the adult feeding the fawn milk. Record “Our deer” as the incomplete choice and include the practice ID in handbacks.csv:301.
- The assessment handback already exists at handbacks.csv:310. Correct the receiving prose without duplicating that row.

**For the layer above**

The common oral exit routine, the day 287 individual-work split, the day 295 individual-work allocation, the day 277 picture, the protective-response teaching, the mixed picture bank, the overloaded partner setup and the shorter schedules require section-level correction as reported above. The unit's comparison narration and Respond allocation require lead decisions. No additional change to the progression is indicated.

### Exit and assessment evidence

The following references identify the teaching and the places checked for supplied answers. `X`, `I` and `R` identify the corresponding `s12-` item rows. The common second-speaker exposure is recorded once in the section report.

| Item | Where the requested work is taught | Answer search and result |
|---|---|---|
| X273 | d273:32-48, recognizing changes and tracing dates | School chart, bank, silo rows and spoken alternatives. The correct row must be selected. |
| X274 | d274:32-48, finding and naming the same feature on two living things | Maple and dog cards, covered deer bodies, reserved faces and frame. The face comparison is fresh. |
| X275 | d275:36-48, removing and restoring frequency words | Sunrise strips, chart, fence strip and mixed spoken pieces. The child must rebuild the sunset sentence. |
| X276 | d275:36,44 and d276:36-48, comparing timed positions | Host moon record and arch strip. Practice uses two positions at once. The complete new path requires interpretation. |
| X277 | d277:36-48, grouping a topic and dated facts | Class map, blank map, loose labels and mill account. The account supplies facts for retelling. The mill picture contradicts the account as noted above. |
| X278 | d278:36-48, separating the young animal's action from the reply | *Cheep at the nest*, fawn captions, practice drawings and four new rows. The correct ordered pair must be selected. |
| X279 | d279:32-48, connecting clauses and identifying actors | Robin captions, movable clauses, hand demonstration and reaching picture. The two actions are named separately. The new link must be formed. |
| X280 | d278:36 and d280:36-48, separating pictured evidence from heard information | Wide photograph, robin account and close drawing. The reading is removed for the pictured-cue retell. |
| X281 | d281:36-48, grouping supplied facts by role | Class map, detail strips, empty role boxes and low-branch account. Two short calls distinguish the new evidence. |
| X282 | d282:36-48, listening and matching by actor | Practice spread and three fresh sequences. Matching and retelling are separate observations. |
| X283 | d283:32-48, ordering the page build and explaining placement | Game routine, deer model, step cards, narrated oak build. The reason must be applied to the new page. |
| X284 | d283:36-48 and d284:36-48, reconstructing ordered steps | Maple practice, step cards and hidden spiral-shell build. The picture-last order differs from practice. |
| X285 | d285:32-48, locating an action caption and distinguishing it from a heading | Wheelbarrow, deer captions, loose labels and bare chick portrait. No finished portrait caption is supplied. |
| X286 | d274:36; d281:36-48; d286:36-48, naming both actors and a common part | Resting comparison, shared map, new calling and feeding panels, blank report. The child draws and labels the visit. |
| X287 | d287:36-48, replacing information lost when the listener cannot see | Covered photograph, earlier draft and fresh worm view. “It does this” supplies no usable actor or action. |
| X287b | d287:36-48, deciding what an absent reader needs | Child's own newly completed caption. The judgment depends on what the child actually wrote. |
| X288 | d279:36 and d288:32-48, identifying the connected actions | Practice strips, new nestling sentence and two empty spaces. Identifying the actions in the new sentence is the task. |
| X288b | d287:48 and d288:36-48, checking a page against the action link | Private book draft and unmarked self-check. No judgment is preprinted. |
| X289 | d281:36, d286:48-52 and d289:36-48, independent reporting from heard and pictured evidence | Robin rehearsal, cleared frames, resting swallows, account and blank paper. The new report is reconstructed from the source. |
| X290 | d290:36-48, pairing actors with verbs and retrieving likeness | Entrance view, 18 mixed words and practice cards. The report must be composed. The grid evidence problem remains. |
| X291 | d283:36, d284:36-48 and d291:36-48, explaining the actual page-making sequence | Earlier page, feather pieces and concealed witness icons. No prescribed order is printed. The witness handoff needs repair. |
| X292 | d282:36-48, d289:48 and d292:36-54, listening and reporting from picture words | Familiar rehearsals, second tunnel view and result-first account. The child retells the visit in sequence. |
| I1a | d277:36, d281:32 and d289:32, topic versus detail | scripts.md:15, listening marks and still picture. Three headings are available without the correct mark identified. |
| I1b | d278:36, d281:36 and d282:36-48, signal and response classification | scripts.md:15-17 and listen.md. The four actions are unpaired. The upper-right and lower-right match is supported. |
| I2 | d278:36, d281:36, d286:48-52 and d289:48, topic, signal meaning, role labels and report production | scripts.md:19, blank paper, neutral picture and mixed words. The listening matches are collected first. |
| I3a | d278:36, d279:36-48, d282:52 and d289:48, full linked retelling | Canary report, reminder, closed-beak picture and private visit. The required feeding sequence is a retell. |
| I3b | d274:36-48, d281:40 and d286:40-52, shared feature | scripts.md:15,23 and source.md. The unit report expressly states the beak likeness. See the unit-level concern. |
| I3c | d274:36-44, d280:40 and d281:40, visible contrasts | scripts.md:15,25 and source.md. The unit report expressly states the size contrast. See the unit-level concern. |
| I4a | d283:36, d284:36-52 and d291:48-52, ordering actual steps | scripts.md:27 and the three demonstration pictures. Shell, leaf and stone orders match the key. A finished page does not display the order. |
| I4b | d283:36-48, d284:40-48 and d291:36-40, caption placement for a reader | scripts.md:29 and the finished page. No reader reason is printed. |
| R295a | d277:36, d278:36 and d295:37, whole topic and signal meaning | accounts.md:23. The child must produce a heading that conveys the request. |
| R295b | d279:36, d281:36 and d295:37, roles and response | accounts.md:25 and the puppet pictures. The new protective relation is supplied for retelling. Earlier protection teaching needs the section fix. |
| R295c | d274:36, d275:36 and d295:37, likeness and recurrence | accounts.md:27 and the two window views. The pictures support the common light patch. |
| R295d | d283:36, d284:48 and d295:37, sequence and reader purpose | accounts.md:29 and cloud picture. The source gives the maker's actions. The reader reason still has to be explained. |

### Late leans

- **g1-sc-inform → science:s1-parent-offspring, option (d), stands as written.** The first five days use earlier science knowledge. Day 278 introduces the new relationship through supplied accounts when the host opens.

**Checked / not checked**

- Read days 273-295 in order, including all home paths, student pages, return directions and supports. Checked 29 practice rows, 26 exit rows, eight end items, 85 wrong-response rows and the applicable handbacks. Every existing item ID appears on its assigned day and has a handback entry.
- Verified the 30-minute totals, role order, `Show:` entries and teacher responses against the plan. The two day-shape reports returned no in-scope faults. The frame check returned zero failures.
- Verified the conference arithmetic for the ordinary path. Four prompts at five seconds, replies of 30 + 20 + 25 + 15 seconds and ten seconds to switch total 120 seconds. Ten visits take 20 minutes. The upper-entry comparison adjustment keeps that total. The first ten's stagger leaves each pair 20 − 5 − 4 = 11 minutes together.
- The standard lesson check stopped at the sandbox's temporary-directory restriction. The nonprinting filtered rerun and the completed scoped check both identified the day 294 handback failure. The scoped check reported one failure across 23 days and zero piece failures. Browser print fit was not checked.
- The day-page student counts range from 11 to 39 words. The additional print is designated for adult reading. I found no required independent passage above the 60-word limit. The kit 21 teacher-prose ceiling is applied by lesson.py:602-606.
- Reviewed the supplied pictures for content, the indoor and precut-material directions, private language options and avoidance of personal family comparison. No additional safety fault was found.
- External source checks and their limitations are recorded in the section report. No finding rests on memory. No classroom trial or blind key read was performed.

**Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)**

<!-- read-hashes {"day:english-language-development-grades-k-to-2:273": {"courses/english-language-development-grades-k-to-2/u12-1/d273.md": "e78a851338e4f30f"}, "day:english-language-development-grades-k-to-2:274": {"courses/english-language-development-grades-k-to-2/u12-1/d274.md": "d246c56dffc612c8"}, "day:english-language-development-grades-k-to-2:275": {"courses/english-language-development-grades-k-to-2/u12-1/d275.md": "55486c6a0cfba3fe"}, "day:english-language-development-grades-k-to-2:276": {"courses/english-language-development-grades-k-to-2/u12-1/d276.md": "413fe96b7e15a916"}, "day:english-language-development-grades-k-to-2:277": {"courses/english-language-development-grades-k-to-2/u12-1/d277.md": "0a48f337ce613890"}, "day:english-language-development-grades-k-to-2:278": {"courses/english-language-development-grades-k-to-2/u12-1/d278.md": "ec6e0a2521c90812"}, "day:english-language-development-grades-k-to-2:279": {"courses/english-language-development-grades-k-to-2/u12-1/d279.md": "439139df27e2a4c8"}, "day:english-language-development-grades-k-to-2:280": {"courses/english-language-development-grades-k-to-2/u12-1/d280.md": "6944b7d844c3bff3"}, "day:english-language-development-grades-k-to-2:281": {"courses/english-language-development-grades-k-to-2/u12-1/d281.md": "701cba9cac905fe8"}, "day:english-language-development-grades-k-to-2:282": {"courses/english-language-development-grades-k-to-2/u12-1/d282.md": "30a0dbfecb976b0f"}, "day:english-language-development-grades-k-to-2:283": {"courses/english-language-development-grades-k-to-2/u12-1/d283.md": "0c7be91a26c183a7"}, "day:english-language-development-grades-k-to-2:284": {"courses/english-language-development-grades-k-to-2/u12-1/d284.md": "5c3d5a1c25084c64"}, "day:english-language-development-grades-k-to-2:285": {"courses/english-language-development-grades-k-to-2/u12-1/d285.md": "04dc815d287b6704"}, "day:english-language-development-grades-k-to-2:286": {"courses/english-language-development-grades-k-to-2/u12-1/d286.md": "01d32da534e5362c"}, "day:english-language-development-grades-k-to-2:287": {"courses/english-language-development-grades-k-to-2/u12-1/d287.md": "f924f1807a42e4b9"}, "day:english-language-development-grades-k-to-2:288": {"courses/english-language-development-grades-k-to-2/u12-1/d288.md": "eb53781d5de0dbb6"}, "day:english-language-development-grades-k-to-2:289": {"courses/english-language-development-grades-k-to-2/u12-1/d289.md": "dcdf5f0a5ff8435e"}, "day:english-language-development-grades-k-to-2:290": {"courses/english-language-development-grades-k-to-2/u12-1/d290.md": "7a9728fa9fcf5aec"}, "day:english-language-development-grades-k-to-2:291": {"courses/english-language-development-grades-k-to-2/u12-1/d291.md": "103c1c62d1c0d93a"}, "day:english-language-development-grades-k-to-2:292": {"courses/english-language-development-grades-k-to-2/u12-1/d292.md": "f45e0b3be5d9ac7d"}, "day:english-language-development-grades-k-to-2:293": {"courses/english-language-development-grades-k-to-2/u12-1/d293.md": "a742d3d5f8edf897"}, "day:english-language-development-grades-k-to-2:294": {"courses/english-language-development-grades-k-to-2/u12-1/d294.md": "f15e0f37aa6b9840"}, "day:english-language-development-grades-k-to-2:295": {"courses/english-language-development-grades-k-to-2/u12-1/d295.md": "75b1efda90234b7a"}} -->
