STATUS: FAIL
RIPPLE: none

# Physical education, grades K to 2, days 35 to 45

The main faults affect individual assessment, the shorter path, and whether children receive the practice their records call for. All eleven classroom schedules add to 30 minutes.

## FIRM faults

1. **Day 40 assesses two turn exchanges simultaneously.** `d040.md:50-56`. Section plan `u04-1.md:198` explicitly requires five pairs observed individually, with each child initiating. The day substitutes two pairs together, two together, then one. One adult cannot reliably distinguish both spoken offers and replies at once. This compromises item 6, which carries into the assessment.

   **Fix.** Keep the 40 seconds for kicks and collection. Observe five pairs successively for 12 seconds each. Give each initiator six seconds for the offer, reply, signaled switch and mark. Start each pair on the teacher's nod. This preserves the 100-second rotation.

2. **The shorter path loses six named observations and their feedback.** `d039.md:14,42,48-54,102-104` and `d040.md:34`. When day 38 drops, the day pages retain the fifth-pair observation on day 39 but omit the replacement observation for the fourth pair in each set. Day 40 returns only six observations. The section plan explicitly protects all twelve on this path (`u04-1.md:187`). The picture slips given to everyone serve a separate purpose.

   **Fix.** On the shorter path, begin each lane rotation with the two guided patch sends. Observe the fourth pair through both roles and record those six children as practice. Retain the fifth-pair exit observations. On day 40 return all twelve privately at ten seconds each, using two of the three warm-up minutes.

3. **Day 45 rehearses the wrong levels for two identified errors.** `d045.md:41-43`. The midyear checks require a low swing and a high shake. Errors G and I specifically identify swinging high and shaking low (`errors.csv:8,10`). The response directs everyone to shake low and swing high. A child assigned either repair can complete that round by repeating the movement that caused the miss.

   **Fix.** Keep the new partner-led setting. Swing low near the knees on slow claps, then shake high near the shoulders on quick claps. For errors H and J, widen or shorten the clap gaps respectively. Trade leaders and retry the assigned cue.

4. **The midyear checks depend on unscheduled time for spoken responses.** `d043.md:13,67-69,81-87` and `d044.md:13,67-69,81-87`. Both three-minute stations consume exactly 180 seconds per group. The cool-down reserves two individual 45-second turns. The instructions explicitly require extra supervised time if more children need spoken turns. Three such turns already need 135 seconds. The stated single-adult schedule has no provision for them.

   **Fix.** Add a spoken-response branch inside each existing 70-second turn-taking allocation. Give ten seconds for everyone to prepare, then five individual 12-second turns for proposing the order, receiving acknowledgment and exchanging claps. Retain the two longer reserve turns for access or interruptions.

5. **The home exchange requires a partner the home arrangement may lack.** `d040.md:93-98` and `d042.md:73-79`. Day 40 tells the practicing adult to assess the exchange without identifying the new-partner requirement. Day 42 explicitly calls for another partner. The course default provides one adult and one child. The section reserves the independent exchange for a new partner (`u04-1.md:45-47,83-85`).

   **Fix.** Give the adult the practice role. State that the independent exchange requires another available partner. When none is available, rehearse with the adult and leave that evidence pending. Preserve the applicable kick and tap tasks.

6. **Five student pages omit their teacher-page sentence frames.** `d035.md:102,114-120`, `d038.md:102,114-120`, `d041.md:98,110-116`, `d042.md:91,103-109`, and `d045.md:85,97-103`. `LESSON-DAY.md:207-208` expressly requires frames under Words and supports to appear on the student page too.

   **Fix.** Add the corresponding unfilled frame to side 1 on each day.

   | Day | Frame |
   |---|---|
   | 35 | My other foot goes ___. |
   | 38, 41 | I wait for ___. |
   | 42, 45 | I tried ___. |

   Keep responses spoken or gestured. All five pages have room under the reading cap.

## SOFT notes

1. **`d037.md:44,56`.** The planned count to five during the demonstration occurs later in practice. Add “Count five touches together” to Teach so the teacher models the one-number-per-touch correspondence.

2. **`d039.md:62-68`.** Restore the section plan's fixed declaration order. Confirm each lane's choice separately before signaling all five kicks. This makes the three-minute exit easier to manage and protects the declared target.

3. **`d040.md:14,48,66-68`.** “The first tap count is continuous” is ambiguous beside the split practice count. Change it to “Only the closure count is continuous.” The uninterrupted ten is reserved for assessment.

4. **`d039.md:40` and `d042.md:41`.** Replace “silent” switches with “switches without an offer.” A signed offer can be silent and fully correct.

5. **`d041.md:81`.** The home instructions refer to questions 1 and 3. The home generator labels spoken rows alike. Identify the live questions by the kick and the arrow picture as well, so the parent can distinguish them from the three carried entries.

6. **Credit sections throughout.** The original-activity attribution agrees with the source ledger. Add a short “Informed by” credit for the background guidance actually used, following `LESSON-DAY.md:292-293`.

## For the layer above

- **Day 45's generated teacher page contradicts its privacy rule.** `days.csv:46`, `items.csv:163` and `d045.md:13,59` prohibit collecting evidence. The shared `scripts/lesson.py:2243-2255,2298` nevertheless identifies `sC-X45` as usable IEP progress data. I reproduced that text using the generator's function in memory. Exclude expressly unobserved rehearsal items from the generated evidence statement.

- **The carried travel-and-stop key needs correction.** `items.csv:131`, `s04-E5`, combines the approach and finish but ends with “Judge only the finish.” That restriction belongs to `s04-X40d` alone. Preserve both observations in E5, count them once, and specify that an approach loss is not charged again against the restored finish.

- **The materials ledger is incomplete for days 43 to 45.** `days.csv:44-46` names soft balls and boxes, with flat paths added on day 45. `materials.csv:45-47` records the roster, shapes and slips but lacks those other materials for these days. Add explicit reuse or supply rows covering the named days.

- **The shorter-period provision needs a separate schedule.** `scope-and-sequence.md:331-332` offers 20-to-25-minute periods. Reducing warm-up and cool-down to two minutes each still leaves day 40 at 29 minutes and days 43 and 44 at least 26 minutes, even combining their opening activities. Shortening concurrent review cannot shorten the assessment rotation. Provide a revised allocation that preserves every required watch.

- **The standard student print size is wrong for this band.** `scripts/lesson.py:1060,2301-2304` sets ordinary student pages at 14 points and large print at 18. `DEFAULTS.md:8` and `LESSON-DAY.md:21` require 18 points for K to 2. Apply that size to the ordinary student output for this band.

## What I checked

- Read `AGENTS.md`, `LESSON-DAY.md`, the course defaults, the unit and section plans, every section piece, the reused equipment card and all eleven day files in order. Days 43 to 45 are course-level days, so I also checked their frame and scope requirements and the relevant earlier teaching.
- Matched all **48 distinct spoken items**, including 24 end items, 14 exit items and 10 practice items, against their rows, answers, look-fors, samples and 109 wrong-answer rows. All 16 live unit calls match the private record. All named dependencies exist.
- Checked full schedules, the 64-session path, individual turn arithmetic, hand-backs, home alternatives, student text and word limits. Home sessions run 15 or 18 minutes. All written word counts fall within the applicable caps.
- Found no direct answer printed on a child page, personal disclosure demand, public ranking, child used as the mistake, or prohibited product name. The puppet is explicitly identified as pretend.

**Gates.** The frame check passed with zero failures. The course-filtered movement report found zero teaching days off their engine. The scope check passed, but the filtered plan check stopped because Python lacked `markdown`. The full gate writes files and was excluded by the read-only constraint.

**Outside sources checked.** The [National Physical Education Standards](https://shapeamerica.org/standards/pe/new-pe-standards/) support the movement and sharing indicators. [Get Skilled Get Active](https://education.nsw.gov.au/content/dam/main-education/teaching-and-learning/curriculum/key-learning-areas/pdhpe/media/documents/pdhpe-k-6-get-skilled-get-active-resource.pdf#page=26) supports the support-foot placement and follow-through. I checked space, equipment, signals and supervision against the [Physical Education Safety Guidelines](https://www.princeedwardisland.ca/sites/default/files/publications/eelc_physed_safety_k-12.pdf#page=120), landing and movement guidance against [Kindergarten Safety](https://www.edu.gov.mb.ca/k12/cur/physhlth/foundation/k-safety.pdf) and [Kindergarten Movement](https://www.edu.gov.mb.ca/k12/cur/physhlth/foundation/k-movement.pdf#page=39), and warm-weather pacing and water against [Heat and Athletes](https://www.cdc.gov/heat-health/risk-factors/heat-and-athletes.html). The [National Child Abuse Hotline](https://www.childhelphotline.org/) supports the stated purpose of that home resource.

**From memory and limits.** The error examples and proposed corrections are identified as memory-based in the curriculum's error register. I did not independently establish their frequency. The timing judgments are calculations from the written schedules. I did not conduct a classroom trial, inspect an actual room or individual access plan, render printed pages, test live support services, or judge artwork. No files were changed.

<!-- read-hashes {"day:physical-education-grades-k-to-2:35": {"courses/physical-education-grades-k-to-2/u04-1/d035.md": "2e1b5c69be790324"}, "day:physical-education-grades-k-to-2:36": {"courses/physical-education-grades-k-to-2/u04-1/d036.md": "2f0809a364aa52f0"}, "day:physical-education-grades-k-to-2:37": {"courses/physical-education-grades-k-to-2/u04-1/d037.md": "a6e7dac3f4b630ef"}, "day:physical-education-grades-k-to-2:38": {"courses/physical-education-grades-k-to-2/u04-1/d038.md": "524e59b4f14eb69a"}, "day:physical-education-grades-k-to-2:39": {"courses/physical-education-grades-k-to-2/u04-1/d039.md": "508078b0b2c19714"}, "day:physical-education-grades-k-to-2:40": {"courses/physical-education-grades-k-to-2/u04-1/d040.md": "d7abfa28a8ecb64b"}, "day:physical-education-grades-k-to-2:41": {"courses/physical-education-grades-k-to-2/u04-1/d041.md": "a3413b6b75636dad"}, "day:physical-education-grades-k-to-2:42": {"courses/physical-education-grades-k-to-2/u04-1/d042.md": "1445c69f60e9253b"}, "day:physical-education-grades-k-to-2:43": {"courses/physical-education-grades-k-to-2/u04-1/d043.md": "e9ee79ff8197d758"}, "day:physical-education-grades-k-to-2:44": {"courses/physical-education-grades-k-to-2/u04-1/d044.md": "d9b262f562520dac"}, "day:physical-education-grades-k-to-2:45": {"courses/physical-education-grades-k-to-2/u04-1/d045.md": "b048f59500f495eb"}} -->
