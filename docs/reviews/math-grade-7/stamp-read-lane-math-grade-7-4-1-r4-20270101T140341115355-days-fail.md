STATUS: FAIL
Line: days math-grade-7 47-50

## Reader: clock (its own verdict: fail)

I read days 47 to 50 in full, their section plan and pieces, the unit plan, the relevant course rules and CSV rows. I traced the 50-minute and 45-minute paths for one teacher and 30 students, including the repair branches, paper handling, preparation and marking. The scheduled totals fit both paths. One recurring problem prevents a pass. Several timed stretches leave quick finishers without assigned work for at least two minutes before the next signal.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d047.md:46, d048.md:48, d049.md:52, d050.md:44 | FIRM | timing | The brief requires work for the fastest student until the next signal. On day 47 the bracket scan takes 30 × 2 × 3 = 180 seconds. A student allowing 30 seconds apiece to multiply and label the two familiar area products has 180 − 60 = 120 seconds unassigned. On days 48 and 49 the final three minutes alone are respectively 91 ÷ 7 with a reverse check and 12 × 7 with a reverse unit check. Even allowing 10 seconds to read, 25 to calculate and label and 25 to check leaves 180 − 60 = 120 seconds each day. On day 50 the opening sketch gets 210 seconds. Allow 15 seconds to read, 40 to sketch two squares, 15 to mark the side factor and 20 to quarter the larger square and write the area factor. That leaves 210 − 90 = 120 seconds before the scan. All four stretches survive the short path. These are quick-finisher estimates, not measured classroom times. | Give each stretch a visible continuation using the same paper. Day 47, have students recover each missing side by dividing the area by the other side and check against both labels. Day 48, have them build and reverse-check a scale table for original edges 11, 13 and 15 at factor 7. Day 49, have them draw aligned length and mass scales through zero, 7 cm and 84 g, then recover the unit rate and check another point. Day 50, have them draw the two possible rectangles obtained by doubling just one side and mark how many original squares fit each. Keep the scheduled scans and checks. Put any new questions and keys in the item ledger. |
| d047.md:30, d048.md:30, d049.md:30, d050.md:30 | SOFT | one-adult | The missing-slip branch requires five supervised minutes before the opening return. The stated preparation already uses 6 + 3 = 9 minutes. Running the two jobs consecutively takes 14 minutes before class, plus any marking of late submissions. The pages give a desk and a duration, but leave the additional attendance window implicit. | State that the five supervised minutes are a separate makeup window before the opening return. Reserve the outstanding slips’ share of marking time for checking them before feedback. Say how to keep the answers covered for a student who arrives too late for that window. |
| d048.md:40, d049.md:46 | SOFT | one-adult | Both five-minute checks use 120 seconds to attempt and 30 × 5 = 150 seconds to scan. Only 30 seconds remain for confirmation and correction. With ten misses, even two seconds per private point leaves ten seconds for confirmation and no travel allowance beyond the pointing time. This is possible if the teacher points during the walk. | Direct the teacher to point to the missing whole or mismatched interval during the five-second inspection. Reserve the last 30 seconds for the common confirmation or whole-class correction. |
| d047.md:18–20, d048.md:18–20, d049.md:18–20, d050.md:18–20, materials.csv:82–88 | SOFT | other | The work pages, day keys and board covers are named on the days and the work pages have source text. The materials rows cover stationery, records, tickets and special supplies but do not explicitly account for those printed or displayed pages and covers. The lessons can run from the named pages and plain-paper supplies. | Add the work pages and teacher display supplies to the existing materials notes, including the different distribution on day 47. |

**Counts: 1 FIRM, 3 SOFT.** Repeated findings counted once above.

| Day | FIRM affecting day | SOFT affecting day |
|---|---:|---:|
| 47 | 1 | 2 |
| 48 | 1 | 3 |
| 49 | 1 | 3 |
| 50 | 1 | 2 |

**Data fixes for the lead:**

- `materials.csv`, `percent stationery`, append to `note` “Display the student work page in stages on day 47. Give one work page per student on days 48 to 50. Use plain paper for board covers.”
- `materials.csv`, `percent record`, append to `note` “Keep the generated day key and the section opener at the teacher’s desk on days 47 to 50.”
- Add practice rows for the new continuation questions if adopted. Preserve the existing exit and repair rows and their minutes.

**For the layer above:** none. The section allocations permit the additional independent checks inside their existing blocks.

**Checked / not checked:**

- Checked every scheduled part on both classroom paths. The full schedule totals 5 + 15 + 20 + 5 + 5 = 50 minutes. The short schedule totals 1 + 3 + 15 + 5 + 11 + 5 + 5 = 45 minutes.
- Checked the opening returns, scans, simultaneous partner turns, row distribution and collection, five-minute repairs, continuing cases, record entry and paper availability. The first repair results take at most 30 × 10 = 300 seconds to enter. Older flags take at most 30 × 5 = 150 seconds inside the separate three-minute allowance.
- Checked all four home paths at 38 minutes each and the five-minute extensions. The course meets five times weekly. No separate once-a-week path applies.
- Checked preparation and the stated marking allowance of 30 × 20 = 600 seconds per day. No additional safety fault found.
- Ran `python -X utf8 scripts/dayshape.py shape --course math-grade-7` for the course timing rules. Mechanical reports, question quality and cross-page promise audits were assigned to the other readers.
- Timing estimates are desk calculations. No classroom trial, print rendering or outside source verification was performed. No finding relies on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read all four days in order, the section plan and every associated piece, the unit plan, and the relevant course records. I solved the student questions, including the alternative practice, retries and home versions, and compared them with their keys and earlier teaching. All four exit calculations are correct. Five findings prevent a pass. One home prompt supplies part of its answer, two repair questions supply the explanation they seek, and two independent synthesis tasks return to answers already available to students.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/math-grade-7/u04-1/d047.md:78` | FIRM | key | The home direction says to ask “why each share holds.” Item `s04-P47-4` asks students to decide whether each shaded percentage changes or stays the same. The parent's question gives that decision away before the child answers. This breaks `lessons.txt:54,66`. | Replace the direction with “Ask what happens to both areas and whether each shaded percentage changes. Ask how the drawing supports the answer.” Keep the unchanged-share conclusion in the parent's key. |
| `data/plans/math-grade-7/items.csv:707` | FIRM | key | `s04-P48-7` asks which amount is the whole and why. Its opening sentence already says “3/5 L total including 9/50 L of color.” The key accepts that same statement as the explanation. Students can copy the explanation without deciding how to use the inclusive total. This breaks `lessons.txt:54,66,69`. The numerical rates still require calculation. | Retain the liquid table at `d048.md:111-113`. Ask students to find both rates, name the whole and explain why adding the two table entries would give the wrong divisor. Require the explanation that adding counts the color twice. |
| `data/plans/math-grade-7/items.csv:747` | FIRM | key | `s04-P49-11` supplies “A 4/5 L total includes 1/5 L of ink.” Its requested explanation of the whole is keyed as “All 4/5 L includes the ink.” The continuing repair therefore gives away the explanation it is supposed to recover. This breaks `lessons.txt:54,66,69`. | Retain the quantities. Ask for both rates and why using 3/5 L as the divisor would answer a different question. Accept an explanation that 3/5 L is the non-ink portion and that the requested comparison uses the entire 4/5 L. Update the reveal at `d049.md:58`. |
| `courses/math-grade-7/u04-1/d049.md:52-58,129` | FIRM | content | Students outside the ink group must independently recover the original feed time. `s04-P49-4` already prints 2/5 minute, line 52 has students multiply back, and line 58 checks that same 2/5 minute. Students can copy the requested result from the question they still hold. The full-day second feed also leaves two possible starting times. This breaks `lessons.txt:54,60`. | Give a new distance at the first feed's rate. Ask students to use their seconds per meter to find the time for 11/6 m and check in minutes. Expect `(360/11) × (11/6) = 60` seconds, or 1 minute. Put the new item on the student page and use it on both schedules. |
| `courses/math-grade-7/u04-1/d050.md:54-58,124` | FIRM | content | The teacher confirms the path's two fractional coordinate pairs and both equations at line 54. The next individual practice asks students to recover those same two lengths with the graph still out. Both results, 2/9 and 4/9 m, were just supplied and remain on the graph. This breaks `lessons.txt:54,60`. | Keep the reverse-rule task and the same path, but give new areas of 12/7 and 16/7 m². Ask students to calculate and check both lengths. Expect `(7/18) × (12/7) = 2/3` m and `(7/18) × (16/7) = 8/9` m. Use the new item on both schedules. |
| `data/plans/math-grade-7/items.csv:579` | SOFT | key | `s04-P47-5` asks what dimension remains. The original banner already labels the 4/5 m side in `banners.md:14`. The requested division is meaningful, but a student can supply the final dimension from the drawing without demonstrating it. | Require students to show the combined shaded width and the labeled division before naming the remaining dimension. Retain the existing calculation and accept equivalent exact forms. |
| `data/plans/math-grade-7/items.csv:709` | SOFT | key | `s04-P49-7` explicitly asks students to multiply the rates. The answer, look-fors and successful sample call them reciprocals and say the units cancel, but omit the product. `d049.md:42,77-78` explicitly expects that product. The mathematical conclusion is implicit, but the successful sample is incomplete under `lessons.txt:71`. | Include `(3/2 kg/m) × (2/3 m/kg) = 1` in the answer and successful sample. In the look-fors, accept a written or verbal explanation that reciprocal numerical factors give one and reciprocal units cancel. |
| `data/plans/math-grade-7/items.csv:595` | SOFT | key | `s04-P50-4` requires a ray from zero in its look-fors. The classroom direction at `d050.md:52` supplies that requirement, but the item itself says only to plot the pairs. The home direction at line 79 also checks the three pairs without expressly asking for the ray. | Add “Draw the ray from the origin through the three points” to the stem. Keep the present graph criterion and allow any equivalent correctly labeled scale. |

**Counts: 5 FIRM, 3 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 47 | 1 | 1 |
| 48 | 1 | 0 |
| 49 | 2 | 1 |
| 50 | 1 | 1 |

**Data fixes for the lead:**

- `items.csv`, `s04-P47-5`: change the stem to “Invented for practice. Use the original rectangle before doubling. Show the combined width of its shaded bands. Divide its shaded area by that width, showing units. What dimension remains?” Retain the answer and computed value.
- `items.csv`, `s04-P48-7`: change the stem to “Invented for practice. Read the liquid table. Find liters of color per liter of liquid and the percent that is color. Name the whole. Why would adding the two table entries give the wrong divisor?” Append “Adding the entries would count the color twice” to the answer. Retain `3/10|30`.
- `items.csv`, `s04-P49-7`: add the unitless product of one and its explanation to `answer`, `steps` and the successful `samples` entry. Retain the two existing rates.
- `items.csv`, `s04-P49-11`: change the final sentence to “Which amount is the whole? Why would dividing by 3/5 L answer a different question?” Add to the answer that 3/5 L is only the non-ink portion. Retain `1/4|25`.
- `items.csv`, new `s04-P49-12`: day 49, practice 12, `7.RP.A.1`, `m7-unit-rate-fractions`, judged `key`. Stem “Invented for practice. Use the first feed's seconds per meter for 11/15 m in 2/5 minute. How long would 11/6 m take? Show seconds and check in minutes.” Compute `(360/11)*(11/6)|60/60`, value `60|1`. Answer “60 seconds, or 1 minute.”
- `items.csv`, `s04-P50-4`: append the ray direction specified above. Retain the existing answer and look-fors.
- `items.csv`, new `s04-P50-12`: day 50, practice 12, `7.RP.A.1`, `m7-unit-rate-fractions`, judged `key`. Stem “Invented for practice. Use the reverse path rule to find the lengths for areas of 12/7 and 16/7 square meters. Check both with the forward rule.” Compute `(7/18)*(12/7)|(7/18)*(16/7)`, value `2/3|8/9`. Answer “2/3 m and 8/9 m. Multiplying each by 18/7 restores 12/7 and 16/7 square meters.”
- Add corresponding case entries to `ledger.csv` for the new feed distance and path areas. Update the existing liquid and ink case notes at lines 2140 and 2143 to include the reasoning being checked. Preserve existing item IDs and increment versions on changed items and days.

**For the layer above:**

- `docs/courses/math-grade-7/u04-1.md:161,164,187,190`: specify the fresh feed distance and path areas proposed above for reverse practice. The existing plan calls for reverse checks but does not require reusing the original inputs. These substitutions retain both intended skills. No unit-plan, progression or `days.csv` goal change is needed.

**Checked / not checked:**

- Checked every question on days 47 through 50, including the spoken prompts, alternative practice, extension, independent repairs, Partners, exits and home routes. Checked the actual SVG in `banners.md:14`. Its four square bands and five rectangular bands are equally partitioned within their respective designs, and its dimensions agree with the calculations.
- Exit 47 was taught at `d047.md:36,40,46,52-54`. Checked the Mixture master and preceding banner work. The new calculation gives 2/5 L per liter and 40%. Identifying the inclusive total from the table is part of the requested reading.
- Exit 48 was taught at `d047.md:52-54` and `d048.md:40-42,48-50`. Checked the returned banners, subdivisions, enlargement and liquid retry. The new areas give 1/2 per one and 50 per hundred, with square units canceling.
- Exit 49 was taught at `d049.md:36,40-46,52,60`. Checked the conversion examples, reciprocal example, feed comparisons and ink practice. The cart gives 5/6 km/h and 6/5 h/km.
- Exit 50 was taught at `d047.md:54` and `d050.md:36,46,52-54`. Checked the path, graph, square comparison and tile practice. The first strip's area row is 3/8, 3/4, 3/2 m². Its rate exceeds 5/4 m² per meter.
- Checked earlier teaching of fraction division, the reference whole, length conversion, inverse rules, scale factors, coordinate pairs and diameter. Checked relevant `days.csv`, `items.csv`, `wrongs.csv`, `parts.csv`, `ledger.csv`, `materials.csv`, `sources.csv` and `source-map.csv` rows. The invented quantities were verified by calculation.
- Verified the three cited preparation narratives against source rows 47A, 49A and 50A: [Lots of Flags](https://im.kendallhunt.com/MS/teachers/2/4/1/preparation.html), [Ratios and Rates With Fractions](https://im.kendallhunt.com/MS/teachers/2/4/2/preparation.html) and [Revisiting Proportional Relationships](https://im.kendallhunt.com/MS/teachers/2/4/3/preparation.html). Day 48 is recorded as original in `source-map.csv:159`.
- From memory: the prediction that students reverse rate direction is marked that way in `errors.csv:39`. No finding depends on that prediction being empirically established.
- Ran the read-only day-shape lookup. Mechanical gates, timing and hand-off judgments were left to the other readers as directed. No generated pages, earlier reports or repository history were opened. No files were changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 47 through 50 in order against the unit and section plans, all seven section pieces, the relevant course records and the adjoining days. The four exit questions match the section plan, and all four exits have first and second repair opportunities. Three FIRM findings remain in the handoffs, retrieval evidence and practice records. The days need another contributor read after repair.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d047.md:36 | FIRM | handoff | The returned plaza slip directs students to “correct two labels.” `items.csv:529` explicitly establishes the width as correct and asks students to correct only the map length. `d046.md:97-99` and `handbacks.csv:133` promise a correction to one pair of corresponding measurements. Changing both labels would destroy the trusted reference. | Replace the opening instruction with “In 60 seconds open the plaza slip, keep the trusted width pair, correct the map length using the marked cue and file it.” |
| d049.md:36 | FIRM | lost | `u04-1.md:157,202` promises that everyone shows the ribbon conversion. The teacher scans only the mark under the divisor while students calculate the rates. No subsequent instruction has everyone show the conversion. A student who divides correctly but converts incorrectly passes the only scan. | Have everyone write and show the converted rate in centimeters per minute. Scan that result while students check it against the meter rate. Use the existing feedback minute to restore the conversion for a miss. Keep the same evidence on the short path. |
| d049.md:58,129 and d050.md:58,124 | FIRM | lost | The parallel synthesis tasks promised at `u04-1.md:161,187` are independent calculations printed directly in prose, without their own item rows. `LESSON-DAY.md:54-56,291-294` and `DEFAULTS.md:10` require those questions and keys in data. `items.csv:590` asks for a comparison, and `items.csv:595` asks for five representations. Neither contains the additional reverse calculation. Day 49 also leaves students choosing between two feed records, though the teacher checks only the first. | Add the two practice rows specified below. Reference them in the teacher and student synthesis directions, retaining the existing two-minute alternatives on both schedules. |
| d047.md:30,50 | SOFT | handoff | `u04-1.md:18` names the course representation notes and corrected section 3.3 work as inputs to the first group. The day keeps the course record nearby and selects the map group from the exit, but leaves the use of those earlier corrections implicit. | During setup, compare the flagged plaza papers with the representation notes and corrected work to choose the group's starting cue. Keep unresolved circle needs separate. |
| d047.md:70-78 | SOFT | handoff | `u04-1.md:211` gives the parent the second design and a prediction question. The home version supplies both outlines and the banner sheet's prediction space, but the parent's explicit area question follows the comparison. | Have the parent sketch the rectangle and ask which design will have more shaded area before the child calculates. Revisit the prediction during the existing comparison. |
| d049.md:54,60 | SOFT | handoff | `u04-1.md:161` and `ledger.csv:534` name the exchange of labeled columns. The day keeps the columns available and asks partners to trace units, but never explicitly tells them to exchange columns. | At the start of the partner turns, have partners exchange their labeled columns and identify the input and output units on each other's work. |
| d050.md:52-60 | SOFT | handoff | `u04-1.md:194` names a teacher reading of the written explanation for fixed width, the unit point and matching units. The task and numerical check contain those features, but the direction to inspect the student's explanation is implicit. | During the existing independent work and check, explicitly inspect the written explanation for those three features. |
| d050.md:30,92 | SOFT | handoff | The continuation is supplied in `opener.md:25-41`, which explicitly replaces the corresponding steps on days 51 and 52. However, `d051.md:48,52,114` still presents the ordinary table work and single-strip retry, and `d052.md:23,61` omits the earlier opener from its dependencies and directions. A teacher starting from those pages could miss the replacements. | In day 50's Tomorrow, explicitly identify the three replacement slots and direct the teacher to keep the opener with both receiving pages. At the next section's own edit, add matching pointers to those pages and the missing day 52 dependency. |

**Counts: 3 FIRM, 5 SOFT.** The repeated missing-item finding is counted once where it starts.

| Day | FIRM | SOFT |
|---|---:|---:|
| 47 | 1 | 2 |
| 48 | 0 | 0 |
| 49 | 2 | 1 |
| 50 | 0 | 2 |

**Data fixes for the lead**

Add these two rows to `data/plans/math-grade-7/items.csv`. Both have `stretch=4`, `unit=4.1`, `check=practice`, `n=12`, `code=7.RP.A.1`, `judged=key`, `skill=m7-unit-rate-fractions`. Use the stem without the introductory practice label, prefixed with `Shape:`, for `practice`. Leave the remaining optional fields blank.

- `s04-P49-12`, day 49. Stem “Invented for practice. Use the seconds per meter you found for the 11/15 m feed. Recover its original time in seconds and check it in minutes.” Answer “The original time is 24 seconds, or 2/5 minute.” Compute `(360/11)*(11/15)|24/60`, value `24|2/5`.
- `s04-P50-12`, day 50. Stem “Invented for practice. Use your reverse path rule to recover the lengths for the original and doubled areas in your table.” Answer “The lengths are 2/9 m and 4/9 m.” Compute `(7/18)*(4/7)|(7/18)*(8/7)`, value `2/9|4/9`.

No handback or material row changes are needed.

**For the layer above:** none. The section opener supplies the otherwise missing cross-section repair instructions. Its explicit replacement directions resolve the apparent conflict with the ordinary day 51 and 52 activities.

**Checked / not checked**

- Read the section and unit plans, all seven pieces, the four days, relevant course rules and CSV rows, day 46's exit and Tomorrow, and the receiving work on days 51 and 52.
- Matched all 46 existing section item IDs to page or opener references. Verified all four exit stems against the section plan and the Mixture master against its item row.
- Matched the one-minute returns, five-minute first repairs and accompanying practice papers to `handbacks.csv:133-146`. Checked the separate second attempts for Mixture, banner, cart and fabric on days 49, 50, 51 and 52 respectively.
- Checked materials, home and other-room substitutions, short-path omissions, retained exit tickets and the course's shorter calendar.
- Both verbose dayshape reports found zero engine faults. The day 47 NOTE about 21 is informational. The header identifies kit 21.
- The full filtered `lesson.py check` stopped because the sandbox had no writable temporary directory. The read-only `lesson_course.py math-grade-7 47 50` check with printing disabled reported zero failures across all four days and seven pieces. `frame.py check math-grade-7` reported zero failures.
- Verified the proposed compute expressions with `plan.compute`. Printed layout, independent timing feasibility and blind question solving were outside this reader's assignment.
- No outside research was needed for this handoff read. The prediction of error A is marked “From memory” in `errors.csv:39` and `s04.md:113`. No finding relies on that prediction's empirical frequency.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-7:47": {"courses/math-grade-7/u04-1/d047.md": "3bfbc01a672fc160"}, "day:math-grade-7:48": {"courses/math-grade-7/u04-1/d048.md": "cd04f1b765c9a856"}, "day:math-grade-7:49": {"courses/math-grade-7/u04-1/d049.md": "50dcf8aa64c3a8b4"}, "day:math-grade-7:50": {"courses/math-grade-7/u04-1/d050.md": "c227f7ea7cb64403"}} -->
