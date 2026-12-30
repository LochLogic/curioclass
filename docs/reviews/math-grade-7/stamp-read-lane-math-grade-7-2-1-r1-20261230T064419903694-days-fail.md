STATUS: FAIL
Line: days math-grade-7 13-16

## Reader: clock (its own verdict: fail)

I read all four day files in order and walked their classroom, shortened, no-copy and home versions. The printed full-day headings total 50 minutes each. The 40-minute cuts also total 40, but several actions inside those totals do not fit. The partner turns and row collection can run when students handle the exchanges themselves. The findings below exclude the two common faults already counted against the section.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d014.md:36`; `d015.md:36`; `d016.md:36` | FIRM | timing | Each opening gives one minute for the return and two minutes for calculation, followed by a two-second-per-paper scan. The teacher must read three labeled factors on day 14, two quotients on day 15 and both multiplier checks on day 16. Even five seconds for the entire written response gives 60 + 120 + 30 × 5 = 330 seconds against 300. This is already 30 seconds over before explaining the prompt, acting on the cue or filing. The 40-minute versions retain the same opening. | Have students retain all calculations but display one large indicated result at a time. Budget 60 seconds for the return and private cue, 30 for directions, 120 for work and 90 for one large-mark scan. Check the remaining written evidence during the following guided work, with a named task for students already checked. |
| `d013.md:36,83`; `d014.md:36,76`; `d015.md:36,82`; `d016.md:36,76` | FIRM | timing | The 45-minute route in `scope-and-sequence.md:148` allows three minutes for mixed retrieval, 32 for the main task, five for synthesis and five for exit evidence. Dropping Partners leaves the original five-minute opening. Even day 13's single doubling check needs 60 + 120 + 30 × 3 = 270 seconds against 180. Days 14 to 16 need at least 330 seconds. The short directions do not move the excess work to another timed part. | Write a distinct 45-minute route. Give three minutes to the return, cue and retrieval attempt, begin the 32-minute main task with the response check, and specify the parallel work that gives way. Retain five minutes of synthesis and five minutes for the exit. Keep the repair and hand-back on this route. |
| `d014.md:50-52` | FIRM | one-adult | The teacher is directed to check each explanation against the headings while fifteen pairs explain simultaneously. The spoken path requires 30 × 60 = 1,800 seconds of listening. The two speaking turns supply 120 seconds, and the entire part supplies only 300. One adult cannot hear all thirty explanations. | Assign the heading check explicitly to the listening partner. Have each listener point to the denominator heading and mark the unit on the numbered practice paper. The teacher samples pairs during the two turns and uses the two revision minutes to follow up on flagged labels. |
| `d013.md:52-54,66,83` | FIRM | timing | When printing or rulers fail, the teacher sketches the paths and supplies all four readings. The page still reserves ten minutes for measuring and recording, including five minutes while the teacher helps the plaza group. A quick student can copy the four headings, two row names and four supplied readings in 10 × 6 = 60 seconds. Even allowing another 60 seconds to sketch both paths leaves 180 seconds of the group meeting without another assigned action. The 40-minute route explicitly retains all ten measurement minutes. | On the fallback path, have students sketch and label both paths, reconstruct the two paired number lines, mark equal intervals and predict each copy length independently before uncovering its supplied value. Let early finishers start the two product explanations immediately. State this in both the ordinary and 40-minute directions. |
| `d013.md:36` | SOFT | timing | On the ordinary path, a single-mark doubling scan costs 30 × 3 = 90 seconds. After the minute for folders and two minutes for the prediction, only 30 seconds remain for the initial written idea, both plaza arrows, the factor reminder and the change to scrap. This is tight even when few students missed. | Put the arrow tracing inside the private cue minute. Have the opening question ready on the board and allow a brief written phrase. Move the factor recap into the comparison that follows the scan. |
| `d013.md:18-20,30,87`; `d014.md:18-20`; `d015.md:18-20`; `d016.md:18-20` | SOFT | other | The daily headers list a board and teacher key, but the applicable materials rows do not explicitly inventory those class resources. Day 13 also offers raised intervals without a preparation line. The keys have source rows and are generated, and the ordinary paper path exists. | Add the board and generated teacher key to the class inventory for days 13 to 16. Include preparation and provision of raised intervals on day 13 if that support remains. |

Counts: 4 FIRM, 2 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 13 | 2 | 2 |
| 14 | 2 | 0 |
| 15 | 0 | 0 |
| 16 | 0 | 0 |

Repeated findings are counted at their first affected day. Day 15 and day 16 share both opening findings. The section-level repair and extended-scan findings also apply where listed.

Data fixes for the lead: In `materials.csv`, add a room-level entry for the board and generated teacher key, made day 13 and used days `13 14 15 16`. Include the day 13 tactile provision described in the section report if retained. The proposed timing changes preserve the ordinary `days.csv` totals.

For the layer above: none.

Checked / not checked:

- Checked every classroom block on the 50-minute and 40-minute paths, the 45-minute course allocation, the shorter-year fold, the one-screen and no-copy alternatives, and the home blocks.
- Home totals are 40, 35, 35 and 35 minutes respectively. The home activities fit those totals for one adult and one student.
- Checked the missed-exit branches, five-minute small groups, work available to the other students, prepositioned slips, exchanges, filing and collection. The ordinary daily marking allowance is 30 × 20 seconds = 10 minutes.
- Checked paper-only activity, ruler handling and privacy directions. No unsafe activity was identified.
- Mechanical reports and independent question or key judgments were outside this reader's assignment. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read days 13 through 16 in order, solved all 24 practice items and four exits, and checked the partner and home questions against what students receive. The numerical exit answers are correct. Four findings concern an unrequested scoring requirement, an ambiguous independent comparison and two exit prompts whose scoring conditions are more specific than their wording. The repeated doubling case is counted in the section report only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `data/plans/math-grade-7/items.csv:140`, `wrongs.csv:135` | FIRM | key | `s02-P15-2` asks “How many tiles cover 3 panels?” The answer 42 correctly answers that question. The wrong-answer row explicitly marks “42 with no label” as error H even though the question never requests a written unit. The generated key prints that rejection. This breaks `lessons.txt:56`. | Change the question to “Each panel contains 14 tiles. How many tiles cover 3 panels? Write the total with its unit.” Keep the numerical key and error H. |
| `data/plans/math-grade-7/items.csv:143–144`, `courses/math-grade-7/u02-1/d015.md:52,77` | FIRM | key | `s02-P15-5` establishes multiplier 14. `s02-P15-6` then asks for the first broken product without directing students to derive a new multiplier from the second record. Testing the established multiplier gives a valid first failure at input 2, since 2 × 14 = 28, not 14. The key accepts the failure at input 6 using a new multiplier of 7. The home instruction also names the fixed gap that the student must discover. | Write “The same inputs now give 14, 18, 21 and 25. Find the multiplier from the first pair of this new record. Mark the first later product that fails. What stays fixed instead?” Use “the new record's first pair” in the teacher direction. At home, ask the child to show the first failure and explain what stays fixed before revealing the gap. |
| `data/plans/math-grade-7/items.csv:85`, `courses/math-grade-7/u02-1/d015.md:62` | FIRM | key | `s02-X15` asks what matching increases tell students about the **ratio**. Its second required feature demands an explanation that the **difference** stays fixed. A student can correctly answer “No. The ratio falls from 3 to 1.75 to 1.5, so matching increases do not keep the ratio constant” and lose that feature. The question never explicitly requests identification of what stays fixed. This breaks `lessons.txt:63`. | Preserve both features. End the question with “Explain what stays the same when the input and output increase by matching amounts. Use the ratios to show whether the quantities are proportional.” Synchronize the section's exit wording. |
| `data/plans/math-grade-7/items.csv:86`, `courses/math-grade-7/u02-1/d016.md:56` | FIRM | key | `s02-X16` requests the meaning of each rate without specifying the direction of the travel rate. A student can correctly explain that the cart takes 2/7 second per meter, contrast time per distance with length per length, and convert 2.7 m correctly. The second required feature specifically demands distance per second. A correctly labeled reciprocal is mathematically valid under the printed question. | Add “Find the cart's distance per second and give its units.” Keep the conversion, interpretation and comparison requirements. Retain error B for a quotient labeled in the wrong direction. Synchronize the section and unit exit wording. |

Counts: 4 FIRM, 0 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 13 | 0 | 0 |
| 14 | 0 | 0 |
| 15 | 3 | 0 |
| 16 | 1 | 0 |

**Data fixes for the lead**

- `items.csv:140`, `s02-P15-2`. Add the explicit unit direction above.
- `items.csv:144`, `s02-P15-6`. Replace the stem with the new-record direction above.
- `items.csv:85`, `s02-X15`. Replace the final two sentences with the wording above.
- `items.csv:86`, `s02-X16`. Add the distance-per-second direction above.
- Preserve `Invented for practice.`, existing IDs, computations, values and required scoring features. Advance the changed item and day versions. Apply the section report's numerical changes separately.

**For the layer above**

- `docs/courses/math-grade-7/s02.md:184` and `u02-1.md:58`. Explicitly ask students to identify what the matching increases preserve. The existing day 15 goal is “Use unequal table entries to distinguish a constant ratio from a constant difference.” Both concepts should remain required.
- `docs/courses/math-grade-7/s02.md:185` and `u02-1.md:64`. Specify distance per second in the travel question. The existing day 16 goal is “Interpret a conversion factor and a travel rate as quantities with units.” The planned answer already specifies meters per second.

**Checked / not checked**

- Traced every practice item, partner explanation, exit and home question through its earlier instruction, displayed information, retained work and key.
- Exit 13 draws on `d013.md:40–42` and `d007.md:59`. The first two speeds are 4.5 m/s, the third is 4⅔ m/s, and the corrected distance is 54 m. The recipe work does not disclose the cart answer.
- Exit 14 draws on `d014.md:40–48`. All three quotients are 4.5 m/min. The proposed rate is supplied for testing, and the earlier cart slip does not supply the three-row verification.
- Exit 15 draws on `d015.md:40–54`. The ratios are 3, 1.75 and 1.5. The difference is 6. Its practice records use different values.
- Exit 16 draws on `d016.md:40–48`, `d007.md:39,59` and `d010.md:53`. The conversion is 270 cm and the speed is 3.5 m/s. The conversion fact appears in `ledger.csv:200` and is independently supported by the [NIST SI Learning Hub](https://www.nist.gov/pml/owm/si-learning-hub). The [NIST length reference](https://www.nist.gov/pml/owm/si-units-length) confirms the speed unit.
- Checked the source-map rows for the three adapted days and the original day 14 allocation. No mathematical verdict rests on memory.
- Mechanical reports, timing and handoffs were assigned to the other readers. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 13 through 16 in order, including their teacher, student, home, other-room and shorter-day paths. I traced the incoming plaza slip from day 12 and the outgoing conversion and cart slip into day 17. All 24 practice references and four exit references resolve to the intended item rows. The standard handback dates agree, but several promised actions on those papers do not reach the receiving lesson. The days need a fix round.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d013.md:91`, `d014.md:36,46,84`, `d015.md:36,52,90`, `d016.md:36,46,84`, `u02-2/d017.md:36,52` | FIRM | handoff | The repair sequence does not give every letter a distinct correction and a second place after another miss, as required by `lessons.txt:26` and `u02-1.md:72`. Exit 13's C, B and H become paired groups or reading the divisor, followed by a group labeling the divisor. That group does not retest omitted rows or missing rate meanings. Exit 14's H promises a completed unit sentence, but day 15 reads headings and labels products. Exit 16's B and H both become attaching units to letters on day 17, with no separate reversal or decimal-conversion recheck. Day 16 has a suitable quotient comparison for exit 15's A, but no instruction identifying students who still miss it for another try. | Give each returned slip a letter-specific cue and a fresh independent check. For C, check every row. For B, reconstruct and verify a one-input-unit pair. For H, complete the labeled rate sentence and check the conversion where applicable. For A, compare two quotients and identify the fixed difference. Name the first five minutes of independent work as the follow-up for students still missing after the opening, with separate written tasks by letter and the teacher with the largest group. Keep one retry per student. Carry the day 16 directions into day 17. |
| `d013.md:18-20,30,36,40,52,70-78` | FIRM | handoff | `u02-1.md:85,108`, `opener.md:10` and `materials.csv:24` promise each student the calibrated Batches and bends sheet with comparison panels concealed until prediction. The print line orders only the diagram and places the panels on the board. `items.csv:128,131` still sends students to the named sheet. The home path also asks for both measured pairs without identifying the sheet a family with a ruler needs. | Print the complete Batches and bends sheet at actual size, with both panels concealed for prediction. Keep the bilingual note with it and verify the print count. Tell families to bring that sheet and a checked ruler, or use the four supplied lengths. Preserve the board-only fallback and the independent exit. |
| `d014.md:36` | FIRM | handoff | `s02.md:50` requires paired groups after a miss on the three copy-length quotients. `u02-1.md:132` specifically requires rebuilding pairs if anyone checks only one. The day triggers that response only when more than a third skipped a reading on yesterday's cart slip. A student who checks only one length today has no named response to that retrieval miss. | After scanning `s02-P14-1`, have anyone missing a quotient rebuild the three original/copy pairs and show the missing divisions. Model the grouping for the class when more than a third need it. Keep the previous cart-slip response separate. |
| `d013.md:79`, `d014.md:64-68` | FIRM | handoff | Day 14 at home begins by reading “the cart cue.” Day 13 at home ends after the independent cart exit without directing the adult to keep it, check it or leave a cue. The next home lesson depends on an artifact the preceding home lesson never produces. | After the independent day 13 exit, direct the adult to keep the slip and leave one private cue from the cart key. On day 14 name the saved day 13 cart ticket and have the child act on that cue before the new length rows. |
| `d014.md:68-72`, `d015.md:74-78`, `d016.md:68-72` | FIRM | lost | `s02.md:274` specifically assigns 40 minutes with one child by trimming ten minutes of parallel practice. Each of these home versions gives 5 + 10 + 15 + 5 = 35 minutes. They meet the generic home range in `DEFAULTS.md:8` but lose another five minutes beyond the unit's instruction. | Restore five minutes of named work on each home page. Use day 14's divisor explanation and edge check, day 15's five-panel prediction and justification, and day 16's scale check and comparison of the two unit labels. Retain each independent exit as the final five minutes. |
| `d013.md:91`, `d014.md:84`, `d015.md:90`, `d016.md:84` | FIRM | handoff | `u02-1.md:91` promises five supervised minutes before the next opening to **anyone owing a slip**. All four Tomorrow blocks restrict this to absentees. A student present but unable to finish has no named completion opportunity before feedback. `lessons.txt:71` requires that opportunity. | On each page extend the existing supervised five-minute slot to every absent student or student with an unfinished slip. Keep the question and answers separate, collect privately, and return the completed slip before feedback. Repeat the arrangement in the receiving preparation directions. |
| `d014.md:48,96,110-114` | SOFT | handoff | The teacher calls for an exchange of numbered practice scraps, while the student page directs students to use a notebook. No earlier direction tells them which two responses must be on the exchangeable scrap. | Before `s02-P14-4`, tell students to put their number, panel table and divisions on one practice scrap. Exchange only that scrap, return it for revision and file it. |
| `d014.md:42,52`, `items.csv:135` | SOFT | lost | The unit's talk line at `s02.md:262` asks why the unit labels determine the quotient. The item asks which label identifies the divisor. The partner explanation and comparison supply most of the intended reasoning, but the reason for that order remains implicit. | During the existing explanation turn, ask students to explain why dividing by the bunch count gives stems for one bunch and what reversing the division would measure. |

Counts: 6 FIRM, 2 SOFT. Repeated findings are counted once at their first occurrence.

| Day | FIRM | SOFT |
|---|---:|---:|
| 13 | 4 | 0 |
| 14 | 2 | 2 |
| 15 | 0 | 0 |
| 16 | 0 | 0 |
| **Total** | **6** | **2** |

Days 15 and 16 are affected by the repeated findings on repairs, home duration and unfinished slips. The day 15 numerical disagreement is counted in the section report.

Data fixes for the lead: None to the existing exit stems, answers, error letters or regular handback dates. Retain `wrongs.csv:45-52`. Any new independent repair questions need their own practice rows with matching keys and wrong answers. The day 13 print correction should retain the existing complete-sheet requirement in `materials.csv:24`.

For the layer above: None beyond the section findings already reported. The receiving day 17 needs the corresponding correction for exit 16's B and H handoff.

Checked / not checked:

- Verified the day 12 plaza return against `handbacks.csv:12`, `d012.md:98-100` and `d013.md:30,36,52`. The return precedes the mixture work and both dimensions receive attention.
- Verified ordinary returns on days 14, 15, 16 and 17 against `handbacks.csv:21-24`. All four identify the five-minute Warm-up and opening folders in minute one.
- Checked practice and exit references against `items.csv:83-86,127-150`, the corresponding wrong-answer rows, section plan, day headers and student pages. All four home versions retain the correct independent exit.
- Checked instrument names, materials, family-note delivery, credits, `look_back`, `drop_first`, role headings, planned part durations and `Show:` locations. The standard day blocks agree mechanically. The calendar exceptions are counted in the section report.
- Both requested day-shape reports returned zero engine mismatches. The interleaving summary was informational. The scoped nonprinting lesson check returned zero failures across four days and four pieces. Its day 15 NOTE led to the confirmed table discrepancy.
- Full filtered `lesson.py check` could not finish because no writable temporary directory was available. The structural fallback `frame.py check math-grade-7` returned zero failures. Printed fit was not checked.
- No independent blind solve, full one-adult timing audit or external source review was undertaken in this assigned portion. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-7:13": {"courses/math-grade-7/u02-1/d013.md": "6923497b05ba9823"}, "day:math-grade-7:14": {"courses/math-grade-7/u02-1/d014.md": "3ce6967a3484a3f9"}, "day:math-grade-7:15": {"courses/math-grade-7/u02-1/d015.md": "2d099277e607f167"}, "day:math-grade-7:16": {"courses/math-grade-7/u02-1/d016.md": "b3dd8b645800651f"}} -->
