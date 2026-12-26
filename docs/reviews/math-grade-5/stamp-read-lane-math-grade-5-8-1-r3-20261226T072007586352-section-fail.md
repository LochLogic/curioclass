STATUS: FAIL
Line: section math-grade-5 8.1

I read `u08-1.md` in full, all 13 accompanying pieces, the unit plan, the relevant course rules and the associated data rows. The mathematical sequence is sound, and the four planned days meet the explicit engine's structural requirements. Two faults prevent a pass. The day 112 scoring rule conflicts with the unit key, and the repair plan misses some errors that the exits can reveal.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u08-1.md:44`, `key-exits.md:16,20` | FIRM | key | The unit key at `s08.md:119` explicitly accepts “because 100 centimeters fit in each meter.” The section requires place-value reasoning and assigns nearly for the given relationship alone. A child who writes 10², 246 centimeters, two places left and the unit's second accepted reason receives conflicting judgments. | Distinguish an explanation using the number of centimeters per meter from merely copying the equality. Explicitly accept both explanations authorized by the unit. Refer the weakness in the unit criterion to the lead below. Make the same distinction in the CSV and day page. |
| `u08-1.md:56–67,107,110,126,140,143` | FIRM | handoff | Repairs are restricted to the listed letters. `s08.md:113,161` requires action on misses and explicitly recognizes unlettered errors. For example, 11 of 30 students could give 39.2, 392, 3,920 on E110 and correctly explain the first change. None doubled. The next opening revisits only the first change, and the group repairs doubling. Their failed division receives no repair. E111 notation omissions and E112 unexplained shifts have the same routing gap. | Add a fallback for unlettered misses. On day 111 trace the missed operation backward on the returned chart. On day 112 rebuild a missing power from factor boxes. On day 113 connect each of two shifts to one factor of ten. Use the existing repair slots, with everyone participating when more than a third missed and each student correcting the applicable step. Keep unlettered errors unlettered. |
| `u08-1.md:156` | SOFT | ladder | The return of the two-column table is dated day 112. `ledger.csv:758` records day 113, when `d113.md:61,120–125` actually restores it. Day 112 uses paired scales. | Change the sentence to “Day 112 restores the Measurement scale. Day 113 restores the Two-column table of units.” Retain the grade 4 section 6.2 reference. |
| `u08-1.md:38`, `key-exits.md:14` | SOFT | key | The unit identifies both 10 × 3 and a value of 30 as A. The section and key list only the expression. | Add “30 (A)” beside 10 × 3 and add the corresponding wrong-answer row. |
| `u08-1.md:90,93`, `handbacks.csv:127–128` | SOFT | handoff | The day 109 exit sheets have a real return and repair on day 110, but the handback ledger jumps from 108→109 to 110→111. The materials row and both day pages preserve the handoff. | Add the missing 109→110 row specified below. |
| `exit-110.md:11` through `exit-113-large.md:11` | SOFT | other | Both sizes of every supplied slip run (a) and (b) together in one paragraph. `LESSON-DAY.md:221` calls for a separate line per part. | Start (b) on a new line in all eight files. Preserve the exact stems and answer space. |

**Counts:** 2 FIRM, 4 SOFT.

**Data fixes for the lead**

- `items.csv:414`, `s08-X112`, `steps` — retain the general scoring rules. Replace the two sentences governing shift reasoning with “Accept two factors of ten with one shift each, equivalent place-value reasoning, or an explanation that 100 centimeters fit in each meter. A bare copy of the given equality without an explanation is nearly.” Raise the item version from 2 to 3.
- `wrongs.csv` — add `s08-X111,30,10*3,30,A,Reads the exponent as a multiplier of ten.`
- `handbacks.csv` — add `109,110,sC-X109a sC-X109b sC-X109c sC-X109d,Warm-up,2,,Return original sheets face down. Mark one step to recheck. Meet students with a zero during On your own.`
- `handbacks.csv:128–130` — extend the notes to cover the unlettered repair paths above. Preserve the receiving days, parts and five-minute allocations.

**For the layer above**

- `s08.md:119` permits a unit relationship as the entire explanation of a two-place shift. The stem already supplies that relationship. The stated goal in `days.csv:113` is “Convert larger metric length units to smaller units and explain digit shifts with powers of ten.” A child can repeat the relationship without explaining why the shift is two places. The lead should consider replacing the second accepted explanation with “because 100 centimeters fit in each meter and multiplying by 100 means multiplying by ten twice.” This would preserve the goal and remove the scoring conflict at its source. Until that decision, the approved unit key governs.
- `s08.md:109` and `scope-and-sequence.md:164` prescribe different 45-minute allocations. The former gives 5 + 8 + 18 + 6 + 8 = 45. The latter gives 5 + 10 + 15 + 10 + 5 = 45. Confirm the unit-specific allocation as the result of unit planning and identify it as the exception in the shorter-path guidance.

**For the layers below:** Carry the E112 scoring decision and unlettered repair paths into the day pages. Preserve the five-minute repair when shortening days 111 and 113.

**Checked / not checked**

- Read all required section pieces, including both exit sizes, both records, the family note, opener and private key. All four exit stems match their CSV rows exactly in the plan and both print sizes. The private key contains each CSV answer verbatim.
- The 30-row records have the required 5 M1, 6 P1, 5 P2 and 6 S1 decisions, totaling 22. C1 remains formative.
- P1(a) is prepared at `u08-1.md:108`, P1(b–c) at 109–112 and P1(d) at 108–110. P2(a–b) is prepared at 91–93 and 125–127, P2(c–d) at 92 and 141–143, and P2(e) at 108 and 125–127. The reserved fifth power, paired product comparison and two-direction place interview are absent from teaching.
- Both requested `dayshape.py report` runs produced no finding for section 8.1 or days 110–113. Other sections had findings.
- The full filtered `lesson.py check` stopped because the sandbox provided no writable temporary directory. The read-only `lesson_course.py math-grade-5 110 113` fallback with Chrome disabled reported zero failures across all 17 files. `frame.py check math-grade-5` reported zero failures.
- Checked the public source lessons linked in the days report. The predicted misconceptions are marked from memory in the unit and section. Timing is calculated, not classroom-tested. No rendered print-fit or image-quality judgment was made.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-5:8.1": {"courses/math-grade-5/u08-1/exit-110-large.md": "b5e31432e69120e7", "courses/math-grade-5/u08-1/exit-110.md": "51aa36dc44affaa2", "courses/math-grade-5/u08-1/exit-111-large.md": "4598d928ba88d887", "courses/math-grade-5/u08-1/exit-111.md": "5b80a163464b9e82", "courses/math-grade-5/u08-1/exit-112-large.md": "0d8b52ad9a002b3f", "courses/math-grade-5/u08-1/exit-112.md": "4f04bbe5cbede227", "courses/math-grade-5/u08-1/exit-113-large.md": "835a72ad549adbfd", "courses/math-grade-5/u08-1/exit-113.md": "1c3adfee1a685819", "courses/math-grade-5/u08-1/family.md": "809a1ff32b30a052", "courses/math-grade-5/u08-1/key-exits.md": "70189cf1d7377d03", "courses/math-grade-5/u08-1/opener.md": "7f7cfc962a11b561", "courses/math-grade-5/u08-1/quick-record.md": "0149e9f44485866b", "courses/math-grade-5/u08-1/record.md": "c91e78d5c0767ed0", "docs/courses/math-grade-5/u08-1.md": "2bd5c2e1fead446d"}} -->
