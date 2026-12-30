STATUS: FAIL
Line: days math-grade-6 127-130

## Reader: clock (its own verdict: fail)

I read all four teacher and student pages in order, including their home versions, shorter routes, preparation, assessment handling and Tomorrow instructions. I walked the actions against one teacher and 30 students. Day 130 has an additional blocking fault in its shortened schedule. Days 127 to 129 remain affected by the section-level findings above, which are not counted a second time here.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/math-grade-6/u07-3/d130.md:34,38,44,65` | FIRM | timing | The shortened route keeps five minutes of mixed practice and all 40 independent minutes, then collects at the final signal. The full route explicitly takes one minute to collect the packets and any numbered extra paper. The short route therefore needs 300 + 2,400 + 60 = 2,760 seconds, or 46 minutes. It also cuts the wrong part under `scope-and-sequence.md:143`, which omits unrelated practice on a shortened assessment day and retains the 45-minute assessment core. | For a 45-minute class omit the mixed-practice opening. Start with the prepared, cleared desks. Retain the 40-minute packet and five-minute Share, including the final collection minute. If anyone is unfinished, collect immediately, keep the key hidden and use the remaining time for the named quiet-reading alternative. Keep Share as the emergency cut when a full class runs late, with collection still reserved. |
| `courses/math-grade-6/u07-3/d127.md:28`; `d128.md:28`; `d129.md:29` | SOFT | timing | The three preparation minutes allow 180 ÷ 30 = 6 seconds per desk for matching and filing the returned slip, setting out practice, placing a covered numbered exit, arranging scrap and supplying a pencil. This is possible with materials already numbered, folded and in seat order. There is little room to prepare covers or locate missing folders. | State that slips are sorted into seat order during marking, covers are reused and pencils stay at desks. Alternatively increase `prep_min` to 10 and reserve five minutes for placement after copying. |
| `courses/math-grade-6/u07-3/d128.md:48-50` | SOFT | timing | The two-minute written attempt leaves 180 seconds. A scan of 30 large marks consumes 90 seconds, and ten corrections consume 30 more. Only 60 seconds remain to enlarge the interval, label hundredths, prompt students and let them revise. Reading a different decimal on every board makes this particularly tight. | Prepare the enlarged interval before class and keep it covered. Give 90 seconds for the attempt, 90 for the first scan, 60 for feedback and revision, and 60 for corrections and transition. Tell students to mark both bounds while the teacher scans. |
| `courses/math-grade-6/u07-3/d130.md:28,44,50`; `data/plans/math-grade-6/materials.csv:266` | SOFT | one-adult | Without projection, the page directs the teacher to use the covered paper key. The materials row supplies one room copy. Passing that copy around would give each student only 180 ÷ 30 = 6 seconds to compare seven items. A sufficiently large displayed copy could work, but the paper route does not specify how everyone sees it. | State that the teacher reads the seven short answers aloud from the covered key while students compare privately, or prepares a covered board-size key. Keep the three-minute comparison and one-minute collection. |
| `courses/math-grade-6/u07-3/d130.md:17-18,28,73`; `data/plans/math-grade-6/materials.csv:303-304` | SOFT | timing | Both opening sheets are made on day 130 and issued per student. The six-minute copying instruction names only 30 packets and the teacher key. The later marking instruction requires two individual cues and private filing. The two response masters exist, but preparing the 60 response faces has no explicit place in the copying sequence. | Print Opening 131 and Opening 132 on opposite sides of one additional sheet per student during preparation. State the quantity, change `new_print` to 2, and mark the two routes during the revised marking allowance. Keep the sheet private until day 131. |

Counts: 1 FIRM, 4 SOFT.

- Day 127: 0 FIRM, 1 SOFT.
- Day 128: 0 FIRM, 1 SOFT, plus the repeated preparation finding counted on day 127.
- Day 129: 0 FIRM, 0 SOFT, plus the repeated preparation finding counted on day 127.
- Day 130: 1 FIRM, 2 SOFT.

Data fixes for the lead: Retain day 130's full-period `check_min` and `by_hand` cells. Its `source-map.csv:170` already specifies the correct shortened route. For the proposed combined feedback sheet, change `materials.csv:303` note to “Front of the two-sided response sheet. Mark privately and file with the diagnostic.” Change row 304 note to “Reverse of the two-sided response sheet. Reopen privately on day 132.” Update row 266's note to include the paper-key read-aloud alternative.

For the layer above: The day 130 marking allocation needs the unit-plan change specified in the section report. No other change above the section is needed.

Checked / not checked:

- Walked the 50-minute and 45-minute paths for all four days, including returns, correction branches, first and subsequent retries, changes of paper, partner turns, clearing work and collection.
- Checked days 127 to 129 at home at 5 + 10 + 15 + 5 = 35 minutes each. Checked day 130 at home at 5 + 40 + 5 = 50 minutes.
- Checked that the seven assessment windows total 5 + 6 + 4 + 4 + 4 + 5 + 12 = 40 minutes. The work can run concurrently. No additional assessment item or exit consumes those minutes.
- Checked the earlier starred-retry instructions in section 7.2's opener against the available demonstration time. Their two minutes replace repeated modeling and leave the newer five-minute repair intact.
- Checked the existing practice, retry, exit and feedback masters, the covered key and the component record. Generated tickets and keys were traced to their source rows. Rendered pages and classroom performance were not tested.
- Mechanical checks, blind solving and general promise tracing were left to the assigned readers. No safety fault found.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read days 127 through 130 in order, independently solved all 41 item rows, and checked the additional spoken and home questions against their teaching, available materials and keys. Three further hard faults remain. A partner prompt permits an answer just confirmed, a ratio question permits copying its given ratio, and M7 supplies both separately scored variable definitions. The numerical exit answers and the remaining mid-unit calculations are correct.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d127.md:54,62,153, items.csv:1453 | FIRM | key | P127-10 allows students to cover **any** comparison sign and give a distinguishing trial. A student can select the first game and repeat the teacher’s explicit confirmation that 13 qualifies. On the correction path the teacher also tested 14 and 15 for that game at line 48. The key accepts equivalent trials. This is an answer to the permitted question already supplied, under `AGENTS.md:114-116`. | Ask “Cover the sign in your rule for the game with a 26-point limit. Choose a score you have not tested. Explain how its result tells you which side qualifies.” Keep 27 as a teacher-only example and accept any valid fresh trial with the direction justified. |
| d127.md:94, items.csv:1327 | SOFT | key | The sorting directions use “not yet for missing reasoning,” although X127 asks for a definition, inequality and graph. Its item key requires no separate written justification. The generic wording could lead a teacher to discount a complete representation. | Say that a correct definition with units, inequality and graph supply the required evidence. Reserve a missing-reason classification for questions that request a reason. |
| d128.md:79-80 | SOFT | content | The home sequence tests the equation `n + 5 = 11`, then draws a gap and asks how to find “another solution.” It never explicitly supplies the comparison `x > 2` that makes both endpoints solutions in the classroom demonstration. The only named equation has exactly one solution. | After the equation, say “Now try 6 and 7 in x > 2. Both work. Draw the gap between them.” Ask how another solution of that inequality could be found. |
| d128.md:117, items.csv:1454 | SOFT | key | P128-1 asks for “the unit rate” without naming the requested direction. The context strongly suggests tags per sheet, but day 26 explicitly taught that reversing the units gives another meaningful unit rate. | Ask “How many tags are on each sheet?” Keep 23 tags per sheet as the answer. |
| d129.md:35-37,118, items.csv:1464 | FIRM | key | P129-1 gives the ratio 11 to 19 and asks for the ratio for five batches. Five batches have exactly the same ratio. A student can copy `11 to 19` and give a mathematically correct answer without scaling. The key’s equivalent-work provision accepts that result. Insisting on 55 to 95 alone would reject a correct ratio. This breaks `lessons.txt:43,62`. | Ask “One batch uses 11 measures of lime and 19 measures of water. How many measures of each are needed for five batches?” Require 55 measures of lime and 95 measures of water. |
| d129.md:95, items.csv:1329 | SOFT | key | X129 requests the upper inequality, three decisions and the graph. The sorting directions again mention missing reasoning without identifying whether additional prose is expected. The item key does not require it. | State that the three decisions and the graph showing the contextual restriction supply the evidence. Do not require an additional written explanation. |
| d130.md:122-132, items.csv:1344, key-130.md:22 | FIRM | key | M7 prints “Temperature t” with degrees Celsius and “Elevation h” with meters, then asks students to define both variables with units. Both complete associations are available to copy. `u07-1/record.md:24` awards two separate definition marks, and `s07.md:110` includes those definitions in the look-fors. This violates `AGENTS.md:114-116` and the section’s direction at `u07-3.md:21` to print no definitions. | Present the conditions through contextual readings. “A freezer must stay warmer than −1.75°C. A platform must be below 3.5 meters relative to sea level. Use t for the first situation and h for the second. Define each variable with units.” Retain the inequalities, graphs, trials and infinitude question. Change the workspace headings to “Freezer” and “Platform” so students supply the measured quantities themselves. |

Counts: 3 FIRM, 4 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 127 | 1 | 1 |
| 128 | 0 | 2 |
| 129 | 1 | 1 |
| 130 | 1 | 0 |

Data fixes for the lead:

- `items.csv:1453`, `s07-P127-10`. Use the restricted second-game prompt above. Require a fresh trial, its result and the resulting direction in `steps`. Retain alternative correct trials.
- `items.csv:1454`, `s07-P128-1`. Specify tags per sheet in the stem. Existing computation and answer stand.
- `items.csv:1464`, `s07-P129-1`. Replace the stem with the two-quantity question above. Keep `compute=11*5|19*5` and `value=55|95`. Give both quantities and their units in `answer`, `steps` and `samples`. Update `wrongs.csv:1473` to 55 measures of lime and 19 of water. Update `ledger.csv:1428` to name the two per-batch quantities.
- `items.csv:1344`, `s07-M7`. Use the freezer and platform wording above. Retain both definition marks and all existing mathematical components. Update the case description in `ledger.csv:1479` to match.
- Preserve item IDs and raise changed item and day versions. The section report lists the independent-case changes separately.

For the layer above: none. The proposed wording preserves the unit’s quantities, standards and scored components.

Checked / not checked:

- **Day 127.** Solved P127-1 through P127-10 and X127, including both repair choices and the home question. Traced ratio scaling to `d023.md:39`, subtraction to `d083.md:40-42`, signed distance to `d125.md:40-42` and `d126.md:41-43`, and the exit to `d127.md:42-48,56-58`. The exit insert has correct quarter-unit spacing and leaves the boundary and ray unmarked.
- **Day 128.** Solved P128-1 through P128-10 and X128, including both repair choices and the home question. Traced unit rates to `d026.md:40-42`, multiplication to `d087.md:40-42`, substitution to `d097.md:41-45` and rational insertions to `d128.md:42-48,56-62`. Checked the incomplete display and both sides of the exit. Only −1.25 passes the three trials. The earlier fraction conversion in P123-17 does not supply the new inequality decisions.
- **Day 129.** Solved P129-1 through P129-9 and X129, including both repair choices and the home question. Traced scaling to `d021.md:40-42`, division to `d092.md:40-42`, and inclusive boundaries and contextual restrictions to `d129.md:43-49,57-63`. The corridor permits every length from 0 through 7.5 meters, including both ends. Only 7.5 qualifies among the three printed trials.
- **Day 130.** Solved both warm-ups and all seven packet items. M1 traces to `d120.md:45,49`, M2 to `d121.md:41-45`, M3 to `d122.md:40-42` and `d123.md:41-45`, M4 to `d124.md:61`, M5 to `d125.md:40-42`, M6 to `d126.md:41-43` and M7 to `d127.md:42-58` and `d128.md:42-62`. Checked both packet sides, headings, companion key, component record and the home version. The key is withheld until completion.
- Verified source `120B` against [NIST, SI Units: Temperature](https://www.nist.gov/pml/owm/si-units-temperature). The water-freezing reference used in M1 is supported. The remaining numerical situations are invented practice cases or mathematical deductions. No factual finding rests on memory.
- Mechanical checks, timing, handoffs and visual styling were outside this reader’s assigned scope. No safety fault surfaced in the questions.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 127 through 130 in order, including their teacher, student, home and alternative-room instructions, and traced their questions, materials and handoffs. The three exit stems match the item ledger, and all seven printed mid-unit key answers match their assessment rows. The daily pages lose promised supports, home materials and feedback instructions. The findings below count only faults originating at the day layer. The incoming starred retries, missing worked contrasts, subsequent retry routes and day 130 calendar fault are counted in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d127.md:94`, `d128.md:34,94`, `d129.md:35`, `handbacks.csv:143-144` | FIRM | handoff | The E127 and E128 returns occur during Warm-up, but their only handback rows allocate five minutes in On your own. The notes mention opening folders without assigning return minutes. `lessons.txt:9,21` requires the handing-back minute and the separate repair to agree across the pages and ledger. The incoming E126 return has that allocation in `handbacks.csv:167`. | For E127 and E128 reserve the first mixed minute on both sending and receiving pages. Give 15 seconds to open and point to the endpoint or circle the tested value, then 45 seconds for the first calculation. Add the corresponding Warm-up rows. Retain the five-minute On your own rows. State the already recorded E126 split on day 127 as well. |
| `d127.md:74-82`, `d128.md:74-82` | FIRM | lost | Both home exits require a reverse side. The home directions never tell the adult to prepare **Exit ticket 127** or **Exit ticket 128**. The generated home print list names the student page and an exit ticket, and the ticket generator prints the prompt separately from these inserts (`lesson.py:2574-2577,2723-2728`). A family following that list lacks the supplied quarter scale or trial table. | In each home Swap line, name the matching insert and say to print or copy it onto the reverse before giving the ticket. Specify the day 127 quarter steps from -2 to 1 with whole labels only and the day 128 three-row trial table. Keep the prepared ticket concealed until the exit. |
| `d127.md:81-82`, `d128.md:78-82`, `d129.md:79-83` | FIRM | handoff | The home sequence promises a marked retry and yesterday’s cue, but the preceding home exits merely say to save the slip. No home instruction selects F/G or F/H, and the home blocks omit the retry item references. The home generator supplies answers only for named items (`lesson.py:2556-2562`). The adult cannot follow the printed home sequence to assign and check the promised correction. | Name the applicable retry IDs in each home block. After each exit tell the adult how to identify the first miss and mark one route for the receiving day. Use P127-4/5 for D/E, P128-5/6 for F/G and P129-4/5 for F/H. Hold E129 through day 130 and name the day 131 R/S return. Include the matching checks without assigning a home score. |
| `d127.md:42-50,80` | FIRM | lost | `u07-3.md:205` schedules “Which test tells you whether to fill the circle?” on day 127. It appears only in the home version. The classroom teacher demonstrates equality but never asks the planned question. | Ask it during Teach before deciding the endpoint. Elicit substitution of the boundary value, then test it and mark the circle. Give the question an item row and reference it in its classroom location. |
| `d127.md:88-90`, `d128.md:88-90`, `d129.md:89-91` | FIRM | lost | The promised sentence frame in `u07-3.md:218`, “At ___ the statement is ___ because ___,” appears on none of the teaching days or their student pages. The access offers do not supply that language support. | Include the exact frame under Words and supports and beneath a relevant practice question on each teaching day. Use it for the strict boundary, substitution and inclusive boundary respectively. Keep it away during independent assessment. |
| `d127.md:86`, `d128.md:86`, `d129.md:87` | FIRM | lost | `u07-3.md:218` promises an extension finding two strict conditions with a shared solution and explaining why it satisfies each. Every longer version instead repeats a placement verification. No day carries the promised task or minutes, as required by `lessons.txt:12`. | Put the extension in the longer version of day 128 with five additional minutes. Have students construct two strict conditions, identify a shared rational solution and verify it by substitution into both. Supply a keyed practice row and an example of acceptable work. |
| `d130.md:13,17-18,28,73-75` | FIRM | handoff | `materials.csv:303-304` makes **Opening 131** and **Opening 132** on day 130, one per student. The print directions provide one packet and say to keep the opening sheets, while preparation copies only packets and prepares the key. No instruction produces the 30 copies of each opening sheet that the two subsequent responses require. | Print the two opening masters back-to-back as one additional sheet per student, kept separate from the assessment. Specify 30 copies, mark the assigned route on each side during feedback preparation, file them privately and update `new_print` and preparation instructions in both the day and section plan. |
| `d129.md:12,95` | SOFT | other | The marking explanation promises to check “both representations and the reason.” E129 requests an inequality, decisions and a graph. `items.csv:1329` requires no separate written reason. The generic wording could lead a teacher to seek extra evidence. | Describe the marking as checking the inequality, three decisions and both graph endpoints. Accept the requested mathematical evidence without demanding an extra sentence. |

Counts: 7 FIRM, 1 SOFT

| Day | FIRM affecting the day | SOFT affecting the day |
|---|---:|---:|
| 127 | 6 | 0 |
| 128 | 5 | 0 |
| 129 | 4 | 1 |
| 130 | 1 | 0 |

Repeated findings are counted once in the overall total. The per-day figures show every affected day.

Data fixes for the lead:

- Add `handbacks.csv` rows `127,128,s07-X127,Warm-up,1` and `128,129,s07-X128,Warm-up,1`, with blank error cells and notes specifying the 15-second folder action and 45-second calculation. Keep rows 143 and 144 for the separate five-minute repair.
- Add a day 127 practice row for the planned boundary-test question, with testing equality as the expected response. Add a day 128 extension row for the shared-solution construction, accepting any pair of strict conditions with a correctly verified common rational solution. Give each its corresponding wrong-answer row.
- Retain `materials.csv:303-304` as made on day 130 if the opening sheets are prepared as directed above. No changes to the existing exit or assessment stems are needed.

For the layer above: none beyond the section findings already reported.

Checked / not checked:

- Checked all 41 practice, exit and mid-unit assessment rows for days 127 to 130 against their page references. Checked the three exit inserts or blank-paper paths, the seven short-key answers, the component record, the relevant error letters and all named first returns.
- Confirmed the E126 handback, E127 and E128 first repairs, E129 hold through day 130, day 131’s separate E129 repair, and the two planned five-minute mid-unit response openings. The actual receiving pages for days 131 and 132 are unwritten.
- Confirmed the ordinary timed parts, role words, Show lines, first-drop choices and home exit references against the plans. The day 130 shorter-calendar contradiction is counted at section level.
- Both requested shape reports and the frame check passed. The full filtered lesson check remained unfinished. Direct checks found no FAIL lines in these files. The notes about unwritten receiving pages and the number 21 were informational.
- Timing feasibility and independent question solving were outside this reader’s assigned portion. No outside factual claims or memory-derived curriculum judgments were used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-6:127": {"courses/math-grade-6/u07-3/d127.md": "4bce3bb3c5ae2336"}, "day:math-grade-6:128": {"courses/math-grade-6/u07-3/d128.md": "724db9e9938c53c6"}, "day:math-grade-6:129": {"courses/math-grade-6/u07-3/d129.md": "21752822e834d8ee"}, "day:math-grade-6:130": {"courses/math-grade-6/u07-3/d130.md": "d3cb8fabf7cfc0cc"}} -->
