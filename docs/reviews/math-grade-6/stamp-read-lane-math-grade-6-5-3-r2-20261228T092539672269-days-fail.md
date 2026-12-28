STATUS: FAIL  
Line: days math-grade-6 88-92

I read `d088.md` through `d092.md` in order, including teacher, student and home instructions, all 47 associated item rows, their wrong answers, the referenced pieces and the surrounding hand-offs. All six exit items have identifiable prior teaching and fresh numerical cases. The main faults concern the day 88 check of every student's response and two day 91 instructions that cannot be followed as written. The day 92 practice allocation is counted once in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d088.md:47–49` | FIRM | engine | `ENGINES.md:34` and `LESSON-DAY.md:180` require every student to show each Together answer and the teacher to check before going on. The page gives P88-3 and P88-4 together, then expressly says to scan **only** the remaining area. A student can write that 30 counts individual area units and still show 120. The teacher never checks the first answer. The current allocation already uses 45 + 90 + 30 + 90 + 45 = 300 seconds. A further 30 × 3-second check cannot simply be added. | Move P88-3 into the final two minutes of Teach, after establishing the fixed side. Give 20 seconds to answer with a large word, 90 seconds to scan thirty responses and 10 seconds to confirm groups of 15. Keep P88-4 and its existing two scans in Together. Update the student-page position and section day block consistently. |
| `d091.md:28,52–54` | FIRM | one-adult | The teacher is directed to display one prompt at a time. During the first five-minute meeting, a student needing only the second meeting must rebuild P91-3, while students needing neither meeting must test P91-7. Both need their different prompts for the same five minutes. The header provides only a displayed student page. The teacher is already running the E group. Sequential display would require 5 + 5 minutes of first-round work in five minutes. This also conflicts with the one-screen direction in `u05-3.md:209`. | Give every student working independently in the first round P91-7. In the second round give every student working independently P91-3. A student attending only the second meeting therefore skips P91-3. Update `u05-3.md:160` and the student directions to match. Keep the two repair rounds and the final seven- and three-minute cases intact. |
| `items.csv:913` (`s05-P91-6`), `d091.md:60,121` | FIRM | content | `u05-3.md:38` explicitly reserves all-digit explanations for the exit. P91-6 asks students to explain both placeholders and name the places of the other digits in 0.504. That covers every digit. The key requires all four. The section's day block at line 161 asks partners to compare the two zeros. The exit itself remains fresh. | Keep the zero comparison and preserve the additional place-naming demand on a separate number. Use the revised stem and key below. Keep E91 unchanged. |
| `d089.md:57–59,88` | SOFT | timing | The short path says “After eight independent minutes.” The student attending the repair has completed only three minutes of the ordinary independent sequence after the first eight elapsed minutes. Waiting for eight independent minutes would make this route 5 + 10 + 8 + 5 + 8 + 2 + 2 + 5 + 5 = 50 minutes. The intended route fits when the first eight include the meeting. | Write “After the first eight minutes of On your own, including the repair round, give two minutes each for verification and exchange, then five for the individual comparison.” |
| `items.csv:898–899` (`s05-P89-5`, `s05-P89-6`) | SOFT | other | Both rows are tagged `6.NS.B.3`, part `c`. `parts.csv:32–33` assigns `c` to multiplication and `d` to division. The problems restore a division exchange or subtraction, with multiplication serving as verification. | Change `part` to `d` in both rows. Preserve the multiplication checks, prompts and numerical keys. |
| `d090.md:46–48` | SOFT | engine | P90-3 asks for the amount left and the next digit. The teacher checks only the digit. This is one combined item with an observable response and a corrective move, so I2 is present, but an incorrect remainder can escape detection. | Have students show one large paired entry, `1,001 / 0`. Scan the two linked entries together and cue the subtraction if the first entry is wrong. |
| `d091.md:93`, `items.csv:809` | SOFT | key | The teacher's sorting rule asks for correct division and every place interpreted. The item row explicitly says to follow the student's own digits after a slip. The teacher page does not distinguish an arithmetic slip from a lost unit when forming the H group. | Add “Credit correctly interpreted places after a calculation slip. Send a student to the H repair only when the unit is lost.” |
| `d092.md:81`, `d095.md:85–93` | SOFT | handoff | Day 92 gives the parent a precise instruction to reopen E92 in the first minute of day 95. The classroom receiver does so at `d095.md:38`. The home receiver names only the two assessment papers and comments. This omission originates in the receiving page outside the five days being judged. | On day 95's home page include the held E92 slip in Swap. Divide Return and repair into one minute on E92, two on the measurement plan and two on the short assessment. Keep the five-minute total. |

**Counts: 3 FIRM, 5 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 88 | 1 | 0 |
| 89 | 0 | 2 |
| 90 | 0 | 1 |
| 91 | 2 | 1 |
| 92 | 0 | 1 |
| **Total** | **3** | **5** |

The day 92 SOFT identifies a receiving-page omission for the next section. The section's FIRM and individual-work share finding are excluded from these counts to avoid duplication.

**Data fixes for the lead:**

- `items.csv`, `s05-P89-5` and `s05-P89-6`: change `part` from `c` to `d`.
- `items.csv`, `s05-P91-6`: `days.csv:92` gives the goal “Track the place value of each quotient digit when sharing a decimal amount among whole-number groups.” `u05-3.md:38` says “Avoid measurement stories and all-digit explanations in practice.” Line 161 requires comparison of the two zeros. Preserve both place-value demands by using separate numbers.
  - `stem` = “(a) Compare the two zeros in your completed quotient for 6.552 ÷ 13. What does each hold open? (b) In 8.613, what places do the 6 and 3 occupy?”
  - `answer` = “The first zero records no ones and the second records no hundredths. In 8.613, the 6 counts tenths and the 3 counts thousandths.”
  - `steps` = “Needed for has it: Identify the empty ones and hundredths places in the quotient and identify the tenths and thousandths places in 8.613.”
  - `samples` = the revised answer followed by ` | Both zeros can be removed.`
  - Raise `version` from `2` to `3`. Keep the item ID, standard, part, skill and existing wrong-answer row. The proposed number was absent from the unit pages and searched ledger rows.

**For the layer above:** The section must correct the day 92 repair allocation and coordinate the revised day 91 assignment order. The unit's conflicting home-minute requirement is recorded in the section report.

**Checked / not checked:**

- **Mechanical checks.** Both verbose day-shape reports passed. The full filtered `lesson.py check` stopped because no writable temporary directory was available. `frame.py check math-grade-6` passed. Direct read-only calls to `check_day`, `new_day_gates`, `check_piece` and `new_piece_gates` returned zero failures. Days 88 and 90 had informational notes about 21, which is the kit version.
- **I1 and I4.** All five days provide ordinary retrieval, a repair alternative, an individual exit and a named response. E87 reaches day 88. E88 through E91 reach the next teaching day. E92 is filed on day 93, withheld through day 94 and returned on day 95. The classroom routes agree with `handbacks.csv:99–105`.
- **I2.** All five days specify `Show: boards` and teacher actions for widespread and smaller misses. The day 88 exception is recorded above.
- **I3 and one adult.** The scheduled solo blocks are 20, 17, 20, 20 and 20 minutes. The normal day 89 allocation is 5 + 3 + 3 + 3 + 3 = 17. The other ordinary allocations are 5 + 5 + 7 + 3 = 20, except day 92's four five-minute rounds. The individual-work qualification for students attending meetings is in the section report.
- **Timing.** Ordinary days total 5 + 10 + 5 + 20 + 5 + 5 = 50. Day 89 totals 5 + 10 + 8 + 17 + 5 + 5 = 50. Ordinary short paths remove five partner minutes. Day 89's intended short path is 5 + 10 + 8 + (5 + 3 + 2 + 2 + 5) + 5 = 45. The ordinary opening uses 60 + 60 + 30 × 5 + 30 = 300 seconds. A repair opening uses 60 + 240 = 300. Ordinary Together uses 45 + 90 + 30 + 90 + 45 = 300 seconds. Day 89 uses 195 + 60 + 90 + 30 + 90 + 15 = 480 seconds. Fifteen pairs work concurrently for 1 + 1 + 1 + 1 + 1 = 5 minutes. Each exit allows 270 seconds before collection, with the teacher's 30 × 3 = 90 seconds of observation concurrent with writing.
- **Preparation and marking.** Listed preparation totals eight minutes per day. Thirty slips at twenty seconds take ten minutes. Day 89's thirty slips at thirty seconds take fifteen. Supplies, private folders, prepositioned returns, drawing materials and room copies were checked. No practical safety issue or personal disclosure requirement was found.
- **Reading load.** Using `lesson.words()` on expanded student prompts, relevant sheets, current and returned exit stems and the complete supports paragraph gave conservative counts of 255, 250, 253, 239 and 191 words. Each is below 400. Teacher prose counts were 743, 746, 724, 734 and 727, below 750. Home blocks were 118, 151, 115, 123 and 142 words, each totaling 40 minutes.
- **Exit teaching and answer exposure.** I checked each exit against teacher speech, worked examples, expanded student rows, held pieces and earlier unit examples. The following table records the teaching and exposure checks individually.

| Exit item | Where its demand is taught | Where I looked for its answer | Result |
|---|---|---|---|
| `s05-X88` | `d088.md:41–55` teaches partial quotients, a fixed side, areas removed and multiplication checks. | The 672 and 570 demonstrations, the 1,176 practice, both 851 rectangles and P88-1 through P88-10. | The 936 ÷ 18 partition is fresh. No supplied 52 or completed cuts for that case. |
| `s05-X89` | `d088.md:43` connects widths to removed amounts. `d089.md:41–47,57–59` teaches quotient places, zero, subtraction and exchange. | The 5,635 and 6,306 models, the covered 3,105 record, the 9,648 practice and the place chart. | The 7,416 ÷ 24 record and its 309 explanation are fresh. |
| `s05-X90a` | `d089.md:41–45` teaches the algorithm and placeholder. `d090.md:46–54` extends it to five-digit dividends and three-digit divisors. | The 43,901, 36,927, 48,616 and 15,477 records and their revealed checks. | No supplied solution to 28,014 ÷ 138. |
| `s05-X90b` | `d089.md:47,51` teaches fractional and decimal continuation. `d090.md:40–42,54,60` distinguishes loose objects from equal shares. | The counters and clay examples, 189 ÷ 8, the remainder-of-two comparison and the student page. | The ribbon case and exact share of 219 5/18 centimeters are fresh. |
| `s05-X91` | `d089.md:51–59` introduces decimal sharing. `d091.md:40–54` models and practices decimal quotient places and product checks. | The 4.68 comparison, 32.76 record, proposed quotients, 0.504 explanation and P91-6. | No copyable 58.32 ÷ 24 answer. The practice-shape contradiction is separate from answer exposure. |
| `s05-X92` | `d092.md:40–54,60` teaches common scaling, preservation of the missing factor, transformed long division and verification. | The 7.2 and 4.536 examples, all four covered rewrite rows, the place chart and 963 ÷ 90 comparison. | Neither the rewrite of 5.796 ÷ 0.28 nor its quotient of 20.7 is supplied. |

- **Limits.** I inspected source markup and the in-memory exit structure. Physical print fit, actual classroom pace and student performance remain unverified. This was a contributor page read, with targeted mathematical checks where warranted. It does not establish a blind key pass. The error predictions are identified as memory-based in the plan.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-6:88": {"courses/math-grade-6/u05-3/d088.md": "ca594755d3e6310c"}, "day:math-grade-6:89": {"courses/math-grade-6/u05-3/d089.md": "a0a895c34e375245"}, "day:math-grade-6:90": {"courses/math-grade-6/u05-3/d090.md": "2e34c36faaedcd94"}, "day:math-grade-6:91": {"courses/math-grade-6/u05-3/d091.md": "e944686df561ac70"}, "day:math-grade-6:92": {"courses/math-grade-6/u05-3/d092.md": "721fe88eaad6a007"}} -->
