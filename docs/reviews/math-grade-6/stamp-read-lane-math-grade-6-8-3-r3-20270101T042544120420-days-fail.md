STATUS: FAIL  
Line: days math-grade-6 147-150

I read all four days in order, the section plan and its four supporting pieces, the full unit plan, the relevant course rules and CSV records, and the adjoining material needed to trace repairs. The mathematical sequence progresses coherently from equal sharing through balance and average distance to comparison. All four exits test taught ideas on fresh data. One repeated answer-exposure fault on the projected warm-up path needs correction before Claude’s final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d147.md:34`, repeated in `d148.md:34`, `d149.md:34`, `d150.md:34` | FIRM | content | Each warm-up gives the first question 30 seconds, then directs students to check the display during the first 90-second scan, before attempting the second question. The generated display puts both answers on one screen (`scripts/lesson.py:2938-2965,3089-3095`). Following that sequence exposes 46, 10.23, 12.45 or 6.12 before the corresponding calculation. This breaks the same-question answer rule in `AGENTS.md:114-116` and the retrieval requirement in `ENGINES.md:52`. Counted once where it starts. | On all four pages, replace the direction to check the display during both scans with “Keep answers covered. During scan one, reverse-check the first result. Reveal both answers only after everyone attempts the second.” Use division by three, doubling to 100, counting quarter units and multiplying by four respectively for the first checks. Keep the existing seconds. |
| `d147.md:44` | SOFT | handoff | On the combined calendar the page directs the teacher to check the Twin plots change against the section 8.2 opener. That opener, line 57, routes the retry but does not give its answer. The answer is in `d146.md:40` and `items.csv:1846`. The two-minute slot and the correct task survive. | Replace the combined-calendar sentence with “If combined, shift Twin plots’ 25 to 27 instead. Check for a right tail to 27 and span 18 to 27 centimeters.” Retain the one-minute attempt and one-minute check. |
| `d147.md:56,140` | SOFT | content | The repeat task `s08-P147-14` lets students change the target without explaining feasibility. With visible piles 4, 8 and 5, a target of 4 would require a missing pile of negative one. The key and section plan line 79 assume feasible targets. | Tell students to choose a target for which four times the target exceeds the visible total. Give this guard orally before the repeat rounds. |
| `d149.md:97`, `d150.md:50-52` | SOFT | handoff | The I and H repairs cover cancellation and reversed meanings. A student who adds all four distances correctly but reports their sum as the average has a repair slot, although neither numbered route explicitly addresses that error. It is outside the two planned exit errors. | Mark that slip “Share the distance total over every place.” Use the existing first five minutes on day 150. Have that student label the distance sum and divisor separately on the changed two-strip example before averaging. |
| `d150.md:54,95` | SOFT | handoff | The day establishes error J using four dots centered at 18. The next repair uses the separate two-dot comparison centered at 20 from `u08-3.md:47` and `opener.md:44`. The direction to save strips does not identify which comparison students should retain. The opener supplies the missing detail. | Replace “then save strips for tomorrow” with “Save the opener’s 20, 20 versus 15, 25 comparison for tomorrow’s strip repair.” |

**Counts: 1 FIRM, 4 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 147 | 1 | 2 |
| 148 | 0 | 0 |
| 149 | 0 | 1 |
| 150 | 0 | 1 |

The repeated warm-up finding is charged to day 147 only. Its correction applies to all four days.

**Data fixes for the lead:** none. The findings can be addressed in the teacher directions without changing the assessed items, keys, minutes or handback rows.

**For the layer above:** none requiring a change to the mathematical goals or assessment. One wording reconciliation belongs with the lead. Section plan line 55 and unit plan line 183 require the invented-data label to print on student materials, while `LESSON-DAY.md:235-239` and `scripts/practice_label.py:1-14` expressly remove it from math student output. Replace the printing requirement in those plans with a requirement to retain the label in source text and teacher-facing materials, consistent with the established build rule. The day sources already carry the label.

**Checked / not checked:**

- **Mechanical checks.** Both requested `dayshape.py report` commands completed with zero days or plans off their engine. `frame.py check math-grade-6` reported zero failures.
- **Lesson check.** The requested filtered `lesson.py check` stopped because the sandbox provided no writable temporary directory. I ran its read-only `check_day`, `new_day_gates`, `check_piece` and `new_piece_gates` functions directly on the eight section files. No failures. Notes concern the unwritten receiving days 151 and 152. Printed pagination and physical slip fit remain unverified.
- **Engines.** All four use the explicit engine in the required order. Each has visible retrieval, a `Show: boards` check with a teacher response, twenty scheduled independent minutes, a group selected from the previous exit, a private individual exit and a Tomorrow handoff. The projected retrieval issue is recorded above. Together checks occur at `d147.md:48`, `d148.md:46`, `d149.md:48` and `d150.md:46`.
- **Timing.** Each ordinary day totals 5 + 10 + 5 + 20 + 5 + 5 = 50 minutes. Omitting Partners gives 45. Each opening totals 30 + 90 + 75 + 90 + 15 = 300 seconds, with each scan taking 30 × 3 seconds. Prefiling avoids a separate individual handout. Teach divides into 4 + 4 + 2, 2 + 2 + 6, 7 + 2 + 1 and 8 + 2 minutes respectively. Together on day 147 uses 90 + 45 + 90 + 75 = 300 seconds. Days 148 and 150 use 30 × 2 = 60 seconds for the scan, leaving 240 seconds for marking, explanation and correction. Day 149 uses 3 × 30 × 3 + 30 = 300 seconds, with initial writing in Teach.
- **Independent work and collection.** The ordinary solo allocation is 5 + 10 + 4 + 1 = 20 minutes. The repeat constructions provide continuing work during coaching. Partners use 2 + 2 + 1 = 5 minutes in fifteen simultaneous pairs. Each exit uses 15 + 240 + 45 = 300 seconds. The combined day 147 runs 5 + 5 + 10 + 5 + 20 + 5 = 50, or 45 with solo reduced to 5 + 6 + 3 + 1 = 15 minutes. The two incoming histogram repairs retain separate slots.
- **Preparation and marking.** Each page states 5 + 3 = 8 preparation minutes and 30 × 20 seconds = 10 marking minutes including cues and filing. Day 150 has the heaviest judgment load. These are planned allowances, not observed classroom times. Home totals are 37, 35, 35 and 35 minutes.
- **Reading and materials.** The student frames, expanded practice prompts, tickets and additional same-day retry prompts count 387, 324, 373 and 332 words respectively before removing invented-data labels. The ordinary routes fit the 400-word limit. I checked the paper alternatives, reuse of counters, histograms and distance cards, SVG positions and plotted values, written supports and blank backs. No safety or disclosure fault found.
- **Handoffs.** Checked `handbacks.csv:173-178`, days 145 and 146, both preceding opener routes, and the day 151 plan. Nearly and not yet are counted together. The first five solo minutes and separate starred retries are preserved. Actual receipt on days 151 and 152 cannot yet be checked because their day files are unwritten.

**Exit-by-exit teaching and answer check**

| Item | Where taught | Answer search and result |
|---|---|---|
| `s08-X147` | `d147.md:40-48,56` teaches equal shares, conserved totals and the original pile count. | Checked the tape example, three-pile model, five-dot check, Sharing places, repeat construction and partner routes. None supplies the new four-pile calculation. The key correctly gives 20 ÷ 4 = 5 counters. |
| `s08-X148` | `d147.md:42,56` establishes sharing. `d148.md:38-46,54` connects transfers to balanced distances. | Checked both Balance arrows plots, the repair prompts, reconstructed dot and partner example. None supplies the two demonstrations for 2, 2, 5. The mean is 3, with shortages 1 + 1 matching excess 2. |
| `s08-X149` | `d149.md:38-48,56,93` teaches unsigned distance, averaging, the zero-distance place and interpretation. | Checked the two-strip model, separate Together plot, Distance cards front, repeat triples and partner partition. The worked model also yields 3 centimeters, but the exit requires different observations and distances. Its distances 5, 1, 3, 3 average 3 centimeters. No same-question answer found. |
| `s08-X150` | `d149.md:38-40,56` teaches MAD. `d150.md:38-46,54,62` teaches the separated observation’s contribution and comparison at a common mean. | Checked the reverse card, original and changed plots, independent counterexamples, partner case and extension. The two raw groups are reserved for the exit. Both means are 6 centimeters, with MADs 1 and 3 centimeters. The isolated 12 increases B’s spread. The exact half contribution is correctly optional. |

All four exits direct students to close practice, scrap, folders and notebooks and cover the board, charts and models before opening tickets. The issue in the findings table concerns the warm-ups, not the exits.

- **Outside sources verified.** The credited grade 6 unit 8 lesson narratives support the sequence of [equal sharing](https://im.kendallhunt.com/MS/teachers/1/8/9/preparation.html), [balance point](https://im.kendallhunt.com/MS/teachers/1/8/10/preparation.html), [mean absolute deviation](https://im.kendallhunt.com/MS/teachers/1/8/11/preparation.html) and [comparison using mean and MAD](https://im.kendallhunt.com/MS/teachers/1/8/12/preparation.html). The day credits match the repository’s prescribed adaptation form.
- **From memory.** The predicted student errors are marked from memory in the plans and error register. Their prevalence was not independently established. The mathematical judgments above were checked against the supplied cases and calculations.
- **Scope.** No section verdict, blind key certification or rendered-art review. No files changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:math-grade-6:147": {"courses/math-grade-6/u08-3/d147.md": "87776d858c70b921"}, "day:math-grade-6:148": {"courses/math-grade-6/u08-3/d148.md": "c008a8d8c91c3349"}, "day:math-grade-6:149": {"courses/math-grade-6/u08-3/d149.md": "6693bad2a7dc1b93"}, "day:math-grade-6:150": {"courses/math-grade-6/u08-3/d150.md": "235732a91117cd2d"}} -->
