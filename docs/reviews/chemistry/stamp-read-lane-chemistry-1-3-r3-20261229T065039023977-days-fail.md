STATUS: FAIL  
Line: days chemistry 11-16

I read the section plan, all 17 supporting pieces and days 11 through 16 in order, against the unit plan, course rules, relevant ledger rows and earlier teaching. The chemistry and assessment sequence are largely sound. The days are not ready for final read. The section and day schedules disagree, three day 16 response masters omit required evidence, and the response day has unresolved printing and timing faults.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u01-3.md:106-112,131-137,156-162,181-187`; `d011.md:33-67`; `d012.md:32-68`; `d013.md:32-70`; `d014.md:32-70` | FIRM | mechanical | Both shape reports flag Share before On your own on plan days 11, 12 and 14. The actual pages instead combine the paired investigation and repair in Partners. The opening minutes also disagree. Day 11 uses 7/8 instead of 5/10, day 12 uses 6/9 instead of 5/10, day 13 uses 7/6 instead of 6/7, and day 14 uses 7/10/13 instead of 5/10/10/5. This breaks the required agreement between the day and its numbered section block. | Have the lead reconcile the section blocks as specified below. Preserve the five-minute repairs, individual work and exits. Record why day 13 needs Partners before independent record revision. Count this shared discrepancy once. |
| `d011.md:98`; `wrongs.csv:19` | SOFT | handoff | Tomorrow identifies M as a second possible X11 error, and day 12 actually repairs it, but the exit's wrong-answer rows record only G. A teacher using the generated key can miss the second route. | Add the X11 M example specified below. Keep the existing correction and retry. |
| `d013.md:52-64`; `u01-3.md:241` | SOFT | content | The planned question about whether the source changed the law or the explanation is absent from the spoken sequence. P13-6 still elicits conservation and revision, so the underlying goal survives. | Ask the planned question while dating the class claim. Expect the explanation to change while the conservation law continues to hold. |
| `d015.md:48,129-131` | SOFT | other | The teacher is told to leave both reports side by side during revision, but the student writes the revised account on their reverse. Students must repeatedly turn over the evidence they are comparing. | Display both released reports together during questions 6 and silent review. On the paper-only path expressly permit turning the sheet back to consult them. |
| `d016.md:14,52-58,70,76`; `response-1.md:12`; `response-3.md:12-14`; `response-6.md:12` | FIRM | lost | Three assigned masters disagree with `items.csv:27,29,32`. X16a omits the explicit particle number, charge and location requirements. X16c has only one row, although the key requires two missing sites, extension in both directions and a repeating ratio. X16f replaces the glow evidence with a statement that the sensor could not count, supplying the limitation students should infer. The classroom, home and no-copy versions consequently ask different questions. | Replace all three stems verbatim from their existing item rows. Print X16c as two aligned rows with opposite missing corners. Restore X16f's equal-brightness observations and conditional prediction. Use those same masters in every room. |
| `d016.md:56-58,66`; `response-1.md:14-22`; `response-3.md:16-24`; `response-7.md:14-22`; `readiness.md:11-15` | FIRM | lost | The structure and contact prompts explicitly require drawings, the array requires extension, and readiness requires two particle drawings. The assigned masters provide ruled lines or short inline blanks. `LESSON-DAY.md:209-210` and kit lesson 58 require actual drawing space. These are `blank` pieces printed as written. The generated day ticket cannot supply the missing space because `exit: master` suppresses it. | Give the atom and shelf masters a large open drawing box with label space. Put the array inside an expandable grid. Give readiness two open drawing boxes with room for motion arrows and labels. Give each response front a name line and retain separate explanation space. |
| `d016.md:74-85`; `DEFAULTS.md:8`; `u01-3.md:253` | FIRM | mechanical | The filtered lesson check reports `At home parts add to 50 minutes; a teaching day runs 30 to 40`. The page totals 5 + 10 + 15 + 10 + 10 = 50. The section also tells the parent to use the same four response blocks and protect readiness. | Resolve the higher-layer conflict explicitly. For a 40-minute home version use 5 feedback, 5 guided rebuilding, 10 independent parallel work, 10 transfer revision and 10 readiness. Retain the assigned relationship and both readiness questions. Update the section's home allocation with it. |
| `d016.md:11,48-52,89`; `u01-3.md:222,228-231` | FIRM | timing | The named first cut is the five-minute second drawing. The shorter route keeps it and moves five minutes before class. That still requires 5 + 45 = 50 supervised minutes. Dropping the named part also loses the minute releasing the assigned reports. The higher layers protect 40 response minutes plus 10 readiness minutes. | Reserve a full 50-minute meeting for this combined response and readiness day. Have the lead resolve the contradictory drop instruction in the section and day headers. If a genuine 45-minute version is required, obtain an explicit allocation change above the day and preserve the report release. |

**Counts: 5 FIRM, 3 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 11 | 1 | 1 |
| 12 | 0 | 0 |
| 13 | 0 | 1 |
| 14 | 0 | 0 |
| 15 | 0 | 1 |
| 16 | 4 | 0 |

The shared schedule finding is counted at day 11, its first occurrence.

**Data fixes for the lead**

- `data/plans/chemistry/wrongs.csv`: Add `s01-X11,Oxygen makes six bonds because it has six outer electrons.,,,M,Use only for confusion between outer electrons and shared pairs.`
- Retain `items.csv` rows `s01-X16a`, `s01-X16c` and `s01-X16f`. Their existing demands and keys resolve the discrepancies in the printed masters.
- No change to the six `days.csv` goals, assessment points or existing handback minutes.

**For the layer above**

- Reconcile `docs/courses/chemistry/u01-3.md` day blocks with the valid engine order and actual opening minutes in `days.csv:12-15`. Use the following allocations in minutes.

| Day | Warm-up | Launch or Teach | Together | Partners | On your own | Exit | Clean-up |
|---|---:|---:|---:|---:|---:|---:|---:|
| 11 | 7 | 8 | 0 | 15 | 10 | 8 | 2 |
| 12 | 6 | 9 | 0 | 15 | 10 | 8 | 2 |
| 13 | 7 | 6 | 9 | 5 | 13 | 8 | 2 |
| 14 | 7 | 10 | 0 | 13 | 10 | 8 | 2 |

  Identify the final five paired minutes as the repair or optional exchange on days 11, 12 and 14. Preserve the day 13 conference before individual revision, as `handbacks.csv:11` requires. Align the first-cut lines with those parts.

- Reconcile `u01-3.md:253` with the home limit. Specify the shortened one-child allocation above while retaining the classroom allocation in `s01.md:111` and `scope-and-sequence.md:64`.
- Resolve the day 16 first-cut requirement against the protected 40 + 10 allocation. The current section plan cannot both preserve those allocations and release five minutes.

**Checked / not checked**

- Read all six day files, supporting pieces, the complete section and unit plans, applicable frame and scope lines, defaults, engine and lesson requirements, and relevant rows from all twelve chemistry planning CSVs. Checked the earlier instruction, incoming day 10 promises, unit 2 readiness plan and grade 7 prerequisite pages.
- Both requested `dayshape.py` reports ran. Zero day-page engine faults. Three applicable section-plan order faults, counted together above.
- The ordinary filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. The read-only rerun with browser printing disabled reported the day 16 home failure. Direct day and piece checks confirmed the applicable text results. `frame.py check chemistry` returned zero failures. Printed side counts and physical ticket fit remain unverified.
- Teaching days total 50 minutes each. Their individual blocks total 10 + 10 + 13 + 10 = 43 minutes across 200 minutes, or 21.5%. The full-class scans at three seconds each require 90 seconds. Thirty five-second retries require 150 seconds inside the three-minute checking windows. Day 16's front check uses exactly 30 × 10 = 300 seconds during independent work. The separate contact conference leaves ten individual minutes. Day 15 preserves 10 + 15 + 15 + 10. Days 11 through 14 have workable 45-minute arithmetic on the stated repair paths.
- Checked retrieval, teacher action after each `Show:`, individual work, exit collection and private handbacks. The check-day exemptions apply on day 15. The day 16 return-and-sort includes observable retrieval. Days 17 and 18 are unwritten. Their section plan provides the return and repair routes, so receipt on actual pages could not be verified.
- Recounted student-page text with `lesson.words()`. Counts in order are 82, 79, 118, 94, 330 and 53 before separate pieces and read-aloud exclusions. Checked the separate folds and assigned response paths. No independent-reading overrun established. The teacher counts use the kit 21 ceiling implemented in `lesson.py:602-604`.
- Paper-only handling, precut materials, private feedback, invented-report labels, chemical exclusions and the absence of compelled personal disclosures were checked. No live reactions or equipment hazards were introduced. No classroom trial occurred.

**Question-by-question teaching and answer check**

| Question | Where taught | Where checked for an exposed answer |
|---|---|---|
| X11 | `d001:45`, `d007:50-56,64`, `d011:49-61` | Carbon record, counter work, student page and ticket. The methane inventory with surplus oxygen is fresh. |
| X12 | `d007:50-56`, `d012:46-62` | Ethene fold, ethane caption, propane overlay and ticket. Neither worked structure supplies the corrected three-site distribution. |
| X13 | `d003:46`, `d006:47-55`, `d010:44-48`, `d013:40-64` | Gas reports, conditional claim, independent readings and ticket. The chlorine conflict requires a fresh explanation and trust check. |
| X14 | `d005:41-51`, `d006:53-55`, `d007:46-48`, `d013:50-64`, `d014:50-64` | Observation cards, table, consensus headings, notebook work and ticket. The unfamiliar solid, compression and contrary evidence must be joined independently. |
| R / E1 | `d002:44`, `d003:44-46`, `d005:51`, `d007:48-56`, `d008:65-71`, `d010:52-54`, `d013:56-64`, `d014:64` | Sulfur record, private cue and sealed selection. No finished sulfur model is provided. |
| T1 / E2 | `d005:39-43`, `d006:35-45`, `d014:50-62` | Clean table, consensus and first-transfer page. No worked Mg/Ca forecast. |
| T1 / E3 | `d006:47-55`, `d007:46-48`, `d010:44-48` | Supplied ion evidence, table and consensus. The movement, ratio and repeating structure remain to be shown. |
| T1 / E4 | `d003:46`, `d007:50-56`, `d008:51-55` | Plain table, consensus and molecular prompt. HBr and SiH₄ are unworked pairings. |
| T2 / E5 | `d007:48-50`, `d011:49-51`, `d012:50-62` | Chain prompt, consensus and covered reports. No four-carbon model or finished attraction comparison. |
| T2 / E6 | `d001:45`, `d007:64`, `d010:48`, `d011:59-65`, `d013:40-52` | Report A, first prediction, covers and release directions. Report B is withheld until commitment. |
| T2 / E7 | `d007:36`, `d010:48`, `d011:49-65`, `d013:40-64` | Both reports and final question. The reports provide observations. The proportional account, scope comparison and conservation reasoning remain student work. Verified the key totals of 8 C, 20 H and 26 O. |
| X16a | `d002:44`, `d003:44-46`, `d016:43` | Structure card, table and response master. Missing prompt requirements reported above. |
| X16b | `d005:39-43`, `d014:50-62`, `d016:44` | Trend card and assigned master. The lost orientation is a fresh task. |
| X16c | `d007:48,60-64`, `d016:45` | Bonding card, master and no-copy directions. Missing row and extension demands reported above. |
| X16d | `d007:50-56`, `d008:55`, `d016:45` | Oxygen reconstruction and HCl master. The contribution must be transferred to chlorine. |
| X16e | `d012:50-62`, `d013:36`, `d016:45` | Ethene contrast and ring master. The new ring site requires independent counting. |
| X16f | `d011:49-61`, `d013:40-52`, `d016:46` | Evidence card, master and item row. The master discloses the sensor limitation, as reported above. |
| X16g | `d005:51`, `d008:45`, `d016:43,58` | Contact card, conference and shelf prompt. The support setting is fresh. |
| R1 | Grade 7 `u01-3/d015.md:32`, `d016.md:32-36`, `u01-4/d021.md:33` | Reverse readiness sheet and release directions. No phase-change answer in the preceding repair work. |
| R2 | Grade 7 `u04-4/d088.md:39-53,124` | Reverse readiness sheet, earlier carbon records and repair cards. The processing evidence must be interpreted independently. |

**Outside sources checked**

- Atomic counts, grouping and trends were checked against [Atomic Structure and Symbolism](https://openstax.org/books/chemistry-2e/pages/2-3-atomic-structure-and-symbolism), [The Periodic Table](https://openstax.org/books/chemistry-2e/pages/2-5-the-periodic-table), [Electronic Structure](https://openstax.org/books/chemistry-2e/pages/6-4-electronic-structure-of-atoms-electron-configurations), [Periodic Variations](https://openstax.org/books/chemistry-2e/pages/6-5-periodic-variations-in-element-properties), [Periodicity](https://openstax.org/books/chemistry-2e/pages/18-1-periodicity) and [Noble Gases](https://openstax.org/books/chemistry-2e/pages/18-12-occurrence-preparation-and-properties-of-the-noble-gases).
- Bonding, composition and combustion were checked against [Ionic Bonding](https://openstax.org/books/chemistry-2e/pages/7-1-ionic-bonding), [Covalent Bonding](https://openstax.org/books/chemistry-2e/pages/7-2-covalent-bonding), [Lewis Structures](https://openstax.org/books/chemistry-2e/pages/7-3-lewis-symbols-and-structures), [Chemical Equations](https://openstax.org/books/chemistry-2e/pages/4-1-writing-and-balancing-chemical-equations), [Hydrocarbons](https://openstax.org/books/chemistry-2e/pages/20-1-hydrocarbons) and [Penn State combustion evidence](https://courses.ems.psu.edu/egee102/book/export/html/2453).
- Observation and detector claims were checked against [Washington alkali observations](https://chem.washington.edu/lecture-demos/activity-series-alkali-metals-water), [Purdue active metal reactions](https://chemed.chem.purdue.edu/genchem/topicreview/bp/ch9/active.php), [NASA spectroscopy](https://science.nasa.gov/mission/webb/science-overview/science-explainers/spectroscopy-101-types-of-spectra-and-spectroscopy/), [infrared absorption frequencies](https://www.csustan.edu/chemistry/interpretation-infrared-spectra) and [EPA detection limits](https://www.epa.gov/cwa-methods/method-detection-limit-frequent-questions).
- Bulk electrical interactions and readiness were checked against [HS Structure and Properties of Matter](https://www.nextgenscience.org/topic-arrangement/hsstructure-and-properties-matter), [Phase Transitions](https://openstax.org/books/chemistry-2e/pages/10-3-phase-transitions) and [MS-PS1-3](https://www.nextgenscience.org/pe/ms-ps1-3-matter-and-its-interactions).

The invented signal values and detector runs are instructional constructions. Expected misconceptions remain from memory, as the unit identifies them. Timing judgments are arithmetic and professional judgment, untested in a classroom.

**Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)**

<!-- read-hashes {"day:chemistry:11": {"courses/chemistry/u01-3/d011.md": "60de9ede38fbdd3f"}, "day:chemistry:12": {"courses/chemistry/u01-3/d012.md": "e7d190e9f36b1b3b"}, "day:chemistry:13": {"courses/chemistry/u01-3/d013.md": "ec691a33f616602b"}, "day:chemistry:14": {"courses/chemistry/u01-3/d014.md": "fe52cfa7252e45de"}, "day:chemistry:15": {"courses/chemistry/u01-3/d015.md": "ef949bffa70025c4"}, "day:chemistry:16": {"courses/chemistry/u01-3/d016.md": "bb410f094774bf47"}} -->
