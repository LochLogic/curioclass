STATUS: FAIL
Line: days science-grade-8 117-121

I read all five days in order, all twelve supporting pieces, the section and unit plans, the relevant course rules and ledger rows, and the earlier teaching and later hand-offs needed to check these days. The inheritance sequence builds coherently from chromosome contributions through probability and source evaluation to independent transfer. The mid-unit assessment preserves the separation of its two sheets. One FIRM stands on day 120. Its combined independent reading exceeds the course limit once the actual prompts are expanded. The days need a fix before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d120.md:15,55-61, drafts-120.md:14-26, readings-118.md:8-26 | FIRM | content | `DEFAULTS.md:7` caps everything printed for independent student reading at 400 words. `u05-3.md:77` explicitly requires combined independent reading and prompts under 400. Using `lesson.words` after expanding the item references gives 334 words for Three private records, 62 for Three readings and 27 for X120. That is **423 words** before the opening practice. The mechanical check counts the pieces separately and reports only 64 words for the day page. | Keep all three complete unit prompts and the exit. Reduce the draft headings to four words total, such as “Drafts”, “Nursery”, “Animal”, “Cells”. Use a numbered clean source sheet of at most 44 words, retaining the agencies, all three claims and the somatic gloss. Introduce the agency abbreviations on the practice copy. Read the opening practice aloud together. Recount the assembled independent material, including X120, to confirm at most 399 words. |
| d117.md:52-54,76, backup-117.md:12-16 | SOFT | content | P117-4 asks students to match a recorded trial to a square cell. The fallback gives aggregate counts only. The teacher substitutes a possible pairing and P117-6, which preserves planning and evaluation, but the printed instruction still asks for unavailable evidence. | On the fallback path explicitly cross out “Match one recorded trial” and have students label one possible pairing consistent with the table. Explain that the actual parental bars cannot be recovered from these counts. |
| d118.md:27-29,49-51 and d119.md:26-28,50-56 | SOFT | safety | `u05-3.md:73` calls for reading the room's stop rule before handling equipment. Day 117 does this. The next two sampling days carry the containment and mouth-contact precautions but omit that reminder. Day 118 also omits the low-roll instruction in `days.csv:119`. | Begin each sampling part with the stop signal and the instruction to roll low inside the rim. Take 15 seconds from the existing preparation for draws. Retain the card alternative. |
| d119.md:50-54 | SOFT | content | The live first round can produce no marked young. The second round calls for a marked young from that cross. With six independent first-round draws, for example, the chance of no marked young is 1/64. The predicted cross and supplied samples remain usable, but the live branch lacks a direction for this outcome. | Keep the zero count. For round two, construct a possible marked offspring from one marked and one unmarked bar, or use the supplied marked offspring. Label it as a modeled possibility and preserve the original sample. |
| d120.md:55, readings-118.md:10-26 | SOFT | handoff | Day 120 permits citation by number, and `u05-3.md:77` specifies numbered source lines. The three readings have titles but no printed numbers. The titles still identify the sources. | Number the three readings 1, 2 and 3 consistently on the practice and clean copies for days 118, 119, 120 and 129. |

**Counts: 1 FIRM, 4 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 117 | 0 | 1 |
| 118 | 0 | 1 |
| 119 | 0 | 1 |
| 120 | 1 | 1 |
| 121 | 0 | 0 |

The shared safety reminder is counted once on day 118.

**Data fixes for the lead:** none. The reading-load fix can preserve the existing item rows, component tests and handback schedule.

**For the layer above:** none. The existing section requirements can be met by changing the supporting print material.

### Checked / not checked

- **Mechanical checks.** Both verbose `dayshape.py report` commands completed with no findings naming these days or section 5.3. The reported engine faults belong to unit 4.
- **Sandbox limitation.** The filtered `lesson.py check` stopped because no writable temporary directory was available. The range-specific `lesson_course.py science-grade-8 117 121` check with browser printing disabled reported zero failures across the five days and their pieces. `frame.py check science-grade-8` reported zero failures. Printed page and slip fit remain unverified.
- **Engine substance.** Days 117, 119 and 120 use investigation. Day 118 uses the planned explicit explain phase. Retrieval, every-student checks and teacher responses are present at d117:34-46, d118:33-51, d119:32-46 and d120:33-47. The four days allocate 70 of 200 minutes to On your own, exceeding the 40-minute run floor. Day 118 supplies 15 minutes against its 13-minute floor. Day 120 places the previous exit's repair before the private drafts, as its plan directs. Day 121 correctly uses the Check exception.
- **Timing.** The following arithmetic includes the named distribution, collection, storage and review intervals. Six groups work simultaneously. The figures are planning checks, without classroom trials.

| Day | Full path | Shorter path | One-adult and marking checks |
|---|---|---|---|
| 117 | 7 + 9 + 14 + 10 + 5 + 5 = 50 | 45 without Share | Groups use 2 + 8 + 2 + 2 minutes. Eight trials in eight minutes give 60 seconds per trial at each table. Share uses 3 × 1 + 2 minutes. Marking takes 30 × 16 seconds = 8 minutes. |
| 118 | 7 + 8 + 10 + 15 + 5 + 5 = 50 | 45 without Partners | Together leaves eight minutes before two minutes of packing. Twelve draws in eight minutes allow up to 40 seconds each before prediction and comparison time. Partners use two individual one-minute turns within five minutes. Marking takes 8 minutes. |
| 119 | 7 + 8 + 10 + 15 + 5 + 5 = 50 | 45 without Share | Groups use 2 + 2 + 3 + 1 + 2 minutes. The individual comparison uses 8 + 2 + 5 minutes. Short Launch uses 3 + 5 minutes and retains the route check and guided comparison. Marking takes 8 minutes. |
| 120 | 5 + 5 + 5 + 30 + 5 = 50 | 45 without Partners | Partners use 1 + 1 + 2 + 1 minutes. Three independent ten-minute drafts retain their separate releases and filing. Exit uses 4 + 1 minutes. The correction and sorting minute is tight. Marking takes 30 × 30 seconds = 15 minutes. |
| 121 | 14 + 14 + 5 + 12 + 5 = 50 | Preserve all 50 minutes, split if interrupted | Forty minutes of assessment and ten of independent review. Collection precedes the second release. Priority tagging takes 30 × 30 seconds = 15 minutes. Later M1 and M2 scoring uses 15 × 1 minute per assigned night. |

- **Home paths.** The five totals are 37, 37, 38, 40 and 50 minutes. The last falls within the assessment exception in `LESSON-DAY.md:257-260`.
- **Hand-offs.** Checked X116 through X120, T118 and T119, draft comments, the three score returns and late-work arrangements against `handbacks.csv:296-312,339-343`. Days 123-125 carry the available feedback and score returns. The day 122 page is unwritten in this checkout. Its section plan and repair sheet establish the intended repair, but the actual receipt of X120 and the day 121 tags cannot yet be confirmed. Days 128 and 129 were checked against their section plan.

### Individual exit and assessment checks

| Item | Teaching evidence | Answer exposure and result |
|---|---|---|
| X117 | d117:38,44-54,60 teaches ordered outcomes, one contribution per parent, the square and simple dominance. | Checked the family drawing, chromosome cards, tally, fallback record and spot practice. None supplies the crested siblings' completed diagram and square. The two Dd and two dd paths are correct. |
| X118 | d118:35-43,49-55 teaches pooling, proportions, sampling variation and comparison with a prediction. | Checked the class graph, recorded draws, sampler, feedback and teaching examples. The fin batches are new. Their combined 6/16 exceeds 1/4. No worked answer is exposed. |
| X119 | d117:44-54 and d119:42-62 teach parental contributions, a mixed-by-unmarked cross and testing a promise against evidence. | Checked the sampler, sales notice, source readings and feedback. The practice advertisement concerns treatment. The pollen guarantee requires a new counterexample. Both parents can supply lowercase l. |
| X120 | d117:38-60, d118:37-51 and d119:50-54 teach independent contributions, equal-chance paths and sample variation. | Checked the returned comparisons, opening questions, crop proposal, readings and drafts. No worked mixed-by-mixed snail distribution appears. The four paths give 1/4, 1/2 and 1/4. The key follows independent work. |
| P3 | d118:57-61, d119:42-68 and d120:35-51 teach selection, direct changes, reproductive-cell limits, source comparison and societal trade-offs. | The clean readings supply the required evidence. They do not supply the complete nursery synthesis, the choice of source limitation or the student's societal question. The sales and payment examples are put away. The reading-load finding above remains. |
| P1 | d114:42-50, d115:39-57 and d116:46-54 teach chromosome location, protein action, helpful and harmful consequences, retained function and limits of evidence. | Checked the earlier examples and staged draft sheet. The feeding and swimming case is reserved. The cell prompt remains covered until the animal response is collected. |
| P2 | d112:39-61, d113:44-56 and d116:46-48 teach both systems, exchange, wall support, instructions, protein production and food use. | Checked the earlier particle paths and both draft prompts. No worked free-passage failure supplies the required leak and second-part consequence. |
| M1 | d114:42-50 and d115:39-57 teach the causal chain, contrasting outcomes and an unmeasured condition. | Checked sheet one, its companion cell question, the earlier teaching records and the prior drafts. The bite-force comparisons are new. The chromosome wording on sheet two is withheld. |
| M2 | d112:39-61, d113:36-56 and d116:46-48 teach the five part functions and the connection between food production and use. | The sheet supplies the treatment and food sources. Students must infer the differing outcomes and explain the failed substitution. Neither M1 nor the earlier membrane case provides that explanation. |
| M3 | d117:38-54 and d118:37-51 teach chromosome contributions, backward inference, probabilities and sample size. | Checked the earlier crosses, curled-tail inference and both check sheets. No earlier example gives the hidden moth pair from both observed classes. Rr is required, with probabilities 1/2, 1/2 and zero. The consistent-follow-through scoring direction is present. |

- **Sources checked online.** [UC Davis, Maize History](https://rilab.ucdavis.edu/maize_history.html) supports the origin, adaptation and continuing traditional cultivation claims. [FDA, Types of Genetic Modification Methods for Crops](https://www.fda.gov/food/agricultural-biotechnology/types-genetic-modification-methods-crops) supports the three crop actions. [National Library of Medicine, What is gene therapy?](https://medlineplus.gov/genetics/understanding/therapy/genetherapy/) and [Ethical issues surrounding gene therapy](https://medlineplus.gov/genetics/understanding/therapy/ethics/) support the treatment and inheritance distinction. The [OpenSciEd genetics overview](https://openscied.org/instructional-materials/8-5-genetics/) supports the broad lesson sequence.
- **Cattle evidence.** The exact USDA link in the unit plan was inaccessible through the web tool. The indexed [Short et al. study, Table 3](https://www.ars.usda.gov/ARSUserFiles/30300000/Publications/short02JAS.pdf#page=5) reports the intermediate one-copy group mean used by the simplified cattle model.
- **Safety and sensitivity.** Checked coin containment, card substitution, animal and plant examples, privacy, absence arrangements and assessment separation. No personal genetic or financial disclosure is requested. The graph scale and inherited chromosome labels agree with the tasks. Visual polish was outside this read.
- **Memory.** The predicted misconceptions are identified as memory-based in the unit register. No finding relies on recollection of previous reviews. Classroom pacing and ease of writing remain professional estimates.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:science-grade-8:117": {"courses/science-grade-8/u05-3/d117.md": "d1aa06411d847345"}, "day:science-grade-8:118": {"courses/science-grade-8/u05-3/d118.md": "e3761986e7cba7b1"}, "day:science-grade-8:119": {"courses/science-grade-8/u05-3/d119.md": "339288714306dd38"}, "day:science-grade-8:120": {"courses/science-grade-8/u05-3/d120.md": "31c129bde0e9334d"}, "day:science-grade-8:121": {"courses/science-grade-8/u05-3/d121.md": "0d30cb0d9ab6d195"}} -->
