STATUS: FAIL
Line: section chemistry 3.2

## Reader: clock (its own verdict: fail)

I read the complete section plan, all 13 supporting pieces, the unit plan and the relevant course rules and ledger rows. I traced the practical and supplied-record routes for six groups of five, including preparation, cleanup, repairs and the one-student alternative. The section needs revision before final reading. The principal fault is the time one teacher needs to transcribe the class evidence on days 36 and 37.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u03-2.md:69,143,169`, `opener.md:28,34`, `table.md:43–52,58–80` | FIRM | one-adult | The teacher must record shared rows during independent work. On day 36, six stations × three rounds × four cups gives 72 cells, each requiring separate bubble and surface observations plus initials. Even allowing just three seconds to inspect each of the two marks gives 432 seconds. Inspecting the solid and water starts for 12 covered cups adds 72 seconds. The grain conference adds 120 seconds. That is **624 seconds in 600**, before writing anything, moving, recording intervals or checking the minute-eight repair. On day 37, each station supplies two frozen dimensions, four covered-cup observations, actual time and elapsed time. Six × eight marks × three seconds gives **144 seconds in 120**, before copying, initials, flags or travel. Both short routes retain these obligations. | Make the six stations' initialed records the displayed class evidence. Provide a separate reusable station panel for each group, with the existing table's columns and source labels. Have observers enter their readings directly there alongside their personal records. During independent work the teacher checks the displayed panels and addresses exceptions. File the six panels together as the Station table. Preserve separate supplied records, personal originals, the conferences and the ten-minute account draft. Revise the opener, plan, table and affected days together. |
| `u03-2.md:57,142,191`, `strips.md:45–54`, `station-36.md:25–36` | SOFT | other | The practical comparison calls for fixed millimeter outlines. The supplied illustration specifies an 8 mm cube but provides no calibrated outline for matching actual pieces. The station ruler makes a workable alternative possible. | Specify measuring and recording corresponding visible dimensions directly with the listed millimeter ruler. Alternatively, put calibrated comparison outlines with a print-scale check on the reusable strips and include them in the equipment check. |
| `u03-2.md:67`, `opener.md:24–26` | SOFT | timing | Six sinks × five turns accommodate exactly 30 students. The common cleanup uses 60 + 225 + 15 = 300 seconds. The adult who handles waste has no explicit washing turn. A separate sixth turn would require another 45 seconds. | Reserve the teacher's washing turn during the initial gear-return minute, after securing waste and removing gloves. Specify who returns equipment during that interval and require the rehearsal to include the adult's wash. Use records if the full routine cannot fit. |
| `u03-2.md:69`, `opener.md:36` | SOFT | one-adult | The eight-minute missed panel and fifteen-minute missed account have durations but no scheduled supervision arrangement. A returning student cannot finish either inside the ordinary three-to-seven-minute opening before feedback. | Name a supervised make-up period before feedback, with the relevant panel concealed until that period. For a missed account, specify access to originals and the subsequent ten-minute revision opportunity. Keep these arrangements separate from the ordinary class opening. |

**Counts:** 1 FIRM, 3 SOFT.

**Data fixes for the lead:** In `data/plans/chemistry/materials.csv`, change the `station table` row at line 113 to `per=group` and replace its note with “table.md. Six reusable station panels for observed results and a separate set for supplied results. Observers initial entries directly. Teacher verifies and files the panels together through day 39. Release only the assigned panel.” Keep the existing made day and used days. If the ruler alternative is adopted, the existing station gear row already supplies it.

**For the layer above:** none. The unit requires retained personal and shared evidence. It does not require the teacher to recopy every observation during independent work.

**For the layers below:** Days 34, 35 and 37 need a feasible private correction routine during Launch. Days 36 and 37 inherit the class-record timing fault above. Day 35 needs a more explicit teacher-only drainage rehearsal.

**Checked / not checked:**

- Checked all four section schedules, the six-station rotation and sink arithmetic, preparation and marking allowances, numbered masters, reusable records, independent panels, home materials and repair branches.
- Checked the course shape with `python -B -X utf8 scripts/dayshape.py shape --course chemistry`. The course uses daily 50-minute meetings. No once-a-week route is specified.
- Checked protective equipment and washing expectations against the [American Chemical Society secondary student laboratory code](https://institute.acs.org/acs-center/lab-safety/education-training/high-school-labs/student-lab-code-of-conduct.html).
- Mechanical reports, question quality, keys and cross-page promises were left to the other readers as assigned. No equipment rehearsal, stock-specific safety verification or classroom trial was performed. Timing estimates use the brief's allowances and explicit arithmetic. No finding rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all 12 supporting pieces, the unit plan, the relevant course rules and data rows, and the four days. The investigations provide distinct evidence for the four exits. The principal fault is that the day 34 exit requires a specific inventory of six baseline features without telling students how complete their inventory must be. The section needs a correction before final reading.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/chemistry/u03-2.md:28`, `courses/chemistry/u03-2/panel-34.md:13`, `data/plans/chemistry/items.csv:297` | FIRM | key | **s03-X34.** The prompt asks students to annotate a record with their measurement choices. The key requires all six of fill, air space, level, width, shape and starting condition, with justification. A student can give a scientifically defensible selection, distinguish wall distortion from expansion and explain the pending result without knowing that six separate features are compulsory. This breaks `lessons.txt:73,82`. The unit plan at `s03.md:168` requires all six. | Replace the final sentence with “(a) Mark six features of your own bottle and its contents that you need to record before freezing. Include measurements and starting conditions. Explain what each will help you compare. (b) Explain what the recording establishes and what remains uncertain about your own bottle and the effect of freezing.” Keep the six criteria. Use the same wording in the panel, section plan and item row. |
| `docs/courses/chemistry/u03-2.md:30`, `courses/chemistry/u03-2/panel-35.md:13`, `data/plans/chemistry/items.csv:298` | SOFT | key | **s03-X35.** The unit plan at `s03.md:73,169` explicitly asks for one limit. The section asks for a claim “within the limits of these trials.” A student can satisfy that wording by restricting the claim to these trials without identifying what the experiment cannot establish. | End with “Use the measurements to defend a claim about transport and deposition. Name one thing these trials cannot establish.” Add that explicit limit to the look-fors, accepting equivalent scientifically valid limits. |
| `docs/courses/chemistry/u03-2.md:32`, `courses/chemistry/u03-2/panel-36.md:13`, `data/plans/chemistry/items.csv:299` | SOFT | key | **s03-X36.** The expected follow-up includes retaining the anomalous observation. The question asks for a recommendation but never explicitly asks what should happen to the original entry. A good recommendation could verify identity and repeat the comparisons without mentioning the disposition of that entry. | Ask “What conclusion about cave formation does the pattern support? What should happen to the exceptional entry, and what follow-up would help you interpret it?” Preserve the existing control, identity and repeat requirements. |

Counts: 1 FIRM, 2 SOFT

Data fixes for the lead:

- `items.csv`, `s03-X34`, `stem` — use the revised two-part ending above. Keep the six required features and the distinction between evidence sources.
- `items.csv`, `s03-X35`, `stem` and `steps` — make the requested limit explicit if adopting the SOFT correction.
- `items.csv`, `s03-X36`, `stem` — use the revised ending above if adopting the SOFT correction.

For the layer above: none. The unit plan supplies the intended evidence and sufficient authority to correct the lower wording.

For the layers below: Correct the practice keys and prompts identified in the days report. The exit findings above are counted here once.

Checked / not checked:

- Checked the four panels against their corresponding CSV stems and section-plan text. All four currently agree word for word.
- Read the drawings directly from their source. The six initial widths are 55, 56, 55, 54, 56 and 55 mm. The frozen widths are 57, 57, 58, 56, 58 and 56 mm. The marked distortion is retained. The bed diagram gives drier positions of 7, 11 and 9 cm and wetter positions of 8, 6 and 7 cm, including a reversal. The cup diagrams distinguish bubbling from surface changes.
- Checked the geological explanations against [Solution Caves](https://www.nps.gov/subjects/caves/solution-caves.htm), [Weathering](https://www.nps.gov/subjects/erosion/weathering.htm), [Sedimentary Rocks](https://www.nps.gov/subjects/geology/sedimentary.htm) and [The Water Cycle](https://www.usgs.gov/water-science-school/water-cycle), corresponding to C3S0, C3S1, C3S9 and C3S8.
- Checked the molecular explanations against [Water and Steam FAQ](https://iapws.org/faqs/faq1), [Water as a Solvent](https://www.usgs.gov/water-science-school/science/water-qa-why-water-universal-solvent), [Why Does Water Dissolve Salt?](https://www.acs.org/middleschoolchemistry/lessonplans/chapter5/lesson3.html), [The Fate of Calcium Carbonate](https://www.acs.org/education/whatischemistry/adventures-in-chemistry/experiments/fate-of-calcium-carbonate.html) and [Density and Floating](https://www.acs.org/middleschoolchemistry/lessonplans/chapter3/lesson4.html), corresponding to C3S7, C3S2, C3S23, C3S18 and C3S24.
- The numerical station records are original invented cases. The anticipated misconception frequencies and examples are memory-based judgments, as the unit plan identifies them.
- Checked the general protective requirements against [Secondary School Laboratory Safety Guidelines](https://www.acs.org/content/dam/acsorg/about/governance/committees/chemicalsafety/publications/acs-secondary-safety-guidelines.pdf). Stock-specific safety sheets and local procedures remain unverified.
- Mechanical checks, minute feasibility and handoffs were excluded by the assigned question-reader role. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all thirteen pieces, the unit plan, the relevant course rules and ledger rows, and the receiving and sending pages. The investigation sequence, four independent panels and comparison account carry the intended evidence. The section is not ready for final read. The practical allocations disagree with the unit plan, one planned repair changes its example between pages, and the record of the investigation packet ends before its actual use.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u03-2.md:90-95,115-120,140-145,166-171` | FIRM | timing | `s03.md:191-194` allocates 32, 30, 30 and 32 minutes respectively to practical work and its specified recording or comparison tasks, separately from safety, exits and cleanup. The section gives day 35 only 17 − 7 = 10 minutes for repeated bed runs and day 36 only 21 − 7 = 14 minutes for chemical rounds and covered starts. Even counting all independent and Share minutes gives day 34 only 16 − 5 + 10 + 5 = 26 and day 37 only 12 − 5 + 15 + 5 = 27 minutes for the specified work. These are materially different schedules. | Reconcile the four schedules with unit field U6 before release. Restore the promised allocations while retaining the repairs, individual evidence and safety controls. If those allocations cannot coexist with the engine, escalate the specific conflict to the unit-plan owner rather than silently shortening the practical blocks. |
| `u03-2.md:44,90` | FIRM | handoff | Field 4 promises an error M contrast involving moisture and slope on day 34. The day block instead uses airflow. `u03-1.md:40`, `grid.md:6,50` and `handbacks.csv:85` also specify airflow. A teacher following field 4 will prepare a different repair from the one students have on their sheet. | Change the day 34 M contrast in field 4 to varying airflow while matching containers and starting water. Retain the day 36 stirring retry and identify the moisture and slope contrast separately on day 35. |
| `u03-2.md:169-171`, `materials.csv:111,114`, `handbacks.csv:92-94` | FIRM | handoff | The plan explicitly retains the verified Comparison grid through day 40 selection. Its `used_days` ends at 37. The account makes the day 37 to 38 trip in the handback ledger, but the revised investigation packet has no day 39 to 40 selection row. The basin has its own row. `d039.md:72` seals both and `d040.md:32-34` requires the investigation packet and plan for five minutes. | Extend the grid's use through selection and record the investigation packet's separate five-minute return. Keep the grid unscored. Name the attached grid in the affected receiving-day materials. |
| `table.md:32-41`, `u03-2.md:117` | SOFT | other | The bed table has one measure, unit and step for all six stations. The plan allows a count beyond a chosen line or a distance and does not require all tables to make the same choice. A mixed class record can lose the meaning of its numbers. | Add a measure, unit and reference-line field per station, or require agreement on one class measure and reference before the first pour. |
| `u03-2.md:142`, `station-36.md:25-36` | SOFT | other | The practical directions refer to millimeter outlines for matching the two specimens. The supplied diagram identifies 8 mm cubes but supplies no measured template for actual specimens. The listed millimeter scale still allows a direct comparison. | Specify that students trace the two actual pieces against the millimeter scale on their strips, or supply a measured matching template. |

Counts: 3 FIRM, 2 SOFT.

Data fixes for the lead:

- `materials.csv:111`, `comparison grid`, change `used_days` to `33 34 35 36 37 38 39 40`. Keep `scored=no`. Add `comparison grid` to the supplies and corresponding page headers for days 38 to 40.
- Add `handbacks.csv` row `39,40,revised comparison account s03-E1,On your own: investigation selection,5,,Return the sealed account with verified plan and dated originals unchanged for selection.`
- In `errors.csv:30,37-39`, align the later G, N, O and P repair descriptions with `d041.md:40-55`. Day 41 has no Share or Warm-up. Name `Groups: return and repair` for the assigned contrast and `On your own: revision` for checking the corresponding original evidence.

For the layer above:

- `s03.md:191-194` requires an allocation decision if its prescribed practical minutes cannot be preserved alongside the required engine and repair blocks. The conflicting amounts are shown in the first finding. Retain the practical evidence requirements and the full cleanup intervals in any resolution.

For the layers below:

- Day 35 loses part of its promised comparison work.
- Day 37 needs the paired baseline records on a late switch to supplied evidence, the small-group repeat repair and the promised charged-particle labels. See the days report.

Checked / not checked:

- Checked the complete section, pieces, applicable unit and course promises, day references, printed prompts, material counts, handbacks and repair routes through day 41.
- Both requested day-shape reports produced no fault for section 3.2 or days 34 to 37. Nine plan findings concern other sections.
- The standard lesson check stopped because the sandbox had no writable temporary directory. The focused read-only lesson check without browser printing returned zero failures for all four days and thirteen pieces. The full text-only rerun had returned zero day failures but had not finished. `frame.py check chemistry` returned zero failures.
- No rendered print review, independent question solve or general timing audit. This was the assigned promises read. Findings rest on repository evidence, with no outside factual claims or memory-derived findings.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:chemistry:3.2": {"courses/chemistry/u03-2/account.md": "30e34a7e44a75d4c", "courses/chemistry/u03-2/insets.md": "f76177474cb90f6c", "courses/chemistry/u03-2/opener.md": "f757e6d5823bcfe8", "courses/chemistry/u03-2/panel-34.md": "944ff88bccaeaafb", "courses/chemistry/u03-2/panel-35.md": "1c24fc27d6dfaef5", "courses/chemistry/u03-2/panel-36.md": "9817dddc716f808e", "courses/chemistry/u03-2/panel-37.md": "c643cefdbd0eb8af", "courses/chemistry/u03-2/station-34.md": "573e4d5d3c2a9e80", "courses/chemistry/u03-2/station-35.md": "648f81943f7a5feb", "courses/chemistry/u03-2/station-36.md": "a07106ea8a2e724f", "courses/chemistry/u03-2/station-37.md": "cd9e236ec3bce0c3", "courses/chemistry/u03-2/strips.md": "77dfa7c691479ba9", "courses/chemistry/u03-2/table.md": "990af8a21701de3a", "docs/courses/chemistry/u03-2.md": "8244ecd08871aea3"}} -->
