STATUS: FAIL
Line: section math-grade-7 2.3

## Reader: clock (its own verdict: fail)

I read the full section plan, both pieces, the unit plan, the relevant course rules and data, and all three day pages. The standard schedules total 50 minutes, but the common repair allocation and the day 24 information exchange cannot run as specified with one teacher and 30 students. Both need revision before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u02-3.md:48,70,87,111,136` | FIRM | timing | The plan puts a five-minute common repair inside a five-minute opening that also reserves the first minute for returns. That is already 60 + 300 = 360 seconds against 300, before the separate retrieval and scan. `s02.md:121` requires five to ten minutes in the next teaching core while preserving retrieval. Days 23, 24 and 25 actually give the common repair about one minute each. The shorter paths retain this conflict. | Keep the opening for returns, private cues and retrieval. When more than a third miss, replace five minutes of parallel core practice with the common repair. On day 23 incorporate the dispenser reversal into the first five Teach minutes. On day 24 use five minutes of rule comparison, retaining the heater bridge and row tests. On day 25 use the first five Together minutes to compare starting quantities before the rate work. Specify the retained tasks on both short paths. |
| `u02-3.md:113`, `d024.md:53-61` | FIRM | one-adult | Together reserves 240 seconds for four turns, 60 for exchange and 180 for recording. That leaves 120 seconds. `Show: jot` requires reading written responses. Even one written request per student costs 30 × 5 = 150 seconds. The 30-second release brings the minimum to 240 + 60 + 180 + 150 + 30 = 660 seconds against 600. Checking both requests takes longer. | Have each student write each request during its turn. Start reading the two requests per student during the exchange and recording interval. Use minutes 5 through 9 for 30 × 2 × 5 = 300 seconds of reading while pairs exchange, record and verify labels. Reserve minute 10 for cues, the common correction if needed and release. Keep this arrangement on short days. |
| `u02-3.md:114,161` | SOFT | timing | The shorter calendar in `scope-and-sequence.md:155` folds ten minutes of day 25 into day 24 while preserving the five-minute bridge. The section gives no classroom allocation for that combination. Its ordinary 50 minutes plus the retained ten would take 60 minutes. The existing 40-minute route offers a feasible solution. | State that the compact calendar uses day 24's 40-minute classroom sequence plus ten minutes for the scale-and-rate choice before the exit. Name the two calculations and model choice retained from day 25. |

Counts: 2 FIRM, 1 SOFT.

Data fixes for the lead: In `handbacks.csv` rows 30-33, retain the existing opening allocations for returns and retrieval. Replace the common-repair directions in the notes with the five-minute core placements above. State that the two day 24 exit components share one return and one common repair.

For the layer above: none. `s02.md:121` already provides the necessary repair allocation.

For the layers below: Correct the day 23 and 25 opening scans, day 23 corrected-response scan, day 24 folded exit check and day 25 revised-label check. Carry the two section-level fixes into the affected day pages.

Checked / not checked:

- Walked the 50-, 45- and 40-minute classroom schedules, the one-child versions and the shorter-calendar combination. The course specifies five meetings a week. There is no once-a-week version.
- Checked the 15 heater sets, paired work, private record, repair papers, return schedules, preparation and marking allocations.
- Read the engine shape and relevant timing rules. Mechanical reports, question quality and other readers' assignments were excluded as directed.
- Timing estimates use the brief's stated allowances. No classroom trial, outside source or memory-based factual claim was used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: questions (its own verdict: fail)

I read the full section plan, opener, Heater readings cards, unit plan and relevant course and data rows. I solved the questions independently and compared the results with the keys and earlier work. Three FIRM findings remain. The section specifies a different answer check from the student task on day 23 and provides two independent practice questions whose answers students already hold. The three exit tickets have correct mathematics and defensible scoring criteria.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-7/u02-3.md:89` | FIRM | key | The section tells the teacher to check for 2 and 4 at inputs 6 and 12. The actual question `s02-P23-4` in `items.csv:238` gives inputs 15 and 30. Its correct outputs are 5 and 10, as `d023.md:52` confirms. The section's check cannot judge the table students are asked to make. | Replace “Check for 2 and 4 at inputs 6 and 12” with “Check for 5 and 10 at inputs 15 and 30.” Keep the multiplier 1/3. |
| `docs/courses/math-grade-7/u02-3.md:90` | FIRM | content | The independent edge check `s02-P23-8` repeats a solved case. `s01-P2-4` in `items.csv:65` already asks for the copy of 14 cm under factor 3/2. `u01-1/d002.md:44,62,66` establishes the factor, confirms 14 becomes 21 cm and explicitly leaves practice with students. Writing 1.5 instead of 3/2 leaves the same question and answer. This breaks the kit's answers-given-away rule 61. | Use a 19 cm edge enlarged by 1.5. The answer is 28.5 cm. Update the section, day, item, wrong answer and ledger together. |
| `docs/courses/math-grade-7/u02-3.md:138` | FIRM | content | The final independent check asks students to recover 13 cm from 208 m. `s02-P25-6` gives them 13 cm, and `s02-P25-10` explicitly tells them to turn back to that problem. `d025.md:56` also has students work backward before this check. They can copy the requested length without reversing a scale. The home path repeats the fault at `d025.md:85`. | Replace the final check with “A different edge represents 272 m at 16 m per cm. Find its drawing length. Show the reverse calculation.” Key 272 ÷ 16 = 17 cm. Keep the earlier 13 cm edge and its forward calculation. |
| `docs/courses/math-grade-7/u02-3.md:138` | SOFT | content | The runner calculation 242 ÷ 22 = 11 repeats the calculation in `s02-P18-8`, `items.csv:226`. Students who completed that notebook extension already have the numerical result. The new quantity and units still require interpretation, so this is weaker evidence of copying than the reverse-edge question. | Use 308 m at 22 m per minute, giving 14 minutes. Retain the separate 352 m case. Update the associated computation and reverse check. |

Counts: 3 FIRM, 1 SOFT

Data fixes for the lead:

- `items.csv`, `s02-P23-8`: change 14 cm to 19 cm, answer to 28.5 cm, `compute` to `19*15/10`, `value` to `28.5`.
- `wrongs.csv`, `s02-P23-8`: change `shown` to `28.5`, preserving error H.
- `ledger.csv:317`, Scale reminders on days 23 to 25: change “Enlarge 14 by 1.5” to “Enlarge 19 by 1.5.”
- `items.csv`, `s02-P25-10`: use the replacement prompt above, answer “272 m divided by 16 m per cm gives 17 cm,” `compute` `272/16`, `value` `17`.
- `wrongs.csv`, `s02-P25-10`: use `shown` `4352 cm`, `compute` `272*16`, `value` `4352`, preserving error B.
- For the optional runner change, update `items.csv` `s02-P25-7` to 308 m, 14 minutes, `308/22`, `14`. Update `s02-P25-8` to `208/13|F(14;308)`, keeping its existing values. Update `wrongs.csv` `s02-P25-7` to `6776 minutes`, `308*22`, `6776`.
- Retain the existing item IDs and raise versions for changed items and days.

For the layer above: none. The unit plan requires the scale and rate practice and reserves the exit cases. It does not require the problematic practice numbers.

For the layers below: carry the independent-case replacements into `d023.md:64` and `d025.md:62`, including their home paths through the existing item references. The day 23 Together question and day key already agree with each other. The days report lists additional findings originating on the days.

Checked / not checked:

- Checked all three exit questions, including their separately scored parts, against `s02.md:192-194`, the section plan, `days.csv`, `items.csv`, `wrongs.csv` and the reserved cases in `ledger.csv:312,314,316`.
- Checked the complete Heater readings card markup. The two cards supply complementary information. Their table contains readings and times without supplying the rises or fitted equation.
- Verified `sources.csv` rows 23A and 24A against [Comparing Relationships with Equations](https://im.kendallhunt.com/MS/teachers/2/2/8/preparation.html) and [Solving Problems about Proportional Relationships](https://im.kendallhunt.com/MS/teachers/2/2/9/preparation.html). Both support the adapted instructional purposes. The numerical scenarios are original practice data, including day 25 as recorded in `source-map.csv:152`.
- The skipped-row misconception is marked from memory in the section and `errors.csv:13`. Its mathematical example checks correctly. No finding depends on an unverified external fact.
- Mechanical checks, timing and hand-offs were excluded by the reader assignment. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read `u02-3.md`, `opener.md` and `heater.md` in full against the unit plan, applicable course rules, ledger rows and adjoining sections. The standard sequence preserves the three mathematical goals and exit tasks. Three broken promises remain in the repair arrangements, the shorter calendar and the transfer to graphing. The section needs a fix round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u02-3.md:48,58,87-90,111-114,136-140` | FIRM | handoff | `s02.md:121` requires a five-to-ten-minute repair in the next teaching **core** when more than a third miss, preserving retrieval. The section assigns the common repair to the warm-up instead. The written days give the previous exit one dedicated cue minute in each opening. Days 24 and 25 then give the returning group only one independent minute (`d024.md:65`, `d025.md:56`). `handbacks.csv:30-33` records only the openings. The promised five-minute core repair and a distinct second attempt are consequently missing for these routes. | Reserve independent minutes 1 to 5 on days 23, 24 and 25 for the largest remaining need, replacing parallel repetitions when many miss. Keep the opening return and individual cue, specify the fresh attempt and its check in minute five, and identify the work returning students omit. Preserve the heater table, first model choice and exits on every path. Record these slots in `handbacks.csv`. |
| `u02-3.md:159-161` | FIRM | lost | `scope-and-sequence.md:150,155,165` folds day 25 into day 24 on the 150-day calendar. It requires ten minutes of scale-and-rate choice inside the engineering application and retains the five-minute bridge. Neither the section plan nor either day supplies this route. The existing day 25 return of the tank slip would also disappear. | Add a combined-day plan with 5 opening, 5 bridge, 10 information exchange, 15 independent heater work including the model limit, 10 scale-and-rate choice and 5 tank exit. Use the first independent scale/rate pair and its model choice, followed by both day 25 questions as independent practice with feedback. Name the cards and slips, return both sets of evidence at the next meeting, and specify the resulting repair priorities. Carry this route onto the affected day pages. |
| `u02-3.md:17` | FIRM | handoff | The plan explicitly sends day 25's labeled pairs to section 2.4 **for plotting**. `d025.md:62` saves them. The receiving plan acknowledges model decisions at `u02-4.md:17`, but its day 26 plotting uses new panel counts (`:95-98`), and days 27 to 29 use wire, copies and robots (`:119-123,143-145,166-169`). No receiving task plots the saved pairs. | Identify the saved centimeter/meter pair and the minute/meter pair on day 25. In section 2.4, give them a named plotting step on separately labeled axes, for example within day 26's five-minute comparison of counts and continuous lengths. Explicitly retrieve the notebooks and preserve the panel plot and coordinate retrieval. |

Counts: 3 FIRM, 0 SOFT.

**Data fixes for the lead**

- Add `handbacks.csv` routes `22,23,s02-X22,On your own,5,B`, and `23,24,s02-X23,On your own,5,A`, with the corresponding retry and check described in `note`.
- Add `24,25,s02-X24a,On your own,2,C` and `24,25,s02-X24b,On your own,3` with a note assigning the appropriate A or C correction, combining the five minutes for a single need. Keep the existing opening returns and distinguish those from the independent retries.
- Record the saved labeled pairs in `materials.csv` with `made_day=25`, `used_days=25 26`, `kept_in=notebook`, `per=student`, `scored=no`. Name them on both pages.

**For the layer above**

`days.csv:26` and `scope-and-sequence.md:140` allot day 25 all 45 core minutes as major work. `s02.md:26,230` explicitly subtracts three geometry minutes, producing 42 on day 25 and 762 for the unit instead of 765. Reconcile those records. If retaining the unit plan's classification, change the day 25 allocation to 42 major minutes and the unit numerator to 762, then refresh the dependent totals. The section cannot make both allocations true.

**For the layers below**

The separate days report identifies the mismatched day 23 table, unrecorded change-sheet return, incomplete day 24 home materials and sentence frame, day 25 error C repair, and discrepancies in alternate-room, printed-ticket and 45-minute instructions. The three section findings above are counted only here.

**Checked / not checked**

- Checked all section pieces, planned parts, contrasts, retrievals, questions, supports, credits, exit shapes, paper routes and the applicable course and unit promises.
- Checked the adjoining plans, day 22's exit and Tomorrow, and the existing section 2.4 repair sheet. Day 26 has no written day page yet.
- Both requested `dayshape.py report` commands found zero days or plans off their engine.
- The full `lesson.py check` stopped because the read-only sandbox has no usable temporary directory. `frame.py check math-grade-7` passed, and the scoped `lesson_course.py` check with printing disabled reported zero failures across the three days and both pieces.
- This was the assigned handoff read. Independent timing, blind solving and external source verification belong to the other reads. No finding rests on outside information or memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-7:2.3": {"courses/math-grade-7/u02-3/heater.md": "6923750cd719c183", "courses/math-grade-7/u02-3/opener.md": "60ac78d723314b0f", "docs/courses/math-grade-7/u02-3.md": "520a436fd63e4f27"}} -->
