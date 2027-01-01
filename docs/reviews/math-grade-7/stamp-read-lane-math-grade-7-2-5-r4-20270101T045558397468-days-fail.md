STATUS: FAIL
Line: days math-grade-7 31

## Reader: clock (its own verdict: fail)

I read day 31 in full and walked the 50-, 45- and 40-minute classroom routes, the one-child home route and the no-print alternative. The posted block totals add correctly. The warm-up leaves no time for its final confirmation, and the equation scan occupies the entire interval in which the teacher may also need to provide the promised writing support. The independent-work gap is counted once in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-grade-7/u02-5/d031.md:37–39,97 | FIRM | timing | The warm-up allocates 60 seconds to return, 60 to the cue, 90 to retrieval and 30 × 3 = 90 to scanning. That consumes all 300 seconds before the teacher confirms the product. Even a five-second confirmation gives 305 seconds. All three classroom routes retain this opening. | Give 80 seconds for the initial calculation, 90 for the large-answer scan and 10 for confirmation and correction. Keep both opening minutes. The total is 60 + 60 + 80 + 90 + 10 = 300 seconds. |
| courses/math-grade-7/u02-5/d031.md:51,97,101 | FIRM | one-adult | The last five minutes of Together require 30 × 2 equations × 5 seconds = 300 seconds of teacher scanning. The teacher has zero seconds left to scribe a student's explanation during the required settings investigation. Even 30 seconds of dictation makes 330 seconds. Line 97 explicitly retains the scans and investigation on the 40-minute route. | During the initial writing period, check the first equation of 12 students in its final 60 seconds. Check the remaining 48 equations in 240 seconds of the investigation. Reserve the remaining 60 seconds for requested dictation or feedback. Keep both equations and the full investigation on every classroom route. |
| courses/math-grade-7/u02-5/d031.md:57–61,81 | SOFT | one-adult | Minute four calls for all three repair prompts together, while the single-screen direction says to show one at a time. Rotating three prompts through 60 seconds gives 20 seconds apiece, including reading and writing. The additive-rule group must calculate two outputs and correct an equation. | Make the three labeled repair rows one display for the entire minute. Direct students to their assigned row only. Reveal the checks together in minute five. |
| courses/math-grade-7/u02-5/d031.md:21,31,77 | SOFT | timing | The no-print allowance is 6 × 20 = 120 minutes for handwriting, checking and separating the sets. The additional 30 numbered, folded response sheets with four matching spaces have no explicit preparation allowance. At 15 seconds per sheet, that is another 450 seconds, or 7.5 minutes. The six ordinary copying minutes might absorb part of this work. | Specify that each 20-minute batch includes preparing its five numbered response sheets, or add eight minutes to the one-time no-print allowance. Name the carbonless sets and four-space response sheets in the materials record. |
| courses/math-grade-7/u02-5/d031.md:65,97 | SOFT | timing | The 40-minute route gives five minutes for the recommendation. The required scan takes 30 × 8 = 240 seconds, leaving 60 seconds before the first paper must be ready. A student writing the outcome condition last may have nothing relevant to show at that first visit. | Have everyone write the outcome condition first and underline it. Start the scan after one minute while students finish their numerical recommendation. Include the claims comparison in the launch or final self-check. |

Counts: 2 FIRM, 3 SOFT  
Day 31: 2 FIRM, 3 SOFT

Data fixes for the lead: In `materials.csv`, extend the `Graph 31` row's `note` to specify six five-part carbonless sets and 30 folded numbered response sheets with A, B, Difference and Evidence spaces for the no-print route. The section report identifies the separate practice-row change.

For the layer above: The insufficient work during ribbon repair is counted in the section report. No change to the unit plan, course minutes or day goal is needed.

Checked / not checked:
- Checked every classroom block and the home alternative. The scheduled totals are 5 + 15 + 20 + 5 + 5 = 50, 5 + 15 + 20 + 5 = 45, and 5 + 13 + 17 + 5 = 40 minutes.
- Checked individual and whole-class repair branches for A, C and G, the persistent-miss recheck, missing-unit cues, stopped-flow work and the handback windows for Graph 30 and Graph 31.
- Checked simultaneous partner turns, shortened-route slip naming, closure of materials, exit collection and the 30 × 30-second marking allowance.
- Verified the relevant paper sources, private record, generated slip and key provisions, and materials rows. No unsafe physical activity or household disclosure was required.
- Did not run mechanical gates, evaluate answer quality or conduct a separate handoff-completeness review, as assigned. No rendered print test or classroom trial was performed. Timing estimates are based on the supplied directions and reader allowances.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I solved the eleven practice items and both parts of the exit, including the alternative ribbon repairs, extension, home prompts and additional questions in the teaching directions. I compared the solutions with the keys, wrong-answer records, earlier teaching and material available to students. The partner question accepts an answer just supplied during independent practice. The repeated four-minute task is counted above.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/math-grade-7/u02-5/d031.md:65,69,73`; `items.csv:315` | FIRM | key | `s02-P31-7` asks for one condition needed to compare the jobs fairly. Line 65 already supplies equal initial soil and one standard. Line 69 supplies matching starting soil and one cleanliness test again. The key accepts any condition linking the work or results. A student can repeat “use one cleanliness test” for full credit without addressing the different surfaces. This breaks `lessons.txt:54,69`, rules 1 and 4. | Give the partners a specific surface mismatch. Ask them to design a second trial and explain how it improves the comparison. Require a response that addresses the differing surfaces. Update the check revealed after both turns. |
| `courses/math-grade-7/u02-5/d031.md:49`; `cleaning.md:16-19`; `wrongs.csv:280` | SOFT | key | The wrong-answer row treats “24 and 32” as missing units. Those numerals are complete entries in the supplied four-minute row because its headings already identify minutes and liters. The distinction between an unlabeled answer and a correctly completed table is unclear. | Specify that H applies only when the quantities cannot be identified. Accept numerals in the correctly headed cells. Keep the spoken contrast for answers given outside the table. |

Counts: 1 FIRM, 1 SOFT  
Day 31: 1 FIRM, 1 SOFT

Data fixes for the lead:
- `items.csv`, `s02-P31-7`. Replace the stem with “Invented for practice. Plan P cleans tile and plan Q cleans concrete. How could you arrange another trial to compare the plans fairly across both surfaces? Explain.” Replace the answer with “Test P on concrete and Q on tile using comparable fresh areas. Then compare the plans on each surface.” Set `steps` to “Needed for has it: Describe a test that lets both plans be compared on the same surface and explain why that controls the surface difference.” Accept equivalent designs. Update the meeting sample accordingly and retain the existing unsuccessful sample. Increment the version.
- `wrongs.csv`, `s02-P31-7`. Replace the note with “The response gives no way to control the difference in surfaces.”
- `wrongs.csv`, `s02-P31-2`. Replace `shown` with “24 and 32 with no identifying headings or labels.” Add “Accept the numerals in the correctly headed table cells” to the note.

For the layer above: none

Checked / not checked:
- Checked multiplier retrieval against `d017.md:45-53`, table tests against `d020.md:45-51`, model conditions against `d024.md:54-72`, scale equations against `d025.md:45-59`, and point interpretation against `d027.md:43-45` and `d030.md:44-48`.
- Checked exit (a) against `d020.md:45-51`, `d027.md:43-45` and `d031.md:43-51,63`. The final readings differ by 3 liters. A fits a rate of 5 liters per minute. B has unequal ratios of 3 and 5.5. The plotted labels supply observations without giving the fit decisions.
- Checked exit (b) against `d031.md:65,69`. The unequal areas introduce a new comparison requiring a fair retest. The key allows equivalent fair tests under `u02-5.md:34`.
- Checked both graph faces, the cleaning sheet, earlier unit examples, student supports and home directions for exposed answers. Inspected drawing code without rendering pages.
- Verified the [lesson preparation source](https://im.kendallhunt.com/MS/teachers/2/2/15/preparation.html) and original case records. No finding rests on memory. Mechanical checks, timing and handoffs were outside this assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read day 31 in full and traced its promises through day 30’s exit and Tomorrow, day 32’s return, day 33’s repair, the associated pieces and the ledger rows. The ribbon and cleaning repairs have receiving slots and follow-up attempts. The teacher’s check of the written recommendation loses two explicit look-fors from the section plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d031.md:65` | FIRM | lost | `u02-5.md:264` requires the teacher to check the written recommendation for correct predicted totals, comparable units and a condition on the work accomplished. The individual scan checks only an outcome condition. Line 63 checks predictions before students write their recommendations. It cannot establish that students used those predictions accurately with comparable units in their written comparisons. | Have students underline their labeled ten-minute predictions and circle their outcome condition. During the existing scan, check for 60 and 80 liters at the same ten minutes and a condition on equivalent work and results. Retain the subsequent comparison of the two claims. |
| `d031.md:57,81` | SOFT | handoff | The fourth-minute repair displays all three prompts together, while Other rooms says to show one prompt at a time. The alternative-room direction leaves the simultaneous assigned retries unclear. | Add an exception to Other rooms directing the teacher to display all three ribbon repair prompts together in minute four, with students answering only their assigned prompt. |
| `d031.md:93` | SOFT | handoff | The home exit names Graph 31 and the correct ticket, but gives the parent no reminder to keep the marked slip for day 32’s private return and day 33’s flagged repair. Both later home blocks expect it. | Shorten the home wording elsewhere to stay within 170 words and add “Mark one feature privately. Save Graph 31 through day 33.” |

Counts: 1 FIRM, 2 SOFT. Day 31: 1 FIRM, 2 SOFT.

Data fixes for the lead: none.

For the layer above: Restore the student model choice identified in the section report. Counted there only.

Checked / not checked:
- Checked all 11 practice item references and `s02-X31`, the materials and safety lines, both paper graphs, the sentence frame, lesson credit, `drop_first` and the 50-, 45- and 40-minute routes.
- Confirmed day 30 errors A, C and G receive their respective retries in day 31’s independent minute four, a check in five and a persistent-miss recheck in minutes six and seven.
- Confirmed `s02-X31` returns privately in day 32’s first minute. Day 33 receives C, G, H and unsupported cleaning claims in repair minutes one through four and six through ten, including the fresh check in minute nine. These match `handbacks.csv:43-44`.
- Both day-shape reports were clear. The full lesson check could not finish its temporary-file print step. The course-specific non-print check reported zero failures for day 31, and the frame check passed.
- Timing feasibility, independent question solving and rendered print fit were outside this assigned read. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-7:31": {"courses/math-grade-7/u02-5/d031.md": "3e15d88ae167970c"}} -->
