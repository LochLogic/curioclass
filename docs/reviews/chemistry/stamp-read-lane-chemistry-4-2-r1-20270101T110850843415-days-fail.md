STATUS: FAIL
Line: days chemistry 45-48

## Reader: clock (its own verdict: fail)

I read days 45 through 48 in order and walked the teacher's work, the students' work, paper handling, preparation, marking and repair branches. All four days have the same blocking timing pattern. The pages budget two seconds per student for checks that require at least three seconds for a single mark and five seconds for a written answer. The shorter routes retain those checks. The separate day 48 inspection problem is reported at its source in the section plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d045.md:29,35,41,49`, `d046.md:29,35,47`, `d047.md:28,34,40`, `d048.md:28,34,40` | FIRM | timing | **Repeated on all four days.** A single large mark takes 30 × 3 = 90 seconds, exceeding the allotted minute by 30 seconds. **Day 45:** Warm-up takes at least 60 + 60 + 90 + 120 = 330 seconds. Each notation pass takes at least 180 + 240 + 90 + 120 = 630 seconds. Together takes 60 + 90 + 180 = 330 seconds. The day therefore needs at least 52 minutes, even treating every result as one mark. **Day 46:** Warm-up takes at least 330 seconds. Together requires four complete board checks, two units and two masses. Those alone take 4 × 30 × 3 = 360 seconds inside the first 300 seconds, before copying, reveals or denominator repair. The separate three-minute tracing task makes at least 540 seconds against 480. **Day 47:** Warm-up takes 330 seconds and Launch takes 120 + 90 + 60 + 300 = 570 seconds against 540. **Day 48:** Reading thirty written evidence limits takes 150 seconds. Warm-up takes 60 + 60 + 150 + 120 = 390 seconds. Launch takes 120 + 90 + 120 = 330 seconds. The minimum period totals are consequently 52, 51.5, 51 and 52 minutes. Dropping Partners or Share leaves days 46 to 48 at 46.5, 46 and 47 minutes. These bounds exclude additional retry checks. | Replace the two-second instruction everywhere. **Day 45:** Give Warm-up 45 seconds for returns, 60 for the grid, 90 for scanning and 105 for repair. Give each notation pass 120 seconds modeling, 210 rebuilding, 150 checking written results and 120 reversing. Give Together 45 seconds predicting, 90 scanning one large choice and 165 comparing and teaching. **Day 46:** Use 45, 45, 90 and 120 seconds in Warm-up. Use the full eight minutes for two four-minute frames, each with 20 seconds copying and predicting, 90 checking the unit, 40 restoring the denominator and writing the mass, and 90 checking the mass. Have students trace the mass explanation during the scans. **Day 47:** Use the same revised Warm-up split as day 46. Give Launch 90 seconds predicting, 90 checking, 60 comparing and 300 modeling. **Day 48:** Use 30 seconds opening folders, 45 writing, 150 checking and 75 repairing. Give Launch 90 seconds predicting, 90 checking and 120 aligning. In the correction intervals reserve 30 seconds for ten single-mark retries where needed. Keep all independent and exit minutes. |
| `d045.md:11,78-80` | SOFT | timing | The suggested cut saves no scheduled minutes. Keeping both notation passes and all of Together gives 5 + 20 + 5 + 10 + 10 = 50 minutes. The prose correctly reserves the full period, but `drop_first: Together` could lead someone to remove the five minutes holding the mole definition and second repair. | Change `drop_first` to `Together: equivalent-form extension`, matching the section plan. State explicitly that this day requires 50 scheduled minutes and that a shorter meeting requires additional class time. |
| `d045.md:14-15,25,41`, `d046.md:14`, `d047.md:13`, `d048.md:13`, `data/plans/chemistry/materials.csv:39,157` | SOFT | other | Day 45 requires clips for thirty students without listing them in the materials header or ledger. All four pages require individual opaque covers and board covers, but the individual cover provision ends on day 44 and the room cover row skips days 45 to 48. Ordinary folded paper can substitute, so this does not establish an impossible lesson. | List thirty clips on day 45 or replace clipping with nesting the originals inside the follow-up fold. Extend the individual and room cover provisions through day 48. |
| `d046.md:25` | SOFT | timing | Three minutes copying, three returning papers and two covering rows use all eight preparation minutes. Clearing thirty calculators is an additional job. Even three seconds each adds 90 seconds if the teacher does it. | Have students clear their own calculators in parallel when opening their folders. Include that action in the revised opening interval. |
| `d048.md:24,50`, `data/plans/chemistry/materials.csv:160` | SOFT | other | The link chart has a ledger row and a preparation instruction, but there is no dedicated chart page among the section pieces. A teacher can draw it in the available preparation time. | Specify a private six-by-five seating grid with one box per student and separate day 48 and day 51 marks. Put the blank grid on a reusable teacher page or give its drawing instructions in Before class. |

Counts: 1 FIRM, 4 SOFT. The FIRM is one repeated pattern counted once.

| Day | FIRM affecting the day | SOFT affecting the day |
|---|---:|---:|
| 45 | 1 | 2 |
| 46 | 1 | 2 |
| 47 | 1 | 1 |
| 48 | 1 | 2 |

Data fixes for the lead:
- `materials.csv`, row `opaque covers`: add `45 46 47 48` to `used_days`.
- `materials.csv`, row `model folder`: change the individual opaque cover provision from days 42 to 44 to days 42 to 48.
- If clips remain, add `notation clips,45,45,folder,student,One clip for the returned Particle counts responses and follow-up.,no`.
- `materials.csv`, row `link chart`: specify six rows of five seats and separate day 48 and day 51 marks.
- No change to the scheduled day totals, independent minutes or handback rows is needed for the proposed timing repairs.

For the layer above: none.

Checked / not checked:
- Checked every timed part on the full and shorter classroom paths. Day 45 preserves fifty minutes. Days 46 to 48 remove five minutes each. The course specifies no once-a-week route.
- Checked the two separate ten-minute readiness repairs, the day 44 retry inside the first two independent minutes, the later guided repair intervals and the ten-student recheck allowance.
- Checked all four home schedules. Each totals 38 minutes.
- Checked the ten-minute marking allocations at 30 × 20 seconds, the separate supervised missed-ticket provision and the eight advance preparation minutes charged to day 49.
- Verified that the four classroom days are paper-only. No additional classroom safety fault found.
- Ran `python -X utf8 scripts/dayshape.py shape --course chemistry` for the schedule. Left the mechanical reports and lesson checks to the assigned readers. No files changed.
- No outside sources or memory-derived findings were used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I solved and compared the practice and exit questions on days 45 through 48, including the retained notation and coefficient tasks, partner checks and home versions. All four exit keys give correct results for their supplied cases. The additional faults below concern practice answers disclosed before individual reconstruction, scoring requirements beyond the question, and a drawing the question directs students to use that the sheet does not contain. Section-level findings are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/chemistry/u04-2/d045.md:41-43` | FIRM | content | The teacher models first, using the exact two returned counts, then students individually reconstruct the keyed work. For `s04-P45-2` the teacher supplies the eight shifts and normalized number. For `s04-P45-3` the teacher supplies the four equal terms and total. These are the very responses required at `items.csv:419-420`. The original readiness questions are intentionally repairs, but the subsequent individual responses can be copied without applying the demonstrated move. This breaks `lessons.txt:58-61`. | Keep both original questions verbatim as required by `s04.md:37-40`. Demonstrate the moves first on a different count and a different set of equal groups, such as 73,000,000 and three groups of 3 × 10⁴. Have students reconstruct the original responses before revealing the original solutions. Keep the original papers for comparison afterward. |
| `data/plans/chemistry/items.csv:421` | FIRM | key | `s04-P45-4` asks which row has greater mass. The sheet supplies total blanks and asks for a comparison. The required key additionally demands the general conclusion about equal counts and unequal masses. A student who correctly writes “B, 72 g versus 56 g” has answered the question without stating that generalization. `lessons.txt:82` excludes unasked requirements. | Ask “Which row has greater mass? Explain what the two totals show about equal counts.” Put the same request on `groups.md:27` and ask it before the comparison at `d045.md:49`. Accept an equivalent explanation grounded in the two rows. |
| `data/plans/chemistry/items.csv:424` | FIRM | key | `s04-P46-2` asks students to convert 1,500 g to kilograms. Its required steps specify multiplication by the displayed conversion fraction. The student question at `d046.md:104` does not require that method. Dividing 1,500 by 1,000 and labeling 1.5 kg is correct. The unit plan's retrieval key at `s04.md:50` also accepts 1.5 kg. | Keep the question. Set `steps` to “Needed for has it: 1.5 kg or an equivalent correctly labeled result. Accept division or a valid conversion factor.” Keep the worked factor in the model answer. |
| `data/plans/chemistry/items.csv:430` | FIRM | key | `s04-P47-2` asks which reactant contributes more mass. Its required steps include both side totals and the complete C, H and O inventory. `masses.md:13-19` provides total blanks but asks for no atom inventory. `d047.md:40-42` gives the inventory in the teacher's subsequent model. A correct comparison can fail the key for omitting an unasked inventory. | Separate the initial prediction from the later model. Require oxygen for the prediction and 64 g versus 16 g for the worked comparison. Keep the two 80 g total blanks. Put the atom inventory under “Extra, never required” for this item, or explicitly request it before the teacher traces it. |
| `data/plans/chemistry/items.csv:431` | FIRM | content | `s04-P47-3` directs students to connect the full ammonia row to “its drawing on Reacting masses.” `masses.md:21-34` contains the equation, table and a blank work area, with no drawing. `d047.md:46` assigns reading, counting and recording but never directs anyone to construct that drawing. The direction refers to evidence the sheet does not hold. | Change the stem to “Draw the reacting groups for the full ammonia row. Match each group to its mole and mass entries, and check each atom kind.” Give the drawing its own blank area before the smaller row. Have the counter construct it before the recorder completes the full row. |
| `data/plans/chemistry/items.csv:434` | SOFT | key | `s04-P48-2` asks what factor connects two records without specifying direction in the stem. The teacher supplies the direction at `d048.md:40`, so the classroom question is recoverable. The reverse factor of one half would be mathematically valid with the reverse direction stated. | Ask “What factor takes the full nitrogen mass on Reacting masses to the nitrogen mass on Nitrogen record?” Keep two as the expected answer. |

**Counts:** 5 FIRM, 1 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 45 | 2 | 0 |
| 46 | 1 | 0 |
| 47 | 2 | 0 |
| 48 | 0 | 1 |
| **Total** | **5** | **1** |

**Data fixes for the lead:**

- `items.csv`, `s04-P45-4`. Replace the stem with the two-sentence prompt above. Require the heavier row, the two supporting totals and an explanation that the mass per object matters.
- `items.csv`, `s04-P46-2`. Replace `steps` as specified above. Accept the correctly labeled quotient without a prescribed written method.
- `items.csv`, `s04-P47-2`. Set `steps` to “Needed for has it: Oxygen contributes more mass. The worked comparison gives 64 g oxygen and 16 g methane, with 80 g on each side. | Extra, never required: One C, four H and four O on each side.” Make the passing sample distinguish the initial prediction from the completed table.
- `items.csv`, `s04-P47-3`. Replace the nonexistent-drawing reference with the construction direction above. Retain the correct full-row values and atom inventory.
- `items.csv`, `s04-P48-2`. Specify the direction from the full row to the new record.
- If the day 45 repair demonstrations are added, record them as worked examples with their own rows and keys. Keep `s04-R1`, `s04-R2`, `s04-P45-2` and `s04-P45-3` on the original numbers.

**For the layer above:** None beyond the section report.

**Checked / not checked:**

- **Day 45.** Checked all five practice rows, both returned readiness questions, the two retained coefficient retry choices, the exit and home prompts. The salt distinction was taught at `d023.md:50`, intact groups at `d044.md:40-54`, and the count-to-mole relation at `d045.md:49-51`. The exit correctly yields 0.500 mol of each specified entity. Its fractional cases are withheld.
- **Day 46.** Checked all six practice rows, the partner reversal, the exit and home prompts. Display resolution was taught at `d019.md:45`. `d046.md:39-47` teaches unit cancellation and both directions of the entity conversion. The exit correctly yields 0.250 mol He and 1.00 g. The independent 42 g and 4.8 g examples differ from the teacher's carbon example. Verified the kilogram relation against [SI units of mass](https://www.nist.gov/pml/owm/si-units-mass) and the measurement concept against [C2S10, measurement uncertainty](https://openstax.org/books/chemistry-2e/pages/1-5-measurement-uncertainty-accuracy-and-precision).
- **Day 47.** Checked all four practice rows, sharing prompts, the exit and home questions. `d044.md:40-60` teaches atom tracking. `d047.md:42-46` teaches mole-to-mass conversion and backward scaling. The exit ratio is 128 g to 32 g to 160 g, with equivalent proportional ratios accepted. The sulfur oxide case is withheld.
- **Day 48.** Checked all four practice rows, the evidence challenge, sharing, exit and home prompts. `d013.md:40-44` teaches evidence limits and `d036.md:59` specifically addresses bubbling. Different gases can produce bubbles, as illustrated by [C1S1, hydrogen formation](https://chem.washington.edu/lecture-demos/activity-series-alkali-metals-water) and [C4S2, carbon dioxide formation](https://www.acs.org/middleschoolchemistry/lessonplans/chapter6/lesson2.html). `d047.md:42-46` and `d048.md:40-46` teach the two checks needed on the exit. Its four amounts are each 0.75 mol, its totals are 34.5 g per side and each side contains one C, two H and two O.
- Checked student-facing titles, goals, teacher disclosures, worked examples, retained sheets, labels and closing directions. The home answer cues are adult-facing under `LESSON-DAY.md:248-255`. No additional exit answer was exposed.
- All four days specify paper-only student work. No unsafe student question was found. The error predictions are from memory as labeled in the unit plan. No factual verdict relies on memory.
- Mechanical reports, general timing and handoff checks were outside this reader's assignment. No files were changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 45 through 48 in order, including their teacher, student, home and shorter versions. I followed the incoming day 41 and 44 papers and the outgoing work through days 49, 50, 51 and 53. All four exits have their correct section item IDs and next-day returns. The missing day 44 retry and incomplete follow-up for repeated errors prevent a pass. Several explicit teaching and evidence promises also disappear between the plan and the day pages.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d045.md:55,67-76` | FIRM | handoff | `d044.md:98`, `frames.md:39-45` and `handbacks.csv:105-106` promise a fresh B or C retry in the first two independent minutes. Day 45 merely points to already corrected labels. It never assigns either saved line, substitutes it for the mass comparison or checks the new mark. The home route also omits the saved frames. | In the first two independent minutes assign `s04-P44-11` for B or `s04-P44-12` for C from Coefficient frames. Check for 5F₂ or the remaining O. Replace only the mass comparison for these students and retain the doubled count. Name the frames and the same conditional substitution at home. Add the exception to `u04-2.md:81`. |
| `d046.md:41,47,51`, `d047.md:34,42,46,50`, `d048.md:34,44,50` | FIRM | handoff | `lessons.txt:40,88` requires a second try with its own minutes when a repair fails. The first repairs for X45 F/H/I, X46 E/G and X47 J have named time. There is no defined second attempt for a student still missing one. Day 46 visits only F, leaving H and I without even that visit. The later visits point to factors or links without assigning a distinct second case. `handbacks.csv:107-109` records only the first sequence. | On days 46, 47 and 48 reserve the first two minutes of On your own for one assigned fresh retry after a repeated miss. Give separate prompts for F, H, I, E, G and J, with a visible check and the precise practice step each replaces. Preserve the final independent calculation or explanation. Record the return in the preceding Tomorrow, receiving page, section plan and handbacks ledger. |
| `d045.md:49-55,82-84,102-106` | FIRM | lost | `u04-2.md:152` promises “What does one mark stand for?” The provided P45-4 asks only which row weighs more. Nothing on the day, Counted strips or opener asks the promised interpretation. The sentence frame in `u04-2.md:160` is also absent from the opener and all four days. | Ask the planned question while revealing the A and B rows. Require an answer naming one represented object and its individual mass. Print “I counted __, so the unit I need is __.” beside the practice and use it again when naming entities on day 46. Keep it away from the exit. |
| `d045.md:49-55`, `d046.md:35-39` | FIRM | handoff | `u04-2.md:56,101` promises a teacher-held class table of group masses and a day 46 Teach opening from yesterday's class rows. Day 45 compares the numbers but never establishes and saves that table. Day 46 begins Teach with kilograms and mentions individual strips later. `ENGINES.md:98` also specifies the class table as the starting point of the explain day. | On day 45 retain the two class rows showing count, individual mass and total. On day 46 begin Teach by reopening those rows beside the counting question, then connect them to the unit-cancellation model. Use the same retained table on the one-screen and board paths. |
| `d047.md:46,50`, `masses.md:23-34` | FIRM | lost | `items.csv:431`, P47-3, asks students to connect the full ammonia row to its drawing on Reacting masses. The sheet contains an equation and table but no full-row drawing or direction to make one at that point. Groups builds the row. The first explicit drawing instruction comes later during the smaller-row task. | Add a blank drawing area and a direction above the smaller row. During Groups have the counter draw one N₂ and three H₂ becoming two NH₃, with everyone copying and checking the representation against the full row before uncovering the smaller one. Carry that step into the home Build part. |
| `d047.md:46`, `d048.md:44` | FIRM | handoff | `u04-2.md:52` specifies the J repair as labeling the mole row, covering it and rebuilding the gram row. Day 47 covers the smaller row instead. Day 48 says to rebuild moles before grams but never covers the mole row. The prescribed comparison is absent on both pages. | After labeling the mole row, cover that row alone. Reconstruct grams from the equation and molar masses, then uncover the mole row to check each factor. Keep the smaller-row cover separate. Apply this procedure during the day 48 J repair as well. |
| `d048.md:50,105` | FIRM | lost | `u04-2.md:152` requires reading the individual explanation for a common multiplier and a preserved atom count linked to a mass. The day directs the teacher to scan one underlined link and look for a multiplier and possible challenge. The P48-4 example at `items.csv:436` permits a mass link and hypothetical conflict without demonstrating the preserved inventory. The chart can therefore record a complete link without the promised atom evidence. | Require the student to underline one connected statement containing a preserved atom count, its scale factor and the associated mass. Check those features in the existing five-minute scan and flag a missing feature for day 51. Align P48-4 and the Nitrogen record direction with that requirement. |
| `d048.md:79` | FIRM | lost | `s04.md:207` and `u04-2.md:160` promise an extension locating an inconsistent multiplier in a partial mass row. None of the four extensions supplies such a row. Tracing a student's proposed conflict backward does not supply the specified task. | Give a short optional partial-row task on day 48 with one inconsistent multiplier and a check. For example, use the full ammonia row with a proposed doubled row of 56 g N₂, 9 g H₂ and a blank product. Identify the inconsistent factor, correct H₂ to 12 g and complete 68 g NH₃. Give it its own extension minutes and practice row. |
| `d045.md:14-15,25` | SOFT | other | The teacher is told to provide clips for the notation follow-up, but the materials and print lines omit them. The attachment can also be made by nesting the folds. | List one clip per student or specify nesting both returned responses inside the follow-up fold. |
| `d047.md:66-70` | SOFT | handoff | Home Review uses “yesterday's conversion” without naming Conversion frames. The preceding home day supplies that sheet, so the task is recoverable. | Add “Bring yesterday's Conversion frames and returned ticket” to Swap. |

**Counts:** 8 FIRM, 2 SOFT. Repeated patterns are counted once at the first receiving day.

| Day | FIRM | SOFT |
|---|---:|---:|
| 45 | 3 | 1 |
| 46 | 1 | 0 |
| 47 | 2 | 1 |
| 48 | 2 | 0 |

**Data fixes for the lead:**

- Keep `handbacks.csv:105-106` and `items.csv:416-417` unchanged. Day 45 must implement their existing retry.
- Add the following second-attempt records to `handbacks.csv`, with the error field blank because each row routes alternatives. Specify one assigned case per student in the note.

| from_day | to_day | what | where | minutes | note |
|---|---|---|---|---:|---|
| 45 | 46 | s04-X45 | On your own | 2 | After a repeated miss, assign one fresh F, H or I case. Check the new response during the visit. |
| 46 | 47 | s04-X46 | On your own | 2 | After a repeated miss, assign one fresh E or G case. Check the new response during the visit. |
| 47 | 48 | s04-X47 | On your own | 2 | After a repeated J miss, assign a fresh mole-to-mass row. Check the new response during the visit. |

- Add separate practice rows and corresponding wrong rows for those alternatives. Suggested unused IDs are `s04-P46-7` through `s04-P46-9`, `s04-P47-5` through `s04-P47-6`, and `s04-P48-5`.
- Add `s04-P45-6` for the one-mark question with the represented object and its individual mass as the look-fors.
- Update `s04-P48-4` at `items.csv:436` to require the preserved atom count in the same explanation as the group-to-mass link and challenge. Update its answer, steps and samples together.
- Add `s04-P48-6` for the inconsistent-multiplier extension, with the correction and completed row in the key.

**For the layer above:** The section report identifies the exit-case conflict, the day 45 cut and the readiness and conversion commitments requiring alignment. No additional higher-layer change is needed for the day findings.

**Checked / not checked:**

- Checked all four teacher and student pages, home versions, alternate-room directions, shorter versions, 19 practice rows and four exit rows. All 23 existing item IDs are referenced. All four home exits match their classroom IDs.
- Confirmed both day 41 readiness responses return privately on day 45 with separate ten-minute repairs. Confirmed X45 through X48 have consecutive-day first returns matching `handbacks.csv:107-110`.
- Confirmed the day 48 J repair reaches `d049.md:36,56` through the full-row and waiting-wave cases. The advance preparation at `d048.md:87` agrees with `d049.md:9,26`. The day 48 evidence chart and Nitrogen record reach `d051.md:24,52-58`.
- Checked retained sheet names and `used_days`, including the reuse on days 50, 51 and 53. Checked the paper-only restriction and the next-section preparation handoff.
- Both verbose day-shape reports have no findings for days 45-48. The read-only lesson check reported zero failures on each day. The three notes about 21 concern the kit number. Printed sides and ticket fit were not verified because the sandbox prevented temporary printing.
- This read covers promises between pages and mechanical checks. It does not independently certify every timing calculation, question solution or outside reference. No finding rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:chemistry:45": {"courses/chemistry/u04-2/d045.md": "7525288c7a7fec9f"}, "day:chemistry:46": {"courses/chemistry/u04-2/d046.md": "7a857f1350c085b8"}, "day:chemistry:47": {"courses/chemistry/u04-2/d047.md": "6c3b3b86321af538"}, "day:chemistry:48": {"courses/chemistry/u04-2/d048.md": "d8a59e0de2540cab"}} -->
