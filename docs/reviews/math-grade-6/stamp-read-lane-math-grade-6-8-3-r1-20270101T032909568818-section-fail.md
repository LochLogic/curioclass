STATUS: FAIL
Line: section math-grade-6 8.3

## Reader: clock (its own verdict: fail)

I read the complete section plan, all four pieces, the unit plan, the applicable course rules and the supporting data. I walked the schedules for one adult and 30 students, including the combined schedule inherited from section 8.2. The principal fault is insufficient independent work for students who finish the single assigned construction early. The section needs a continuing sequence of practice that students can follow while the teacher works with a group.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u08-3.md:57,75,95,115,135 | FIRM | one-adult | The plan gives students outside the repair group 15 minutes before synthesis, with one construction each. Even allowing generous working time, day 147 takes 60 seconds to recover the pile, 120 to sketch transfers and 60 to divide and verify, leaving 660 of 900 seconds. Day 148 takes 90 seconds to label spans, 60 to restore the dot and 90 to check, leaving 660. Day 149 takes 60 seconds to fit the strip, 180 to sketch the sharing and 60 to label, leaving 600. Day 150 takes 120 seconds to plot, 120 to compute and 90 to verify, leaving 570. Even students returning after five minutes of repair have 270 to 360 seconds without another assigned action. The extension at line 156 cannot serve the first two days before MAD is taught. This breaks lessons.txt rules 25 and 59. | Give each day a visible continuation after the first construction. On 147 change the missing place and target, then verify every transfer. On 148 cover a different dot and reconstruct it from the arrows. On 149 construct and check another three-width record with a zero distance. On 150 repeat with a different displacement and compare the two results. Provide checked examples and direct students to continue generating and verifying new records until synthesis. State which additional case returning students omit. Carry the sequence into all four day pages. |
| u08-3.md:55,57,72,92,112,132,147 | SOFT | timing | Both raised-answer scans must fit the five-minute opening. At three seconds per response, two scans take 2 × 30 × 3 = 180 seconds, leaving 120 seconds for retrieving the returned slip, solving both problems and giving feedback. The plan permits redistribution, but the day pages' detailed allocations overrun this budget. | Specify the opening split alongside field 8. Prefile the previous slip, act on its cue at the start of repair, and reserve 90 seconds for each scan. Use the remaining 120 seconds for the two attempts and concise feedback, with students checking during the scans. |

Counts: 1 FIRM, 1 SOFT.

Data fixes for the lead: Add practice rows and corresponding wrong-answer rows for any new fixed continuation cases. Keep the existing exit rows and day totals unchanged.

For the layer above: none. The unit's 50-minute schedule and the scope's 45-minute schedule can accommodate the repairs with more sustained independent practice and a revised opening.

For the layers below: Carry the continuing practice into days 147–150. Correct the warm-up scans, the day 149 guided check and the materials for the combined schedule as detailed below.

Checked / not checked:
- Read `u08-3.md`, `opener.md`, `sharing.md`, `balance.md` and `distance.md` in full.
- Checked the unit plan, applicable frame and scope lines, defaults, engine rules, lesson-day rules and relevant CSV rows.
- Ran the read-only `dayshape.py shape` command. It confirms a 50-minute explicit lesson with a 13-minute independent-work floor.
- Checked the ordinary and compressed schedules, including the preceding section's combined-day directions. No once-a-week route is specified.
- Timing estimates are my walkthrough estimates using the brief's scan rates. They are not measured classroom results. No outside source or remembered factual claim was needed.
- Mechanical checks, question quality and general hand-off review were left to the other readers as assigned. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, opener, Sharing places, Balance arrows and Distance cards in full, including the SVG drawings. I checked the questions against the unit plan, associated data rows and teaching sequence. Two FIRM findings remain. The divisor check repeats the modeled calculation, and the distance practice reuses the guided answer. Both faults originate in the section design and recur on the day pages.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u08-3.md:73-74`, `d147.md:40-46`, `items.csv:1793` | FIRM | key | Together asks which divisor matches the original dots. Teach has just used those same three piles and written `12 ÷ 3 = 4`. A student can reproduce the divisor without distinguishing observations from distinct values. This breaks `lessons.txt:54,58`. | Keep the original model. Give Together a fresh plot of counted piles containing 2, 2, 4, 5 and 7 counters. Ask which divisor fits and why. Expect five, one per original pile. Contrast four distinct sizes and a largest pile of seven. Use the new plot at home too. |
| `u08-3.md:114-115`, `distance.md:14-20`, `d149.md:44,52,128-148`, `items.csv:1818,1822-1824` | FIRM | key | Together obtains 4, 0 and 4 from the very plot used immediately afterward to restore the missing distance. The third distance is already answered. The standalone card also prints 4 and 0, and the student page announces the zero in advance. Covering those fields leaves the repeated guided case unchanged. This breaks `lessons.txt:60,63`. | Give Together a separate invented ruler-width example of 11, 16 and 21 cm with mean 16 cm. Expect distances 5, 0 and 5 cm. Reserve the existing 14, 18 and 22 cm plot for independent work. Leave all three distance fields blank on both versions. Have students determine the first two distances, fit the third strip and share the total. Replace the advance zero cue with “Explain how you chose your divisor.” |
| `distance.md:29-35`, `items.csv:1836` | SOFT | content | The printed reverse axis begins at 18, so a positive move left from 18 cannot remain on that axis. The blank grid permits a new scale, but the key says moves must stay “within the scale” without identifying which scale. | Direct students to draw a new axis on the blank grid with room on both sides of 18. Accept any equal opposite moves representing positive widths that fit their chosen axis. |

Counts: 2 FIRM, 1 SOFT

Data fixes for the lead:

- `items.csv`, `s08-P147-5`: Replace the stem with “Invented for practice. The counted piles have 2, 2, 4, 5 and 7 counters. Plot one dot per pile. Which divisor fits the mean? Explain.” Set the answer and required look-for to five original piles, including both twos. Update the samples accordingly.
- `wrongs.csv`, `s08-P147-5`: Change the largest-count response from six to seven, retaining R. Include four distinct sizes as the G contrast.
- `items.csv`, `s08-P149-4`: Use the new guided example above. Set the answer to 5, 0 and 5 cm, `compute` to `16-11|16-16|21-16` and `value` to `5|0|5`. Update steps and samples.
- `items.csv`, `s08-P149-8`: Ask students to determine the first two distances on the front plot, fit the third strip and show equal sharing. Keep the independent answer of 4 cm and 8/3 cm.
- `items.csv`, `s08-P149-10`: Ask “How did you choose the divisor for the average distance? Explain using the middle dot.” Retain the existing mathematical look-for.
- `items.csv`, `s08-P150-9`: Clarify the student-drawn scale in the stem and key.
- Retain item IDs and raise changed item and day versions under `LESSON-DAY.md:320`.

For the layer above: none.

For the layers below: Carry the new guided cases through days 147 and 149, including their home paths. The days report identifies additional scoring faults.

Checked / not checked:

- Checked the section’s four exit questions, planned practice and extensions against `s08.md:104-107,190-193,241-244`, the relevant standards parts, item rows and source map.
- Checked the SVG coordinates, repeated dots, scales, labels and writing fields in all three student pieces.
- Verified the mathematical source sequence in `source-map.csv:133-136` against [Mean](https://im.kendallhunt.com/MS/teachers/1/8/9/preparation.html), [Finding and Interpreting the Mean as the Balance Point](https://im.kendallhunt.com/MS/teachers/1/8/10/preparation.html), [Variability and MAD](https://im.kendallhunt.com/MS/teachers/1/8/11/preparation.html) and [Using Mean and MAD to Make Comparisons](https://im.kendallhunt.com/MS/teachers/1/8/12/preparation.html). The numerical practice records are invented, as specified in `s08.md:155`.
- The predicted misconceptions are marked “From memory” in the error register. I independently checked the arithmetic. No finding depends on an unverified recollection.
- Mechanical checks, timing and handoffs were outside this reader’s assigned scope.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all four pieces, the unit plan, the relevant course rules and ledger rows, and the incoming and outgoing handoffs. The mathematical sequence and the four exit goals carry through. The section is not ready for its final read. The compressed calendar loses a required return and repair, the feedback directions conflict with the planned parallel work, and the final exit key adds a requirement beyond the unit's stated answer.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u08-3.md:57-59,72-77; opener.md:14-18 | FIRM | handoff | `scope-and-sequence.md:147-160`, `u08-2.md:73` and `u08-2/opener.md:49-57` require a different day 147 when day 146 folds into 145. Both tickets return, construction has five minutes before Teach and descriptions retain five solo minutes. Section 8.3 provides only yesterday's descriptions and the ordinary Partners cut. Its supply list omits the Grouping grid and saved plot needed on the combined route. | Add the combined route to the section plan and opener. Return E145 and E146 together. Use 5 opening + 5 construction + 10 Teach + 5 Together + 20 solo + 5 exit = 50. At 45 use 15 solo, split 5 description repair, 6 construction of the missing pile, 3 explanation and 1 Look back. Carry the saved plot, Grouping grid, A and C, and the separate starred attempts specified in the preceding opener. |
| opener.md:18; u08-3.md:57 | FIRM | handoff | The plan gives students with other needs their marked example in parallel. The opener directs the teacher to lead the first repair for everyone when more than a third miss. The corresponding day directions make the parallel route conditional on coaching a smaller group. A student who canceled distances can therefore receive only the location repair, or vice versa, despite the separate I and H routes at lines 45-46. | Preserve the more-than-a-third demonstration. Explicitly direct students with a different marked need to their own written example and changed attempt on both branches. Give them the check for that route. Give ready students their independent task on either branch. |
| items.csv:1675; u08-3.md:33 | FIRM | key | `s08.md:193` accepts the comparison of both means and spreads with an explanation that 12 lies well above B's other lengths. The `Needed for has it` text additionally requires six centimeters above the mean and half the distance total. The section supplies the latter as a worked explanation, but the printed question never asks for a fractional contribution. A student giving the unit's complete answer can lose credit. | Keep the calculations and comparison. Require identification and contextual explanation of the separated 12 and its effect on B's variability. Move the exact six-centimeter distance and half-total calculation to `Extra, never required`. Retain them in the worked answer. |
| u08-3.md:25,43,112-115 | SOFT | handoff | E148 lists H alone. `wrongs.csv:1686` also assigns G to the distinct-size divisor, and day 149 actually receives it. The section's G row mentions only the day 148 repair of earlier work. | Add the 4.5-counter wrong answer and G to E148. Add the separate day 149 repeated-place route using `s08-P149-6` to the repair table and day block. |
| distance.md:16; d149.md:52,144 | SOFT | other | The standalone Distance cards front already supplies 4 and 0. The embedded front has three empty fields and the lesson directs students to enter the first two. The prescribed day print uses the embedded version, so the ordinary lesson can run. | Make the standalone front use the same three blanks and directions as the embedded front. Retain the cover until the independent work begins. |
| opener.md:18; u08-3.md:59 | SOFT | other | The opener waits for collection of practice before students open slips. The plan and day pages have students keep their practice, closing or covering it. The two instructions give different paper-handling directions. | Replace “until collection of practice” with “until students have closed or covered all practice and you have covered the displays.” |

Counts: 3 FIRM, 3 SOFT

Data fixes for the lead:

- `items.csv`, `item_id=s08-X150`, revise `steps` to read “Needed for has it: Both means are 6 centimeters. A has MAD 1 centimeter and B has MAD 3 centimeters, so B varies more. The 12-centimeter strip is well above the other lengths in B and increases the average distance. Accept equivalent explanations. Count a carried error once. Use the student's own values for later work, accepting ties or reversals consistent with them. | Extra, never required: The 12-centimeter strip lies 6 centimeters above the mean and contributes half the distance total.” Raise the item version.
- `materials.csv`, `Grouping grid`, change `used_days` from `145` to `145 147`. Add the combined-calendar use to `note`.
- `materials.csv`, `Starred plot copy`, change `used_days` from `145 146` to `145 146 147`. Identify day 147 as the combined-calendar alternative.
- `materials.csv`, `Statistics slip 145`, change `used_days` from `145 146` to `145 146 147` to agree with its existing combined-calendar note and `handbacks.csv:173`.

For the layer above: none. The preceding section already supplies the combined-calendar instructions and the separate incoming retry slots.

For the layers below: Carry the combined calendar and both feedback branches into the receiving day pages. The days report also identifies the displaced second attempts, missing student supports, partner checks and day 150 card fallback.

Checked / not checked:

- Read `s08.md` in full, all four section pieces, relevant frame and scope lines, defaults, engine and lesson rules, and the specified ledger rows.
- Both verbose day-shape reports passed with zero off-engine days or plans. The frame check passed with zero failures.
- The full filtered lesson check stopped because the read-only sandbox had no usable temporary directory. Direct in-memory `check_piece` and `new_piece_gates` checks returned no faults for all four pieces.
- Checked the preceding section's regular and combined routes and the next section's written plan and opener. Day 151 has no day page yet.
- The error predictions are marked from memory in the curriculum. No independent outside factual claim or source search was required for this handoff read. The review findings rest on the current files.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:8.3": {"courses/math-grade-6/u08-3/balance.md": "f1bc67527880526a", "courses/math-grade-6/u08-3/distance.md": "d4ed09d13b04b66a", "courses/math-grade-6/u08-3/opener.md": "b233f12059a6637d", "courses/math-grade-6/u08-3/sharing.md": "c0534364bc4df3cd", "docs/courses/math-grade-6/u08-3.md": "c663752de630ae8e"}} -->
