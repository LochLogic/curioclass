STATUS: FAIL
Line: days world-geography-and-ancient-civilizations-ii 73-77

I read days 73 through 77 in order, including the teacher, student and home paths, their referenced pieces, the incoming teaching and repair materials, all 103 item rows assigned to these days and the applicable wrong-answer records. The teaching engines generally operate in substance, and the assessment has a distinct unseen-source task. Two additional FIRM findings remain on the day pages. Shared section-level faults are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d073.md:54-58` | FIRM | engine | The section requires thirteen independent minutes after the five-minute group slot (`u06-3.md:116,139`, `opener.md:14`). The day allocates four minutes to scope, seven to the claim and two to comparison with the key. Under `lessons.txt`, lesson 19, marking does not count toward independent work. The protected allocation is therefore 4 + 7 = 11 minutes for a writer who spent the opening five with the teacher. Dropping Partners on the short path leaves the same deficit. | Use four minutes for scope, seven for writing and two for independent revision against the two source accounts. Keep the answer key with the teacher. The teacher checks the present action and scope limit during those final minutes. Preserve the same thirteen minutes at 45 minutes. |
| `d077.md:47-49`, `revision.md:44-46`, `items.csv:787` | FIRM | content | `s06-P77-15` directs students to trace both grid lines to the inlet point. The sheet explicitly supplies a separate point grid and rotated inlet. Point T is on the first diagram. The inlet has no grid lines or point T. The keyed coordinates belong to the first diagram, while the bearing belongs to the second. The assigned two-minute operation cannot be carried out as written. | Change the stem to “Trace both grid lines to T. Record its coordinates in order. On the separate inlet, use the north arrow to check the seat’s direction from the town.” Retain 14° S, 133° E and north in the key. Use the first two minutes for T, three for distance and the final two for the inlet bearing. |
| `d074.md:34,54,96` | SOFT | handoff | The brick prompt's key distinguishes two possible origins, an unknown carrier and unknown stops. The teacher response explicitly checks a claimed carrier but gives no corresponding move for invented stops. The larger missing day 75 repair is counted in the section report. | During the existing brick review ask students to distinguish evidence for a source from evidence listing stops. Record P and Q separately for the conditional day 75 contrast. |
| `d075.md:56,92-94` | SOFT | handoff | The teacher marks a private gap in each four-source practice claim, but the receiving instructions name only the assessment and slips. A teacher following the pages has no explicit moment to direct students back to that practice comment. | Put the claim behind the marked assessment in the numbered folder. In day 77's opening, have students note its feedback while the teacher scans routes. Keep the claim out of view throughout day 76. |
| `d076.md:24,65` | SOFT | timing | Marking is honestly totaled, but ten evening blocks depend on a calendar interval the normal consecutive-day sequence does not provide. Thirty papers × 69 components × 15 seconds = 517.5 minutes. Thirty × 3.75 minutes for explanations adds 112.5, making 630 minutes before any makeups. The page already alerts the lead, so this remains an upstream scheduling issue. | Once the lead settles the calendar, identify the actual marking interval in the scheduling note. Preserve all component decisions and the private cues. |
| `d077.md:125-133` | SOFT | timing | The home path gives two minutes for both late harbor cases and their checks. The classroom sequence uses 90 + 30 + 40 + 20 = 180 seconds. A shorter one-child sequence is possible, but its steps are unspecified. | Specify a two-minute home split, such as 50 seconds to answer cold storage, 20 to check, 35 to answer ferry and 15 to check. Retain the thirteen independent minutes. |

**Counts: 2 FIRM, 4 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 73 | 1 | 0 |
| 74 | 0 | 1 |
| 75 | 0 | 1 |
| 76 | 0 | 1 |
| 77 | 1 | 1 |

**Data fixes for the lead**

- `items.csv:787`, `s06-P77-15`, change `stem` to the wording above. Retain the coordinate and bearing answers, identify the separate diagrams in `steps` and the meeting sample, and increment `version` from 1 to 2. Increment the day 77 version with the change.
- The P/Q practice row and shared repair changes are specified in the section report. No change to teaching goals, standards or assessment component weights is indicated.

**For the layer above**

- Resolve the day 76 widespread E75 repair conflict and the marking interval described in the section report. Neither should be resolved by reducing assessed content.
- Correct the Channel sheet's disclosed answer and missing parallel examples before using the day 77 group sequence.

**Checked / not checked**

- Both requested `dayshape.py report` commands returned zero deviations. The full filtered `lesson.py check` stopped with a temporary-directory error in the read-only sandbox. `frame.py check` returned zero failures. Direct `check_day`, `check_piece`, `new_day_gates` and `new_piece_gates` checks returned no failures for this section.
- The day 76 mechanical note about unnamed response groups is informational. The four routes are supplied on day 77 and in the opener. Day 78 is unwritten, so its actual receipt of the Europe opening could not be checked.
- **Engine and minute audit**

| Day | Observed allocation and invariant evidence |
|---|---|
| 73 | 8 + 7 + 7 + 18 + 5 + 5 = 50. Retrieval at line 34. Show and teacher response at 50-52, with 30 × 3 = 90 seconds. Independent allocation fails as reported. Exit at 66 and return at 94. Short path totals 45. |
| 74 | 8 + 6 + 8 + 18 + 5 + 5 = 50. Retrieval at 34. Show and teacher response at 50-54. The four-minute headland block permits a 90-second scan. Independent work is 3 + 5 + 5 = 13 minutes after the group slot. Thirty authority checks × 10 seconds = 300 seconds during the last five. Exit at 68 and return at 96. Short path totals 45. |
| 75 | 8 + 6 + 6 + 20 + 5 + 5 = 50. Retrieval at 32. Together uses 120 + 90 + 30 + 120 = 360 seconds. Independent writing has 3 + 12 = 15 minutes after the group slot. Thirty causal-link checks × 10 seconds = 300 seconds concurrent with writing. Exit at 64. Short path totals 45. |
| 76 | 5 + 40 + 5 = 50. Assessment work is 7 + 6 + 9 + 7 + 5 + 6 = 40. The check engine exempts retrieval and Show. The last five minutes concern omissions and collection only. All fifty minutes remain on the shorter calendar. |
| 77 | 5 + 15 + 15 + 5 + 10 = 50. Route retrieval and Show at 31-35, with 30 × 4 = 120 seconds. Three five-minute rounds. Two spoken minutes leave thirteen independent minutes. The reason scan takes 30 × 10 = 300 seconds. The final scan allocates 240 + 29 + 31 = 300 seconds. The shortened calendar retains the whole block through continuation. |

- The home allocations total 35, 35, 37, 50 and 40 minutes respectively. The first three days preserve their exits when Partners is omitted. The day 76 home assessment falls within the assessment-day range in `LESSON-DAY.md:257-260`.
- **Question-by-question teaching and disclosure audit.** References below identify the teaching lines and the material searched for a supplied answer. Reading a new map or identifying a feature in an attributed source is the intended operation.

| Exit or assessment item | Teaching evidence | Answer exposure and result |
|---|---|---|
| X73 | `d073.md:46,52,58,90` | `reading-73.md:15-27`, `evidence-73.md:11-18`. Sun navigation and family gathering precede the new stars, swells and transmission account. Students construct the proposed chain. |
| X74 | `d074.md:46,52-60,92` | `reading-74.md:13-28`, `evidence-74.md:11-26`. The separate bank and craft records teach inference. The hypothetical paired sequence and requested revision remain unseen. |
| X75 | `d069.md:47-55`, `d070.md:46-56`, `d075.md:50-56` | `reading-75.md:13-29`, `evidence-75.md:11-16`. The register supplies conditions, dates and decisions. The explanation and limit require synthesis. |
| E1a | `d067.md:38-52` | `reading-67.md:19-25`, P and Q. Prior labels teach the locations. The numbered locator uses a different arrangement. |
| E1b | `d067.md:40,52` | `reading-67.md:19-21`, P's symbol key. The five answers match C, E, A, B and D. |
| E1c | `d067.md:52`, `d068.md:47-53` | P and Q. The reverse reference direction is new. Northwest is supported. |
| E1d | `d067.md:40`, `d068.md:39-51` | P's scale and segment. Two 250-kilometer lengths give 500 kilometers. |
| E1e | `d069.md:47-55` | P's separate landform, climate and estimated-resident panels. The comparative inference is not printed. |
| E2a-c | `d068.md:39-53` | Q's labels, stars and city dot. Students distinguish the three categories. |
| E2d-e | `d068.md:47-53` | Q's grid. Canberra reads approximately 35° S, 149° E. |
| E2f | `d068.md:47-53` | Q. Canberra lies southwest of Suva. |
| E2g-h | `d068.md:53` | Q and its neutral sentence. Both facts must add information. |
| E3a | `d069.md:47-59` | P and R give Australian physical and economic evidence. Students supply the links. |
| E3b | `d069.md:47-59`, `d070.md:46-56` | P and R supply delta, monsoon and transport evidence. No completed Vietnam causal row appears. |
| E3c | `d067.md:40`, `d069.md:47-63` | P and R supply island constraints and resources. The population and settlement reasoning remains independent. |
| E3d | `d069.md:55` | R gives the two dated measures. The comparison is left to the student. |
| E3e | `d069.md:55`, `d075.md:32,56` | P and R do not supply a completed alternative explanation. |
| E4a | `d070.md:46-56`, `d075.md:50-56` | S's two maps and selections. Students compose both comparisons and cite the evidence. |
| E4b | `d071.md:53-57`, `d075.md:56` | S. The rejected generalization and justification remain open. |
| E5a1 | `d071.md:49-57`, `d073.md:52-58` | T's actions and glosses. The prior regional account teaches kinship, and the assessment asks for supported implications from the new notes. |
| E5a2 | `d071.md:45-57`, `d073.md:52-58` | T. Students must supply regional scope and contemporary qualification. |
| E5bU1, V1 | `d072.md:39-49`, `d074.md:52-60` | U and V. Identifying an observation from the new sources is the assessed reading operation. |
| E5bU2, V2 | `d072.md:49-55`, `d074.md:52-60` | U and V. Pigment preparation, possible use, skilled manufacture and connection require inference. The V locality wording merits the section-level clarification. |
| E5bU3, V3 | `d072.md:47-55`, `d073.md:38-44`, `d074.md:34,54` | U and V. The publication dates do not date every object. V's island disclaimer alone cannot answer the vessel or itinerary question. |
| E5bU4, V4 | `d071.md:31-53`, `d072.md:47-55`, `d074.md:60` | U and V credits. The editorial and research team are distinguishable from the evidence providers. |
| E5bU5-6, V5-6 | `d072.md:47-55`, `d074.md:60-64` | U and V wording. Students infer each purpose and select supporting words. |
| X77a-f, r, t, u | `d067.md:38-52`, `d068.md:39-53`, `d077.md:43-49` | `revision.md:19-26,44-46`, `routes.md:13-17`. The Luma assessment is fresh. Its coordinates, bearing, four-bar distance, leader and panel pattern agree with the keys. The practice defects are reported above. |
| X77g, v, w | `d069.md:47-59`, `d077.md:43-49` | `revision.md:28-31,48`, `routes.md:19`. The valley, upland and island cases support new causal links and a further influence. |
| X77h, x | `d070.md:40-56`, `d075.md:50-56`, `d077.md:43-49` | `routes.md:21`. The prior general windy-ridge example does not supply the particular planted and built responses. |
| X77i, j, y, z | `d071.md:49-57`, `d073.md:52-58`, `d074.md:60`, `d077.md:43-49` | `revision.md:33,50-56`, `routes.md:23-33`. The school plan, knowledge series, household support and in-law examples require the assigned relationship, responsibility or scope inference. |
| X77k, l, aa | `d072.md:39-55`, `d074.md:52-60`, `d077.md:43-49` | `revision.md:35-38,58`, `routes.md:35`. The new spindle details support an observation and a reasoned activity inference. The object-origin clarification is listed in the section report. |
| X77m, p, q, s, ab | `d072.md:47-55`, `d073.md:38-44`, `d074.md:34,54`, `d077.md:43-49` | `routes.md:35`. The unpublished journey, first use, user identities and beliefs remain unsupported by the evidence. |
| X77n, o | `d071.md:31-53`, `d072.md:47-55`, `d074.md:60`, `d077.md:43-49` | The circular's attribution and request support identifying its issuer and inferring its purpose. Neither supplies the completed purpose explanation. |

- No unsafe student handling, required personal disclosure, ceremony imitation or prohibited human imagery found. The adult prepares the cut strips.
- Source verification is documented in the section report. No classroom trial, rendered-page check, full blind key read or independent raster extraction was performed. No additional historical finding rests solely on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-ii:73": {"courses/world-geography-and-ancient-civilizations-ii/u06-3/d073.md": "4f86105414a63fa2"}, "day:world-geography-and-ancient-civilizations-ii:74": {"courses/world-geography-and-ancient-civilizations-ii/u06-3/d074.md": "1e344b4007ba9e6a"}, "day:world-geography-and-ancient-civilizations-ii:75": {"courses/world-geography-and-ancient-civilizations-ii/u06-3/d075.md": "378d2297a29f4110"}, "day:world-geography-and-ancient-civilizations-ii:76": {"courses/world-geography-and-ancient-civilizations-ii/u06-3/d076.md": "5450814906f37939"}, "day:world-geography-and-ancient-civilizations-ii:77": {"courses/world-geography-and-ancient-civilizations-ii/u06-3/d077.md": "72b1279c6fd6e01c"}} -->
