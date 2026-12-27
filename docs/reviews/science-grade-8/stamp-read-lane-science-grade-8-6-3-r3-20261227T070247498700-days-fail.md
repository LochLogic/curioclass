STATUS: FAIL
Line: days science-grade-8 140-144

I read days 140 through 144 in order, including teacher, student and home instructions, all 19 practice rows, four exit rows, both mid-unit items, their associated keys and wrong answers, and the relevant earlier and receiving pages. The independent checks use new evidence and have identifiable prior teaching. Day 140 loses genuine retrieval because both opening answers are supplied before students have to retrieve them. The two originating section faults are reported above and are not counted again here.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/science-grade-8/u06-3/d140.md:34-36`; `items.csv:994-995` | FIRM | engine | I1 in `ENGINES.md:52` requires every student to retrieve earlier learning. P140-1 asks which feature could pass by inheritance and calls the correct choice an “inherited stripe.” The next step names 44 million years and draws both edges above the two finds before asking students to locate evidence of coexistence. Both responses are supplied, leaving no uncued retrieval in the Warm-up. | Give two neutral feature histories, one involving a scrape acquired after hatching and one involving a stripe present at hatching in related animals raised apart. Ask which is better evidence of inheritance and why. Have everyone commit before the explanation. For P140-2, let students independently locate the shared date before naming 44 million years or drawing the comparison. |
| `courses/science-grade-8/u06-3/d140.md:44,52` | SOFT | handoff | The independent support group and the whole-class Launch repair are named, but the response to a few students who still equate steering with kinship is implicit. The gap group already has the first five independent minutes. | During the remaining eight independent minutes, revisit the few incorrect steering predictions and ask those students to point to the rim and chain before continuing. |
| `courses/science-grade-8/u06-3/d141.md:34` | SOFT | timing | The five-minute opening includes one minute for the returned cue. That leaves four minutes for the comparison routine, second history, inspection and application to the penguin model. With 30 sketches, a three-second inspection per sketch takes 90 seconds, leaving 150 seconds for all other actions. This is tight but feasible with a simultaneous display. | Make the simultaneous display explicit. Allocate one minute to the cue, one to the comparison, two to sketching and scanning, and one to the shared correction. Finish the individual penguin transfer during the existing independent support interval. |
| `courses/science-grade-8/u06-3/d142.md:54-56` | SOFT | timing | The independent block includes the named five-minute group, model revision, alignment of several earlier records, a diversity review and a preservation explanation. The teacher-led review is embedded in a block described as thirteen minutes of independent revision. | Give the diversity and preservation reminders at the end of Groups. Keep the thirteen-minute independent block for students' own comparisons, annotations and the named small group. |
| `courses/science-grade-8/u06-3/d143.md:34-38` | SOFT | handoff | The teacher must keep the two separately issued sheets paired privately, but neither interval says how collection order or identity is preserved. The missing master fields are recorded in the section report. | Tell students to enter their private number on each sheet and collect by numbered table stacks within each twenty-minute interval. |
| `courses/science-grade-8/u06-3/d144.md:37-39,57` | SOFT | handoff | The page gives the assessment note priority and provides parallel contrasts, but it does not say which contrast a student should use when the held X142 cue and the assessment note identify different errors. Both have return time and a repair opportunity. | State that the assessment note determines the first contrast, and that a different X142 cue uses the remaining independent revision time after the priority repair. |
| `courses/science-grade-8/u06-3/d144.md:63-65,87-91` | SOFT | ladder | The classroom defines frequency and identifies the denominator. The home version jumps from circling the eleven prints to comparing the island shares without explicitly showing the fraction construction promised in the section plan. | After P144-2, have the parent write `6/11`, point to the marked six and the entire eleven, and then let the student construct the island fractions independently. |

Counts: 1 FIRM, 6 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 140 | 1 | 1 |
| 141 | 0 | 1 |
| 142 | 0 | 1 |
| 143 | 0 | 1 |
| 144 | 0 | 2 |
| **Total** | **1** | **6** |

**Data fixes for the lead**

`items.csv`, `s06-P140-1`, replace the stem with “Invented for practice. One animal has a scrape from a fall. Several related animals raised apart have the same stripe at hatching. Which observation better supports inheritance? Why?” Replace the key and look-fors with “The stripe is better evidence because it occurs from hatching in related animals raised apart. The scrape was acquired in a fall.” Update the two samples, corresponding `wrongs.csv` explanation and item version. Preserve the item ID, day and skill. P140-2 needs a change in delivery order only.

**For the layer above**

The section report identifies the source-evidence omission in days 141 and 142, the preanswered day 144 prediction and the unit marking discrepancy. No additional change to the layers above is needed from this day read.

**Checked / not checked**

- **Engine and timing.** The named parts sum to the following minutes. The four teaching days each provide thirteen scheduled independent minutes. Day 143 correctly uses the Check exception.

| Day | Full path | Short path | At home |
|---|---|---|---|
| 140 | 7 + 8 + 13 + 13 + 5 + 4 = 50 | 45 without Share | 38 |
| 141 | 5 + 9 + 14 + 13 + 5 + 4 = 50 | 45 without Share | 38 |
| 142 | 7 + 8 + 12 + 13 + 5 + 5 = 50 | 45 without Share | 38 |
| 143 | 20 + 20 + 10 = 50 | Full sitting retained | 50 |
| 144 | 6 + 6 + 5 + 13 + 16 + 4 = 50 | 45 without extra titles | 38 |

- The investigation run on days 137-142 has 75 individual minutes out of 300, or 25%. The run on days 144-147 has 55 out of 200, or 27.5%. Both exceed the 20% run floor. Day 138 provides the explicit explanation before the check.
- **I2.** Days 140, 141, 142 and 144 have `Show: jot` at lines 42, 40, 44 and 47 respectively. Each names inspection and an instructional response. The substantive problem with the last prediction originates in the section plan.
- **One adult.** Six groups of five work concurrently. Three one-minute reports leave two minutes in a five-minute Share. Day 144's six groups of four and one of six account for all 30 students. Its first five partner minutes and eleven survey minutes fit the stated sixteen, with the survey opening at minute 35 or 30. The opening cue allocations match `handbacks.csv:359-363,381-383`.
- **Marking.** Days 140-142 each require 30 × 20 seconds = 10 minutes. Day 143's initial routing requires 30 × 30 seconds = 15 minutes. Day 144's 25-minute marking calculation is correct. The day 145 and 146 receiving instructions explicitly return M1 and M2.
- **Reading load.** Used `scripts/lesson.py`'s `words()` with expanded item references. The student frames with practice questions contain 125, 96, 126, 69 and 140 words respectively. Day 143 uses the two complete masters instead of the index, totaling 141 words. Reused diagrams and tables were checked for the portions students actually need to read. The full text of every old sheet need not be independently reread. No demonstrated breach of the 400-word course cap.
- **Safety and access.** The paper equipment is prepared by the teacher, the required quantities match the receiving page, and personal beliefs and family information are excluded. I checked factual diagram content, not artistic quality or rendered pagination.

**Scored questions, teaching and answer exposure**

| Item | Where the necessary learning occurs | Where the answer was checked | Result |
|---|---|---|---|
| X140 | `d132.md:54`, `d137.md:59`, `d138.md:42`, `d140.md:44-54`. Common ancestry, branching alternatives, shared arrangements and changed proportions. | Steering drawings, digging and climbing pair, Penguin grid, prior graph and searches, teacher and home wording, student page and slip. | The Flint, Moss and Slate combination is new. No supplied answer to that comparison. |
| X141 | `d141.md:42-50`. Predictions distinguished from observations, incompatible intact contacts distinguished from damaged surfaces. | Back plates, notebook columns, teacher model, home prompts and slip. | Students must generate counterevidence for the recovered chest center. The block and arches illustrate the principle without supplying that observation. |
| X142 | `d138.md:44-54`, `d139.md:47`, `d140.md:44-48`, `d141.md:34`, `d142.md:46-56`. Ordered diversity counts, incomplete preservation, competing function and structural evidence, limits on descent. | Three lines, West and East, Later searches, support drawings, Penguin model, class-model update and slip. | The new sequence gives 2, 3, 2 forms. A and C share the joint pattern. The generic uncertainty reminder immediately beforehand concerns the penguin case and does not give the new comparison. |
| M1 | `d138.md:44-58`, `d139.md:47-59`, `d142.md:46-56`. Order, occurrence, diversity, extinction evidence, structural change and consistent preservation. | `shell.md:9-37`, expanded M1 stem, earlier work, day 143 captions, administration and home directions. | All four pairs are supported. The record gives 2, 3, 3 forms. R's last observation is at 20 million years. Repeated later misses support cautious loss. The sheet supplies evidence without its interpretation. |
| M2 | `d132.md:54`, `d138.md:42`, `d140.md:44-54`, `d141.md:34,46-50`, `d142.md:54-64`. Shared structure, modified proportions, function and ancestry limits. | `limbs.md:9-27`, all three SVG paths and captions, expanded M2 stem, prior X142, teacher and home directions. | A and B have the shared one, two and five arrangement with differing widths. C has a rod and rays. The prior swimming comparison does not supply these drawings, their identifying evidence or the new supported pair. |
| X144 | `d144.md:41,49,63-65`. Whole-group denominator, construction of a share, comparison across surveys and missing causal evidence. | Crest snapshots, eleven-print model, island tallies, definition, student page, home directions and slip. | The fixed numerator and shrinking total are new. `29/87 = 1/3` and `29/58 = 1/2`. Increased frequency with an unchanged banded count is correctly keyed. |

- `dayshape.py report` in both requested modes yielded no in-scope findings. The full lesson check encountered the read-only temporary-directory failure. The scoped nonprinting fallback found zero failures and informational notes only. The frame check passed.
- No live classroom trial, rendered print check, full blind key read or specialist safety review was performed. Timing judgments are estimates. No finding relies on remembered outside information.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:science-grade-8:140": {"courses/science-grade-8/u06-3/d140.md": "3e916266e27e78eb"}, "day:science-grade-8:141": {"courses/science-grade-8/u06-3/d141.md": "64c6d211e1c065ac"}, "day:science-grade-8:142": {"courses/science-grade-8/u06-3/d142.md": "409eacb580a76fb4"}, "day:science-grade-8:143": {"courses/science-grade-8/u06-3/d143.md": "365fe667e48f86b6"}, "day:science-grade-8:144": {"courses/science-grade-8/u06-3/d144.md": "7d30b594ad4622ec"}} -->
