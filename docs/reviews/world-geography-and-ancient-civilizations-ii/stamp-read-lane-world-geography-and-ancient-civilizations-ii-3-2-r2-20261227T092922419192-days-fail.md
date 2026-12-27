STATUS: FAIL
Line: days world-geography-and-ancient-civilizations-ii 30-33

I read all four day files in order, including their teacher, student, shorter and home paths, and checked their referenced questions, keys, evidence and handbacks. All four classroom lessons follow the sources engine in their ordinary 50-minute form. The parent versions omit indispensable source materials from the instructions available to parents. The day 30 short-path repair failure is counted once in the section report, where that rule originates.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d030.md:73-83`, `d031.md:69-79`, `d032.md:73-83`, `d033.md:71-81` | FIRM | lost | The generated home instructions specify the student page and one exit ticket (`lesson.py:2557-2560`). Those pages do not contain the separate source sheets. A parent following the home print directions cannot locate entry 8 or the casting sequence, source 9A and 9B, obtain the chronology and chart headings, or read the school history. The reverse-side evidence is also a separate piece. This breaks the same-day home requirement in `LESSON-DAY.md:250-255` and the brief's indispensable-materials rule. | Add a materials sentence to each home block. Day 30 needs Matching coastlines, Marks that survive and Workshop clues. Day 31 needs Two proposals and A court decision. Day 32 needs the retained timeline and chart or replacements, A changing court and Two bands. Day 33 needs Two proposals, A changing court, the timeline, Beyond official schools and Inside a school. Tell parents to put the named exit evidence on the reverse of the ticket or hold it separately until the exit. Display the practice prompts or copy them by hand so the two-new-print limit holds. |
| `d030.md:37` | SOFT | other | Students who succeed on the retrieval are told to label their town sketches. `s03-P30-1` requests a change and a continuity, and does not establish a sketch. | Have peers label the two entries they just wrote and justify each with a town detail. |
| `d030.md:17,39`, `d031.md:17,59` | SOFT | other | The carried `sources-26.md` teacher note is automatically included in both teacher views. It directs the teacher to show the photograph beside the river map, while the section opener directs the teacher to use the catalog line. The lesson itself correctly distinguishes the catalog from the numbered records. | State in both Before class blocks that only the catalog caption is used today and the photograph and map instructions belong to day 26. |
| `d031.md:37` | SOFT | other | The two invented notes are quoted in the branch for many misses. The other branch asks peers to label both notes without explicitly displaying them. | Write both notes on the board before branching. Keep the five minutes for the class contrast or coaching and peer annotations. |
| `d032.md:63`, `items.csv:230` | SOFT | timing | After coaching, the five converted minutes are assigned to comparing two century spaces. The item presently requires only a simple equality comparison. It provides little sustained work for the students whose independent time is exactly at the floor. | Require students to measure or transfer two equal intervals, check one additional dated position, and explain or correct any inconsistent spacing. Keep the same five minutes and the same equal-interval goal. |
| `d032.md:79-83`, `sources-32.md:13` | SOFT | ladder | The home source explains the authority claim and the pattern, but the parent directions never connect them explicitly to the names Mandate of Heaven and dynastic cycle. The exit uses the former by name. | During Trace, have the parent read the second paragraph and identify the authority argument as the Mandate of Heaven and the rise, decline and replacement interpretation as the dynastic cycle. Leave the challenger's application for the child. |
| `d033.md:93` | SOFT | handoff | Tomorrow names the contrast between schooling and learning at work without giving the two distinct signs of errors F and M required by `LESSON-DAY.md:145-149`. The next section's plan provides a usable repair slot for both. | Name universal attendance as error F and denial of learning outside school as error M. Direct the receiving teacher to underline the named pupils for F and add a workplace learning route for M. |

**Counts:** 1 FIRM, 6 SOFT, counting recurring faults once at their first occurrence.

| Day | FIRM | SOFT |
|---|---:|---:|
| 30 | 1 | 2 |
| 31 | 0 | 1 |
| 32 | 0 | 2 |
| 33 | 0 | 1 |
| **Total** | **1** | **6** |

The home materials finding affects all four days. The carried photograph instruction affects days 30 and 31.

**Data fixes for the lead:** None required for the FIRM. If adopting the day 32 spacing improvement, retain `s03-P32-4` and revise its stem to “Compare two century spaces on your timeline. Check one other dated position. Explain whether the spacing is consistent and correct it if needed.” Update its answer, look-for, sample and version together.

**For the layer above:** The 45-minute E29 repair conflict and its exact correction are recorded once in the section report. No additional unit-plan or progression change is needed.

**Checked / not checked:**

- Both verbose day-shape reports returned zero departures. The filtered `lesson.py check` stopped with `FileNotFoundError` because no writable temporary directory was available. The fallback frame check passed. Direct read-only `check_day` and `new_day_gates` returned zero failures for all four days. The kit-number notes and unwritten day 34 notes are informational. Physical print fit was not checked.
- Checked all 18 practice rows and four exit rows, their wrong-answer records, the applicable standard part, handbacks, materials, sources and teaching ledger. Checked the actual home text generated in memory without creating files.
- The teacher prose counts are 861, 812, 880 and 855. Kit 21's explicit override in `voice.txt:1-4` and `lesson.py:602-604` permits 1,200 words for a 50-minute day. Home blocks contain 86, 78, 74 and 98 words respectively, each totaling 35 minutes.
- Used `lesson.words()` across the student frames, question stems, separate source sheets, slips and relevant carried selections. No demonstrated breach of the 400-word independent reading limit. Day 33 has the least margin and depends on the stated whole-class readings.
- Checked the historical evidence against the linked sources in the section report. No additional historical claim rests solely on memory. No hazardous classroom procedure, ritual performance or compelled personal disclosure was found.

**Engine and time checks**

| Day | Warm-up, Teach, Together, On your own, Partners, Exit | I1 and I2 evidence | Independent minutes after coaching | I4 |
|---|---|---|---|---|
| 30 | 9 + 11 + 6 + 14 + 5 + 5 = 50 | Farming-town retrieval, lines 31-37. Every casting circle scanned and corrected, lines 47-51. | 14 − 5 + 5 = 14 | X30 collected at 67, routed at 95, received on day 31 at 31 and 53. |
| 31 | 9 + 8 + 8 + 14 + 5 + 6 = 50 | Order versus outcome, lines 31-37. Every bracket scanned and corrected, lines 43-47. | 14 − 5 + 5 = 14 | X31 collected at 63, routed at 91, received on day 32 at 31-33 and 57. |
| 32 | 8 + 11 + 7 + 13 + 5 + 6 = 50 | Assembly continuity, lines 31-35. Every dynastic boundary checked and corrected, lines 49-53. | 13 − 5 + 5 = 13 | X32 collected at 67, routed at 95, received on day 33 at 31-33 and 55. |
| 33 | 8 + 7 + 9 + 15 + 5 + 6 = 50 | Apprentice evidence limit, lines 31-35. Every access mark checked and corrected, lines 45-49. | 15 − 5 + 5 = 15 | X33 collected at 65 and routed at 93. Section 3.3 plan lines 105 and 108 receive it. Day 34 itself is unwritten. |

- The four 45-minute versions remove five partner minutes and retain 14, 14, 13 and 15 solo minutes. The separate day 30 second-repair defect is identified above.
- Each opening allows one minute for distribution and five for return and repair, leaving three, three, two and two minutes respectively for retrieval. The two-minute scans on days 30 and 31 allow 120 ÷ 30 = 4 seconds per initial mark before any correction. These are tight, but a simple visible mark and simultaneous correction can fit.
- Fifteen seated pairs work concurrently for 1 + 1 + 3 = 5 minutes. The teacher hears one explanation during the fifth coaching minute. No simultaneous individual hearings are required.
- Each exit includes distribution within its four or five working minutes and a separate collection minute. Planned preparation is 7 + 2 = 9 minutes. Sorting thirty slips at twenty seconds each takes 600 seconds, or 10 minutes. These estimates have not been classroom-tested.

**Scored questions, teaching and answer exposure**

| Item | Where the required learning occurs | Where the answer was checked |
|---|---|---|
| `s03-X30` | `d028.md:63` teaches decisions and coordinated work. `d030.md:37,49-53` connects specialization, casting and practiced fitting. | Checked `sources-26.md:19`, `sources-30.md:11-26`, the teacher model and `evidence-30.md:11-15`. The combination of elite ceremonial use and the core is fresh. Students still infer organization and skill. |
| `s03-X31` | `d018.md:37,41` teaches missing subjects' accounts and limits of royal orders. `d030.md:41-43` teaches divination. `d031.md:39,45-55` models court concern, sourcing and limits. | Checked entries 8, 9A and 9B, the catalog, the model and `evidence-31.md:11-15`. The settlement alternatives are withheld until the exit. The omitted perspective is not supplied. |
| `s03-X32` | `d032.md:39-45,51-59` teaches hereditary rule, regional power, the attributed mandate argument and the interpretive cycle. | Checked `sources-32.md:11-23`, the timeline model, chart and `evidence-32.md:13-16`. The fresh bands require application from a challenger's standpoint. The visible definition is permitted on this daily transfer. |
| `s03-X33` | `d030.md:41-43`, `d031.md:39-55` and `d033.md:39-57` establish recording skill, restricted preparation, alternative learning and evidence limits. | Checked Two proposals, A changing court, `sources-33.md:11-26`, class modeling and `evidence-33.md:11-13`. The particular noble pupils and ceremonial assignment are fresh. The student supplies the comparison. |

No scored exit has a demonstrated same-question answer giveaway or a key that excludes a supported correct response. The integrated day 36 assessment remains outside this day-page read.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-ii:30": {"courses/world-geography-and-ancient-civilizations-ii/u03-2/d030.md": "25b141276c517ca1"}, "day:world-geography-and-ancient-civilizations-ii:31": {"courses/world-geography-and-ancient-civilizations-ii/u03-2/d031.md": "c5a2565a09c0f7ba"}, "day:world-geography-and-ancient-civilizations-ii:32": {"courses/world-geography-and-ancient-civilizations-ii/u03-2/d032.md": "c4934632a04888df"}, "day:world-geography-and-ancient-civilizations-ii:33": {"courses/world-geography-and-ancient-civilizations-ii/u03-2/d033.md": "95693b9627d4bf61"}} -->
