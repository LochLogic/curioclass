STATUS: FAIL  
Line: days world-geography-and-ancient-civilizations-ii 73-77

I read all five days in order, including teacher and student pages, home routes, short paths, print directions, materials, practice and assessment items, keys, wrong answers and handbacks. Days 73–75 teach the intended content and use distinct exit cases. Day 76 covers the required assessment components. Day 77 has additional faults in its sort and retry instructions. The section-level findings above are excluded from the following counts to avoid charging the same fault twice.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d077.md:30–38 | FIRM | engine | The Respond engine puts I2 in the sort, on the display (ENGINES.md:108). The teacher scans only the first dock date, then responds to reversed dates. No teacher move verifies that each student has identified the correct assessment priority, route or omission before the pairs begin. The timeline checks I1 but leaves the required sort unchecked. The student page at line 156 also invites an unrestricted choice. | Have each student mark the assigned route and operation beside the dock dates. Use the existing two-minute scan to compare a large route mark with the teacher's prepared desk-order list, allowing four seconds each. Correct misroutes privately before Groups, using the last minute for a common correction if necessary. Change “Pick one route” to “Use the route on your private cue.” |
| d077.md:56–58; routes.md:37 | FIRM | content | The teacher requires the first answer to remain visible throughout the walk. The student's Second try direction requires covering that answer. A student who follows the printed direction can conceal the very response the teacher must inspect. This is a direct contradiction on the same attempt. | Leave the first attempt face up for the teacher, separated from the notebook by a standing folder or a turned writing position. Tell the student to work from the evidence without consulting the first response. Use the same instruction in both places. |
| d073.md:56–58 | SOFT | engine | The named final 13 minutes contain four marking scope, seven writing and two comparing with the key. This gives eleven minutes of clearly independent production in that segment. The earlier four-minute individual retry or annotation can supply independent work, but the page claims thirteen independent minutes after the group, as promised at u06-3.md:116,139. | Use the final two minutes for independent justification of the present-tense claim and its limit. Have the teacher check against the private key while students finish. Keep the optional partner check separate. |
| d073.md:52,80; items.csv:775 | SOFT | key | `s06-P73-7` asks broadly what relatives could teach that a map leaves out. Its required-answer cell specifies cockle gathering alone. A supported explanation about another family skill could answer the open practice question. | Make the needed criterion a plausible skill taught through family participation, supported by the account. Retain cockle gathering as the example. Alternatively, ask specifically about the Croft family's gathering activity. |
| d074.md:34,54; reading-74.md:11; items.csv:730 | SOFT | content | The student sheet asks what is unknown about the source and carrier. The item row asks about source and journey, and its key also expects missing stops. The teacher's conditional move addresses a carrier only. The route distinction is available in the key but is easy to miss before V3. | Use the same source-and-journey question on both pages. After the first attempt distinguish a possible clay source, an unidentified carrier and an unrecorded sequence of stops. Include both P and Q in the correction. |
| d074.md:54; items.csv:733 | SOFT | engine | Scanning a mark on the bank does not by itself reveal the unsupported battle inference that triggers the teacher's response. The prompt asks how the bank might work. A correctly marked bank can coexist with that inference. | Have students add a short possible-use phrase beside the mark. Scan for the obstacle and any stated event. If the obstacle itself is missed, retrace the approach. If students assert a battle, ask for the event record. |
| d075.md:50–56,72–79; reading-75.md:13–29 | SOFT | content | The historical and present accounts can support a bounded comparison, but the short climate strip provides no local reading for Madjedbebe or Koukourārata. The teacher warns against one of those leaps at line 88. The home directions remove the older map and offer less help locating the evidence. | Make the existing Water and access climate map available on both paths. Explicitly distinguish the regional climate comparison from the local evidence for food practices. Keep the absence of a local climate observation available as a legitimate evidence limit. |
| d076.md:14,30–32,79–155; opener.md:20–76 | SOFT | content | The teacher's directions supply the full tasks. Several printed cues, particularly “Two additions,” “Further influence” and “Limit,” are too abbreviated to recover the requested operation independently after the single oral reading. This is consequential for the last assessment items even though the full directions are available to the teacher. | Use short complete cues beside the spaces, such as “Add two facts to Q's sentence,” “What else affects population?” and “What can this find not establish?” Keep the directions read aloud, preserve the word cap and retain all scoring components. |
| d077.md:12–16,24,60–114 | SOFT | other | With `exit: master`, `lesson.py:2314–2318,2724–2728` suppresses the generated day slip. The 28 cue lines exist in the teacher's Exit ticket part. Fresh attempts contains the stimuli and response line, but no separate student cue master is identifiable among the pieces. A teacher could extract the numbered lines, although the preparation instructions do not identify that operation. | Supply a student-facing master containing the 28 item references, or explicitly direct the teacher to reproduce just the numbered cue block without the surrounding teacher instructions. State how each student receives only the assigned prompt, and include the master in the print and dependency lines. |
| d077.md:128–132 | SOFT | timing | The home route gives two minutes for both cold storage and ferry. The classroom sequence uses 90 + 30 + 40 + 20 = 180 seconds. The home route does not say how the adult shortens the two attempts and checks to 120 seconds. | Give the home route a specific split, for example 60 seconds to answer cold storage, 20 to check, 25 for the ferry if still needed and 15 to check. Preserve the thirteen minutes alone and verify the shorter oral response is sufficient. |

**Counts: 2 FIRM, 8 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 73 | 0 | 2 |
| 74 | 0 | 2 |
| 75 | 0 | 1 |
| 76 | 0 | 1 |
| 77 | 2 | 2 |
| **Total** | **2** | **8** |

The counts exclude faults originating in the section plan and pieces. Those affect days 73, 75 and 77 as detailed in the section report.

**Data fixes for the lead:**

- `items.csv:775`, `s06-P73-7`: broaden `steps` to accept a plausible supported family skill. Keep the cockle-gathering response as a sample.
- `items.csv:730`, `s06-P74-1`: retain the journey requirement and align the printed reading sheet and teacher correction with it.
- `items.csv:649,654,661`, `s06-E2g`, `s06-E3e`, `s06-E5bU3`: if adopting the fuller printed cues, update the stems without changing the judged requirements. Raise item and day versions.
- `materials.csv:195`, Folded routes: identify the cue master and the method for isolating the assigned question, as specified in the section report.
- No `days.csv` goal or assessment coverage change is recommended.

**For the layer above:** The E75 next-day repair conflict and assessment marking interval identified in the section report require lead decisions at unit level. No additional higher-layer change follows from the day-only findings.

**Checked / not checked:**

- Both day-shape reports passed with zero mismatches. `frame.py check` returned zero failures. The filtered ordinary lesson check could not create temporary print files. The print-disabled course check returned zero failures on the five days and 16 pieces. Its NOTE lines concerned plan numbers, assessment groups and the unwritten day 78. No NOTE was counted as a FAIL.
- Checked the complete day and home allocations. The assessment's final five minutes collect and check the existing work, consistent with the Check exception. Day 78 is unwritten, so its receiving page could not be checked.

| Day | Classroom minutes | Short path | Home | Individual work and checks |
|---|---|---|---:|---|
| 73 | 8 + 7 + 7 + 18 + 5 + 5 = 50 | 45 without Partners | 35 | Retrieval scan 30 × 3 = 90 seconds. Together scan 90 seconds. Five-minute retry and thirteen-minute claim segment. See the ordering and key-comparison findings. |
| 74 | 8 + 6 + 8 + 18 + 5 + 5 = 50 | 45 without Partners | 35 | Retrieval and obstacle scans each take 90 seconds. Thirty log changes × 10 seconds = five minutes during justification. The exit allows one minute for the first label, three for revision and one for collection. |
| 75 | 8 + 6 + 6 + 20 + 5 + 5 = 50 | 45 without Partners | 37 | Initial scan 18 × 5 = 90 seconds. Remaining 12 × 5 = 60 seconds. All 30 after makeups require 150 of the 180 citation seconds. Final link scan 30 × 10 = 300 seconds during writing. |
| 76 | 5 + 40 + 5 = 50 | Preserve 50 | 50 | Independent allocation 7 + 6 + 9 + 7 + 5 + 6 = 40. Four minutes for omissions and one for collection. Reconciliation takes 30 × 3 = 90 seconds after collection. |
| 77 | 5 + 15 + 15 + 5 + 10 = 50 | Preserve 50, with same-day continuation if interrupted | 40 | Date scan 30 × 4 = 120 seconds. Three five-minute rounds. Changed-reason scan 30 × 10 = 300 seconds during independent work. The parallel-work floor and final-walk timing fail as reported above. |

- The ordinary teaching-day opening allocates one minute for returns, 30 seconds for retrieval, 90 seconds for the initial scan and five minutes for contrast. The makeup path uses five supervised minutes, 30 seconds for cues and late retrieval and 150 seconds to finish. The plans use numbered folders and simultaneous work. The makeup path has little transition margin. Older two-minute cases replace existing review or annotation instead of displacing the exit. Fifteen simultaneous pairs require two minutes for the two one-minute turns.
- Checked student reading with `lesson.words()` and expanded item references. The new student pages, primary reading sheets and exits total 310, 339 and 337 words on days 73, 74 and 75 respectively before read-aloud exclusions. Day 76's seven packets total 62 + 31 + 57 + 50 + 53 + 35 + 77 = 365 words. Its response directions are expressly read aloud. Day 77's complete practice sheet contains 538 expanded words, but the assigned-route procedure matters. The map route, including both older repair branches and the applicable fresh material, reaches approximately 399 words before further guided-reading exclusions. Reading every route would exceed the cap. The teacher must preserve the assigned-only procedure.
- Checked privacy, cultural boundaries, source attribution, paper supplies, preparations and ordinary marking. No required personal disclosure, reenactment, human-remains image or restricted practice was found. The ordinary exit marking arithmetic is 30 × 20 seconds = ten minutes. Day 75 adds thirty minutes for the practice claims.
- Did not verify physical printing, folded-sheet fit, slow-writer performance or implementation with a live class. The external factual sources and limitations are identified in the section report. No additional factual conclusion rests on memory.

**Exit and assessment teaching and answer-location audit**

The following identifies the teaching for each question and the material examined for an exposed answer. Reading a supplied map, identifying an attributed author or extracting an observation from a source is the intended skill. I did not count the mere presence of that evidence as a giveaway.

| Question | Where taught | Where checked for the answer |
|---|---|---|
| X73 | d073:46,52,56–58,90 | Reading 73, teacher discussion and Learning together. The practice concerns the sun, relationships and a family gathering. The exit requires a new connection among the three groups, a meeting place and navigation. |
| X74 | d072:47–55; d074:46,52–60,92 | A find and a decision, earlier log, both folded panels and exit stem. The bank is practice evidence. The unseen ditches require a revised inference and a limit. |
| X75 | d069:47–55; d070:40–56; d075:44–60,88 | Climate and community selections, claim directions and Harbor register. The paired historical landing and closure comparison is reserved. |
| E1a | d067:38–52 | P's seven leaders, Q, R and the accompanying captions. Political labels supply geographical references, but students must locate the seven leaders. |
| E1b | d067:40,52 and `s06-P67-6` | P's feature marks and key, Q and R. The five feature symbols must be matched to their locations. |
| E1c | d067:40,52; d068:35–47 | P's compass and mapped positions, Q. No completed Australia-from-New-Zealand bearing is supplied. |
| E1d | d067:40; d068:39–41 and `s06-P68-8` | P's 60-unit scale-bar length and 120-unit marked span. The answer is two 250 km lengths, or 500 km. |
| E1e | d069:33,47–55 | P's landform, climate and population panels and R's captions. Students must combine two panels. A regional statement alone is insufficient. |
| E2a–c | d068:39–53 | Q's capital stars, country labels and city dot. The Australian trio follows from the key. |
| E2d–e | d068:47–53 | Q's grid and capital star. The intersection gives about 35° S, 149° E. |
| E2f | d068:35,47,53 | Q's north arrow and the two capital locations. Canberra is southwest of Suva. |
| E2g–h | d068:53 and `s06-P68-6` | Q's neutral sentence, country and water labels. The student must add two distinct facts. |
| E3a | d069:47–55 | P and R's Australia panels, mineral and coastal clues. A causal explanation is required beyond the supplied labels. |
| E3b | d069:47–55; d070:40–56 | P and R's delta, climate, rice, fishing, manufacturing and port evidence. |
| E3c | d069:47–55 and `s06-P69-6` | P and R's island, marine resource, land and water clues. |
| E3d | d069:55; d070:36 | R's two dated population measures. The figures are supplied. The comparison is required. |
| E3e | d069:47,55 | P and R, their captions and assessment directions. Further population influences are not stated as an answer list. |
| E4a | d070:46–56; d075:50–60 | Both S maps and attributed cards. Students must explain the similarity and difference through practices and conditions and cite each source. |
| E4b | d070:40–56; d075:56,88 | S and the preceding comparison prompt. No completed rejection of a generalization is printed. |
| E5a1 | d071:49–53; d073:52–58 | Both T action accounts and six glosses. Definitions do not supply the two supported social interpretations. |
| E5a2 | d071:45–53; d073:52–58 | T's regional and present-day details. Students must qualify the scope of their conclusions. |
| E5bU1 | d072:47–55; d074:52 | U's original editorial and glosses. Identifying the observed material is the task. |
| E5bU2 | d072:49–55; d074:52–60 | U's evidence and pigment gloss. A supported early-use inference remains necessary. |
| E5bU3 | d072:49–55; d074:52–60 | U and its context. No completed limit about beliefs, users or image dates is provided. |
| E5bU4 | d072:47,55; d074:60 | U's editorial heading and separate credit for findings. The author is distinguishable from the source of the research. |
| E5bU5–6 | d072:47,55; d074:60 | U's appeal and question. Students must infer the purpose and select supporting words. |
| E5bV1 | d072:49; d074:52 | V's article extract and shell context. Selecting the observation is the skill. |
| E5bV2 | d073:46; d074:34,52–60 | V's title, nonlocal shell and worked edge. Both skilled production and connection require evidence. |
| E5bV3 | d073:46; d074:34 and `s06-P74-1` | V's island-source disclaimer and context. The key properly excludes that disclaimer alone. See the day 74 wording finding. |
| E5bV4 | d072:47,55; d074:60 | V's author list, affiliations and date. The research team is the attributed modern author. |
| E5bV5–6 | d072:47,55; d074:60 | V's original language and glosses. Purpose and supporting words are separately required. |

**Day 77 individual transfer audit**

All 28 numbered cues were compared with the teacher's assignment table, the Groups and Alone sheets, the other cue lines, Fresh attempts and the corresponding keys.

| Cue and item | Where taught or repaired | Answer-location check |
|---|---|---|
| 1, X77a | d067:38–50; revision:19–23 | Interrupted map and two 154° E edges. The missing continuation must be drawn. |
| 2, X77b | d068:39–53; revision:19–24 | Luma boundary, triangle and dot. Classification requires the key. |
| 3, X77c | d068:47–53; d077:48 | Bluff and Reed positions. The correct bearing is south. |
| 4, X77d | d068:47; revision:25,44–46 | Grid intersection at 23° S, 156° E. |
| 5, X77e | d067:40; d077:48 | Fresh scale gives four 38 km lengths, or 152 km. The missing earlier parallel scale retry is a separate section finding. |
| 6, X77f | d068:53; revision:24 | Luma statement, mapped slopes and trees. Students must add a supported fact. |
| 7, X77g | d069:47–55; revision:28–30,48 | Valley and upland totals, water and work. Neither causal comparison is printed as a completed answer. |
| 8, X77h | d070:40–56; revision:28–31 | The two ridge choices require comparison. |
| 9, X77i | d071:49–53; d077:48 | Erub and Ngāi Tahu actions. Continuing responsibilities must be inferred. |
| 10, X77j | d073:52–58; revision:33 | Related households and local descent group. The Māori grouping terms have to be recovered and applied. |
| 11, X77k | d072:47–55; revision:35–38 | The spindle record supports observation. Cue 12 also prints the accepted observations, reported above. |
| 12, X77l | d074:52–60; revision:35–38,56 | Spindle traces and gloss. The repeated activity remains an inference. |
| 13, X77m | d074:34; revision:35–38 | Imported spindle and absent journey record. The response must explain the vessel gap. |
| 14, X77n | d072:47; revision:35–38 | Circular issuer and date. Identifying the issuer is the intended sourcing task. |
| 15, X77o | d072:47,55; revision:38,56 | Circular request. Its wording supports a purpose without stating the comparative inference. |
| 16, X77p | d072:47–55; revision:35–38,56 | Earlier layer and 1986 publication date. No first-use date is given. |
| 17, X77q | d074:52–60; revision:35–38 | Spindle evidence and absence of an identified user. |
| 18, X77r | d069:33,47–55; revision:21,26 | Rain and homes panels. Six northern and one southern home support the pattern. |
| 19, X77s | d074:34 and `s06-P74-1`; revision:35–38 | Spindle account. A sequence of stops is not documented. |
| 20, X77t | d067:52; revision:19–24 | Leader 1 ends at Bluff. Reading the leader is the operation. |
| 21, X77u | d067:40,52; revision:19–24 | Tree marks overlap the keyed wet slopes. |
| 22, X77v | d069:47–55; revision:28–30,48 | All three fresh settlement settings and the assigned factor or outcome. The causal link is not supplied. |
| 23, X77w | d069:55; revision:28–30 | Valley evidence and the further-influence prompt. Other defensible influences remain open. |
| 24, X77x | d070:46–56; d075:56 | Both ridge choices. A supported generalization limit must be supplied. |
| 25, X77y | d071:45–53; d077:48 | Erub's particular proposal. Students must establish its scope. |
| 26, X77z | d071:49–53; revision:33 | Central Australian conduct example. The relationship must be inferred from the behavior. |
| 27, X77aa | d074:34,52; revision:35–38 | Spindle material and use traces. Both the skill and the contact inference require support. |
| 28, X77ab | d072:49–55; d074:52–60; revision:37 | Groove and fibers. No precise belief is documented. |

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-ii:73": {"courses/world-geography-and-ancient-civilizations-ii/u06-3/d073.md": "9825007a97a36369"}, "day:world-geography-and-ancient-civilizations-ii:74": {"courses/world-geography-and-ancient-civilizations-ii/u06-3/d074.md": "1e344b4007ba9e6a"}, "day:world-geography-and-ancient-civilizations-ii:75": {"courses/world-geography-and-ancient-civilizations-ii/u06-3/d075.md": "61b0c83ca0f70ace"}, "day:world-geography-and-ancient-civilizations-ii:76": {"courses/world-geography-and-ancient-civilizations-ii/u06-3/d076.md": "5450814906f37939"}, "day:world-geography-and-ancient-civilizations-ii:77": {"courses/world-geography-and-ancient-civilizations-ii/u06-3/d077.md": "c9ab8378b9ea3292"}} -->
