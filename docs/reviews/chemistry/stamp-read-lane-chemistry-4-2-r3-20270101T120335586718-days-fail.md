STATUS: FAIL
Line: days chemistry 45-48

I read days 45, 46, 47 and 48 in order, including their teacher, student and home routes, practice and exit rows, returned work and receiving days. All four days have substantive retrieval, an observable whole-class response, independent work and an individual exit. Two discrepancies require correction. Day 45 exceeds the allocated retry inspection interval, and day 47 introduces a metal practice case expressly excluded by the section plan. The day 48 extension fault is counted once in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/chemistry/u04-2/d045.md:55` | FIRM | handoff | `u04-1.md:35` specifies 30 seconds to mark and 90 seconds to inspect the saved B/C retry. `handbacks.csv:106` and `u04-2.md:81` allocate two minutes for that return. The receiving page gives 60 seconds before inspection and up to 30 × 5 = 150 seconds for visits. That is 210 seconds, 90 beyond the assigned slot. Continuing silently preserves student work but moves part of the promised check into the doubled-count task. | Require one large `5F₂` or `O` after 30 seconds. Scan at three seconds each for 90 seconds while students verify their labels. This gives 30 + 30 × 3 = 120 seconds. Keep the following eight minutes for the doubled count and explanation. |
| `courses/chemistry/u04-2/d047.md:50,74,107`; `items.csv:460` | FIRM | content | The E retry `s04-P47-5` uses elemental sodium. `u04-2.md:21` explicitly excludes a metal case from practice. Sodium is a metal, even though this is a paper-only question. The error being repaired does not require a metal. | Substitute 2 mol CO₂ at 44 g/mol. Expect 88 g. Change the teacher scan and home answer from 46 to 88. Retain the one-gram-per-mole misconception and the two-minute retry. |
| `courses/chemistry/u04-2/d045.md:11,80` | SOFT | timing | The shorter route drops an optional comparison with no assigned minutes and explicitly retains all fifty minutes. The arithmetic remains 5 + 20 + 5 + 10 + 10 = 50. The page acknowledges the need for additional class time, so it does not falsely claim a 45-minute fit. It leaves the split unspecified. | State that a 45-minute timetable requires five additional supervised instructional minutes. Identify the exact split and keep the exit together after instruction. Make `drop_first` name the optional equivalent-form comparison only, matching the section plan. |
| `courses/chemistry/u04-2/d045.md:41` | SOFT | handoff | The receiving direction folds the original responses away until comparison. The retained `u04-1/readiness.md:13` says to keep the first marks visible. These give different instructions during reconstruction, although the original assessment has already occurred. | Explain that the original marks remain attached and unaltered, are covered during reconstruction and become visible for comparison. Use the same wording on the follow-up when it is next edited. |
| `courses/chemistry/u04-2/d046.md:35` | SOFT | one-adult | The final 120 seconds say to try the kilogram conversion and check the result and any written cancellation. A teacher inspection of thirty written results at the stated five-second rate would take 150 seconds before student writing. The wording allows self-checking but leaves responsibility unclear. | Give 60 seconds to calculate and 60 seconds to compare with a displayed 1.5 kg calculation. Have students indicate a discrepancy and use the already scheduled factor comparison in Teach. |
| `courses/chemistry/u04-2/d048.md:40`; `items.csv:434` | SOFT | key | The teacher establishes the direction of scaling from the full row, but the item asks only what factor connects the two records. The retained sheet also contains a smaller row. A student seeing the question alone could reasonably use another starting entry or the inverse direction. | Write “What factor takes the full-row nitrogen mass in Reacting masses to the team nitrogen mass in Nitrogen record?” Retain the answer 2. |

Counts: 2 FIRM, 4 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 45 | 1 | 2 |
| 46 | 0 | 1 |
| 47 | 1 | 0 |
| 48 | 0 | 1 |

Data fixes for the lead:

- `data/plans/chemistry/items.csv:460`, `s04-P47-5`. Set the stem to “Carbon dioxide has a rounded molar mass of 44 g/mol. How many grams are in 2 mol? Show the number.” Set `answer` to `88`, `steps` to “Needed for has it: Give 88 for the mass in grams.” and `samples` to “88 | Two moles must weigh 2 g.” Keep the existing wrong-answer row and error E.
- `data/plans/chemistry/items.csv:434`, `s04-P48-2`. Use the directional stem above. The answer and wrong-answer row can stand.
- The day 48 extension data correction is listed in the section report. No `days.csv` or `handbacks.csv` change is needed.

For the layer above: none. The existing goals, error assignments and handback allocations can stand.

Checked / not checked:

- **Mechanical checks.** Both requested day-shape reports were clean for these days. The filtered lesson check and the scoped equivalent reported zero failures. The four notes about 21 refer to the kit version. The frame check passed. Print sides and physical ticket fit remain unverified because the browser check writes files.
- **Engine and minutes.** The investigation run has 51 independent minutes across 200 scheduled minutes, or 25.5%. Day 46 uses the explicit explain-day engine and starts Teach from the retained class table. Its nine Teach and eight Together minutes total seventeen. Its thirteen independent minutes meet the explicit floor.

| Day | Opening arithmetic in seconds | Remaining parts in minutes | Show and teacher response | Short and home routes |
|---|---|---|---|---|
| 45 | 45 + 60 + 90 + 105 = 300 | 20 + 5 + 10 + 10 = 45 | `d045.md:39-49`, jot. Thirty written results at five seconds each per notation pass. Thirty predictions at three seconds each before revealing totals. | Fifty minutes retained explicitly. Home 38. |
| 46 | 45 + 45 + 90 + 120 = 300 | 9 + 8 + 13 + 5 + 10 = 45 | `d046.md:45-47`, boards. Each row takes 20 + 90 + 40 + 90 = 240 seconds. Restore denominators before confirming masses. | Drop five Partners minutes for 45. Home 38. |
| 47 | 45 + 45 + 90 + 120 = 300 | 9 + 8 + 13 + 5 + 10 = 45 | `d047.md:38-42`, jot. Thirty predictions at three seconds each, followed by factor comparison and the worked mass equality. | Drop five Share minutes for 45. Home 38. |
| 48 | 30 + 45 + 150 + 75 = 300 | 5 + 10 + 15 + 5 + 10 = 45 | `d048.md:38-40`, jot. Thirty factors at three seconds each, then realign the nitrogen entries. Thirty individual links at ten seconds each occupy the final five solo minutes. | Drop five Share minutes for 45. Home 38. |

- **Other students during checks.** The pages assign cluster copying, place-value justification, mass comparisons, unit tracing, independent calculations and atom matching during teacher scans. The ten trios on days 47 and 48 have named jobs. Day 48's link inspection occurs while students number matching H atoms and rebuild the other links.
- **Preparation and marking.** The listed preparation tasks total 9, 8, 7 and 8 minutes respectively. Thirty tickets at 20 seconds each equal ten minutes per day including the written cue. Day 48 separately carries the eight advance preparation minutes charged to day 49.
- **Hand-offs.** Checked day 41's separate readiness returns, day 44's saved B/C lines, day 46's F/H/I choices, day 47's E/G choices, day 48's J choice, day 49's two repair intervals and day 51's reuse of the individual link chart. The more-than-a-third rule counts nearly and not yet together. Each exit has an eight-minute supervised absence route.
- **Reading and space.** Using `lesson.words()`, the student page, principal piece and exit together contain 247, 211, 293 and 266 words respectively before excluding oral readings. Days 47 and 48 explicitly read the longer reaction prompts aloud. Reviewed the additional retained strips and directions, blank notebook working space, tall areas and half-slip backs. No demonstrated reading-cap failure. Physical handwriting fit was not tested.
- **Safety and access.** All four instructional days use paper. No student chemical handling, personal disclosure or compulsory public speaking was required. Checked the next-day preparation hand-off against `s04.md:112` and `d049.md:26-30`. No actual stock-sheet inspection or equipment trial was performed.

**Individual exit and answer-exposure checks**

| Item | Where taught | Where the answer was sought and result |
|---|---|---|
| `s04-X45` | `d045.md:41-43,49-55` teaches powers, entity labels, the rounded count, division to obtain moles and unequal masses for equal counts. | Checked Counted strips, both readiness sheets, Coefficient frames, the class table, spoken examples, student page and ticket. The two fractional samples are new. Both yield 0.500 mol. The mass explanation transfers the taught comparison. No complete answer supplied. |
| `s04-X46` | `d045.md:51` and `d046.md:39-47,51` teach count-to-mole division, cancellation and multiplication by molar mass. | Checked Counted strips, Conversion frames, the carbon and nitrogen examples, retry choices, student page and ticket. The helium chain is new. The calculation gives 0.250 mol and 1.00 g. No matching solved chain supplied. |
| `s04-X47(a)` | `d047.md:40-46` teaches coefficient-to-mole alignment and conversion of each substance to grams. | Checked Reacting masses, Conversion frames, group work, the independent ammonia problem, student page and ticket. Day 44's reverse water representation traces hydrogen without the mass calculation. The required ratio is 4:32:36 or equivalent. |
| `s04-X47(b)` | `d047.md:42-46` distinguishes coefficient ratios from mass ratios by applying separate molar masses. | Checked the spoken comparison, tables, retry choices and share directions. The explanation is taught through other reactions. The water case and its worked justification are withheld. |
| `s04-X48` | `d047.md:42-50` and `d048.md:40-52` teach inventories, proportional scaling, the connection between groups and masses, and conflicting evidence. | Checked Reacting masses, Nitrogen record, the J retry, teacher model, extension, student page and ticket. The carbon report is new. One C and two O persist, and all three quantities correspond to 0.75 mol. The stated 33 g total is supported. |

- All four exit directions explicitly close notebooks, folders and sheets and cover the board, models, records and displays. Each gives eight minutes for individual answers and two for collection and filing.
- Checked the chemistry against the linked references in the section report. No factual conclusion in this report depends solely on memory. The register's anticipated errors remain memory-based predictions.
- This was a contributor read, without edits, a rendered build, a classroom trial or a separate blind key-read certification.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:chemistry:45": {"courses/chemistry/u04-2/d045.md": "f94b2e51dbc47a98"}, "day:chemistry:46": {"courses/chemistry/u04-2/d046.md": "fba56b739bd33928"}, "day:chemistry:47": {"courses/chemistry/u04-2/d047.md": "ceefefd640a537ef"}, "day:chemistry:48": {"courses/chemistry/u04-2/d048.md": "7caf4588bf77f620"}} -->
