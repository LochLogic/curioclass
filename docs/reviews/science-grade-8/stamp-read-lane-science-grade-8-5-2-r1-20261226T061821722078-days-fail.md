STATUS: FAIL  
Line: days science-grade-8 111-116

I read all six day files in order, including their teacher, student and home sections, the 31 practice items, six exit items, associated wrong answers, materials and return records. I checked the relevant incoming day 110 work and outgoing day 117 plan. All six days total 50 minutes and match their section blocks mechanically. Ten FIRM findings remain. The most consequential are the day 115 answer disclosures, the day 116 wrong-answer key and premature partner work, and the repair paths on days 112 and 113.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d111.md:37,57-59` | FIRM | handoff | Day 110 circles students who propose different feed for the two rabbit families, as well as students who attribute everything to inheritance or environment (`d110.md:74`, `handbacks.csv:288`). Day 111 restores the two causal arrows but never repairs the unequal-feed comparison. Underlining what was kept the same does not correct a student who deliberately varied feed. | In the five-minute group, first put the two rabbit families at the same age on identical feed. Have students explain why different feed masks an inherited effect. Then connect the birth and goat evidence to the two arrows. Use the same comparison on the widespread-miss path. |
| `d111.md:13,59,75` | SOFT | handoff | The absence route calls for reading the missed example with its answer. `right-110.md:12` points back to the rabbit ticket for the case. An absent student has no completed ticket to return. | Reserve one unused `exit-110.md` master at the desk beside `right-110.md`. Name it in materials and `leans_on`. |
| `d112.md:33-39,55-59` | FIRM | timing | On a widespread F miss the boundary takes two minutes, the required plant retrieval five and the pedigree repair five. That is 12 minutes in seven. The small-group direction also traces provenance without explicitly repairing the belief that the next match must alternate. | Use the conditional 12-minute opening and omit Share on that path. In the smaller group, cover birth order and show that the same parental choice can occur again before nesting the two bars in the nucleus. |
| `d113.md:52-58` | FIRM | one-adult | The first five minutes can require the teacher with yesterday's C group, while a widespread D error requires five minutes with everyone. Five + five + two for storage = 12. The students receiving both repairs get zero independent minutes for P113-5, below the five-minute investigation floor. The protein introduction also sits inside this fully allocated block. | Move the D demonstration into the particle test in Groups. Introduce the difference between information and matter before releasing students. Leave ten minutes for P113-5, with C help during the first five, followed by two minutes of storage. |
| `d114.md:34` and `items.csv:830` | FIRM | key | P114-1 asks for the force unit while naming that unit in the stem. The keyed word can be copied without recalling day 8. | Remove “marked in tenths of a newton” and use the revised spring-scale stem in the section report. |
| `d114.md:50,56,60` and `items.csv:834` | FIRM | key | Immediately before P114-5, the teacher supplies the entire acceptable defense for the protein link. The class is told both that the area measurements fit the protein explanation and that they cannot establish how the protein works. The independent item accepts that very choice and explanation. | End Groups with the comparison and placement of evidence. Ask which link the area data measure directly, without giving the conclusion. Hold the two concluding sentences until Share, after students have written their defenses. |
| `d115.md:39,47,110-124` | FIRM | lost | The five-minute model comparison is entirely teacher explanation. P115-1 is a space-scale calculation. None of the day's six practice prompts elicits the two limits of the chromosome and whole-animal representations required by the scope. | Use P115-7 during the existing five minutes. Have students record both limits before the teacher explains them. Include the response on the student and home paths. |
| `d115.md:41-49` and `items.csv:836` | FIRM | engine | The teacher names both beneficiaries and difficulties immediately before P115-2 asks students to identify them. Its two look-fors reproduce what the teacher has just said. This is the first universal check before pair work. | Present the measured areas and birth evidence without the grower's interpretation. Have students answer P115-2 on boards, inspect all boards, then explain the possible gain and observed harm. Keep the two-minute paired revision after that check. |
| `d115.md:61-67,84` and `items.csv:782` | FIRM | key | X115 tells students the changed gene leaves the protein working and the catch steady. The marking direction explicitly checks that same sequence. The key's alternative accepts the supplied sequence without requiring an additional inference. | Use the revised X115 stem and key in the section report. Keep the student prediction conditional on the tested circumstances. Apply the same item to the home exit. |
| `d116.md:34-42` | FIRM | engine | The five-minute Warm-up sends students into pairs and gives each partner a speaking turn before the Launch `Show: jot`. The first teacher check of every student's attempt comes after partner work. This misses I2 in substance. | Make the flower review individual. Each student circles the measured result and writes one untested condition. Inspect the responses and repair B with the class. Keep the Launch jot and its check before Groups. |
| `d116.md:62-66`, `items.csv:783`, `wrongs.csv:1179` | FIRM | key | The X116 nonmeeting sample and the error C row accidentally include the valid sibling question and the direction to accept other open questions. The generated wrong-answer column therefore includes a response the day explicitly accepts. | Replace the entire wrong example in both records with “The gene itself becomes muscle.” Keep the legitimate sibling question in the answer and meeting sample. Preserve error C. |

**Counts:** 10 FIRM, 1 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 111 | 1 | 1 |
| 112 | 1 | 0 |
| 113 | 1 | 0 |
| 114 | 2 | 0 |
| 115 | 3 | 0 |
| 116 | 2 | 0 |
| **Total** | **10** | **1** |

**Data fixes for the lead:**

- Apply the P114-1, P115-7 and X115 changes specified in the section report. The governing day 114 goal is “Develop a causal chromosome-gene-protein-trait model from contrasting cattle evidence.” The governing day 115 goal is “Model helpful, harmful and neutral consequences of gene changes and consolidate the cattle explanation.” `u05-2.md:161-165,186-191` requires the evidence defense, model comparison and neutral-effect explanation. The fixes preserve these demands.
- `items.csv:783`, `s05-X116`, keep the correct `answer` and `steps`. In `samples`, retain the meeting sample before the separator and replace everything after the separator with `The gene itself becomes muscle.`
- `wrongs.csv:1179`, `s05-X116`, set `shown` to `The gene itself becomes muscle.` Keep `error=C` and the existing note.
- For the absence route, add a `materials.csv` row for the spare rabbit exit master, made day 110, used days `110 111`, teacher folder, per class, unscored. Name the case and answer together in the existing day 110 to 111 absence handback.
- The other corrections concern teaching order, repair placement and instructions. No reduction of a `days.csv` goal is needed.

**For the layer above:** The section plan needs the corresponding day 112 and 113 repair allocations, day 114 retrieval wording, day 115 board sequence, student model-limit task and X115 revision. No change to the unit's goals, assessment coverage or course duration is warranted.

**Checked / not checked:**

- **Engines and time.** The official shape and both verbose reports show no in-scope mechanical exception. The full lesson check encountered an unavailable temporary directory. The nonrendering section check found zero local failures, and `frame.py check science-grade-8` found zero structural failures.
- **Part arithmetic.** The following totals exclude storage from the independent-work column. The teacher's ordinary small group works concurrently with the class. The exceptional repair paths are addressed above.

| Day | Parts in order, minutes | Total | Independent block after storage | Universal check and teacher action |
|---|---|---:|---:|---|
| 111 | 8 + 9 + 12 + 11 + 5 + 5 | 50 | 11 | `41-47` jot, inspect Group 2 and realign sites |
| 112 | 7 + 8 + 12 + 13 + 5 + 5 | 50 | 11 | `43-47` jot, inspect the pair and redraw missing copies |
| 113 | 8 + 7 + 13 + 12 + 5 + 5 | 50 | 10 | `42-44` jot, inspect the stopping layer and retrace the particle |
| 114 | 7 + 8 + 15 + 10 + 5 + 5 | 50 | 9 | `40-44` jot, inspect predicted growth and move the stop mark |
| 115 | 5 + 8 + 9 + 17 + 6 + 5 | 50 | 17 | `45-49` boards, inspect both responses, first answer disclosed |
| 116 | 7 + 8 + 13 + 12 + 5 + 5 | 50 | 12 | `40-42` jot, inspect storage links, after premature pair work |

- The nominal independent allocation after storage is 70 of 300 minutes, or 23.3%. Day 115 has 17 minutes against its 13-minute explicit floor. The investigation days each have at least five minutes on their ordinary paths. All six exits allow four minutes for students and one for collection. Nightly marking is 30 × 16 seconds = 480 seconds, or eight minutes. Three one-minute reports plus two minutes of individual follow-up fit a five-minute Share. Day 115's debate takes two proposals and two challenges of one minute each, plus two minutes to record objections. Home totals are 37, 37, 37, 38, 38 and 38 minutes.
- **Exit teaching and answer search.** I checked each stem, answer, wrong example, teacher explanation, student page and available supporting piece. The six checks are unscored daily exits.

| Exit | Teaching evidence | Answer search and result |
|---|---|---|
| X111 | `d111.md:45-57` establishes chromosome origin, copy counts and one contribution per parent. | `families-111.md:10-21` gives complete cattle examples. `exit-111.md:14-18` gives new tags and two siblings. Students must infer the other parent's possible contributions. No complete answer supplied. |
| X112 | `d111.md:57`, `d112.md:45-57` teach parental origin, nuclear storage and chromosome copying. | The family sheet, mats, part cards and student definition do not supply the two completed tissue drawings. `exit-112.md:14-18` requires applying the copying rule. |
| X113 | `d112.md:37,53-57`, `d113.md:36,48-56` teach food production, respiration, mitochondria and the distinction between cell parts. | The exchange sheet and corrected sketches teach the jobs. `exit-113.md:14-18` supplies the oval's activity but leaves its identity and the stored-food route for the student. Reading the diagram is part of the task. |
| X114 | `d111.md:45-47`, `d113.md:54-56`, `d114.md:42-52` teach gene location, protein function and a causal trait model. | The mechanism strip and cattle comparisons have no burrower grip case. The exit supplies contrasting observations, while the student must link the inherited site to a gene and protein mechanism. |
| X115 | `d114.md:42-52`, `d115.md:39-55` teach the chain and unchanged function under specified conditions. | The flower record is a distinct practice case. The hunter stem itself gives the accepted signal-to-outcome sequence. FIRM above. |
| X116 | `d107.md:48-56`, `d111.md:51-57`, `d112.md:45-57`, `d113.md:48-56`, `d114.md:42-52`, `d116.md:42-54` teach question generation, inheritance and the two cell systems. | Checked both fish and pond-plant routes, the earlier animal and leaf examples, and the question-board covering directions at `d116.md:24,62`. Both routes can earn credit. The sibling heading stays covered until collection. The wrong-answer record is corrupt. |

- **Handoffs.** Checked `d110.md:70-78,107`, the day 110 answer pieces, `handbacks.csv:264,287-296,334-339`, the six Tomorrow blocks and `u05-3.md:53,96-99`. Day 117's plan receives the sibling questions and protein repair. Its day file does not yet exist, so actual receipt and private return are unverified.
- **Content and safety.** The cattle measurements and first-time-mother comparison agree with [the federal cattle study](https://www.ars.usda.gov/ARSUserFiles/30300500/Publications/JAS%202002%2080%201-11.pdf#page=5). The chromosome and muscle explanations agree with [MedlinePlus on cell division](https://medlineplus.gov/genetics/understanding/howgeneswork/cellsdivide/) and [MedlinePlus on myostatin](https://medlineplus.gov/genetics/gene/mstn/). The cases avoid personal disclosure. The cutting is teacher preparation, and student handling is confined to paper materials. No safety FIRM found.
- No printed-layout verification or classroom timing trial was possible. The feasibility judgments are arithmetic and reading-based estimates. Anticipated error frequencies rest on the course's memory-marked register.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:science-grade-8:111": {"courses/science-grade-8/u05-2/d111.md": "c7eac60f7e3bd042"}, "day:science-grade-8:112": {"courses/science-grade-8/u05-2/d112.md": "17674c5200ab2fa2"}, "day:science-grade-8:113": {"courses/science-grade-8/u05-2/d113.md": "70fe3dadf9eb798d"}, "day:science-grade-8:114": {"courses/science-grade-8/u05-2/d114.md": "b174861a5210291f"}, "day:science-grade-8:115": {"courses/science-grade-8/u05-2/d115.md": "0bc7fcca3c99db03"}, "day:science-grade-8:116": {"courses/science-grade-8/u05-2/d116.md": "5a6bed5d2decc0c5"}} -->
