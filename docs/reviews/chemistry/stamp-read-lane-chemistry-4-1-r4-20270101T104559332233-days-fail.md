STATUS: FAIL
Line: days chemistry 42-44

## Reader: clock (its own verdict: pass)

I read days 42, 43 and 44 in full and walked their classroom and home schedules against the named pieces and data rows. I found no additional day-originating FIRM fault. Day 44 still requires both corrections recorded in the section report before the section is ready for final reading. Under the instruction to count a repeated fault once where it starts, those faults are excluded from the day counts.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/chemistry/u04-1/d042.md:26,60` | SOFT | timing | The teacher covers slips during the two-minute batch preparation, then folds and covers them individually during copying. The second interval provides 120 ÷ 30 = four seconds per student, including moving between desks. The advance covering appears to duplicate part of that job. | Stack-cut the slips in advance and distinguish the single cover over the stack from the individual covers already at clean desks. Fold the slips in advance and use the copying interval only to place them under those covers. Count the advance folding in preparation. |
| `courses/chemistry/u04-1/d043.md:15,49,108` | SOFT | one-adult | Three board inspections take 3 × 30 × 3 = 270 seconds. After the final 60 seconds of comparisons and retry directions, 150 seconds remain for drawing, calculating, feedback and any common-outline repair. It can fit, but the page asks students to show answers and continue tracing on one page without distinguishing the surface held up from the working page. | Use the listed separate sheet for each large signed change and the notebook for tracing. Give 45 seconds to draw boundaries, 20, 20 and 30 seconds to calculate the respective changes, five seconds after each of the first two scans for feedback and 25 seconds after the third for correction. Keep the three 90-second inspections and the final minute. |
| `courses/chemistry/u04-1/d044.md:24,42,60` | SOFT | timing | The teacher reserves notebook space before class but students must copy working frames onto folded notebook paper. The three 25-second reveal intervals already include reading directions, drawing counters and marking. Folding and locating the working spaces are not explicitly assigned. | Have students fold the notebook sheet and mark three blank working spaces during the opening review, before the frames are revealed. Keep the two saved prompts on the reverse as specified in the section correction. |

Counts: 0 FIRM, 3 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 42 | 0 | 1 |
| 43 | 0 | 1 |
| 44 | 0 | 1 |

Data fixes for the lead: none beyond the two practice rows in the section report.

For the layer above: The section report identifies the day 44 guided-check overrun and independent-work gap, with the exact changes required. No additional change to the unit plan, frame or scope and sequence is needed.

Checked / not checked:

- **Day 42.** Live full schedule totals 8 + 5 + 14 + 10 + 5 + 8 = 50 minutes. Live short totals 8 + 5 + 13 + 10 + 1 + 8 = 45. Paper full totals 8 + 5 + 12 + 10 + 5 + 10 = 50. Paper short totals 8 + 5 + 11 + 10 + 1 + 10 = 45. The short versions retain the closing transition. Checked the private strip return, six-table setup, station materials, cleanup rotations, clean-desk distribution and individual visits.
- **Day 43.** Full schedule totals 5 + 9 + 8 + 13 + 5 + 10 = 50 minutes. Short totals 5 + 8.5 + 8 + 13 + 0.5 + 10 = 45. Both retain the ten-minute guided repair and the 30-second mark plus 90-second retry inspection. Students with a retry retain ten revision minutes and one comparison minute.
- **Day 44.** The printed headings total 50 and 45 minutes. The short path retains 13.5 independent minutes after closing. The actual guided block and duration of the assigned independent work fail as recorded in the section report.
- **Other paths.** Home totals are 34, 38 and 38 minutes. Checked the eight-minute individual exits, collection arrangements, private returns, the 30 × 20-second marking allowances and the named eight-minute supervised absence provision. The latter depends on an available supervised study period.
- Checked the physical masters for the procedure, supplied records, coefficient frames, response strips and retained paper counters, along with the relevant materials and handback rows. No classroom trial, print build or mechanical gate was performed. Question quality and handoff completeness belong to the other readers.
- Timing judgments use the supplied inspection rates and explicitly estimated handling or student-work times. No prior review or memory-derived finding was used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read days 42, 43 and 44 in order and independently worked all 23 practice items and three exit items, including the repair alternatives, saved prompts, oral questions and home versions. I compared the results with the stored answers, required steps and wrong-answer rows. Day 42 has two practice keys that narrow the acceptable answers beyond their prompts. Day 43 has a retry whose stem supplies its complete scoring condition. Day 44's questions and keys pass this read. The day 43 modeling fault already counted in the section report is not counted again.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `data/plans/chemistry/items.csv:395`, `courses/chemistry/u04-1/d042.md:46` | FIRM | key | `s04-P42-2` asks whether gas ceases to exist and requests its path. The required step says the particles must enter the room and remain there. A correct sketch showing particles crossing the bag boundary, moving through room air and continuing out through ventilation fails that literal requirement. Unit plan `s04.md:49` requires conserved atoms crossing the boundary. It does not require continued confinement in the room. | Require a path across the bag boundary with the particles still accounted for outside it. Accept continuation into another surrounding region. Keep a room-air drawing as one example. |
| `data/plans/chemistry/items.csv:397`, `courses/chemistry/u04-1/d042.md:60,114` | FIRM | key | `s04-P42-4` asks for “one open question.” Its `Needed for has it` text specifies “How many particles escaped?” without identifying that as an example or accepting another unresolved question. A student who correctly compares both changes and asks which gas formed has answered the prompt but lacks the named requirement. This breaks `lessons.txt` rules 41 and 57. | Require any relevant question the observations leave unresolved. Move the escaped-particle question into the example answer. Preserve the comparison, sketch and allowance for unresolved or failed readings. |
| `data/plans/chemistry/items.csv:404`, `courses/chemistry/u04-1/d043.md:49,53` | FIRM | key | `s04-P43-5` tells students that a dot leaves the flask but stays in the hood, then asks them to mark its endpoint. The sole required result is “End outside the flask but within the hood.” Both positions are stated in the stem. The teacher also reads it aloud immediately before the independent retry. A student can reproduce both positions without deciding what the outer boundary retains. This breaks `lessons.txt` rules 1 and 55. | Use “Invented for practice. In a paper model, a sealed hood surrounds a vented flask. A gas particle passes out through the flask vent once. Draw its path and mark where it can be relative to both boundaries.” Retain the endpoint key and require the particle to remain accounted for. |
| `data/plans/chemistry/items.csv:403`, `courses/chemistry/u04-1/d043.md:79,110` | SOFT | content | “Trace carbon into both products” is imprecise. The equation in `catch.md:26` has three products. Two contain carbon. The intended carbon destinations and counts are correct, but a careful student could reasonably question the wording. | Use “Trace the carbon atoms into the products that contain carbon.” Repeat that wording in the home direction. |
| `courses/chemistry/u04-1/d043.md:75` | SOFT | other | The parent direction says to draw three oxygen pairs and count six atoms. The student page asks for the count. The parent view is adult-facing, so the answer is not necessarily revealed, but the direction does not distinguish the prompt from the expected answer. | Write “Draw three oxygen pairs. Ask how many oxygen atoms there are. Expect six after the student counts.” |

Counts: 3 FIRM, 2 SOFT.

- Day 42: 2 FIRM, 0 SOFT.
- Day 43: 1 FIRM, 2 SOFT.
- Day 44: 0 FIRM, 0 SOFT.

Data fixes for the lead:

- `items.csv`, `s04-P42-2`, row 395. Replace `steps` with “Needed for has it: Show gas crossing the bag boundary and continuing to exist outside it.” Update `answer` and the successful `samples` entry to accept any physically consistent onward path.
- `items.csv`, `s04-P42-4`, row 397. Replace `steps` with “Needed for has it: Compare the two changes using the three readings or identify unresolved comparisons. | Sketch where the gas could be before and after opening. | Ask any relevant question the observations leave unresolved.” Retain the Bag A results and escaped-particle question as examples in `answer` and `samples`.
- `items.csv`, `s04-P43-5`, row 404. Replace `stem` with the sealed-hood prompt above. Keep the existing correct endpoint and wrong-answer classification A. Update `ledger.csv:650` to describe the sealed outer boundary of the paper model.
- `items.csv`, `s04-P43-4`, row 403. Replace “Trace carbon into both products” with “Trace the carbon atoms into the products that contain carbon.” Keep the existing carbon counts.

For the layer above: none. The required conservation, inventory and balancing goals can all be retained.

Checked / not checked:

- **Day 42.** Checked the water retrieval against `d018.md:42` and `d033.md:43`, the boundary and gas questions against `d042.md:46,52,60,64` and `procedure.md:27`, and the paper record against Bag A. The two displayed changes are −0.2 g and 0.0 g. The second reading difference does not establish that no gas escaped. E42 has a new internal-transfer case, with a justified whole-system prediction of 93.4 g and an independently chosen unresolved particle question.
- **Day 43.** Checked formula reading against `d001.md:45` and `d010.md:48`, conservation and evidence limits against `d013.md:42,52,62`, and the new inventories and readings against `d043.md:35-49`. The reaction has one Na, five H, three C and five O per side. Two copies have six C per side. Catch totals 43.0 g before and after, with changes of −0.4 g and +0.4 g. E43 requires four H and two O plus an explanation of why the unchanged mass does not independently identify the elements.
- **Day 44.** Checked the molecule and shared-pair retrieval against `d007.md:50-56`, and the coefficient work against `d043.md:41` and `d044.md:38-54`. Checked every frame, retry and strip. The ammonia frames yield three H, six H and three hydrogen pairs. The independent strips require two HF groups and four conserved H atoms. E44 correctly balances as 2NO + O₂ → 2NO₂, with two N and four O on each side. Nothing displayed beforehand supplies that complete balance.
- Checked home and partner variants separately. Adult-facing expected answers were distinguished from material a student is directed to read. The day 45 prompts were checked as saved questions, without reviewing the receiving day.
- Checked earlier factual support in [C1S6, covalent bonding](https://openstax.org/books/chemistry-2e/pages/7-2-covalent-bonding) and [C3S8, the water cycle](https://www.usgs.gov/water-science-school/water-cycle), with the [evaporation explanation](https://www.usgs.gov/water-science-school/science/evaporation-and-water-cycle). The day 43 product wording was checked against [C4S2, the reaction account](https://www.acs.org/middleschoolchemistry/lessonplans/chapter6/lesson2.html). No finding relies on an unverified recollection.
- Mechanical checks, minutes and interday promises were assigned to the other readers. No file was changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 42 through 44 in order, the day 41 response and readiness handoffs, the receiving day 45 plan and lesson, and the later uses of the retained records. The ordinary ticket returns and the two separate scientific-notation repairs are present. Four promises need correction, including the day 44 second try that the receiving lesson never assigns.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/chemistry/u04-1/d042.md:38-46`; `docs/courses/chemistry/u04-1.md:52,69-70` | FIRM | lost | The section requires a 30-second recheck of up to ten corrected Warm-up marks. Day 42 scans the original water drawings and retraces missing matter, but never rechecks those corrections. Its explicit 30-second recheck comes in Launch after the different bag-boundary sketch. Days 43 and 44 preserve both checks. | Reserve the last 30 seconds of the Warm-up's 75-second correction interval for inspecting corrected water paths while classmates finish the grade 5 comparison. Retain the separate Launch recheck of bag arrows. Carry both on the short route. |
| `courses/chemistry/u04-1/d042.md:15-16,38-46,70-72`; `d043.md:25,39,65-67` | FIRM | lost | `u04-1.md:46,144` promises fresh outlines and a personal outline for every student on the one-screen route. `ledger.csv:626,634` specifically calls for liquid and air outlines and fresh bag and room outlines. Day 42 supplies only the procedure table as a disposable grid. Day 43 calls for comparing slack and expanded outlines without specifying how those two outlines reach students. Neither the supplied Bag A nor the procedure strip contains them. | Add unmarked liquid/air and bag/room outlines to the day 42 working grid or specify how each student copies them before the reveal. Provide the separate slack and expanded outlines for day 43 on clean notebook paper, naming their preparation and use in the opening table comparison. Preserve the personal copies on the one-screen route. |
| `courses/chemistry/u04-1/d043.md:14-15,39-49`; `courses/chemistry/u04-1/opener.md:13`; `data/plans/chemistry/materials.csv:5` | FIRM | handoff | The opener promises labeled paper counters on day 43. `s04.md:90` and `u04-1.md:39` prescribe moving marked counters across a boundary and locating each one for error A. Day 43 tells students to trace gas but never has them move the labeled counters or locate each afterward. The dedicated paper-counter row skips day 43. | Retain the day 42 counter sets for day 43 and name them in its materials. During Teach's existing 80-second gas trace, move labeled counters beyond the bag line but within the room. During Together, locate the same labels in the trap. Add day 43 to the counter row's `used_days`. |
| `courses/chemistry/u04-1/d044.md:60,98`; `frames.md:35-41`; `courses/chemistry/u04-2/d045.md:53-55`; `docs/courses/chemistry/u04-2.md:81` | FIRM | handoff | Day 44 saves two fresh prompts and explicitly promises a checked second try for repeated B or C misses. `handbacks.csv:106` reserves the first two independent minutes on day 45. The receiving page visits students and points to fixed labels, but never assigns either saved prompt, specifies the two-minute substitution or checks the new mark. The receiving section plan likewise assigns only mass comparison and doubled-count work. The initial five-plus-five-minute repair is present. | Amend the receiving day 45 plan and page. For repeated B assign `s04-P44-11` and for repeated C assign `s04-P44-12`, one per affected student. Use the first two independent minutes instead of that student's mass comparison, with 30 seconds to mark and 90 seconds to inspect during the visit. Preserve the doubled-count explanation and both separate notation passes. Keep the saved frames available on the home route. |
| `courses/chemistry/u04-1/d042.md:30,38-40,54-56,108-114` | SOFT | other | The paper fallback is named, but the common Warm-up and student directions still tell everyone to fit protection and wash even when missing protection or washing facilities caused the switch to Bag A. The paper substitution is clearest in Together. | State at the first paper-route instruction that students use clean paper throughout, skip live protection and washing, and mark the teacher actions on the displayed procedure as a reading exercise. |
| `courses/chemistry/u04-1/d043.md:71-80,106` | SOFT | handoff | The home sequence asks the student to revise a claim. The student page says to save the first claim, and the Catch record provides the line, but the home sequence never explicitly has the student make that claim before the explanation of buoyancy. | In the five-minute Recall block, have the student write a first explanation of Bag A's closed reading before revealing the expanded-bag explanation. Return to that sentence in Revise. |

Counts: 4 FIRM, 2 SOFT

- Day 42: 2 FIRM, 1 SOFT.
- Day 43: 1 FIRM, 1 SOFT. The continuing outline issue is counted once on day 42.
- Day 44: 1 FIRM, 0 SOFT. The outgoing handoff fault requires correction on the receiving day 45.

Data fixes for the lead: In `data/plans/chemistry/materials.csv:5`, change `paper counters` `used_days` from `2 6 7 10 11 16 42 53` to `2 6 7 10 11 16 42 43 53`. Keep `handbacks.csv:101-106` unchanged. Its dated repair and retry assignments already express the intended sequence.

For the layer above: none

Checked / not checked:

- Matched all 27 day-item IDs to `items.csv`. All three exit stems agree with the section plan after accounting for the printed practice label.
- Traced day 41 response strips to day 42 and both readiness responses to day 45. Verified separate ten-minute notation passes.
- Traced E42 errors A and D, E43 errors C and D, and E44 errors B and C through their first repairs and assigned second tries.
- Checked the retained bag readings and Catch record against days 49 and 50, and the unit record's revision and return directions against day 53.
- Checked home exits, paper substitutions, one-screen directions, shortened-day cuts, materials and preparation/marking declarations.
- Both engine reports had no in-scope faults. The full lesson check stopped for lack of a writable temporary directory. The scoped nonprinting check returned zero failures, with numerical reference notes only. The frame check returned zero failures.
- Did not inspect rendered pages, independently audit every part's timing, or conduct the separate blind question read. No outside sources or recalled facts were used to establish these findings.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:chemistry:42": {"courses/chemistry/u04-1/d042.md": "1d1e881c94237611"}, "day:chemistry:43": {"courses/chemistry/u04-1/d043.md": "b56926759994fbb9"}, "day:chemistry:44": {"courses/chemistry/u04-1/d044.md": "8a5fe1dd11d0fc3c"}} -->
