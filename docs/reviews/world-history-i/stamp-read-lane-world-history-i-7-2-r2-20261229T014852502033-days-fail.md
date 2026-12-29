STATUS: FAIL
Line: days world-history-i 98

I read `d098.md` in full, including the teacher, home and student routes, expanded its item references against the ledger and checked the required source sheets, exit, prior returns and receiving lesson. Day 98 substantially runs the sources engine and provides a teachable historical inquiry. It fails because two referenced practice items do not exist. The section-level repair faults also require corresponding changes on this page.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d098.md:101` | FIRM | mechanical | The lesson checker's `check_day` function returns two failures. `[[s07-P98-I3]]` and `[[s07-P98-T3]]` have no rows in `items.csv`. The section 7.1 opener supplies only I2 and T2. Neither the escort case nor its promised answer is available. This breaks `LESSON-DAY.md:54-56,381-383`. | Remove both unresolved references and the escort instruction. Use the existing conditional I2/T2 retry at lines 39 and 65. Replace line 101 with the instruction to record any continuing E97 error privately for the day 109 return. Do not create a second retry to satisfy the references. |
| `d098.md:33-35` | SOFT | timing | “Include the notice within those four minutes” makes the boundary of the return unclear. The section plan allocates four minutes to correction and a further 20 + 90 + 10 = 120 seconds to the harbor retrieval. Following both as separate activities gives exactly 1 + 4 + 2 = 7 minutes. Including the whole notice task in the four minutes would leave only two minutes for the promised correction and two minutes unassigned. | Say that the four minutes are for correction and the permit. Start the harbor notice afterward, allowing 20 seconds to mark, 90 seconds to scan and justify, and ten seconds to recall the city-state. |
| `d098.md:103` | SOFT | handoff | Tomorrow records the two criteria but does not explicitly name the observable D and K signs or describe the first in-class response. `LESSON-DAY.md:145-149` asks for those signs. The opener and receiving day supply enough information to recover the distinction. | State that a route ending at conquest signals D and an unsupported single-source explanation of funding signals K. Name the day 99 continuing exchange and financing case, with the conditional teaching or small-group slot. Remove the after-class language as part of the section fix. |
| `d098.md:43-47,86-87` | SOFT | content | The teacher models a bank loan and defines profit and commissioning, but the connection between changing demand, possible extra production, receipts, repayment and an artist's commission is compressed. The home version omits the supply response. `s07.md:30` and `ledger.csv:546,619` call for the market model to be extended into patronage. The necessary distinctions are present across the day. | Replace the general rising-orders sentence with a short conditional example in both routes. At the same price more orders could encourage extra production. If sales cover costs and repayment, the merchant might commission a work. Keep the actual exit network and payment decision unseen. |

**Counts:** Day 98: 1 FIRM, 3 SOFT. Total: 1 FIRM, 3 SOFT. The mechanical finding groups two missing references. The section's shared handoff faults are counted only in the section report.

**Data fixes for the lead:** None additional. Apply the coordinated section-report changes. Preserve `s07-X98` and the existing I2/T2 item rows.

**For the layer above:** Apply the section report's return and retry corrections to `u07-2.md`, its opener and the associated records. The day can keep its historical goal, exit criteria and 50-minute allocation.

**Checked / not checked:**

- **Mechanical checks.** Both verbose dayshape reports returned no matching fault. The full `lesson.py check` stopped because the read-only sandbox supplied no usable temporary directory. `frame.py check world-history-i` returned zero failures. Running the lesson checker's read-only `check_day` and `new_day_gates` functions directly identified the two missing rows above and no additional day failures. Print-side counts and physical ticket fit remain unverified.
- **I1.** Lines 31-35 retrieve the earlier source-limit and city-government ideas through visible written responses. The permit and harbor notice give every learner a task.
- **I2.** Lines 49-53 use `Show: mark the page` in Together. The teacher scans all 30 marks and corrects collectively or privately before release. Line 59 provides the larger L repair.
- **I3.** Lines 57-69 provide the independent Black Sea challenge, historical council claim and profit test. Even when the first five minutes become guided work, 3 + 5 + 5 = 13 minutes remain, meeting the floor. The smaller E97 branch adds five minutes while other writers complete `s07-P98-13`.
- **I4.** Lines 71-73 give every learner the held exit. The principal return reaches `d099.md:32,38,50`. The additional after-class route is covered in the section report.
- **Engine and order.** The sources engine fits the goal. The headings, main part order, `Show:` method and optional comparison agree with the section plan. Partners are optional under the course's printed engine shape.

**Timing and one-adult check**

| Part | Arithmetic and result |
|---|---|
| Before class | 4 minutes copying + 2 cutting + 3 folding and filing = 9. The last three minutes permit six seconds per student for folding and filing. Tight, especially with returns, but no demonstrated impossibility. |
| Warm-up | 60 seconds for folders + 240 for correction + 20 to mark + 30 × 3 seconds to scan + 10 to recall = 420 seconds. Fits seven minutes with the clarification above. |
| Teach | Larger group: 5 + 2 + 3 = 10 minutes. Smaller group: 2 + 3 = 5, shifting five minutes to independent work. No misses: 5 + 5 = 10. The three city accounts total 62 prose words. |
| Together | 15 + 20 + 20 + 90 + 30 + 5 = 180 seconds. Adding the 300-second repeated comparison gives eight minutes. The short route retains the full three-minute check. |
| On your own | 5 + 3 + 5 + 5 = 18 minutes, or 23 with the smaller group's extra five. The captivity scan uses 30 × 3 = 90 seconds after the first minute, leaving 30 seconds in the three-minute task. The paragraph scan uses 30 × 9 = 270 seconds during the five-minute profit test, leaving 30 seconds. No simultaneous teacher groups are required by the printed day 98 sequence. |
| Exit | Six minutes for independent work + one minute to collect = seven. Cutting and folding occur before class. |
| Full and short totals | 7 + 10 + 8 + 18 + 7 = 50. Smaller group: 7 + 5 + 8 + 23 + 7 = 50. Dropping only the repeated comparison yields 45 on either route. |
| At home and marking | Home: 5 + 10 + 15 + 7 = 37 minutes. Marking: 30 × 20 seconds = ten minutes. These estimates exclude the incompatible additional student sessions identified above. |

**Question-by-question teaching and answer exposure**

| Item | Where taught or retrieved | Where the answer was sought and result |
|---|---|---|
| `s07-P98-6` | `d097.md:55,59,67`; `d098.md:33` | `sources-98.md:16-18` supplies a permit. Learners must identify an unheard perspective and explain the limit. No completed inference is supplied. |
| `s07-P98-1` | `d034.md:43`; `d098.md:33-35` | `sources-98.md:20-22` distinguishes proposing from deciding. Identifying the governing body from its action is the intended reading task. |
| `s07-P98-I2` | `d097.md:55,59,67`; `d098.md:33` | The port permission and tax exemption are fresh applications. The correction lines concern the earlier imperial comparison. |
| `s07-P98-T2` | `d097.md:59,67`; `d098.md:33` | The clerk and artist provide new source attributions. The earlier observers' names do not answer this case. |
| `s07-P98-14` | `d098.md:41-47` | `sources-98.md:24-30` provides the evidence and drawing directions. This is guided modeling. The teacher confirms spending and uncertainty after checking the marks. |
| `s07-P98-10` | `d098.md:43-45` | The teacher introduces investment risk. Learners still supply a plausible mechanism of loss. No particular loss has been dictated. |
| `s07-P98-2` | `d098.md:51-53` | `control.md:12-16` supplies the invented rule and residence. Applying the condition to Rina is the intended task. No completed decision appears on the sheet. |
| `s07-P98-11` | `d097.md:59`; `d098.md:33,59-63` | Checked the permit, council rule and printed frame. None states the full inference about an officeholder roster's evidentiary limit. |
| `s07-P98-13` | `d098.md:51-63` | `control.md:22` requires two new residents and justified evidence for their experiences. Rina's case alone does not supply those justifications. |
| `s07-P98-3` | `d081.md:40-46,116`; `d098.md:51,67` | `control.md:24-28` supplies the merchants' actions and forced service. Marking that evidence and using it to challenge voluntary movement is the source-reading skill. The prompt does not print a completed rebuttal. |
| `s07-P98-4` | `d098.md:41,51-63` | Checked `sources-98.md:24`, `control.md:36-38` and `d098.md:128-132`. The historical account supplies the restriction. Learners must connect it to trade and explain why commercial success could coexist with exclusion. |
| `s07-P98-5` | `d098.md:43-47`; `d071.md:38-42` | `sources-98.md:32` supplies an advance and order. It gives neither actual receipts nor costs. The profit definition supports the new inference without resolving it. |
| `s07-X98`, network and key | `d094.md:39,47`; `d098.md:41-47`; `sources-98.md:24-30` | Checked the teaching map, timeline, accounts, student prompts, teacher model and both copies of `links.md:18-66`. The held schematic introduces two date bands, five unconnected places and an empty key. No completed split-date network is available to copy. |
| `s07-X98`, payment | `d098.md:43-47,69`; `sources-98.md:28,32` | Checked the Medici account, voyage record, teacher statements and ticket. Learners must construct a possible payment from trade profit or credit. The earlier example does not provide a completed answer to this particular network question. |

- **Reading and supports.** The checker counts 743 teacher words, 141 home words and 195 expanded student-page words. Using `lesson.words()` across the required pieces gives an estimated 445 independently read words when counting the earlier ticket and observer notes, timeline labels, one copy of repeated prompts and the stated aloud passages. This leaves little margin under 450. The longest independent historical extract is well below 150 words. I did not verify rendered font sizes.
- **Safety and dignity.** Forced sale is introduced with a warning, attributed to the merchants involved and separated from the financing exercise. The day forbids simulation and personal disclosure. The opener assigns the cutter to an adult.
- **Sources and limits.** Historical verification is recorded in the section report. No finding rests solely on memory. The timing review is arithmetic and desk review, without classroom observation or a physical print trial.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-history-i:98": {"courses/world-history-i/u07-2/d098.md": "5f79a97e31b00399"}} -->
