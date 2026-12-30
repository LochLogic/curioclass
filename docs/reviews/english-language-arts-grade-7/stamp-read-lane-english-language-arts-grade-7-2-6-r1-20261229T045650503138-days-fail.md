STATUS: FAIL
Line: days english-language-arts-grade-7 53,55

I read both days in full against the section plan, all 33 supporting pieces, the unit plan, applicable course rules, assessment rows, source texts and earlier teaching. Day 53 passes. Day 55 has two FIRM findings, one concerning the shorter schedule and one mechanical handback failure. Both days use the Check engine correctly on the standard schedule. The scored work has identifiable prior teaching, and I found no directly copyable answer to a scored question.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d055.md:77` | FIRM | timing | The shorter route requires an additional supervised sitting for every student. Reading, media, transition and composition take 20 + 10 + 2 + 7 = 39 minutes. Collection takes one more. Restoring the remaining 11 minutes makes 51 minutes on the 40-minute route and 56 on the 45-minute route with its additional five reading minutes. A29 and A31 remain unfinished without that extra sitting. This breaks the bounded shorter route in `scope-and-sequence.md:255` and leaves no scheduled opportunity to complete and mark both items before day 56. | Replace the routine extra sitting with explicit shorter allocations agreed in the section plan. At 40 minutes use 14 reading, 8 media, 1 transition, 7 composition, 4 functions, 4 edits and 2 collection. At 45 use 17, 9, 1, 7, 4, 4 and 3 respectively. Retain both readings of the narration, both idea trails, the summary, all four forms, both annotations and both repairs. Reserve supervised makeups for missed sittings. See the layer-above decision below. |
| `d055.md:89`, `d056.md:30` | FIRM | mechanical | The filtered lesson check reports that items 27 through 31 are judged after class but day 56 never hands back “day 55's assessment.” The receiving page does return the article and graph packet in substance. Its wording fails the assessment handback check in `scripts/lesson.py:541-549`. | On `d056.md:30` replace “Include day 54's paired reading packet and day 55's article and graph packet.” with “Include day 54's paired reading packet and return day 55's assessment in the article and graph packet.” Keep the combined private return and its existing minutes. Rerun the filtered check. |
| `d053.md:45-49` | SOFT | handoff | The home directions keep the discussion sheet with the portfolio but omit day 52's home qualification that the third listener's record remains open until a supervised trio meets (`d052.md:75`). The teacher page protects missing sittings, so the evidence still has a recovery route. | Add to the home assessment directions, “Leave any missing listener record open until the supervised discussion.” |
| `d055.md:57,119-121`, `items.csv:191` | SOFT | content | A31 introduces the two flawed examples as “these corrected examples.” The teacher directions establish that students must edit them, but the student stem can initially suggest that the printed sentences are already corrected. The intended meanings do not supply the actual grammatical repairs. | Begin the stem “Correct both examples below. Add them to your paragraph under ‘Invented for practice.’” Retain the two intended meanings, both flawed sentences and the existing scoring requirements. |

Counts: 2 FIRM, 2 SOFT.

- Day 53: 0 FIRM, 1 SOFT.
- Day 55: 2 FIRM, 1 SOFT.

Data fixes for the lead: In `data/plans/english-language-arts-grade-7/items.csv`, row `s02-A31`, replace the first sentence of `stem` with “Correct both examples below. Add them to your paragraph under ‘Invented for practice.’” Keep the remaining stem, answer, steps, standard and item ID unchanged. This is the optional wording repair above. No required CSV correction.

For the layer above: `u02-6.md:168,247-252` instructs the writer to protect all scored minutes and allocates 45 minutes to scored work plus five minutes to transitions. Those allocations cannot all fit a 40-minute period. Add explicit shorter assessment budgets to the day 55 block, using the proposed allocations above, and clarify that all scored components remain mandatory while the reading and media response windows shorten on those routes. At 40 minutes, the reading allocation can hold one minute for distribution and directions, five for the article and eight for the trails and summary. Media can hold one minute for directions and narration and seven for the response. At 45 minutes, allow eleven response minutes for reading and eight for media. Day 43 already uses comparable shortened response windows (`d043.md:68-70`). If the full scored durations must remain fixed, the lead must instead allocate their overflow explicitly across existing check days before feedback, as the scope permits. Keep the 50-minute `days.csv` row unchanged.

Checked / not checked:

- **Mechanical checks.** Both requested `dayshape.py report` runs completed. Neither named either assigned day or section 2.6. `dayshape.py shape` confirmed the 50-minute block. `frame.py check english-language-arts-grade-7` returned zero failures.
- **Lesson check.** The normal check stopped because the sandbox had no writable temporary directory. The full check rerun without browser printing completed with the single in-scope FAIL above, independently reproduced by `lesson_course.py`. Printed pagination and physical writing space remain unverified.
- **Engine.** `ENGINES.md:44,107` and `LESSON-DAY.md:283-287` exempt Check days from retrieval, `Show:`, teaching-day independent-work floors and exit tickets. Both pages collect independent evidence and withhold coaching. Their assessment parts match `days.csv:54,56`. The two four-minute language parts implement the section's eight-minute language allocation.
- **Day 53 timing.** Preparation is 3 + 2 = 5 minutes. Submission is two minutes for arranging work and 30 × 6 seconds = three minutes for matching numbered folders. The earlier filing step on `d051.md:59` makes this feasible. Reading and logging take 44 + 1 minutes. Short schedules total 5 + 39 + 1 = 45 and 5 + 34 + 1 = 40. Marking is 30 × (5 + 1 + 2 + 2) = 300 minutes, spread over three evenings.
- **Day 55 timing.** Preparation is 6 + 2 + 2 = 10 minutes. The standard schedule totals 20 + 10 + 2 + 7 + 4 + 4 + 3 = 50. The registered 164-word article takes about 82 seconds at the course's 120 words per minute. The media question and two readings total about 100 spoken words, feasible in the allotted minute. Collection by row requires no individual oral judgments. Marking is 30 × (2 + 1 + 1 + 1) = 150 minutes. The marking burden is substantial and explicitly disclosed.
- **Reading load.** `lesson.words()` gives 195 student-page words on day 53 and 160 on day 55. Even counting day 55's directions without the read-aloud exclusion, the article including heading and introductory note, eight-word gloss, blank chart and graph total approximately 394 words with the student page. Both fit the 400-word limit. The home blocks contain 100 and 133 words respectively. Their 50-minute assessment schedules fall within the assessment exception in `LESSON-DAY.md:257-260`.
- **Handbacks.** The day 51 portfolio, day 47 revised scene and day 52 later discussion records are available for day 53. `handbacks.csv:86-88,103` schedules one combined return on day 56. `d056.md:24-30,87` carries that return, the priority cue and day 58 reuse. Day 54 and day 58 files were absent, so their receiving-page wording could not be checked. Their planned work was checked against the unit plan and `days.csv`.
- **Safety and access.** Both days avoid personal disclosure and reenactment. The article, graph, narration, response booklets and accessibility alternatives are identified. The graph has a common zero baseline, correctly scaled bars, labels and numerical values. No visual-quality judgment was made.

**Scored-question teaching and answer exposure**

| Item | Earlier teaching or evidence | Where the answer was sought and result |
|---|---|---|
| A6 | `d046.md:36-48`, `d047.md:47-51`, `d050.md:52,56` | `guide.md`, `plan.md`, final portfolio and submission list. The grain-transport model does not supply the assigned explanation's organization or completed chart. |
| A7 | `d047.md:35-43`, `d048.md:51-53`, `d050.md:53` | Feature 15 and 18, history A3, biography B6 and planning sheet. Students must select, attribute and integrate the evidence. |
| A8 | `d048.md:38-40,54,60`, `d051.md:58` | Payment example, guide and drafts. No finished sequence of links for the scored product. |
| A9 | `d048.md:40,51`, `d050.md:54` | Feature definitions and guide. Accurate application in the writer's own explanation remains necessary. |
| A10 | `d049.md:38-40,54`, `d050.md:55` | Formal-voice examples and revision trail. No polished version of the assigned explanation appears. |
| A11 | `d049.md:40,53`, `d050.md:55` | Feature 48, history, guide and drafts. The writer must construct a supported close. |
| A12 | `d036.md:41-44`, `d042.md:50`, `d052.md:35,55` | A3, D2, D4, F1, F3 and `exchange.md`. The sheet supplies requirements and locations for preparation, without a ready-made later probe. |
| A13 | `d036.md:44`, `d042.md:50`, `d052.md:49-55` | Role and deadline fields require actual action and confirmed turn evidence. |
| A14 | `d036.md:42-44`, `d042.md:50`, `d052.md:55` | Exchange sheet, spoken directions and listener notes. No complete question-and-reply pair is supplied. |
| A15 | `d036.md:52`, `d042.md:50`, `d052.md:53-59` | Rehearsal frame is removed. The reflection depends on the partner's contribution and a reasoned decision. |
| A16 | `d021.md:52`, `d045.md:32-40,48`, `d047.md:41` | `scene.md`, story 9 to 16 and weather C1. The sources constrain the new older narrator's account without supplying it. |
| A17 | `d022.md:36-40`, `d045.md:36,52` | Story dialogue and scene map. Copying a spoken word alone cannot demonstrate the required development and pacing. |
| A18 | `d023.md:36,50-54`, `d045.md:36,48` | Scene map and narrative source. The writer must signal the sequence and shift in the revised scene. |
| A19 | `d023.md:50-54`, `d045.md:36,48` | Story observations and the planning prompt. A sensory choice must convey the writer's action. |
| A20 | `d024.md:37,53-57`, `d045.md:36,48` | Scene map and story. The older narrator's reflection must follow the writer's events. |
| A21 | `d025.md:41,47`, `d050.md:34,46-56`, `d051.md:54-59` | `trail.md`, both comments and dated versions. The unrelated bus example does not provide the writer's own trial, edit or reader benefit. |
| A27 | `d031.md:44,114`, `d032.md:32-46,58` | `g7-u2-09.md:15-27`, `trails.md` and student directions. The blank organizer provides no content labels or completed interpretation. |
| A28 | `d039.md:39`, `d041.md:41-47,53-57` | `dust-days.md:8-12`, narration and article. The observations are provided. The reversal, equal sums and relevance to conservation require analysis. |
| A29 | `d034.md:36-50`, `d040.md:37` | Article, writer's four sentences and annotation directions. No premarked phrases, clauses or functions. |
| A30 | `d040.md:37-43,55`, `d051.md:42,57` | Cold article, relationship prompt and blank writing page. No four-sentence model for this passage. |
| A31 | `d042.md:38-44,54`, `d051.md:40,57` | Article paragraphs 2 and 3, intended meanings and two faulty sentences. The meanings establish the editing constraint. Neither repaired sentence is supplied. |

**Outside source verification**

- The [National Weather Service Dodge City anniversary account](https://www.weather.gov/ddc/BlackSunday1935) confirms March's 12 dense and 14 light days and April's 14 dense and 12 light days. The chart and narration reproduce those counts correctly.
- [NRCS History](https://www.nrcs.usda.gov/about/history/brief-history-nrcs) supports the reserved article's projects, nurseries, watershed responsibilities and later programs. The district selection is separate.
- The [federal conservation history, page 1](https://danr.sd.gov/Conservation/docs/HistoryConservationDistricts/111%20USDA%20NRCS.pdf) and [Sylvia Rainford's Bennett biography](https://www.farmers.gov/blog/dr-hugh-hammond-bennett-sparked-creation-conservation-agency) support the historical evidence used in A6 and A7.
- [Drought Basics](https://www.drought.gov/what-is-drought/drought-basics) and [National Weather Service drought definitions](https://www.weather.gov/safety/drought) support the distinction between weather duration and agricultural impact used in the retained discussion.
- The anticipated misconceptions are marked from memory in the unit register. Timing judgments are planning estimates, untested with students. No outside factual finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:english-language-arts-grade-7:53": {"courses/english-language-arts-grade-7/u02-6/d053.md": "06e7865986d0d951"}, "day:english-language-arts-grade-7:55": {"courses/english-language-arts-grade-7/u02-6/d055.md": "dacde5fe13d24e0a"}} -->
