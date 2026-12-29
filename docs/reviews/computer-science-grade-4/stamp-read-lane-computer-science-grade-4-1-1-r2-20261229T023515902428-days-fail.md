STATUS: FAIL
Line: days computer-science-grade-4 1-6

I read all six day files in full and in order, including their home routes, short routes, prompts, keys, supporting pieces and hand-offs. The daily exits and unit assessment use fresh cases. I found no scored answer supplied directly to the same question. One additional FIRM starts on the day pages. Day 5 collects the individual picture-trial records, but day 6 returns only the booklets. The two section-level FIRMs also affect days 4 and 6 and are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d005.md:51,87`; `d006.md:19-31,62` | FIRM | handoff | Day 5 collects both booklets and picture sheets. `results.md:15-21` holds the student's committed moves for the two fault investigations. Day 6 returns marked booklets only, and `materials.csv:14` ends the picture sheet's use on day 5. A student correcting a missed inspection or retest cannot revisit that original move record. This breaks the collected-paper return in kit lesson 11 and the original-work revision promised in `s01.md:83`. | Keep each completed Picture trials sheet with its numbered booklet. Name both in day 5 Tomorrow and day 6 materials, preparation and revision. Return both inside the closed folder, revise the relevant move beside the original, then conceal both before R1. Use the existing five-minute revision block. |
| `d001.md:37` | SOFT | lost | `s01-P1-1` reduces the unit's compelling question to finding a fault and keeping a device safe. The opening no longer explicitly asks about a device unable to reach the internet, although the opener carries that question and the day later includes the stuck message. | Ask the complete unit question from `s01.md:7` at the hook. Keep the existing predictions and safety discussion. |
| `d001.md:57`; `station.md:46` | SOFT | ladder | The paper messaging task introduces airplane mode without explaining its effect on this simulated connection. Success can depend on familiarity with the setting or guessing between the two available controls. | Before independent work, explain that airplane mode blocks this pretend device's wireless messages. Keep the decision, change and retest for the child. |
| `d002.md:56-62` | SOFT | content | The final retry says to show both cord results for comparison. The repair group skipped the second cord and may also have missed marking the original six-tile reach before joining the common task. | At the start of the common five minutes, have everyone mark the six-tile endpoint. Use the two-tile result only for children who completed that trial. |
| `d003.md:50-52` | SOFT | engine | The trios receive their placement task before the fingers check. The teacher can preserve a guided sort, but the directions do not explicitly keep the class together until every child has responded. | Run the cupboard check first or explicitly direct the three card placements one at a time as class-guided practice. Keep the technical names after sorting. |
| `d004.md:40,52` | SOFT | engine | The board question asks for the metal's destination immediately after the teacher demonstrated that same laptop's destination and pairs placed it. It checks recall of the demonstration more readily than transfer. This is guided practice, separate from the fresh monitor exit. | When moving the board check ahead of pairs, use a different discarded device and ask children to mark its destination beyond collection. Keep the monitor reserved for the exit. |
| `d006.md:62`; `items.csv:61` | SOFT | content | The no-miss revision task asks students to move the gym station and test both links. The mat supplies test results only at the door and hoop, with no rule for inferring times at an arbitrary new position. | Specify a move between the two tested positions, or let the student supply clearly invented new measurements. Have the child justify the new choice using those measurements. |
| `d006.md:108` | SOFT | handoff | The promised day 8 C retry is correctly recorded in `handbacks.csv:18`, but the receiving plan `u02-1.md:127` spends all five warm-up minutes on E7 and the existing retrieval. The day 8 page is unwritten. This is a receiving-plan issue outside the six-day read. | Preserve the separate minute in the receiving plan. Allocate two minutes to E7, three to its retrieval and one to the C comparison. Recover the added minute from optional partner comparison. Provide the same separate minute on the short route and a destination when day 8 folds alone. |

**Counts: 1 FIRM, 7 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 1 | 0 | 2 |
| 2 | 0 | 1 |
| 3 | 0 | 1 |
| 4 | 0 | 1 |
| 5 | 1 | 0 |
| 6 | 0 | 2 |
| **Total** | **1** | **7** |

The day 4 I2 failure and day 6 R2 coverage failure are counted at their origin in the section report.

**Data fixes for the lead:**

- `materials.csv:14`, `check pictures`. Change `used_days` from `5` to `5 6`. Add “Return the completed Picture trials sheet with its numbered booklet for day 6 revision. Hide both before independent retries.”
- `days.csv:7`, `supplies`. Add `check pictures`. Mirror that addition in `d006.md:19` and add `results.md` to its `leans_on` list.
- `items.csv:15`, `s01-P1-1`. For the complete hook, use “When a device stops working or cannot reach the internet, how do we find out why, and how do we keep it safe?” Keep the existing safety and retest look-fors.
- `items.csv:61`, `s01-P6-7`. Use “Move the gym station from the door to the hoop. Which link finishes first at each?” Key and meeting sample should identify cable at the door, 13 against 20 seconds, and staff wireless at the hoop, 26 against 29 seconds. Update `steps` accordingly. Advance changed item versions and their day versions.

**For the layer above:** Retain the unit's full assessment requirements. Correct the day 6 evidence mapping and R2 coverage described in the section report. The receiving section plan needs to reserve the day 8 minute already specified by `handbacks.csv:18`. Its current full route gives 2 + 3 = 5 minutes, leaving zero for the additional minute. Its four-minute short opening also has no separate allocation. The day 7 plan does provide the promised return after the kite trace.

**Checked / not checked:**

- Both `dayshape.py report` commands completed with zero exceptions. The day report checked all four teaching days. The check and respond days were inspected separately against their engine rows.
- The filtered `lesson.py check` stopped because no writable temporary directory was available. The fallback frame check returned zero failures. Direct read-only `check_day` checks returned no failures on days 1 through 6. Notes concerned the kit number and the unwritten receiving pages. Printed fit was not checked.
- All six day headers agree with their `days.csv` materials, safety, unit, kind and day fields. Every section item is referenced in its day's teaching sequence.
- Checked the complete student reading load using `lesson.words()`. The following are conservative counts before subtracting the expressly spoken piece directions, cards and sources. The full printed totals include the prompts read aloud. The remaining column excludes spoken item stems.

| Day | All current student materials and prompts | Frame and pieces after spoken item stems | Reading finding |
|---|---:|---:|---|
| 1 | 380 | 299 | Within 350 after read-aloud |
| 2 | 369 | 274 | Within 350 after read-aloud |
| 3 | 352 | 272 | Within 350 after read-aloud |
| 4 | 372 | 301 | Within 350 after read-aloud |
| 5 | 424 | 255 | Within 350 after read-aloud |
| 6 | 563 | 363 | Reading the six lending cards aloud removes a further 26 words, giving at most 337 before other spoken cues and cards |

The count uses the current day's materials. Previously marked work is acted on through the private correction cues. These figures depend on the stated oral delivery.

**Engine and timing checks**

| Day | Full meeting | Short meeting | Individual work and teacher check |
|---|---|---|---|
| 1 | 7 + 4 + 6 + 10 + 4 + 5 + 4 = 40 | 1 + 3 + 5 + 5 + 10 + 5 + 1 = 30 | Real retrieval after the hook. Boards before paired trials. Ten individual minutes split 4 + 4 + 2. |
| 2 | 6 + 6 + 6 + 12 + 5 + 5 = 40 | 5 + 5 + 5 + 10 + 5 = 30 | Router retrieval and boards before the walk. A/B repair in the first five minutes. Common work and retry follow. |
| 3 | 6 + 6 + 6 + 12 + 5 + 5 = 40 | 5 + 5 + 5 + 10 + 5 = 30 | Profile retrieval and fingers check. C/F repair with separate independent key work. Trio order noted above. |
| 4 | 6 + 6 + 6 + 12 + 4 + 6 = 40 | 4 + 5 + 5 + 10 + 6 = 30 | Chart retrieval and D repair. The board check follows paired release, counted in the section report. |
| 5 | 4 + 30 + 2 + 4 = 40 | 2 + 26 + 2 = 30 | Check exception applies. Four independent items receive 10 + 7 + 6 + 7, or 8 + 6 + 5 + 7. |
| 6 | 4 + 8 + 4 + 5 + 15 + 4 = 40 | 4 + 8 + 5 + 11 + 2 = 30 | Anonymous error, individual vote, grouped repair and revision. Fresh rounds receive 5 + 4 + 3 + 3, or 4 + 3 + 2 + 2. |

- The common three-minute check allows 30 seconds to respond, 30 × 3 = 90 seconds to scan, 30 seconds to model and repeat, and 10 × 3 = 30 seconds to recheck. Remaining misses continue on paper.
- Day 1's four-device arrangement provides 4 × 4 = 16 station minutes after roles. Each pair receives four minutes at its device, four listening, four messaging and four combining captions and replay. The solo total is 4 + 4 + 2 = 10. The one-screen demonstration provides 5 × 30 + 90 = 240 seconds.
- Day 3's simultaneous trios use 3 × 40 = 120 seconds. Day 4's pairs use 2 × 90 = 180 seconds. Day 6's repair allows 5 + 3 × 1 = 8 minutes, with simultaneous checks. Five private probes at one minute each fill the revision block while the others have named work.
- Daily marking allows 30 × 20 seconds = 10 minutes. The two heavier meetings each allow 30 × 2 = 60 minutes across two evenings. The stated close marking and spot-checking are present.
- Home totals are 35, 35, 32, 34, 45 and 35 minutes respectively. Day 5 uses the assessment exception.
- Checked device restrictions, yarn route and seated alternative, precut cards, pictured batteries and waste, pretend identities, voluntary public participation, disclosure instructions and family privacy. No safety FIRM found. No classroom or equipment trial was performed.

**Individual exit, assessment and retry checks**

| Item | Where taught | Where I looked for its answer and result |
|---|---|---|
| `s01-X1` | `d001.md:43-57` teaches a marked control, single change and repeated original test. | `station.md:25-52`, `pad.md:13-26`, student page and teacher demonstration. Pad state and outcome remain in the private lookup until a move is chosen. No supplied answer. |
| `s01-X2` | `d002.md:42-66` teaches reach, measured speed, movement and adult confirmation. | `studio.md:12-44`, `cart.md:12-14`, teacher examples and ticket. The parked cart and 36/18 comparison are fresh. |
| `s01-X3` | `d003.md:44-60` distinguishes entry, room rights and protected information. | `club.md:18-54`, student definitions, teacher examples and ticket. The guest, artist and draft restriction are new. |
| `s01-X4` | `d004.md:44-66` teaches making, use, waste, resource effects and alternatives. | `life.md:19-49`, `monitor.md:12-14`, student vocabulary and ticket. The working monitor is a new case. The answer requires consequences and a causal action. |
| `s01-E1` | `d001.md:43-61` teaches accessory and setting diagnosis, safe change, repeated tests and evidence. | `d005.md:37-47,97-108`, `check.md:13-15,34-37`, `results.md:13-21`, private lookup. Keyboard and drawing outcomes are withheld until choices. |
| `s01-E2` | `d002.md:42-66` teaches local comparisons, cable limits, movement, coverage and trust. | `check.md:17,39-42`, day 5 prompt and prior studio and cart cases. The exhibit measurements and paired recommendations are new. |
| `s01-E3` | `d003.md:44-60` teaches identity verification and the rights attached to an account. | `check.md:19-26,44-48` and day 5 prompt. The cards supply the rules to classify. They do not supply the partition or the identity-versus-editing explanation. |
| `s01-E4` | `d004.md:44-66` teaches ordered stages, benefits, environmental costs and intervention. | `check.md:28-32,50-57`, day 5 prompt and earlier laptop and camera cases. The shuffled cards supply facts, leaving order, effects, judgments and reasoning to the child. |
| `s01-R1` | `d001.md:43-57`; `d006.md:45-52` revisits safe jobs and preview retesting. | `repair.md:15-19`, `retry-states.md:13-23`, `fresh.md:28-31` and private lookup. The microphone and sideways page are fresh. |
| `s01-R2` | `d002.md:42-66`; `d006.md:45-52` revisits comparisons and trust. | `repair.md:21-32`, `fresh.md:33-36` and retry prompt. The answers are not supplied. Both jobs are fixed, leaving the movement gap counted in the section report. |
| `s01-R3` | `d003.md:44-60`; `d006.md:39-50` revisits access after entry. | `repair.md:34-36`, `fresh.md:13-20,38-42` and retry prompt. Loan privacy and the new partition require fresh application. |
| `s01-R4` | `d004.md:44-66`; `d006.md:45-50` revisits the phone's resource and waste effects. | `repair.md:38-44`, `fresh.md:22-26,44-51` and retry prompt. The printer sequence and judgments remain independent. |
| `s01-R5` | `d002.md:42-66`; `d006.md:48-54` revisits local speed and limits. | `repair.md:21-32`, `fresh.md:53-57` and half-slip prompt. The pottery times and 12-tile comparison are fresh. Wireless wins at the bench, and only cable reaches the second spot. |

- Checked the matching answer requirements and suspected discrepancies. No key was found to reject a correct answer on the supplied cases. This was a contributor content read, not a separate blind key-read pass.
- Checked source support against the links in the section report. The anticipated misconceptions remain **from memory**. The day 1 archive credit remains provisional.
- The actual day 7 and 8 files do not yet exist. Their receiving plan and handback rows were checked. No later day was treated as having passed a page read.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:computer-science-grade-4:1": {"courses/computer-science-grade-4/u01-1/d001.md": "63f89f830b945589"}, "day:computer-science-grade-4:2": {"courses/computer-science-grade-4/u01-1/d002.md": "369c8292e142b798"}, "day:computer-science-grade-4:3": {"courses/computer-science-grade-4/u01-1/d003.md": "81394fb7a1ff2ef2"}, "day:computer-science-grade-4:4": {"courses/computer-science-grade-4/u01-1/d004.md": "a1cc8359779059a4"}, "day:computer-science-grade-4:5": {"courses/computer-science-grade-4/u01-1/d005.md": "7635531e5360c22f"}, "day:computer-science-grade-4:6": {"courses/computer-science-grade-4/u01-1/d006.md": "dfef972b605eba84"}} -->
