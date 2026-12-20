STATUS: FAIL
RIPPLE: none

# Health, grades K to 2 | Section 4.1 | Days 19 to 24

The regular 30-minute sequence is coherent. All 30 item references resolve, and the exit and assessment prompts agree with their recorded keys. The shorter schedules and the instructions supplied to families have gaps that prevent teaching the complete sequence as written.

## FIRM faults

### 1. The short-year route loses required teaching and feedback

**Files:** `d019.md:87`, `d021.md:11-13,23,29-33,55-61,82`, `d023.md:51-57`

When day 20 drops, day 19 still sends its exit to day 20. Day 21 directs the teacher to the section plan, then runs a repair using day 20 papers that do not exist. Its materials omit the help card, sandbox and face check needed on this route. Day 23 rehearses reporting a hazard without explicitly restoring the direct request.

This contradicts `s04.md:29`, `u04-1.md:185` and the standalone teacher-page rule in `LESSON-DAY.md:295-296`.

**Fix.** Give the alternate instructions directly on the affected pages.

- Day 19 holds E19 for day 21 if day 20 is omitted.
- Day 21 supplies the missing cards and uses its five-minute opening for Pat, the I-statement and a direct request from each partner. Keep the trip and six observations. Replace the solo rope repair with five minutes of E19 feedback and sandbox practice. Give E21 four minutes and the first private rating two minutes.
- Day 23 includes the direct ask during the picnic exchanges, with both cards down. Retain the second rating.

This preserves the 30-minute day and both intended self-checks.

### 2. The whole-class Unit 5 omission route is missing from the teaching pages

**Files:** `d023.md:57,90`, `d024.md:21,27-55,81-83`

Day 23 promises feedback after day 24's check. Day 24 sends the teacher elsewhere for the extension, then immediately administers the reserved fair assessment. The opener does not supply the alternate sequence.

On this route, `u04-1.md:86,185` and `s04.md:29` require the fair to remain unseen until day 26.

**Fix.** Add a conditional schedule before the fair instructions. Return E23 during day 24's first five minutes and retry the picnic. Use the loose reading-corner mat for unaided application, followed by a separate fluency day on familiar scenes. Administer the unchanged fair on day 26. Use its final minute for collection and unfinished-work records because E23 has already been returned. Distinguish this whole-class route from individual opt-outs.

### 3. The 20-minute classroom path does not fit

**Files:** `d019.md:79`, `d020.md:77`, `d021.md:82`, `d022.md:72`, `d023.md:82`, `d024.md:73`

Every shorter instruction merely prepares materials earlier. The course's `scope-and-sequence.md:283` explicitly provides a 20-minute path with pair rehearsal moved into the classroom routine that week.

| Day | Full minutes | Remaining after moving Partners |
|---|---:|---:|
| 19 | 30 | 22 |
| 20 | 30 | 22 |
| 21 | 30 | 22 |
| 22 | 30 | 18 |
| 23 | 30 | 22 |
| 24 | 30 | 30 |

Day 22's apparent saving also removes 20 of the 30 required helmet turns unless those turns move with the pairs. Day 24 takes 21 minutes just to distribute, administer and collect the pictured portions.

**Fix.** Replace the generic preparation advice with an explicit short schedule. One workable allocation, retaining the same checks, follows.

| Day | Minutes in the short slot | Same-week classroom routine |
|---|---|---|
| 19 | 3 + 4 + 3 + 5 + 5 | Helper sort |
| 20 | 3 + 5 + 7 + 5 | Torn-paper retry and paired messages |
| 21 | 3 + 3 + 3 + 5 + 6 | Paired rope retry and trip rehearsal |
| 22 | 5 + 2 + 7 + 4, with 2 for transitions | Twelve-minute pair block including the first 20 helmet turns |
| 23 | 3 + 5 + 4 + 5 + 3 | Two-minute gear retry and picnic exchanges |
| 24 | 1 + 7 + 1 + 11, covered sets already placed | Private hearing, outstanding scribing, tally and five-minute response |

Specify the sequence of the split work so that practice precedes the independent check and feedback follows completed responses. The day 24 allocation also needs the timing ruling below.

### 4. The At home print instructions omit the spoken cases needed to answer

**Files:** `d019.md:67-75`, `d020.md:65-73`, `d021.md:69-78`, `d022.md:59-68`, `d023.md:69-78`, `d024.md:63-68`

The home blocks tell the parent to read scenes or alternatives that the generated questions do not contain. For example, X19 supplies only the linking instruction. X23 supplies only the instruction to join an ending and reason. The actual situations, alternatives and order are in `key-prompts.md`.

The home generator in `scripts/lesson.py:2172-2240` supplies the student page, applicable ticket, questions and answers. It does not import those scene scripts. A parent following that print list cannot administer the same unseen tasks.

**Fix.** Name the additional adult script and corresponding picture sheet in each home block's Swap line. For days 19 through 23, identify *Teacher only • Exit pictures* and the respective shelter, lunch, gate, scooter or slide sheet. For day 24, identify *Teacher only • Fair pictures*, the picture key and the complete fair picture set. Specify plain opaque covers as a fallback. Keep the adult script and answers out of the child's view.

## SOFT notes

1. **`d020.md:51,101-105`.** Fifteen sandbox sets serve 30 independent sorts. Tell children to mark each action's position on their own page and leave waving outside both categories. This removes uncertainty about sharing movable pieces.
2. **`d021.md:55`.** Simultaneous whispered requests are difficult to distinguish. Have partners listen during the opening retry and take a staggered sample during solo work. Record only individually heard responses.
3. **`d022.md:43-47`.** Thirty turns at 36 seconds consume exactly 18 minutes. The arithmetic works, including the stated handovers, but leaves no recovery time. Trial the rotation with the actual doll and clasp.
4. **`d023.md:57-61,100`.** Explicitly collect or turn over the student sort page before revealing X23. Its goal states the safe action. The existing clearing direction can cover this, but should name the page.
5. **`d022.md:76,84`, `d023.md:86,94`.** Move the factual references into Credit as “informed by” references. Include sources 4M and 4N for the intended recipient and leaving found hazards alone. Keep the original-work credit.

## For the layer above

- **Scoring conflict.** `s04.md:52` and `scope-and-sequence.md:27` allow “shown with help” for a step seen on some tries. `u04-1.md:99,172` restricts it to successful prompted retries. A child who independently makes one correct helper link and misses the other exposes the disagreement. Reconcile the scoring rule and specify how that child enters the class tally. Preserve both original links.
- **Missing wrong-answer mapping.** `items.csv:206` gives the favorite-color miss for `s04-E8b`. `handbacks.csv:121` routes it to H, but `wrongs.csv` has no E8b row. Add that mapping so the generated key carries the planned diagnosis.
- **Short assessment timing.** The scope promises a 20-minute split, while `s04.md:95-97` requires the tally and response within the regular check day. Explicitly authorize the same-week continuation for tally and response on the short route.
- **Fair covers publication.** `d024-covers.md` exists and contains all 12 correct prompts. Its generated filename, `d024-covers-student.html`, is excluded by `scripts/day_pages.py:172` and is outside the suffixes copied at lines 219-225. Publish the cover sheet through the section print inventory or provide an equivalent accessible adult copy. The shared template also incorrectly describes half-sheet tickets as four per sheet and these home lessons as 30 to 40 minutes (`site/templates/courses/section.html:85,96`).

## What I checked

- Read all six days in order, the section and unit plans, all 36 non-day pieces' text and instructions, the five requested ledgers, handbacks, source records, course defaults and relevant adjacent-day handoffs.
- Reconciled all 30 item IDs, including the third lunch response on the student page, nine exit components including that response, and all 12 fair prompts. Confirmed the written prompt and key matches.
- Checked distinct practice and assessment situations, withdrawn aids, private responses, bilingual notices, disclosure provisions, public passes and fictional framing. Found no required personal disclosure or child presented as the mistake.
- Checked all full-day totals. Home totals are 23, 23, 25, 24, 23 and 25 minutes respectively. Teacher, student and home word counts fit their applicable caps.

**Gates.** The frame check returned zero failures and the unit-plan check passed. The course gate writes output and baselines, so I did not run it under the no-write instruction. The installed Python lacks `markdown`. I ran the non-rendering plan, day and piece checks in memory without that import. They returned zero failures and a day 24 response-group note accounted for by the day 28 routing.

### Outside source verification

- The curb pause and seeking adult help before retrieving a ball agree with [NHTSA pedestrian guidance](https://www.nhtsa.gov/sites/nhtsa.gov/files/811027.pdf).
- The passenger protection, helmet positioning, buckle and kick-scooter examples agree with [CDC child passenger safety](https://www.cdc.gov/child-passenger-safety/about/), [CDC helmet evidence](https://www.cdc.gov/transportation-safety/calculator/bike-helmet.html), [NHTSA helmet fitting](https://www.nhtsa.gov/sites/nhtsa.dot.gov/files/8019_fitting-a-helmet.pdf) and [CPSC helmet selection](https://www.cpsc.gov/s3fs-public/349-WhichHelmetBrochure_3-23-2026_PRINT_0.pdf?VersionId=aZcVAGW_YRL14br6.1SUlVkNhKKM8saf).
- The medicine and found-object rules agree with [Poison Control](https://www.poison.org/articles/teaching-children-to-take-medicine), [Missouri Poison Center](https://missouripoisoncenter.org/poison-prevention-lesson-plans/preschool/in-the-home/) and [CDC medication safety](https://www.cdc.gov/medication-safety/protect/index.html).
- The exposure statements agree with [CDC secondhand smoke guidance](https://www.cdc.gov/tobacco/secondhand-smoke/index.html) and [CDC vaping guidance](https://www.cdc.gov/tobacco/e-cigarettes/health-effects.html). The [CDC adult survey summary](https://www.cdc.gov/tobacco/php/data-statistics/adult-data-cigarettes/index.html) confirms the cited 19.8% estimate for 2022, supporting the majority statement.
- Checked the relevant early-grade expectations in the 2021 HECAT modules for [Safety](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_s.pdf), [Alcohol and Other Drugs](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_aod.pdf) and [Tobacco](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_t.pdf).

**Memory and limits.** The register's predicted errors A through M are explicitly memory-based. The timing judgments and proposed allocations are desk estimates, untested with children. I did not render or judge images, verify physical print fit, conduct a classroom trial or clear the two existing browser-check references. No files were changed.

<!-- read-hashes {"day:health-grades-k-to-2:19": {"courses/health-grades-k-to-2/u04-1/d019.md": "34530016f839a885"}, "day:health-grades-k-to-2:20": {"courses/health-grades-k-to-2/u04-1/d020.md": "cc339b2975e27491"}, "day:health-grades-k-to-2:21": {"courses/health-grades-k-to-2/u04-1/d021.md": "0b59af476873dca1"}, "day:health-grades-k-to-2:22": {"courses/health-grades-k-to-2/u04-1/d022.md": "ae631225cfe941de"}, "day:health-grades-k-to-2:23": {"courses/health-grades-k-to-2/u04-1/d023.md": "91e27b0b3a7d8480"}, "day:health-grades-k-to-2:24": {"courses/health-grades-k-to-2/u04-1/d024.md": "644a52d02134bfaf"}} -->
