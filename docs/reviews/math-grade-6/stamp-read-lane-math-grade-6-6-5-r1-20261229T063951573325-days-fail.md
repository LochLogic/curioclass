STATUS: FAIL
Line: days math-grade-6 112-114

## Reader: clock (its own verdict: fail)

Read days 112, 113 and 114 in order, including their student pages, actual question stems, opening returns, preparation, repair branches, independent work, exits and home alternatives. The full, 43-minute and 45-minute totals add correctly. The short routes retain the same overloaded checks. Day 112 also lacks sufficient independent work for early starters, and the two graph days assume a duplex arrangement that the supplied practice sheets exceed at standard print size.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d112.md:34, d113.md:34, d114.md:34 | FIRM | timing | Each ordinary Warm-up requires scanning two written numerical results from all 30 students. At five seconds per written answer, that is 2 × 30 × 5 = 300 seconds before opening folders, marking the return, calculating or confirming anything. The first result alone takes 150 seconds against its 120-second allocation. Day 112 additionally owes the individual operation check in u06-5.md:65, another 30 × 3 = 90 seconds if checked separately. The 43- and 45-minute routes retain this exact opening. | Give 15 seconds to open prefilled folders and mark the returned step, 15 seconds for the first calculation, 90 seconds for a single large response code revealed after calculation, 75 seconds for the algorithm, 90 seconds for its response code and 15 seconds for confirmation. Check the day 112 operation during the first scan by making the raised code represent both the operation and the result. Preserve the separate five-minute widespread-repair branch. |
| d113.md:48, d114.md:46 | FIRM | one-adult | Together gives one minute per scan. Reading the distance with its unit or the complete prediction line takes at least 30 × 5 = 150 seconds. On day 113 the early finisher has only the multiplication 4 × 5 to check. On day 114 the student labels two step sizes. Even allowing 25 seconds for those actions leaves 125 seconds without work during the first scan. This exceeds the brief's two-minute limit. The ten-student recheck costs another 50 seconds, leaving only 40 seconds after the initial 60-second attempt and both scans for all correction and transitions. | Have students calculate first, then show one large response code representing the complete answer. Allow 60 seconds to attempt, 90 to scan while students trace and annotate both scales or changes, 60 to model or cue, 30 to revise, 30 to recheck ten marks and 30 to confirm and transition. Retain both predictions on day 114. |
| d112.md:52-54,119-123; rate.md:25-35 | FIRM | timing | Students without a repair start P112-7 immediately. The next rule is introduced only after the five-minute group and the five-minute P112-7 interval. These students therefore have 600 seconds for a rule, three rows and continuing the two lists. Two requested rows already occurred in Teach. Even allowing 60 seconds to establish the rule, 3 × 30 seconds to fill rows, 4 × 30 seconds to extend and check pattern pairs, and 60 seconds to compare work accounts for 330 seconds, leaving 270 seconds. This violates lessons.txt point 59. | Give early starters a separate five-minute extension on folder paper. Have them extend both lists through four further positions, plot the new pairs using a second scale and verify the multiplier from two rows. Students returning from repair omit that extension. Keep P112-7, P112-8 and the final explanation in their existing 13 minutes. Add the extension as a keyed practice row. |
| d113.md:18,28,62; d114.md:18,28,60; cart.md:14-20; records.md:14-31 | FIRM | other | Both days require the complete practice sheet on one face and the exit grid on its reverse. The standard print area is 10 inches, or 960 CSS pixels (lesson.py:1101-1107). Cart grids alone occupy 218 + 254 + 254 = 726 pixels vertically. The title, name and five wrapped instruction lines add about 200 pixels, with paragraph margins and the required footer taking the total past 960. Two records has 274 + 197 + 300 = 771 pixels of drawings. Its four body rows alone require at least 149 more pixels, leaving 40 for the entire heading, table header, name, directions and footer. The prescribed one-sheet set therefore cannot hold all three printed sides. | Reflow the practice masters onto one face each, placing the two lower plots side by side with their directions above them. Keep the exit grids on the reverse and retain the separate half slips. Verify one practice face plus one exit face at standard size before retaining the existing copy count and preparation time. |
| d112.md:48,62; d113.md:62; d114.md:60 | SOFT | timing | The remaining single-mark checks still claim two seconds each. A single input-letter or attempt scan takes 90 seconds instead of 60. Day 112 Together can accommodate 60 seconds writing + 90 scanning + 30 rechecking ten marks = 180 seconds, leaving 120 for feedback. The exits can accommodate the 90-second attempt scan during independent writing. | State the 90-second scan explicitly. On day 112 distinguish the individual's input-letter check from the class confirmation of the two entries. Keep the exit scan concurrent with student work and preserve the last 30 seconds for collection. |
| d113.md:17,66; d114.md:17,34,64; materials.csv:204,216,218 | SOFT | other | The no-copy routes require existing grid paper, but the day materials and materials ledger do not identify that substitute. Day 114 uses the returned Grid 113, although its header lists only the returned slip and the grid's ledger row ends at 113. Grid 114 likewise ends at 114 despite its scheduled return on 117. The named masters exist, so this is a supply-record risk rather than proof that the normal room cannot run. | Name the returned grid with its slip in the day 114 materials. List existing grid paper as the no-copy substitute on both graph days and update the ledger dates below. |

Counts: 4 FIRM, 2 SOFT, counting each repeated pattern once.

| Day | FIRM applying to day | SOFT applying to day |
|---|---:|---:|
| 112 | 2 | 1 |
| 113 | 3 | 2 |
| 114 | 3 | 2 |

The section report separately counts the day 112 partner gap and the shared marking allocation.

Data fixes for the lead:
- `materials.csv:216`, Grid 113, change `used_days` from `113` to `113 114`.
- `materials.csv:218`, Grid 114, change `used_days` from `114` to `114 117`.
- `materials.csv:204`, exit slip, append `117` to `used_days` for the delayed return.
- Add a materials row `Unit 6 grid paper,113,113 114,private folder,student,One sheet per student on the no-copy path with the reverse reserved for exit axes.,no`.
- Add `items.csv` practice item `s06-P112-10`, section 6.5, day 112, On your own, for the early-starter extension. Continue from (12,36) through (16,48), (20,60), (24,72) and (28,84). Require a consistent second scale and verification that the second coordinate is three times the first. Add its matching wrong-answer row for mismatched list positions.

For the layer above: The home-minute conflict is recorded in the section report. No further change needed above the section.

Checked / not checked:
- Walked all six classroom parts, preparation, returns, correction, collection and marking for 30 students. Full path = 50 minutes, Partners removed = 43, extended explanation = 45. Each home path totals 40 minutes.
- Checked the widespread V, P and Q opening repairs, the smaller five-minute groups, independent corrections, students already successful, and the scheduled R repair on day 117. The widespread repair replaces the ordinary opening, freeing its five minutes.
- Checked both exit components on graph days and the five supervised minutes for unfinished tickets. The graph exits are tight but possible with materials already prepared and the attempt scan concurrent with writing.
- Checked paper dimensions against source markup and print CSS. No rendered output was opened or generated. Physical copying speeds and actual classroom completion times remain untested.
- No unsafe activity found. Mechanical gates, answer leakage, key accuracy and unrelated hand-offs were left to the other readers as assigned. No external sources or memory-derived factual claims were needed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read days 112, 113 and 114 in order, solved all 26 practice items and three exit tickets, and checked the additional spoken, repair and home questions. The exit answers are correct and the required mathematical methods have teaching support. Four day-level FIRM findings remain concerning scoring requirements and the home version of day 114. Findings originating in the section plan or its pieces are counted above only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `items.csv:1187`, `wrongs.csv:1212`, `d112.md:40,109` | FIRM | key | **P112-3.** The stem says to add four in one list and twelve in the other. It does not assign either list to an axis. The key requires the four-step list across and explicitly rejects `(12,4)`. A student who labels the twelve-step list horizontally and the four-step list vertically has correctly graphed the corresponding terms under the printed instructions. This breaks `lessons.txt:56`. | Specify “Put the list that grows by 4 on the horizontal axis and the list that grows by 12 on the vertical axis.” Retain the intended key and wrong answer. |
| `items.csv:1192`, `d112.md:54,78,123` | FIRM | key | **P112-8.** The stem asks why no single multiplier works. The mandatory `steps` cell requires the particular doubling argument using inputs one and two. A student can correctly show that `7 ÷ 1 = 7` and `9 ÷ 3 = 3`, so no single multiplier fits, without providing that doubling argument. The home prompt also leaves the method open. `lessons.txt:56,60` requires acceptance of other true reasons and limits required steps to what was asked. | Require outputs 7, 8 and 9 and any valid demonstration that the same multiplier cannot generate all rows. Move the doubling argument to an optional example. Let the teacher use doubling as a follow-up after students explain. |
| `items.csv:1194`, `d113.md:34,74,105` | SOFT | key | **P113-1.** The question asks only for the distance. Its “Needed for has it” sentence includes the intermediate rate of five meters per second. A correct answer of 55 meters, including one found by scaling the two-second interval, should receive credit without a separately stated unit rate. | Make “55 meters” the required result and put the five-meter-per-second calculation under “Extra, never required.” |
| `items.csv:1195`, `d113.md:34,107` | SOFT | key | **P113-2.** The prompt explicitly requests long division. The teacher look-for gives only 69. It provides no way to distinguish the requested algorithm from a correct quotient obtained another way. | Add the visible long-division steps to the look-for. Accept equivalent layouts showing 193 minus 168, bringing down 2, and 252 minus 252, giving 69. |
| `items.csv:1207-1208`, `d114.md:52,76,113-115` | FIRM | key | **P114-6 and P114-7.** P114-6 asks for the table and multiplier, while the required key includes the equation `y = 6x`. The section plan at `u06-5.md:114` specifically calls for that label, so the student prompt needs it. P114-7 requires `12 − 4 = 8` in its mandatory steps even though `13 − 5 = 8` and `14 − 6 = 8` establish the same fixed addition. A correct solution using another row must score. Both reflect the same required-step defect under `lessons.txt:56,60`. | Add “Write the matching equation” to P114-6. For P114-7, accept any matching subtraction, equivalent reasoning or a correct rule showing the addition of eight, together with `(7,15)`. Keep the first-row subtraction as an example. |
| `d114.md:68,73-74`, `records.md:21-27` | FIRM | key | **Home Teach.** The parent is told to ask where the “second graph” starts and expect eleven at input zero. On the supplied sheet the first graph is the additive relation starting at eleven. The second graph is the middle plot, representing `y = 6x`, which starts at zero. A child who correctly identifies the second graph's start receives the wrong correction. | Replace the spoken question with “Where does the upper graph on Two records start?” Expect `(0,11)`. Keep the middle plot for independent work. |

Counts: 4 FIRM, 2 SOFT

- Day 112: 2 FIRM, 0 SOFT.
- Day 113: 0 FIRM, 2 SOFT.
- Day 114: 2 FIRM, 0 SOFT.

**Data fixes for the lead:**

- `s06-P112-3`, `stem`: specify which list runs horizontally and which runs vertically.
- `s06-P112-8`, `steps`: “Needed for has it: The outputs are 7, 8 and 9. Give any valid reason that no one multiplier fits all three rows. | Extra, never required: Doubling the first input would give 14 instead of 8.” Retain the illustrative answer and add the unequal-ratios method to the acceptable examples.
- `s06-P113-1`, `steps`: “Needed for has it: 55 meters. | Extra, never required: The cart travels 5 meters per second.”
- `s06-P113-2`, `steps`: require a correct long-division record and quotient 69. Include the worked subtraction sequence in `answer` and the meeting sample.
- `s06-P114-6`, `stem`: “Read the middle plot as a table. Which multiplier fits all three rows? Write the matching equation.”
- `s06-P114-7`, `steps`: “Needed for has it: A fixed addition of 8, shown by the rule y = x + 8 or an equivalent equation, and the next point (7,15). | Extra, never required: 12 − 4 = 8, 13 − 5 = 8 or 14 − 6 = 8.”
- Retain IDs and raise changed item versions. The home graph correction requires no CSV change.

**For the layer above:** none.

**Checked / not checked:**

- **Day 112.** Checked P112-1 through P112-9, the returned power critique, repair V, spoken questions and home route. Earlier instruction includes `d031.md:39-41`, `d033.md:40-42`, `d092.md:40-42`, `d104.md:47` and `d111.md:39-41`. E112 asks for a fresh printer relationship. `d112.md:40-44,54,115` teaches the paired quantities, equation, roles and table. The equation `p = 15t` gives 0, 15 and 45 pages. The practice materials do not supply that answer.
- **Day 113.** Checked P113-1 through P113-8, repair P, both partner descriptions and the home route. Earlier teaching includes `d027.md:42`, `d036.md:58` and `d089.md:43`. E113 builds on `d113.md:40-48,54`. The equation `d = 2.4t` gives `(0,0)`, `(2,4.8)` and `(5,12)`. All three fit the blank grid with a consistent scale. Neither the cart practice nor the reverse-side grid gives the robot answer.
- **Day 114.** Checked P114-1 through P114-9, repair Q, both partner options and the home route. Earlier teaching includes `d053.md:37`, `d083.md:40` and `d113.md:42-44`. E114 builds on `d114.md:40-46,52`. The two starts are zero and fourteen, with respective changes of three and one per input unit. The four points fit Grid 114 and are absent from the practice plots as a worked comparison.
- Checked the student-facing titles, directions, figures, teacher examples, preceding questions, held sheets, reverse sides and generated key and slip rules. The parent answer view is intended for the adult.
- The question contexts are invented or mathematical. Source verification and memory-based error predictions are recorded in the section report. No student is asked to disclose personal financial information.
- Mechanical checks, timing, engine compliance and handoffs were outside this reader's assigned scope. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 112, 113 and 114 in order, including their teacher, student, home and shorter-day directions. I traced all 29 item references and the incoming and outgoing papers through day 117. All three exits are present, and their printed stems and answers match the section plan's exit entries. The days fail on specific missing classroom and alternative-room instructions, a changed Warm-up, and incomplete repair hand-offs.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/math-grade-6/u06-5/d112.md:91`, `d113.md:91`, `d114.md:89` | FIRM | handoff | Days 112 and 113 promise to record persistent needs for day 117. Day 114 promises the starting-point repair for the last two piles. `d116.md:71` assigns one repair using the current assessment and days 114 and 115 evidence. It never directs the teacher to consult the persistent P and Q needs recorded from days 112 and 113. `d117.md:17-18,44-60` supplies only one assigned repair and retry per child. A student still reversing dependence after the day 113 repair and still reversing coordinates after day 114 has no named second opportunity for both. The same single assignment can displace the promised R repair. The availability of separate P, Q and R masters alone does not assign the work. | Record each unresolved letter separately with its item ID. Make the day 116 assignment consult those records alongside E114 and the two assessments. Keep the single priority repair and retry required by `s06.md:145,212`. Give each remaining unresolved step a separate named correction opportunity during day 117 revision, with the relevant earlier work and cue available, and explicitly carry any still-unresolved letter into day 119's response record. Do not count the same five-minute group or single retry as two different repairs. |
| `d112.md:70-79`, `d113.md:66-79`, `d114.md:64-77` | FIRM | lost | The alternative paths omit information the named questions need. Day 112 home refers to an invented table and a lower table without naming Rate table or giving its rows. `s06-P112-6` does not identify the two entries to cover, and `s06-P112-7` depends on the requested inputs printed on that sheet. Day 113 home and the no-copy room copy the plots, but `s06-P113-6` also needs the four candidate rows and both rules found only on Cart grids. Day 114's no-copy room copies practice plots but omits the top table needed by `s06-P114-3` and the second set of pairs needed by `s06-P114-7`. `LESSON-DAY.md:136-140,272-273` requires usable alternatives. | On day 112 name Rate table, supply its hours and dollars rows, tell the adult to cover the dollars at two hours and the hours at eight dollars, and reveal the lower rule and inputs only after the student's attempt. On day 113 direct both alternatives to reproduce all of Cart grids, including its four rows, two rules and scale instructions. On day 114 reproduce all of Two records, including both tables and the plots. Keep the numbered exit grids and independent slips separate from practice. |
| `d112.md:44-48,76`, `d113.md:40-48,76` | FIRM | lost | `u06-5.md:122` explicitly assigns two classroom questions. Variants appear only in the home `Say.` lines. Day 112 asks which letter remains chosen after covering entries, but does not ask the promised question about the choice before calculation. Day 113 supplies the two scales and asks for a distance without asking how much a space represents on **each** axis. The classroom teacher never receives the two planned prompts. | Put “What did you choose before you calculated?” into day 112's hours-and-dollars work and “How much does one space mean on each axis?” into day 113's cart work. Use the corresponding practice rows on both teacher and student pages, with the expected responses of hours, and one second horizontally and five meters vertically. |
| `d112.md:87,113-117` | FIRM | lost | `u06-5.md:134` supplies the dependence sentence frame. The teacher page repeats it under Words and supports, but the student page omits it. `LESSON-DAY.md:207-208` explicitly requires a frame in Words and supports to print on the student page too. | Print “I choose ___, so ___ depends on it.” immediately beneath the hours-and-dollars question on Side 1. Keep it off the independent exit. |
| `d113.md:34,74,105` | FIRM | content | `u06-5.md:88,129` specifies the earlier cart-rate question at four seconds for twenty meters. `items.csv:1194` asks about eleven seconds, and the teacher confirms 55 meters. The home and student versions pull that changed question. The four-second example occurs in Together instead. A teacher following field 8 will mark the written Warm-up against a different answer. | Restore four seconds and twenty meters in `s06-P113-1`, its answer, working, samples and wrong-answer row, and in the teacher's confirmation. Retain `s06-P113-5` as the separate guided task of locating that row by vertical intervals. |
| `d114.md:34,50,72` | FIRM | handoff | `d113.md:62` explicitly requires graphing only on Grid 113 and writing only on the slip. Day 114 correctly returns both parts at line 34, but its repair tells every student to correct a step on the slip, including students with a reversed plotted point. At home it tells the child to trace axes on yesterday's slip. The axes and the plotted error are on Grid 113. | Name the returned Grid 113 in materials. Have students with Q correct the plotted point on Grid 113 and check it against the matching row on the slip. In the home Warm-up replace “yesterday's slip” with “yesterday's Grid 113, beside its slip.” |
| `d112.md:48` | SOFT | engine | The section's routine at `u06-5.md:49,67` calls for everyone to show the recovered entries and identify the input. The teacher explicitly scans the raised input letter and confirms the two answers, but it is unclear whether the two recovered values are also visible to the teacher on every sheet. | Have everyone raise one response showing both recovered entries and the input letter. Name all three as the marks to check. |
| `d113.md:17,40-44,54` | SOFT | lost | `u06-5.md:45` assigns dashes or colored pencil to distinguish routes. The materials line offers both, and the opener names line patterns, but the teaching steps never identify which traces to distinguish. | In Teach, direct students to trace the two-second route with a solid line and the three-second route with a dashed line, or use two colors. |

Counts: 6 FIRM, 2 SOFT

Repeated findings are counted once on their first affected day.

| Day | FIRM | SOFT |
|---|---:|---:|
| 112 | 4 | 1 |
| 113 | 1 | 1 |
| 114 | 1 | 0 |
| **Total** | **6** | **2** |

Data fixes for the lead:

- `items.csv:1189`, `s06-P112-5`, include the planned question “What did you choose before you calculated?” before the equation request. The existing answer already identifies hours as input.
- `items.csv:1196`, `s06-P113-3`, include “How much does one space mean on each axis?” The existing answer already gives both scales.
- `items.csv:1194`, `s06-P113-1`, use “Invented for practice. A cart goes 10 meters every 2 seconds at steady speed. How far in 4 seconds?” Use `10/2*4` for `compute`, `20` for `value`, and “At 5 meters per second it travels 20 meters.” for the answer and corresponding required steps. Update the samples to match.
- `wrongs.csv:1219`, `s06-P113-1`, change the shown answer to `40 meters`, `compute` to `10*4`, and `value` to `40`. Retain the existing error explanation.
- Preserve the item IDs and raise the changed item and day versions. Apply the grid-use and day 114 practice-row changes listed in the section report.
- `handbacks.csv:125-128` already routes E111, E112, E113 and E114 to days 112, 113, 114 and 117 respectively. Retain these original return slots. Record any additional dedicated hand-back created for an unresolved letter separately.

For the layer above: The 50-minute home allocation in `s06.md:265` conflicts with the 30-to-40-minute teaching-day requirement. Use the 40-minute allocation stated in the section report. Preserve the unit's one-priority-retry rule and distinguish it from correction of other outstanding steps.

Checked / not checked:

- Checked all 29 item IDs against the day files. No missing or extra references. All three section exit stems, answers and practice-shape descriptions match their CSV rows exactly.
- Checked the six parts and their minutes on every day, the three `Show: boards` lines, tool assignments, preparation and marking metadata, credits, retrieval references and `drop_first: Partners`. The 43- and 45-minute versions retain the exits and repair parts.
- Traced E111 to day 112, E112 to day 113 and E113 to day 114. Each has a five-minute repair allocation. E114 stays filed on days 115 and 116 and receives its one-minute return on day 117, followed by the separate group and revision provisions.
- Checked the V, P, Q and R contrasts and day 117 repair and retry masters. Checked the science-record alternative, the home exits, no-copy paths, and the withdrawal of supplied tables and axes for the day 115 assessment.
- Both verbose day-shape reports found zero engine faults. The standard lesson check could not create its temporary print directory. With printing disabled, the filtered check and scoped check reported zero failures for these days. The two notes about `21` refer to the kit number already present in both headers. The fallback frame check reported zero failures.
- Did not verify rendered pagination, independently audit part timing or conduct a blind question solve. No external factual claim or memory-based judgment was needed for these hand-off findings.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-6:112": {"courses/math-grade-6/u06-5/d112.md": "580790dceeac9eef"}, "day:math-grade-6:113": {"courses/math-grade-6/u06-5/d113.md": "6570dad5101e4512"}, "day:math-grade-6:114": {"courses/math-grade-6/u06-5/d114.md": "0b2ed7c089570542"}} -->
