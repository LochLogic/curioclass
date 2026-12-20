STATUS: FAIL
RIPPLE: yes (day 24 scoring, day 28 response groups, day 22 practice pictures and the 20-minute path)

# Independent read of Health K to 2, section 4.1

Three FIRM faults. The assessment has a substantial scoring contradiction, two correct assessment pictures repeat teaching pictures, and the shorter-period timetable does not fit as written.

## FIRM faults

### 1. The helper scoring rule changes the meaning of partial success

**Location.** `docs/courses/health-grades-k-to-2/u04-1.md:99,172`, `courses/health-grades-k-to-2/u04-1/key-guide.md:12`, `record.md:14,23-26`.

**Problem.** The section twice restricts *shown with help* to successful prompted retries. The unit plan (`s04.md:52`), scope and sequence (`scope-and-sequence.md:27`) and frame (`frame.md:73-74`) also assign that mark when a step is demonstrated on some tries.

A child independently linking Val to listening but missing Ren's protective action has demonstrated the helper step on one of two tries. The section leaves that child without the prescribed overall mark. The picture key's instruction to count a gap can then distort the response tally.

For example, six children making one correct helper link each and four missing the safety choice should produce four *not yet seen* choice marks and zero *not yet seen* helper marks, assuming everyone else succeeds. Counting incomplete helper performances as misses reverses the rehearsal decision.

**Exact fix.** Replace both restrictive sentences and add this rule to the picture key and record legend:

> Two correct independent helper links mean shown. One correct link across two completed attempts means shown with help. Neither correct means not yet seen. A successful prompted retry also earns shown with help. Preserve the original independent evidence and record actual prompting separately. Leave missing observations pending. Count only not yet seen steps in the class response tally.

Keep separate helper and sign observations and the existing independent scoring of item 2.

### 2. Two assessment answers reproduce the teaching pictures exactly

**Location.** `u04-1.md:38,46-49,143`, `ride.md:15`, `rides.md:12,16`.

**Problem.** The section requires fresh assessment art. The unit calls for unseen pictured scenes (`s04.md:43-44`). I compared the SVG content of the answer options directly.

| Assessment item | Correct picture | Identical teaching picture |
|---|---|---|
| 3a | Right, fastened harness | `ride.md:15`, middle panel |
| 3b | Left, worn seat belt | `ride.md:15`, first panel |

Both complete rider-and-restraint drawings are copied into the correct options. The incorrect alternatives are new. A child can select the familiar pictures without distinguishing fastening from merely having a restraint available.

This is an assessment-content issue under `UNIT-PLAN.md:98-106`, independent of drawing quality. The familiar vocabulary symbols in item 7 are expressly permitted by the unit and do not present the same problem.

**Exact fix.** Replace the two day 22 teaching illustrations in `ride.md:15` with genuinely different depictions, such as different riders and a different viewpoint showing the harness and the driver's shoulder-and-lap belt. Keep the single-example teaching format. Preserve the assessment pairs, correct sides, prompts and keys.

### 3. The 20-minute route exceeds its available time

**Location.** `u04-1.md:105-110,168-175,185`, against `scope-and-sequence.md:283`.

**Problem.** The short-year provision correctly folds day 20 into neighboring days. The separate shorter-period provision remains unresolved.

- **Day 19.** Moving the entire eight-minute partner rehearsal into the classroom routine still leaves 3 + 5 + 3 + 6 + 5 = **22 minutes**.
- **Day 24.** Distribution, strip, collection and booklet alone total 2 + 7 + 1 + 11 = **21 minutes**, before the four-minute tally and five-minute response. These are simultaneous pictured responses. Moving individual scribing outside the slot does not recover those minutes.

**Exact fix.** Add a shorter-period paragraph to field 8 with explicit allocations. One workable draft, untested with children, is:

- Day 19: opening 3, model 5, guided replay 3, private hand 4, exit ticket 5. Move partner rehearsal into the same week's routine before the exit ticket.
- Day 24: prestack covered materials. Allow 3 minutes for opening and both helper links, 1 for the safety moment, 30 seconds for strip collection, 6½ for the remaining pictured items, 4 for tallying and 5 for response. Within the 6½ minutes, allow 30 seconds per gear pair, 60 seconds for item 4, 45 seconds each for items 5 and 6, 60 seconds for item 7, 75 seconds for item 8 and 15 seconds for closing.
- Place extended individual responses and scribing in the same week's classroom routine, preserving independent attempts before linked feedback. Explicitly schedule the displaced day 22 doll turns alongside the relocated partner rehearsal.

The shortened check needs a classroom timing trial. Preserve every assessed component.

## SOFT notes

1. **Day 21 decision evidence.** `u04-1.md:29-31` emphasizes deciding to pause. `items.csv:190-191` and `key-guide.md:24-26` distinguish recognizing the decision from making an unsafe proposal. State explicitly that recognizing the decision while still inside earns that component, with unsafe proposals addressed separately. This protects the kindergarten boundary before grade 1 option comparison.

2. **Day 24 rehearsal exception.** `u04-1.md:99` gives a general direction for fifteen pairs to rehearse before solo work. Day 24 correctly specifies no practice before assessment at line 168. Limit the general direction to teaching days.

3. **Day 23 delivery.** `key-prompts.md:42` begins the ending list with “From the top the child backs away.” In a slide scene, that can sound like the child is backing away from the top of the equipment. Say “Read the left column from top to bottom” as a teacher direction, then begin the character's actions.

4. **Teacher preparation.** `opener.md:16` gives a general quantity of 30 individual sheets. Several days require multiple sheets per child. Point to the daily print lists for actual quantities, particularly the fair booklet. The $3 printing estimate remains unverified.

5. **Day 22 handovers.** `u04-1.md:145-146` accounts for all 30 turns correctly. The 36 seconds include reset and handover, leaving little recovery time. Keep the pre-adjusted equipment and directed-hands option, and explicitly carry unfinished demonstrations into a later routine without recording them as completed.

## For the layer above

- **Missing wrong-answer data.** `items.csv:206` contains the item 8b favorite-color miss. `s04.md:61`, `u04-1.md:60`, `errors.csv:38` and `handbacks.csv:121` consistently assign H. However, `wrongs.csv:121-123` moves directly from item 7 and unscored item 8a to oral practice. There is no `s04-E8b` wrong-answer row. Add the favorite-color response with error H and its meaning. The generated key uses `wrongs.csv` for that column (`scripts/lesson.py:2312-2321,2337-2341`). The section's own letter assignment is correct.
- **Shorter-period feasibility.** The scope's general instruction needs a concrete implementation for this assessment. If the compressed picture timings prove unattainable, the lead should specify how the remaining work is divided across the classroom routine while preserving the response and all assessment items.

No change to the owned indicators, unit goals, sensitive-unit boundary or progression is warranted by this read.

## For the lower layers

The following are handoffs for the day-page read. They do not determine this verdict.

- `d019.md:77-79` and `d024.md:71-73` offer preparation shortcuts without the necessary 20-minute allocations. Carry the corrected shorter-period plan into those pages.
- `d023.md:90` and `d024.md:55` give the ordinary E23 return schedule. On the Unit 5 leave-out route, state the exception locally. Return E23 at the opening of the extension, then omit that hand-back from the postponed fair check, following `u04-1.md:86,185`.
- `d024.md:49-55` should carry the corrected partial-success classification into the tally and rehearsal decision.
- Check the day 28 grouping instructions against that same classification when the correction lands.

## What I checked

### Assessment

Read all 36 listed section pieces and the section plan in the supplied order. Checked the embedded picture content, the five exit tickets, all twelve end-of-unit response components, the separate day 20 Exit box, oral practice, the record sheet, error register and hand-back rows.

The printed questions and teacher-key answers match their item rows. All present wrong-answer letters resolve to the register, with no duplicate conflicting assignments found. The missing 8b row is identified above.

Independently checked the fair answers:

| Item | Expected evidence |
|---|---|
| 1a | Val to ear |
| 1b | Ren to protecting hand |
| 2 | Stair top alone |
| 3a, 3b, 3c | Right, left, left |
| 4 | Middle ending, leave both and tell |
| 5 | Caregiver to Sol |
| 6 | Continuous clear-air route around the tent |
| 7 | Most adults do neither |
| 8a, 8b | Unscored way home, scored safety reason |

The choice of route home remains unscored. The teacher retains the safety reason as the valuing evidence.

### Sequence and time

| Day | Kind | Full minutes |
|---|---|---:|
| 19 | Understanding | 30 |
| 20 | Fluency | 30 |
| 21 | Understanding | 30 |
| 22 | Understanding | 30 |
| 23 | Understanding | 30 |
| 24 | Check | 30 |

The full sequence matches `days.csv:20-25`. Day 22 has 18 minutes of concurrent equipment turns. Day 24's booklet allocations total exactly 660 seconds. The folded day 21 totals 30 minutes, including the relocated private self-check.

Checked the Unit 3 retrieval, help and decision card withdrawals, both self-checks, Unit 5 leave-out route, year-end handoff and grade 1 returns. The section has 1,260 counted words against the 1,600-word cap.

### Classroom and sensitivity

The doll-only helmet practice, prohibition on sharing helmets, picture-only hazards, private helper drawing, fictional characters, bilingual notes, school-adult alternative, accessible response modes and disclosure directions are present. Both the one-child and one-projector routes are specified.

I found no required disclosure about a child's home, family, finances, body, religion or exposure to smoking. The Spanish notes retain the essential choices and privacy protections.

### Sources

The following linked sources opened and supported the relevant claims or reference roles.

- The [2024 National Health Education Standards](https://shapeamerica.org/standards/health/new-he-standards/) support the two owned actions. The [HECAT 2021 index](https://www.cdc.gov/healthy-youth/hecat/2021-edition.html) and its [Safety](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_s.pdf), [Alcohol and Other Drugs](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_aod.pdf) and [Tobacco](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_t.pdf) modules support the behavior mapping.
- [Child passenger safety](https://www.cdc.gov/child-passenger-safety/about/), [bicycle helmet evidence](https://www.cdc.gov/transportation-safety/calculator/bike-helmet.html), [helmet selection for kick scooters](https://www.cpsc.gov/s3fs-public/349-WhichHelmetBrochure_3-23-2026_PRINT_0.pdf?VersionId=aZcVAGW_YRL14br6.1SUlVkNhKKM8saf), [helmet fitting](https://www.nhtsa.gov/sites/nhtsa.dot.gov/files/8019_fitting-a-helmet.pdf) and [pedestrian safety](https://www.nhtsa.gov/road-safety/pedestrian-safety) support the protective actions.
- [Medication safety](https://www.cdc.gov/medication-safety/protect/index.html), [Poison Control's guidance for teaching children](https://www.poison.org/articles/teaching-children-to-take-medicine) and [Missouri Poison Center's preschool guidance](https://missouripoisoncenter.org/poison-prevention-lesson-plans/preschool/in-the-home/) support adult supervision, intended recipient, leaving hazards alone and telling.
- [Vaping health effects](https://www.cdc.gov/tobacco/e-cigarettes/health-effects.html) and [secondhand smoke effects](https://www.cdc.gov/tobacco/secondhand-smoke/health.html) support the lung and exposure teaching. The [2024 adult tobacco summary](https://www.cdc.gov/tobacco/php/data-statistics/adult-data-cigarettes/index.html) confirms the cited 19.8% for 2022, supporting the plain-language majority statement.
- [Disclosure guidance for educators](https://nj.gov/education/safety/sandp/cwss/childabuse/docs/ErinsLawResourceDocument.pdf#page=16) supports listening without probing and following reporting procedures. [CDC reuse guidance](https://www.cdc.gov/other/agencymaterials.html) supports checking restrictions on reused materials.

**Browser check remains pending** for the previously refused [car seat and booster page](https://www.nhtsa.gov/vehicle-safety/car-seats-and-booster-seats) and [federal Poison Help](https://poisonhelp.hrsa.gov/). I did not retry either refusal. Neither is essential to the factual findings above.

**Memory.** The predicted misconceptions A through M are marked from memory in the plan or register. I checked their consistency with the tasks, not their prevalence among children. No medical or safety finding here rests solely on memory.

**Gates.** `frame.py check health-grades-k-to-2` returned zero failures and `unitplan.py check health-grades-k-to-2` passed. The filtered `plan.py check` reported zero sequence failures before stopping on missing Python module `markdown`. The baseline-writing course gate was excluded by the read-only instruction.

**Not checked.** Classroom trials, actual printing costs, rendered-page quality, physical equipment fit, local reporting procedures, formal specialist reads and blind key-read certification. Day pages were consulted for handoffs only. No files were edited, created or deleted.

<!-- read-hashes {"section:health-grades-k-to-2:4.1": {"courses/health-grades-k-to-2/u04-1/air.md": "45aace7b1fab136d", "courses/health-grades-k-to-2/u04-1/counter.md": "3adc592e91d93996", "courses/health-grades-k-to-2/u04-1/d024-covers.md": "d742f90a62c2ab43", "courses/health-grades-k-to-2/u04-1/decision.md": "b481c83d55dd8a2d", "courses/health-grades-k-to-2/u04-1/faces.md": "e8d7ce316289f887", "courses/health-grades-k-to-2/u04-1/fair.md": "2163ba9cf77e3aea", "courses/health-grades-k-to-2/u04-1/family.md": "b9cd429fb9704a5c", "courses/health-grades-k-to-2/u04-1/garden.md": "b615278aced66927", "courses/health-grades-k-to-2/u04-1/gate.md": "6cd93f78539239f1", "courses/health-grades-k-to-2/u04-1/hand.md": "8162c91d0d628ce8", "courses/health-grades-k-to-2/u04-1/help.md": "5469c7fadca5c821", "courses/health-grades-k-to-2/u04-1/home.md": "cab11bf0deca40d7", "courses/health-grades-k-to-2/u04-1/key-fair.md": "c6763556b684d809", "courses/health-grades-k-to-2/u04-1/key-guide.md": "e65a1fa8fba44685", "courses/health-grades-k-to-2/u04-1/key-prompts.md": "65f06a2d6915d3a9", "courses/health-grades-k-to-2/u04-1/lobby.md": "7ed238348b00b3ab", "courses/health-grades-k-to-2/u04-1/lunch.md": "9e48c4fa3d378654", "courses/health-grades-k-to-2/u04-1/messages.md": "e29378871383400c", "courses/health-grades-k-to-2/u04-1/music.md": "fd2446c49354e764", "courses/health-grades-k-to-2/u04-1/notice.md": "f29a3742a45cad4b", "courses/health-grades-k-to-2/u04-1/opener.md": "757d29f49d94b7fb", "courses/health-grades-k-to-2/u04-1/picnic.md": "21f37d48412a6883", "courses/health-grades-k-to-2/u04-1/pond.md": "2279224691a3e5e0", "courses/health-grades-k-to-2/u04-1/record.md": "98b334d5982c79b6", "courses/health-grades-k-to-2/u04-1/ride.md": "1e574209303cb121", "courses/health-grades-k-to-2/u04-1/rides.md": "ebb253a1812f5287", "courses/health-grades-k-to-2/u04-1/rink.md": "f20b14ca5c28cb63", "courses/health-grades-k-to-2/u04-1/sandbox.md": "e4fd7f7e60f15304", "courses/health-grades-k-to-2/u04-1/scooter.md": "a2b1e27108568d6f", "courses/health-grades-k-to-2/u04-1/shelter.md": "0f23a43973a600f3", "courses/health-grades-k-to-2/u04-1/slide.md": "fe90a3db1d6bc9d0", "courses/health-grades-k-to-2/u04-1/sort.md": "c95fff85c6d51935", "courses/health-grades-k-to-2/u04-1/strip.md": "cd357b186367c991", "courses/health-grades-k-to-2/u04-1/trip.md": "c7fbc0a44c50a652", "courses/health-grades-k-to-2/u04-1/walk.md": "80f434ea8bb53d07", "courses/health-grades-k-to-2/u04-1/words.md": "168b80e2314a0daf", "docs/courses/health-grades-k-to-2/u04-1.md": "0b7594c8c5615977"}} -->
