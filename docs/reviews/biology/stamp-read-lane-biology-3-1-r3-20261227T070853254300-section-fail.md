STATUS: FAIL  
Line: section biology 3.1

I read the complete section plan, all eight accompanying pieces, unit plan 3, the relevant course rules and data rows, and days 26 through 29. The scientific sequence is coherent, the four exits use fresh situations, and the supplied records support the intended distinction between matter and energy. One timing conflict on day 27 needs repair before the section is ready for Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-1.md:39-43, 99-105 | FIRM | timing | Unit plan `s03.md:112` assigns day 27 ten minutes of interpretation. The section gives five minutes to sketching the setup and only five to interpreting the mass comparison and carbon routes. Share spends another five on page layout. Moreover, the two prescribed five-minute C and D repairs consume 5 + 5 = 10 minutes of the ten-minute independent block for a student needing both. The plan never allocates that student a separate opportunity to complete both independent tasks. Dropping Share leaves the same conflict. | Replace the five-minute Share with five more minutes of On your own. Allocate five minutes to the setup sketch, five to comparing the two dated dry readings and five to drawing and evaluating carbon routes. Integrate C and D into the first and second slots respectively, with individual attempts in each and the final five protected for independent reasoning. For the 45-minute path, use the supplied records and shorten Groups from 15 to 10 minutes by omitting the balance rotation. Update `drop_first` and the corresponding day. |
| series.md:13-25; cohorts.md:29-37 | SOFT | content | The invented visits have elapsed minutes but no calendar dates, although the log requests dates and the plan repeatedly calls these dated records. The sequence also differs from the ordinary five-day school calendar. For example, 7,200 minutes is five elapsed days between course days 27 and 32. That interval would normally cross a weekend. | Supply an explicit invented calendar for the paper trial, including the pre-wetting reading, and make each elapsed value agree with its date and time. Distinguish the invented trial calendar from actual classroom dates. |
| u03-1.md:34-43; wrongs.csv:189 | SOFT | content | The section's error table omits F, although P26-5 explicitly records the misconception that warmth returns to make sugar on its own. Unit plan `s03.md:145` already defines the contrast. The day does provide an energy-arrow repair, so the student has a relevant repair opportunity. | Add F to field 4 with a day 26 contrast between carbon returning through air and energy leaving as warmth. Use the existing second readiness repair. |
| u03-1.md:19, 157 | SOFT | other | The section describes earlier biology sections as planned only. The ledger now records written day 1, 4, 14, 15 and 25 work, including the readiness handoff. This qualification has become stale. | Describe these as earlier course work and retain the supplied examples for students who need the bridge. |
| u03-1.md:169 | SOFT | other | The still-to-make list includes the cohort log, exception procedure, paper frames and slips that are now present in the section or item rows. | Replace the completed entries with the remaining pilot, equipment and later-series work. |

Counts: 1 FIRM, 4 SOFT.

**Data fixes for the lead:** None. The day 27 timing change preserves its existing goal, five-minute procedure opening, supplies and exit.

**For the layer above:**

- `docs/courses/biology/s03.md:37` incorrectly disputes the molecular-scale retrieval recorded in the frame and scope and sequence. Grade 8 `courses/science-grade-8/u04-5/d098.md:38` explicitly assigns `s04-P98-1`. The corresponding `data/plans/science-grade-8/items.csv:677` asks why an enlarged food-molecule drawing needs a scale. Remove the assertion that the attribution needs correction. Retain the supplied molecular representation as a support.
- `docs/courses/biology/DEFAULTS.md:5` and `LESSON-DAY.md:124` state the older teacher prose and preparation limits. `scripts/lesson.py:602-608` applies separate kit 21 ceilings of 1,200 teacher words for a 50-minute day and 150 Before class words. Reconcile the documentation with the current kit exception. I have treated the executable kit 21 limits as controlling for these pages.

**For the layers below:** Carry the day 27 timing repair into `d027.md`, including its shorter path. Day 28 also needs the reading-load correction identified in the days report.

**Checked / not checked:**

- Read `lessons.txt` first, then the section plan, `cohorts.md`, `family.md`, `leaf.md`, `opener.md`, `readiness.md`, `record.md`, `return.md`, `series.md` and all four days.
- Checked the complete unit plan, relevant frame and scope lines, defaults, engine rules, lesson-day rules, section-plan requirements and the relevant days, items, wrongs, errors, handbacks, materials, parts, ledger, source and hard-to-see rows.
- Both verbose shape reports ran. No line identified section 3.1 or days 26 through 29. Other biology sections had reported faults.
- The filtered `lesson.py check` stopped because the read-only sandbox had no writable temporary directory. `frame.py check biology` reported zero failures. The lesson module's in-memory checks found no failures on the eight pieces or four days. Printed sides and slip fit remain unverified.
- Checked the fast-cycle account against [The Carbon Cycle](https://science.nasa.gov/earth/earth-observatory/the-carbon-cycle/), the destructive-harvest and reserve rationale against [Growth and Allocation of Dry Matter in Bean Seedlings, pages 204-205](https://hrcak.srce.hr/file/49504), and the supervision and protection rules against [Safety and School Science Instruction](https://www.nsta.org/nstas-official-positions/safety-and-school-science-instruction). These support the underlying ideas and precautions. The numerical classroom records are explicitly invented.
- Checked the one-adult paper route, the conditional live route, private allergy alternatives, spill and mold responses, handwashing, protection and teacher-only drying. No personal disclosure is required. No physical drying or equipment trial was performed.
- The expected misconceptions are explicitly marked as anticipated from memory. Classroom pacing judgments beyond the stated arithmetic remain estimates from memory, without a classroom pilot.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:3.1": {"courses/biology/u03-1/cohorts.md": "bc1254bd6582a0c8", "courses/biology/u03-1/family.md": "bf41fab31d22a941", "courses/biology/u03-1/leaf.md": "14ba02e6ee10fc67", "courses/biology/u03-1/opener.md": "04491de5a2b80fa2", "courses/biology/u03-1/readiness.md": "8cd27b01f7a4afd8", "courses/biology/u03-1/record.md": "3b10075c4511a467", "courses/biology/u03-1/return.md": "141b65e3cf19af03", "courses/biology/u03-1/series.md": "62249e462e9c03e0", "docs/courses/biology/u03-1.md": "9af08bec065ccdad"}} -->
