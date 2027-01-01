STATUS: FAIL
Line: section math-grade-6 8.1

## Reader: clock (its own verdict: fail)

I read the section plan, all nine supporting pieces, the unit plan, the relevant course rules and ledger rows, and the incoming papers from section 7.6. The section needs a timing revision before the final read. Day 142's opening cannot accommodate the required hand-back and individual measurement check. The marking allowance for day 143 also falls short. Both problems affect the full and shortened lessons.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-6/u08-1.md:79 | FIRM | timing | The opening and zero check have 120 seconds. `handbacks.csv:158` reserves 60 seconds for reading the Changed card and filing both packets. Checking 30 starting positions costs another 30 × 3 = 90 seconds. That is 150 seconds before asking the opening question, demonstrating the next centimeter or correcting a shifted start. `d142.md:34` makes the conflict explicit by giving the ruler review just 60 seconds. The 45-minute path retains this entire block. | Repartition the five minutes. Allow 60 seconds for the folder, 20 for the question and modeled zero check, 45 for three readings, 15 to mark the starting point and variable on one response, 150 for one combined check of 30 responses at five seconds each, and 10 for the correction. During the scan have students check the three recorded endpoints against the displayed ruler and mark the shortest and longest. Update day 142 to match. |
| docs/courses/math-grade-6/u08-1.md:64,94; courses/math-grade-6/u08-1/d143.md:93 | FIRM | timing | E143 requires a plot on one face and two written responses on the other. Even grouping the repeated dots into one look, checking three occupied positions and the intervening scale takes 4 × 3 = 12 seconds. Reading the exclusion reason and caption takes at least 2 × 5 = 10 more. That is 30 × 22 = 660 seconds, already 11 minutes against 10, before turning, sorting, circling a cue, writing a retry number or filing. | Give E143 30 seconds per student, 15 minutes total. Reserve 12 seconds for the plot, 10 for both notes and eight for handling, feedback and filing. Change day 143's `mark_min`, Tomorrow, the section's general marking instruction and `opener.md:18` together. |
| docs/courses/math-grade-6/u08-1.md:15,62; data/plans/math-grade-6/materials.csv:257-258 | SOFT | other | Both marked unit 7 packets exist and are prefiled, so the return can run. Their material rows end on day 141, however, and the day 142 header omits both. The family note also exists but lacks a corresponding materials row. | Extend both packet rows through day 142, list both packet titles in day 142's materials, and register the existing family note for its day 142 distribution. |

Counts: 2 FIRM, 1 SOFT

Data fixes for the lead: In `materials.csv`, change `Courtyard plan.used_days` to `139 140 141 142` and `Short responses F1 to F9.used_days` to `140 141 142`. Add `Unit 8 family note,142,142,take-home folder,student,Send both languages through the usual class channel.,no`. No changes to the scheduled hand-back minutes are needed.

For the layer above: none

For the layers below: Correct the day 142 opening and day 143 marking allowance above. The days report identifies additional scan and independent-work timing faults.

Checked / not checked:

- Checked the 50-minute and 45-minute schedules, the five-minute extensions, the home schedules, the paper alternatives, preparation, marking and the availability of the named materials.
- Checked the day 141 Changed cards, both returned packets and the readiness graphs against their originating pages and the hand-back and material rows.
- The course meets five times weekly. There is no separate once-a-week route for these days.
- Ran the course shape lookup. Mechanical gates, question validity and cross-page promise review were outside this reader's assignment.
- Timing estimates use the brief's minimum checking rates and explicitly stated planning estimates. No classroom trial, outside source or memory-derived finding is claimed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all nine non-day pieces, the unit plan and the relevant course and data rows. I checked the questions against the supplied records, drawings and answer requirements. Three FIRM findings concern answers already available to students, including the repeated use of the same guided plots for independent work. The three exit drawings and data sets agree with their intended answers.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `strip-record.md:12-18`, `u08-1.md:79` | FIRM | key | On the fallback route, the sheet prints 14, 18 and 23 centimeters immediately below the three blanks. The entire answer required by `s08-P142-2` is that same ordered list. A student can fill every blank without reading a measurement. This breaks `lessons.txt:54,69`. | Replace the ordered fallback list on the student sheet with three drawings of strips against labeled centimeter scales, starting at zero and ending at 14, 18 and 23. Leave the endpoints unannotated. Keep the numerical answers in the teacher key. Make the same change on `d142.md:150-156` and use the drawings for the home fallback. |
| `u08-1.md:50-52,102`, `opener.md:25-27`, `bands.md:16-21` | FIRM | key | The day 144 B and D retries reconstruct answers students already produced on their saved day 143 band plot. That plot has two dots at 16 and two at 19, precisely the finished B retry. Its axis already places 18 between 17 and 19, precisely the D retry. The saved page is in the student's folder. This breaks the changed-case rule in `lessons.txt:60-61`. | Keep the original error demonstrations. For B, use 36, 36 and 39 centimeters, then add another 39. For D, mark 51, 52 and 54 centimeters, then insert 53. Change the repair column, opener, corresponding data rows and day 144 prompts and keys together. |
| `u08-1.md:120-122`, `twin.md:12-28` | FIRM | key | Teach, Together and On your own all use the same two drawings. Students have already marked the peaks or gap and traced matching positions before being asked where those same widths bunch. The independent question adds counts, but the location comparison has already been guided on the identical case. This breaks the explicit new-case requirement in `lessons.txt:60`. | Keep Twin plots for independent work. Give Teach and Together a separate pair of ruler-width plots at 40 through 44 centimeters with stack heights `1, 1, 6, 1, 1` and `1, 4, 0, 4, 1`. Have students mark those plots on scrap. Introduce Twin plots for the first time in independent work. Give the home route the same separate guided pair. Update the guided key and remove the instruction to mark a peak or gap from the independent sheet. |

Counts: 3 FIRM, 0 SOFT

Data fixes for the lead:

- `errors.csv:117`, error B, change `if_many` to “On 144 match marks to 36, 36 and 39 centimeters. Add another 39 and draw its own dot.”
- `errors.csv:119`, error D, change `if_many` to “On 144 mark 51, 52 and 54 centimeters at equal unit intervals. Insert 53.”
- `items.csv:1752`, `s08-P144-5`, replace 16 and 19 with 36 and 39 throughout the stem, answer, steps and meeting sample. Retain four marks and the existing calculation.
- `items.csv:1754`, `s08-P144-7`, replace 16, 17, 19 and 18 with 51, 52, 54 and 53 respectively throughout the stem, answer, steps and meeting sample.
- `items.csv:1750-1751`, `s08-P144-3` and `s08-P144-4`, identify the separate guided plots. For `s08-P144-4`, key a peak at 42 on the first plot and peaks at 41 and 43 or a gap at 42 on the second. Retain acceptance of one valid feature per plot. Update the corresponding wrong example in `wrongs.csv:1769` to “Both peak at 42.”
- Add a `ledger.csv` case for the separate guided pair, with the widths, frequencies, ruler method and centimeter units. Keep the existing Twin plots case for independent work.

For the layer above: none

For the layers below: The repeated cases above also affect days 142 and 144. Additional question and key findings appear in the days report.

Checked / not checked:

- Checked all section pieces, including both languages of the family note, the readiness directions and the record sheet. Read the SVG code for the sticker cards, bar graph, blank grid, Twin plots and Display 144.
- Verified the mathematical source mapping against [6.8.1, Got Data?](https://im.kendallhunt.com/MS/teachers/1/8/1/preparation.html), [6.8.2, Statistical Questions](https://im.kendallhunt.com/MS/teachers/1/8/2/preparation.html), [6.8.3, Representing Data Graphically](https://im.kendallhunt.com/MS/teachers/1/8/3/preparation.html), [6.8.4, Dot Plots](https://im.kendallhunt.com/MS/teachers/1/8/4/preparation.html) and [6.8.5, Using Dot Plots to Answer Statistical Questions](https://im.kendallhunt.com/MS/teachers/1/8/5/preparation.html).
- The paper-object data are invented practice cases. Their values were checked against the local records and by calculation. The predicted student errors are identified as from memory in the plan and error register.
- No unsafe question or disclosure request found. Mechanical checks, timing and handoffs were outside this reader's assignment. No rendered pages were opened.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all nine pieces, the unit plan, the relevant course rules and CSV rows, and the sending and receiving instructions for this section. The three exit questions agree with their item rows, and the planned mathematical sequence is intact. Two discrepancies in the records teachers use for returns and repairs need correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `materials.csv:257-258`, `u08-1.md:15`, `d142.md:17,28,34` | FIRM | handoff | The section promises the return of both marked unit 7 packets on day 142. Day 141 promises the same return at `d141.md:140`. Both materials rows end at day 141, and the receiving materials list names neither packet. A teacher preparing from that list would have the Changed card but could miss both scored originals. | Add 142 to both materials rows and name **Courtyard plan** and **Short responses F1 to F9** in day 142's materials. Keep their return in the existing first minute alongside the Changed card. |
| `wrongs.csv:1679`, `errors.csv:131`, `u08-1.md:53`, `opener.md:28` | FIRM | handoff | The E143 error P correction directs the teacher to label a second reading of 12 centimeters. The section plan, error register, opener and `items.csv:1755` all specify 21 centimeters. These give different assignments for the same repair. | Change the E143 error P note to “Restore the ruler label and annotate a fresh reading of 21 centimeters.” Keep the existing day 144 item and key. |
| `u08-1.md:62`, `materials.csv:330` | SOFT | other | The section stores scrap squares in the unit envelope. The Pile counters row stores them in private folders for reuse on days 147 and 148. Both locations are feasible, but the transfer is unstated. | Say that spare squares stay in the unit envelope and students file their own counters after day 143 for reuse on days 147 and 148. |
| `readiness.md:10`, `opener.md:14`, `d141.md:184`, `u07-6/readiness.md:8` | SOFT | handoff | The receiving instructions call the paper **Graph sheet**, while the actual printed heading is **Graphs for the next unit**. The day and reverse-side reference identify the correct sheet, so the return remains possible. | Introduce it as “Graphs for the next unit, the Graph sheet on the reverse of day 141” in both receiving pieces. |

Counts: 2 FIRM, 2 SOFT.

**Data fixes for the lead**

- `materials.csv:257`, Courtyard plan, change `used_days` from `139 140 141` to `139 140 141 142`. Preserve `scored = yes 141`.
- `materials.csv:258`, Short responses F1 to F9, change `used_days` from `140 141` to `140 141 142`. Preserve `scored = yes 141`.
- `wrongs.csv:1679`, `item_id = s08-X143`, `error = P`, replace `note` with “Restore the ruler label and annotate a fresh reading of 21 centimeters.”

**For the layer above:** none.

**For the layers below**

- Correct the day-page findings in the days report, especially the competing repair assignments and the missing readiness comparison step.
- Correct the sending instruction at `u07-6/d141.md:140` from “five minutes of day 143 Teach” to “the first five minutes of day 143 Together.” The receiving section plan at `u08-1.md:101`, `handbacks.csv:159` and `d143.md:40-44` agree on Together. Preserve the original groups-of-four and red-plus-yellow repair before the transfer to groups of five.
- Day 154's plan at `u08-4.md:139` reserves ten minutes to complete the day 143 summary using the same six observations. Its day page was absent at the time of this read. Verify the actual return when that page is written.

**Checked / not checked**

- Read all nine pieces, including the printed bar heights, band readings, sticker counts, Twin plots, Display 144, bilingual family note, readiness instructions and Statistics record.
- Traced P1a through P1h and F1 into section 8.5, and checked the record's component headings against the assessment rows.
- Checked the relevant days, parts, materials, handbacks, errors, wrong answers, items, ledger and source-map rows.
- Both `dayshape.py report` commands returned zero engine findings. The plan report checked 131 teaching days.
- The ordinary `lesson.py check` stopped because no writable temporary directory was available. The read-only rerun with browser printing disabled reported zero failures on all nine section pieces. `frame.py check math-grade-6` reported zero failures.
- Printed pagination was not verified. No outside source was required for this handoff read. No finding rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:8.1": {"courses/math-grade-6/u08-1/bands.md": "61a0d2f25a3c548b", "courses/math-grade-6/u08-1/display-144.md": "f46b7c02b501ed7c", "courses/math-grade-6/u08-1/family.md": "19a8305e00a5db70", "courses/math-grade-6/u08-1/opener.md": "9b9ed93dcba0e01d", "courses/math-grade-6/u08-1/readiness.md": "2b225295aea6e3f0", "courses/math-grade-6/u08-1/record.md": "bcdd5a6eb3a4b3f2", "courses/math-grade-6/u08-1/stickers.md": "0fbf7a46ed75d0ea", "courses/math-grade-6/u08-1/strip-record.md": "4933aa4c8484ecb5", "courses/math-grade-6/u08-1/twin.md": "335694e88a8b721c", "docs/courses/math-grade-6/u08-1.md": "abaf38783ba55fe2"}} -->
