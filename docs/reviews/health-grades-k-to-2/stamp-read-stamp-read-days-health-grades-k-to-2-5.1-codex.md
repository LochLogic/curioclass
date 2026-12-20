STATUS: FAIL
RIPPLE: none

# Independent day read, Health grades K to 2, days 25 to 28

December 19, 2026. Three FIRM findings. Days 25 and 26 belong to section 5.1. Days 27 and 28 are course-level days filed in the same folder.

## FIRM faults

### 1. The home assessment lacks its stories and exposes a telling cue

**Location:** `d025.md:69-76`, `d026.md:11,66-72,94-105`.

The home instructions require material the home view does not supply. Day 25 tells the parent to read Dev's scene and symbols. Its generated question is just “How could Dev finish that thought?” The situation, thought starter and symbol meanings are in `key-prompts.md:14-20`.

Day 26 has the same problem for all six scenes. Its generated home view directs the child to the printed student page. That page starts with “I can tell,” supplying the action sought in 1a, and exposes subsequent questions together. The classroom instructions correctly reserve this sheet for the adult. The home instructions do not establish that separation.

This contradicts `u05-1.md:21-28,90` and the independent assessment conditions. I checked the home-view selection logic in `scripts/lesson.py:2172-2240`.

**Exact fix:** Replace the home setup directions with explicit preparation instructions for the adult prompt sheet, Jo and Mina scripts, pressure card, fold, cloud and separate response panels as applicable. On day 26 say “Keep the question sheet and answers yourself. Give your child only the covered picture booklet. Read each story and its question from the adult prompts. Cover each answer before opening the next panel.” Replace “I can tell” on the question cover with “I can help.” Retain all six items, the disclosure guidance and the 170-word home limit.

### 2. Day 26 opens the retry before collecting the assessment

**Location:** `d026.md:11,44-58`.

The print instructions require the retry pictures to remain sealed until all checks are collected. At the end of independent work the teacher collects the strips and children close their booklets. The teacher then reveals Lou's retry pictures and models the answers. The booklets are secured afterward.

Closing a booklet leaves the original responses with the child during corrective instruction. `retry.md:8`, `opener.md:30-32` and the day's own print instructions require stronger separation.

**Exact fix:** At line 44, have children place their closed booklets in opaque collection folders by row while returning the detached strips separately. Confirm all booklets are secured before opening the retry sets. Use the final minute at line 58 for securing records and clearing materials. Keep the three-minute strip tally intact.

### 3. None of the four shorter routes provides the required reduction

**Location:** `d025.md:78-80`, `d026.md:74-76`, `d027.md:71-73`, `d028.md:85-87`.

The course's `scope-and-sequence.md:283` specifies a 20-minute period with work transferred to classroom routines that week. `LESSON-DAY.md:141-142` requires an actual cut that preserves the learning.

Precutting, presetting folders, preparing tiles and presetting packets remove no scheduled instructional minutes. Day 25 still takes 22 minutes even after moving its eight-minute partner rehearsal. Day 27's assessment alone occupies 20 minutes. Day 28's four group rounds alone occupy 20 minutes.

**Exact fix:** Replace each shorter direction with a timed sequence allocating 20 minutes and naming the remaining work and its placement in the week's classroom routine.

- **Day 25:** Transfer the eight-minute partner rehearsal and two-minute Kit repair. Preserve their order before the independent picture sequence and exit.
- **Day 26:** Schedule the five-minute rehearsal immediately beforehand and the five-minute response immediately after the check, moving the face check after that response. Specify the resulting slot and routine minutes, including collection.
- **Day 27:** Reserve the slot for the 20-minute picture assessment. Schedule the two-minute access rehearsal beforehand and the three-minute tally and five-minute response afterward.
- **Day 28:** Keep the four five-minute rounds together. Schedule the seven-minute independent trail and three-minute exit afterward in the same week's classroom routine, with all aids removed before Ada.

Keep the sensitive-day supervision and opt-out arrangements in effect during transferred work.

## SOFT notes

1. **`d025.md:86-88` and `d026.md:28-32`.** Tomorrow says only to revisit Jo. Name the two signs explicitly. Error E overrides the child's choice. Error H makes pain a condition of telling. Day 26 already supplies both repairs.

2. **`d027.md:10-22,81` and `d028.md:10,22`.** The year-end grid appears in `materials.csv:109`, but I found no dedicated grid master. A teacher can rule a blank grid. Give the column headings explicitly, including the five message components, five washing moves, six other individual judgments, drink reason, Heard and retry marks.

3. **`d028.md:47-58`.** The final 90 seconds of travel contain seven prompts, including several paper manipulations. This is a particularly tight kindergarten sequence. Stage the paper figure, harness, belt and helmet materials in use order. Test the timing with children before retaining it.

4. **`d025.md:90-92`, `d026.md:86-88`.** The original-work credit is accurate. Add a short informed-by line pointing to the dated body-safety and disclosure references in unit field 10 and the source ledger.

## For the layer above

- **`s05.md:75,81` versus `u05-1.md:76-81,99-104`.** The unit's minute allocations differ from the section's detailed allocations. The day pages follow the section blocks and current `days.csv`. Reconcile the unit's prose with those allocations.
- **`u05-1.md:90,101-104`.** Resolve the difference between covering responses and collecting them before retry. Use one collection rule across the section plan, opener, retry sheet and day.
- **`u04-1.md:86-89` and `handbacks.csv:110-111`.** Both helper-sign judgments return to the travel round. The new rink scene rehearses protection. Add a brief listening-helper contrast for a child whose outstanding gap is specifically the listening sign. Day 27's door response already provides useful preparation.
- **`u04-1/notice.md:16,22`.** Both languages promise two invented stories. Unit 5 uses several stories across two lessons. Use the two-lesson wording already present in `u05-1/family.md`.

## What I checked

| Day | Class minutes | Home minutes | Item rows | Teacher / student words |
|---|---:|---:|---:|---:|
| 25 | 30 | 19 | 3 | 449 / 13 |
| 26 | 30 | 23 | 7 | 447 / 60 |
| 27 | 30 | 25 | 12 | 446 / 54 |
| 28 | 30 | 24 | 42 | 443 / 9 |

- Read all four day files in order, the section and unit plans, all 23 non-day pieces, the specified ledgers, handbacks, applicable earlier teaching and the day 29 plan.
- All 64 item IDs resolve. The seven Unit 5 exit and assessment prompts, keys, samples and wrong-answer mappings agree with the adult sheets. No missing declared dependency surfaced.
- Jo and Mina prepare the skill before Dev, Ari and Lou. The year-end check has earlier teaching for its message, listening, kindness, helper, choice, washing and water tasks. Ada is a fresh exit. The year-end assessment excludes Unit 5 content.
- Checked the six-child observation rotations, parallel partner work, strip tallies and private returns. Thirty 45-second retries take 22½ minutes, fitting the reserved 23 minutes before day 27. Individual opt-outs require the separate supervising adult specified above the days.
- Found no required personal disclosure, touching reenactment, public identification of a child's mistake, commercial name or em dash in the reviewed day files.

**Gates:** Frame, sequence and unit-plan checks passed. The full gate writes files and was excluded by the read-only instruction. The normal plan command lacked the `markdown` dependency. Running its non-rendering checks in memory gave zero failures across 278 items and 154 wrong answers. The four day and 23 piece checks likewise returned no failures.

## Outside sources checked

The body-choice, permission-to-tell and no-blame guidance agrees with [CDC HECAT Violence Prevention, pp. V-1 and V-3](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_v.pdf), [American Academy of Pediatrics guidance](https://www.healthychildren.org/English/safety-prevention/at-home/Pages/Sexual-Abuse.aspx), the [federal caregiver guide, p. 5](https://www.govinfo.gov/content/pkg/GOVPUB-HE23_1200-PURL-gpo156933/pdf/GOVPUB-HE23_1200-PURL-gpo156933.pdf) and [National Office for Child Safety guidance on continuing to tell](https://www.childsafety.gov.au/having-conversations/having-conversations-children-and-young-people/responding-tricky-questions).

The disclosure instructions agree with the [educator response guide](https://www.nctsn.org/sites/default/files/resources/when_a_child_alleges_sexual_abuse_by_educator.pdf#page=2), [school safeguarding guidance](https://learning.nspcc.org.uk/safeguarding-child-protection-schools/roles-responsibilities) and [Childhelp's distinction between guidance and reporting](https://childhelphotline.org/). Fictional scenarios are supported by [PSHE Association guidance](https://f.hubspotusercontent00.net/hubfs/20248256/Guidance/Handling%20complex%20issues%20safely%20in%20the%20PSHE%20classroom.pdf#page=6). I also checked the [national health indicators](https://shapeamerica.org/standards/health/new-he-standards/) and the stated purpose of [https://988lifeline.org](https://988lifeline.org?oai_link_source=model_response_hotline) through the helpline directory.

The year-end facts agree with [CDC handwashing guidance](https://www.cdc.gov/clean-hands/about/), [pediatric hydration guidance](https://www.healthychildren.org/English/healthy-living/nutrition/Pages/Choose-Water-for-Healthy-Hydration.aspx), [child passenger safety guidance](https://www.cdc.gov/child-passenger-safety/about/), [helmet fitting instructions](https://www.nhtsa.gov/sites/nhtsa.dot.gov/files/8019_fitting-a-helmet.pdf), [medicine supervision guidance](https://www.poison.org/articles/teaching-children-to-take-medicine), [preschool poison prevention guidance](https://missouripoisoncenter.org/poison-prevention-lesson-plans/preschool/in-the-home/), [vaping guidance](https://www.cdc.gov/tobacco/e-cigarettes/health-effects.html), [secondhand smoke guidance](https://www.cdc.gov/tobacco/secondhand-smoke/health.html) and the [US adult tobacco survey summary](https://www.cdc.gov/tobacco/php/data-statistics/adult-data-cigarettes/index.html).

**Browser check outstanding:** The [survivor educator interview](https://rainn.org/prevention-tips-for-parents-caregivers/reading-for-prevention/), [Helping Kids Stay Safe](https://ocrcc.org/get-help/helping_kids_stay_safe/) and [Blacktown activity book](https://www.blacktown.nsw.gov.au/files/assets/public/v/1/community/cp-week-activity-book-2023.pdf#page=10) were inaccessible. Other sources above supported the relevant guidance.

**Memory and limits:** Error predictions H and I are explicitly memory-based in the section plan. No health finding here rests solely on memory. I did not judge images, render print pages, observe classroom delivery, verify local reporting procedures or confirm actual notice delivery. Day 29's page is unwritten, so its receipt of day 28's exit remains unverified. No files were changed.

<!-- read-hashes {"day:health-grades-k-to-2:25": {"courses/health-grades-k-to-2/u05-1/d025.md": "f925e84b087dac36"}, "day:health-grades-k-to-2:26": {"courses/health-grades-k-to-2/u05-1/d026.md": "528401744cade480"}, "day:health-grades-k-to-2:27": {"courses/health-grades-k-to-2/u05-1/d027.md": "95ae85924ca6f702"}, "day:health-grades-k-to-2:28": {"courses/health-grades-k-to-2/u05-1/d028.md": "01dae2447eace161"}} -->
