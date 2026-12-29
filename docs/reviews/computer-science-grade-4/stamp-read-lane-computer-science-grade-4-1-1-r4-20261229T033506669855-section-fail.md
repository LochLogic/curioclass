STATUS: FAIL
Line: section computer-science-grade-4 1.1

## Reader: clock (its own verdict: fail)

I read the complete section plan, all 17 supporting pieces and the unit plan against the course timing, materials and repair requirements. I walked the classroom routes for one adult and 30 students, including the shorter meetings and alternative equipment arrangements. Two timing faults remain. The full-length independent practice on days 2 and 3 leaves a gap for fast finishers, and the maximum private-probe allocation on day 6 exhausts the revision block.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u01-1.md:121,167,189 | FIRM | timing | Days 2 and 3 give five minutes to the same common tasks that the short route completes in three. The prepared distances and key shapes are already on `studio.md:22` and `club.md:38-44`. On day 2, allow 30 seconds to read, 60 for three signal marks, 45 for the partition and circles and 45 for two test points. On day 3, allow 30 seconds to reset, 40 per worker to predict, try and record, and 30 to verify. Both total 180 seconds. A student finishing at that pace has 300 − 180 = 120 seconds without another assigned action before the timed retry. This breaks lessons.txt point 25 and the two-minute gap rule. | Keep the three-minute common task on both routes. On the full route add two minutes of independent work. On day 2 have students move the partition, mark two new comparison points and explain what the readings still cannot prove. On day 3 have them reverse the trade, record the restored destinations and explain one unchanged identity. Include both results in the existing private comparison. |
| u01-1.md:264,268,288 | FIRM | one-adult | The five-probe branch consumes 5 × 60 = 300 seconds of a 300-second revision block on both routes. The same adult must give the revision directions, read the alternative gym task aloud and oversee hiding the original papers before retries. Even allowing only 10 seconds to launch and 10 to close gives 320 seconds. The additional-probe provision does not reserve those transitions when all five probes stay in class. | Limit classroom probes to four. Use 30 seconds to launch revision and the gym task, four minutes for private probes and 30 seconds to close papers and expose the separate retry pocket. Route the fifth and any further probes to the existing supervised window before feedback. |
| u01-1.md:105,121 | SOFT | other | The short day 2 route asks 15 seated pairs to pass beside slack yarn for two 60-second turns. `materials.csv:9` supplies one short length. Using it serially would take 15 × 120 = 1,800 seconds against 120 available. The existing pencil-path substitute makes the route runnable. | State explicitly that one pair demonstrates with the yarn and the other 14 pairs use pencil paths simultaneously, or have every pair use a pencil path. |
| u01-1.md:111,210 | SOFT | timing | Day 4 gives 90 seconds to scan 30 drawings for both a destination and its metal. That permits exactly three seconds per drawing. Two separate three-second looks would require 180 seconds. A single combined mark can fit. | Ask students to place one large metal mark inside their drawn destination. Scan that combined mark once and use the existing correction and recheck minutes. |

Counts: 2 FIRM, 2 SOFT

Data fixes for the lead: Add two practice rows in `items.csv`, `s01-P2-12` for the moved partition and `s01-P3-13` for the reversed trade, with their answers and corresponding `wrongs.csv` rows. Keep the existing `days.csv` and `handbacks.csv` minutes. No additional yarn is needed with the pencil-path fix.

For the layer above: none.

For the layers below: Carry the independent-practice additions into `d002.md:60` and `d003.md:60`, and the four-probe limit into `d006.md:62,94`. Clarify the simultaneous yarn substitute and the combined clock mark on the corresponding days. Day 5's home duration is reported separately below.

Checked / not checked:

- Checked all six full and short classroom schedules, the one-screen and four-device alternatives, paper substitutions, private returns, repair branches and materials against the relevant ledger rows.
- The four-device arrangement accommodates 15 pairs in four rounds. Each pair receives four live minutes, ten individual paper minutes and two paired paper minutes, plus the initial role minute.
- Checked the shorter-year fold-in instructions against `scope-and-sequence.md:161-170`. Receiving lessons beyond day 6 were outside this read.
- Ran `python -X utf8 scripts/dayshape.py shape --course computer-science-grade-4`. Mechanical reports, question quality and hand-off completeness were left to the other readers as assigned.
- No external factual claims were needed. Timing estimates are my own desk estimates, untested in class. No prior reports or memory-derived evidence were used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all 15 non-day pieces, the unit plan, the applicable course rules and the supporting CSV rows. I worked through the questions against the student materials and private keys. Four FIRM findings remain. The most consequential is a retry that supplies the connection decision it is supposed to assess.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u01-1.md:72`, `items.csv:11` | FIRM | key | R2 gives the entire scanner answer in its scene. “A school cable reaches a fixed scanner beyond wireless range” supplies the link and the reason required by the key. A student can copy that sentence into the scanner row without comparing the links. This breaks `frame.md:95-96`, which requires a judgment with a reason on a new case, and `lessons.txt:37`. | Give the scanner's distance and the two coverage limits separately. Use “The fixed scanner is 16 tiles from the router. School cable reaches 20 tiles. Staff wireless reaches 13 tiles.” Require the student to select cable and establish that 16 exceeds 13 but fits 20. Preserve the cart comparison and trust question. |
| `station.md:13,37`, `key-practice.md:16` | FIRM | content | P1-5 requires students to place a puzzle tile again and see it fit. The picture and station choices establish only that a calendar covers a puzzle. Neither identifies a failed placement nor shows the tile and its destination. On the paper path, bringing the puzzle forward and checking that it is visible answers the failure the student was actually given. The key requires a different task. This breaks `lessons.txt:55` and the unit's instruction at `s01.md:8` to repeat the failed task. | Add a loose puzzle tile and an empty matching space to the picture. State before the attempt, “You were trying to put this tile into its space. The calendar covered the puzzle.” Keep placement and fit concealed until the student chooses the repeated test. Carry this starting condition into the day 1 hook and home demonstration. |
| `life.md:53-58`, `items.csv:49` | FIRM | key | P4-5 asks students to try both keys at both doors, then tells them that Fern cannot enter music. The key explicitly requires both matches and **both denials**. One of those four results is supplied before students mark the table. This breaks `lessons.txt:37,41`. | Replace the question on the sheet and in the item stem with “Both visitors signed in. Try each key at both doors. Explain Fern's results. What did signing in establish?” Keep the four results and the identity-versus-permission explanation in the key. |
| `u01-1.md:262`, `key-practice.md:30-35`, `repair.md:21-42` | FIRM | key | The plan calls for neutral results during simultaneous repairs so later groups still have to solve their panels. The private lookup instead supplies the winning gym links, who can edit, and all three phone answers. Students moving to those panels in subsequent rounds can already have seen the answers to P6-3, P6-4 and P6-5. Covering the display afterward cannot restore an unseen attempt. This breaks `lessons.txt:37,42`. | Keep the preview observation available only after a requested test. For the other panels, display only the original time records, key symbols and phone stages during rotations. Check completed responses privately or show the solution comparison once everyone assigned that panel has committed. State this distinction in the practice key, section plan and day 6 repair directions. |
| `u01-1.md:66-68,265`, `retry-states.md:13-23` | SOFT | key | R1 allows a student to answer only missed components, but the picture lookup starts with both faults unresolved. A student assigned just the retest needs a defined starting state. Otherwise a correct retest can produce continued failure while the sample assumes success. | For a retest-only assignment, have the adult set the corresponding pictured control to its corrected position before the attempt. For a change-only assignment, supply the inspection observation. Keep the requested component unanswered and score only that component. |
| `u01-1.md:30-32`, `items.csv:3` | SOFT | content | X2's sample says nobody has checked the unknown network. The scene establishes that the student lacks confirmation. It does not establish what everyone else has done. The scoring criterion itself correctly accepts lack of confirmation. | Change the sample and answer to “I have no confirmation for the other network, so I will wait and ask an adult.” |
| `studio.md:40-44`, `key-practice.md:24` | SOFT | key | The lamp retry asks for the part to leave alone. The illustrations offer wall power and an open case, both adult-only choices under the safety directions. The key names the power cord, which is not separately pictured. | Label a lamp power cord in the picture and ask which connection an adult handles. Accept pointing to the power connection. Keep the prohibition against opening cases. |

Counts: 4 FIRM, 3 SOFT

Data fixes for the lead:

- `items.csv`, `s01-R2`: replace the scanner sentence with the three measurements above. Update `answer`, `steps` and `samples` to credit the coverage comparison. Retain the existing cart and unknown-network requirements. Raise version 4 to 5.
- `items.csv`, `s01-P4-5`: replace `stem` with the neutral question above. Retain the existing four-door-result requirement and explanation. Raise version 2 to 3.
- `items.csv`, `s01-X2`: revise the unsupported sentence in `answer` and `samples` as above. Raise version 3 to 4.
- `items.csv`, `s01-P2-8`: if adopting the lamp clarification, use “After the lamp repair, show the test. Which power connection must an adult handle?” Match the illustrated connection in `answer`, `steps` and `samples`.
- Keep all existing item IDs. No changes to the standards, goals or error letters are needed.

For the layer above: none.

For the layers below: Carry the new puzzle starting condition into day 1, the neutral Fern question into day 4, and the repair reveal and retry instructions into day 6. Additional day-specific findings follow in the days report.

Checked / not checked:

- Checked the full section and unit plans, all pieces, all six days, the applicable frame and scope lines, defaults, engine guidance, lesson and unit-plan rules, and relevant course ledger rows.
- Read the SVG drawing code and verified the actual Unicode key and lock symbols. The club and repair key shapes distinguish the intended matches.
- Checked the source records for systems against [Systems](https://www.raspberrypi.org/curriculum/archived/key-stage-2/computing-systems-and-networks-sharing-information/systems) and [Digital systems](https://www.thenational.academy/teachers/programmes/computing-primary-ks2/units/introduction-to-computer-systems/lessons/digital-systems).
- Checked network claims against [Wired and Wireless Connections](https://e115.engr.ncsu.edu/networking/network-media/), [Wireless Mesh](https://umra.hr.umich.edu/wireless-mesh-addressing-wi-fi-dead-zones-in-your-home/) and [Cybersecurity While Traveling](https://it.nc.gov/resources/online-safety-privacy/tips-guidance/cybersecurity-while-traveling). The varying times and coverage measurements are invented case data.
- Checked the access distinction against [NIST Authentication](https://csrc.nist.gov/glossary/term/authentication) and [NIST Authorization](https://csrc.nist.gov/glossary/term/authorization). Checked materials, production energy and recovery claims against [Electronics Donation and Recycling](https://www.epa.gov/recycle/electronics-donation-and-recycling).
- Checked the earlier router and profile foundations against [Connecting networks](https://www.raspberrypi.org/curriculum/archived/key-stage-2/computing-systems-and-networks-the-internet/connecting-networks) and [Heads Up](https://consumer.ftc.gov/articles/heads-up).
- The archived second lesson remains a browser check in source row 1B. Gated lesson packs and third-party credits were not verified. The anticipated misconceptions are marked from memory in the repository. No FIRM finding rests on outside information recalled from memory.
- Read the course shape output. Mechanical gates, timing, handoffs and rendered appearance were outside this reader's assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all 16 supporting pieces, the unit plan, the applicable course rules and ledger rows, and the receiving section's planned handoffs. The four teaching goals, assessment cases, practice sheets and ordinary daily returns are largely consistent. Three unresolved handoffs prevent a pass. In particular, the next section has no place for the promised connection retry, and the response plan does not cover every student who still needs a repair.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u01-1.md:266`, `handbacks.csv:18`, `u02-1.md:127,134,184` | FIRM | handoff | Day 6 promises a separate minute in day 8 Warm-up for error C, comparing confirmed wireless at 15 seconds with cable at 26. The receiving plan assigns all five minutes to E7 (2) and the remote and sign retrieval (3). Its sign favors cable, so it cannot substitute for the promised counterexample. The short version has no separate slot either. When day 8 alone folds, the retry has no destination. | Reserve a separate minute for the 15 versus 26 comparison in day 8 Warm-up on both paths. On the full path transfer one minute from Partners. On the short path transfer one minute from the paired rewrite test. When day 8 alone folds, put the comparison in a named minute on day 9 and record the exception. Preserve E7 feedback and the original retrieval. |
| `u01-1.md:265-266`, `wrongs.csv:14-20`, `handbacks.csv:17-18` | FIRM | handoff | The fresh responses can show A and B on R1, C and F on R2, D on R3 and E on R4, as well as C on R5. The plan gives everyone one minute on day 7 to correct or verify one result. Only R5-C has a named further attempt. A child who shows two different errors again has no second place for the other one. The day 7 plan at `u02-1.md:105,108` adds a branching decision exercise, which does not repair those separate systems errors. | Give each persistent error a named fresh attempt after the private return. Use separate, brief fault, connection, access and device-life tasks in the receiving section, with distinct actions for A/B and C/F. Identify which minute takes each additional miss, including on the shorter path. Route R2-C as well as R5-C to the connection comparison. Keep subsequent unrelated checks separate. |
| `u01-1.md:90,98,262`, `errors.csv:6`, `handbacks.csv:15-16` | FIRM | handoff | Field 4 promises the full five-minute waste repair on day 6, including students still needing it after the day 5 cue. The day 6 schedule guarantees that first position only for unresolved day 4 waste. A child whose first waste error appears on day 5 and who also has an earlier numbered fault can reach the phone panel in a later 45-second work round. The ledger gives E one pooled minute, with no rule ensuring the promised five for these students. | Make all students with E start on the phone panel for the first five minutes, including new day 5 misses. Let them take their other flagged panels on subsequent signals. Carry that priority into the day page and ledger notes. Have them draw the waste outcome as `s01.md:90` requires. |
| `u01-1.md:274`, `items.csv:17` | SOFT | other | The planned day 1 question asks what will happen without replay. The actual question asks what students will know. The second wording better matches the evidence the key expects, but the two copies differ. | Use the existing `s01-P1-3` stem verbatim in field 7. |
| `record.md:12-14`, `items.csv:14`, `scripts/lesson.py:3778-3781` | SOFT | other | The record directions refer to four exit columns. The generator also creates an exit column for day 6 because R5 is an exit row. The instruction to track pottery separately leaves the use of that fifth column implicit. | Name E1 through E4 as the teaching tickets, E6 as the pottery comparison and the four End columns on the second copy as the matching assigned retries. Leave unassigned cells blank. |
| `u01-1.md:292`, `d005.md:69-70`, `LESSON-DAY.md:257-260` | SOFT | other | The section describes all home meetings as 30 to 40 minutes. Day 5 explicitly provides 35 minutes of assessment and 10 of response. The shared assessment-day rule allows that 45-minute route. | State the day 5 assessment exception in field 10 so families receive one consistent expectation. |

**Counts: 3 FIRM, 3 SOFT**

**Data fixes for the lead:**

- `handbacks.csv:18` change `what` to `s01-R2 s01-R5`, retaining `from_day=6`, `to_day=8`, `where=Warm-up`, `minutes=1`, `error=C`. Add the alternate destination when day 8 alone folds.
- Add separate handback rows from day 6 for persistent R1-A, R1-B, R2-F, R3-D and R4-E. Each needs its own receiving part, minutes and fresh action agreed with the receiving plan. The existing one-minute general return remains separate.
- `handbacks.csv:4,6,9,11,14,16` retain the pooled eight-minute allocation and amend the shared note to give every E student the first five-minute phone panel. Include unresolved X4 waste as well as new E4 waste.
- `materials.csv:15` change `repair panels` `used_days` from `6` to `6 7` if the recorded Tone and page trials remain on that sheet's reverse. Name the reverse in the return note and the receiving day's materials.

**For the layer above:** none. The unit plan and scope provide for the necessary teaching, assessment and response. The receiving section plan needs the handoff changes above.

**For the layers below:** Days 1, 3 and 6 have additional missed teaching or repair instructions detailed in the days report. Carry the section-level repair and return changes into day 6 and the receiving days without counting those faults again.

**Checked / not checked:**

- Checked all section pieces, the six day blocks, unit requirements, four grade 3 retrievals, error register, material use, check and retry rows, shortened periods and folded meetings.
- Both day-shape reports found zero exceptions. The frame check returned zero failures.
- The full `lesson.py check` stopped because the read-only sandbox had no usable temporary directory. The course-only check with browser printing disabled returned zero failures across six days and 16 pieces. Printed sides and slip fit remain unverified.
- Days 7 and 8 have section plans but no written day pages in this checkout. I checked the outgoing promises against those plans.
- This was a handoff read. I did not independently audit teaching speed, blind-solve questions or verify external factual sources. The anticipated errors are identified as from memory in the unit and section plans. No finding relies on my memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:computer-science-grade-4:1.1": {"courses/computer-science-grade-4/u01-1/cart.md": "e051e5eae628824b", "courses/computer-science-grade-4/u01-1/check.md": "5788334685abeac5", "courses/computer-science-grade-4/u01-1/club.md": "a64100aa9b94a6c6", "courses/computer-science-grade-4/u01-1/family.md": "27b05fca6a0322e5", "courses/computer-science-grade-4/u01-1/fresh.md": "e75ece762400204c", "courses/computer-science-grade-4/u01-1/key-practice.md": "a543cc1de13d0e75", "courses/computer-science-grade-4/u01-1/life.md": "5679589b1ea0e85b", "courses/computer-science-grade-4/u01-1/monitor.md": "8af0aa4f86d0f791", "courses/computer-science-grade-4/u01-1/opener.md": "73dbded2618dfd8f", "courses/computer-science-grade-4/u01-1/pad.md": "a4062dd5c8a577da", "courses/computer-science-grade-4/u01-1/record.md": "1fee9bc6d3eff541", "courses/computer-science-grade-4/u01-1/repair.md": "f6f2708a0bfa0634", "courses/computer-science-grade-4/u01-1/results.md": "a67c89c25ecafc5a", "courses/computer-science-grade-4/u01-1/retry-states.md": "6c070b729f619960", "courses/computer-science-grade-4/u01-1/station.md": "7fc0354083d465e2", "courses/computer-science-grade-4/u01-1/studio.md": "aa60d9ebab363ac6", "docs/courses/computer-science-grade-4/u01-1.md": "45b46335c5ead2dc"}} -->
