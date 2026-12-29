STATUS: FAIL
Line: section math-grade-6 6.2

## Reader: clock (its own verdict: fail)

I read the complete section plan, all eight supporting pieces, the unit plan, the relevant course rules and data, and days 100 through 103. The section needs changes before the final read. The main problems are the time required to check individual responses, the amount of independent work on day 101, collection time, and the shorter assessment route. The timing estimates below use one adult and 30 students.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-2.md:67,108`, `opener.md:12` | FIRM | one-adult | Day 101 requires two separate written expressions, each checked before confirmation. Reading 30 expressions twice at five seconds each takes 300 seconds. That consumes the entire five-minute Together block before either prompt, writing, correction or retry. Rechecking ten misses per expression adds another 100 seconds. The opener's two-second allowance is insufficient. Both the full and short paths fail. | Make each initial display a single large mark identifying the starting operand. Allow 15 seconds to prompt and write, 90 to scan, 15 to correct and retry, and 30 to recheck ten marks, twice. Students then verify their complete written expressions against the teacher's display. Change the opener's scan guidance accordingly. |
| `u06-2.md:109-110` | FIRM | timing | Day 101 has too little named work for 18 independent minutes and seven partner minutes. A quick student can insert the grouping marks in 60 seconds, describe and label the product in 120, and write the quotient in 60. Even allowing the full five extra minutes for another check and two for board checking gives 11 minutes, leaving seven. In Partners, two one-minute turns, one minute to box the factor and one to compare and revise leave three minutes. This breaks lesson 59 in `lessons.txt`. The independent gap remains when Partners drops. | Add a second independent set with a new grouping decision, a labeled expression and a quotient, with a worked check. Give it seven minutes. Students returning from repair omit the extra five-minute verification. In Partners add a second two-way description and one minute to compare which words preserve the complete sum. |
| `u06-2.md:67,88,111,134` | FIRM | timing | Days 100 through 102 reserve five independent minutes for the exit and then collect the papers. Even with five rows passing papers simultaneously and only four seconds per row for the teacher to receive each stack, the block costs 300 + 20 = 320 seconds. The three full paths require at least 50:20 and the three shortened paths 43:20. | Keep all five answering minutes. At the closing signal have students leave numbered slips face down at their desks. State that the teacher collects them after dismissal and budget one additional minute for collection. Carry the same instruction into all three days. |
| `u06-2.md:147,155-157` | FIRM | timing | The 45-minute assessment route drops Share. `scope-and-sequence.md:143` and `source-map.csv:165` explicitly remove unrelated mixed practice and preserve the assessment core. The required allocation is 40 + 5 = 45. Keeping the opening as well requires 50 minutes. The current cut loses the five-minute comparison and grouping evidence. | Make Warm-up the first cut for a scheduled 45-minute assessment. Set out the first paper face down before class. Run the full 40-minute assessment and five-minute Share, collecting the second sheets at the start of Share. Preserve the separate rule withholding answers when work remains outstanding. |
| `u06-2.md:178` | FIRM | one-adult | The plan offers every student a private reading during the simultaneous diagnostic without a workable high-demand route. M2a alone has 24 words after removing the practice label. Even at three words per second, 30 private readings take 240 seconds, the entire four-minute item, before moving between desks or allowing the last student to answer. Both assessment lengths have the same problem. | Read the printed prompt once to the class at the start of each item when requested. Offer a separate supervised sitting with the same item budgets for students requiring private reading or dictation that cannot be accommodated concurrently. Keep the questions and keys separate until that sitting ends. |
| `u06-2.md:178`, `opener.md:12` | SOFT | other | Tactile blank strips and raised outlines are offered, but the section has no corresponding supply entry. The ordinary folded-paper route works. The optional tactile route has no preparation instruction or allocation. | List raised blank strips and outlines as needed access supplies, give the teacher a preparation instruction and name the unmarked paper model from which to prepare each. |

Counts: 5 FIRM, 1 SOFT

Data fixes for the lead:
- In `materials.csv`, add an access supply row for raised blank strips and outlines, made on day 100, used on days 100 and 102, kept in private folders, per student as needed, unscored. Specify blank outlines without answers.
- Add the new day 101 practice and partner items to `items.csv` and their corresponding rows to `wrongs.csv` when the replacement cases are written. Keep the current item IDs.
- The existing day 103 `check_min` and source-map allocations can stand. Correct the shortened route in prose.

For the layer above: The 60-minute diagnostic marking allowance in `s06.md:144` needs reconsideration if the detailed day 103 marking instructions are retained. The eight individual written records add approximately 20 minutes to the stated 60. See the days report.

For the layers below: Carry the section fixes into days 100 through 103. Day 103 also needs an activity when the comparison is withheld and an honest marking allocation. Day 102 needs clearer simultaneous access to the independent task and repair contrasts.

Checked / not checked:
- Checked all four classroom schedules, the three 43-minute routes, the 45-minute assessment route, the home schedules, and the paper and display alternatives.
- Checked the five-minute repair routes against `handbacks.csv:112-117`, the incoming day 99 instructions, and the receiving day 104 and 105 allocations.
- Checked the supporting pieces against the relevant materials and item rows. No unsafe activity found.
- Ran the course shape command. Mechanical reports, question accuracy, answer disclosure and general handoff review belong to the other readers.
- No outside source was needed for this timing and materials read. Timing estimates are constructed from the brief and the printed actions, not classroom observations or remembered research.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all eight supporting pieces, the unit plan and the relevant course and item records. The mathematical sequence is sound, and both drawings represent their intended quantities correctly. Three questions or repairs disclose answers that students should supply. The diagnostic also inherits a problem with the allowed-input question from the unit plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u06-2.md:23, items.csv:953 | FIRM | key | E100 prints `a ÷ b`. Unit plan s06.md:198 requires students to write the displayed fraction as division. A student can copy that part of the required equality without interpreting the bar. This breaks lessons.txt:37 and 49. | Keep the stacked fraction and numerical givens. Replace part (a) with “Write the fraction shown as division. Find its value as a fraction and a decimal in one equality chain.” Keep part (b) and the existing mathematical answer. |
| u06-2.md:53, contrasts.md:12 | FIRM | content | The D repair repeats `x + 8 = 21`, including the same subtraction and answer of 13 that d099.md:54 already supplied to this repair group. Lessons.txt:44 explicitly requires fresh repair numbers. | Use `x + 11 = 29` for the day 100 attempt. The incorrect one-sided result is 29. Subtracting 11 from both sides gives 18. Update the day 100 contrast and d100.md:50 together. |
| u06-2.md:131, d102.md:46 | FIRM | key | The P102-4 retry marks 30 out of 100 before students answer again. The key at items.csv:1083 accepts any equivalent factor, so the displayed `30/100` is itself a complete accepted answer. This breaks lessons.txt:42 and 46. | On a miss, mark the whole as 100% and leave the part unlabeled. Have students find the corresponding part per hundred and retry. Reveal `30/100 = 0.30` afterward. |
| u06-2.md:34, paper-103-1.md:28, items.csv:957 | FIRM | key | M2a supplies `n in {0, 1, 3}` and asks students to list its allowed inputs. The key credits that same list. A student can copy this component without understanding the variable's role. Lessons.txt:52 expressly rules out credit for copying a supplied list. The unit plan also specifies this task. | Retain the packet rate and candidate counts. Ask students to define the letter, write the expression and explain why each proposed packet count can be used before an equation restricts it. Require that explanation in the key. Keep M2b on the separate sheet. |
| u06-2.md:170, ledger.csv:1060 | SOFT | content | The plan and vocabulary ledger give `11:17 → 33:51`, while P101-1 gives `13:19 → 39:57`. The former is also the exact earlier question in s03-P53-1. The delivered item has a correct key. | Use `13:19 → 39:57` in the plan and ledger note to match the delivered question. |
| key-103.md:20 | SOFT | key | The short M5 key names the terms, factors, coefficient and quotient but omits explicit entries for the outer sum and grouped product. Both are separate student response boxes at d103.md:131-137. The full teacher key supplies the underlying structure. | Add “Sum `4(r + 9) + 3w + s/7`. Grouped product `4(r + 9)`.” Keep the explanation teacher-judged. |

**Counts: 4 FIRM, 2 SOFT**

**Data fixes for the lead:** Change the stem of `s06-X100` as specified above. Change `s06-M2a` stem, answer, steps and meeting sample together to require the variable-role explanation. Update the `ledger.csv` day 101 equivalent-ratios note through the ledger script. Preserve item IDs and increment changed item versions.

**For the layer above:** Revise s06.md:54 and its M2 meeting sample at line 85 to require an explanation of why the expression accepts the proposed counts. The present wording supplies the exact list it asks students to reproduce. Preserve the distinction required by s06.md:83 and the two-sheet separation.

**For the layers below:** Correct the day 100 guided division cue, clarify the day 101 expansion requirement, accept equivalent tape markings on day 102 and correct the day 103 subtraction error description. Details follow in the days report.

**Checked / not checked:**

- Checked all 37 item rows, their corresponding wrong-answer records, the student and teacher materials, and the relevant earlier teaching examples.
- Inspected both SVGs. The fraction bar places the letters correctly. The poster tape's first segment occupies `216/480 = 45%` of the full length and carries only the supplied count.
- Verified the cited teaching sources against sources.csv:61-63 and the linked preparation pages for [fraction notation](https://im.kendallhunt.com/MS/teachers/1/6/5/preparation.html), [variable expressions](https://im.kendallhunt.com/MS/teachers/1/6/6/preparation.html) and [percent equations](https://im.kendallhunt.com/MS/teachers/1/6/7/preparation.html). The diagnostic is identified as original in source-map.csv:165.
- The error predictions are marked from memory in the repository. I independently checked their arithmetic. The print orders are fictional.
- Mechanical gates, scheduling and handoff audits were excluded by the assigned question-only scope.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all eight pieces, the unit plan, the relevant course rules and CSV records, and the adjoining handoffs. Four discrepancies prevent a pass. Two practice cases disagree with their item records, the shorter assessment route contradicts the scope and sequence, and the materials ledger gives different copying instructions from the pages.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-2.md:85`, `items.csv:1066`, `d100.md:46` | FIRM | content | The plan promises `0.75q = 3` and four groups. The actual question and key use `0.75q = 9` and twelve groups. The teacher is told to underline 3 while marking twelve groups. | Retain `s06-P100-4` as written. Change the plan to `0.75q = 9` and twelve groups of 0.75. Change the teacher direction to underline 9. |
| `u06-2.md:106,170`, `ledger.csv:1060`, `items.csv:1070` | FIRM | content | The day 101 opening promises to scale 11:17 to 33:51. The assigned student question instead scales 13:19 to 39:57. A teacher preparing the board from field 8 would give a different question and answer. | Use 13:19 to 39:57 in field 8 and the equivalent-ratios ledger entry. Preserve `s06-P101-1` and its existing key. |
| `u06-2.md:147,155-157`, `scope-and-sequence.md:139,143`, `d103.md:13,61` | FIRM | lost | The 45-minute assessment route must omit unrelated mixed practice and retain the 45-minute assessment core. The section and day instead drop Share, losing the five-minute answer comparison and grouping evidence promised by `s06.md:49,144`. | Set day 103 `drop_first` to Warm-up in both files. Specify 40 independent minutes plus five comparison minutes on the 45-minute route. Keep the separate withholding rule for unfinished attempts. |
| `materials.csv:209,227`, `u06-2.md:122,146,153,157`, `d102.md:17-18,52`, `d103.md:16-17,43` | FIRM | handoff | The ledger calls for a private Print jobs sheet and short key per student. Day 102 displays the job tape and has students copy it. Day 103 keeps the short key with the teacher and displays it after collection. The ledger would lead a teacher to prepare thirty additional copies of each and place a diagnostic key in student folders. | Record Print jobs as one room display. Separate the day 103 teacher-held short key from the day 116 individual folded keys. Preserve the displayed practice and guarded release described on the pages. |
| `jobs.md:12,18`, `items.csv:1084-1085` | SOFT | other | The sheet repeats the poster and flyer questions in different words from their item rows. The quantities and required checks agree, but future edits could leave two versions. | Keep the unfinished diagram and use the two item references for the directions, or remove the duplicate directions and identify the diagram as the display for `s06-P102-5`. |

Counts: 4 FIRM, 1 SOFT

Data fixes for the lead:

- `ledger.csv:1060`, `u06-2`, day 101, `equivalent ratios`. Replace “Compare 11 to 17 with 33 to 51” with “Compare 13 to 19 with 39 to 57.”
- `materials.csv:209`, `Print jobs`. Retain `made_day=102`, `used_days=102`, `scored=no`. Set `kept_in=teacher file`, `per=room`, `note=Display the unfinished tape. Students copy it on their own paper.`
- `materials.csv:227`, `short key`. Retain the day 116 individual-copy arrangement in a row with `made_day=116`, `used_days=116`. Add `Short key 103,103,103,teacher file,room,Display only after all attempts are complete.,no`.
- No change to the assessment or exit item rows is needed for these findings.

For the layer above:

- `s06.md:265` allocates 5 + 10 + 20 + 10 + 5 = 50 minutes to ordinary home lessons. `DEFAULTS.md:8` and `LESSON-DAY.md:257-259` require 30 to 40 minutes. Replace that ordinary home allocation with the 40-minute route used here, keeping the full assessment and later feedback budgets. This conflict belongs to the unit plan.
- `s06.md:224` specifies a fixed 10-minute model, 20-minute practice and 10-minute synthesis before the ordinary exit. Clarify how this older allocation maps to the current explicit engine and the section-specific parts, particularly which minutes preserve synthesis when Partners is cut. The course's current engine makes Partners optional.

For the layers below:

- Correct the day 100 guided example and day 103 shorter route with their corresponding section findings above.
- Restore the promised printed sentence frames, the ordinary 45-minute route and the grouped-product extension.
- Complete the day 103 to day 105 handoff for error I. Details follow in the days report.

Checked / not checked:

- Read all section pieces, including the fraction display, worked contrasts, print jobs, diagnostic masters, strip, short key and opener. Compared them with the section plan, unit plan, item records, error records, materials, source map and handbacks.
- Verified the section's assessment ownership, the two-sheet exchange, all eight diagnostic item references and the separate equation and expression feedback openings.
- Both verbose day-shape reports showed zero off-engine plans or days. The frame check returned zero failures.
- The ordinary lesson check encountered a sandbox temporary-directory error. With browser printing disabled, the filtered check reported zero failures on all eight pieces and four days. Printed fit was not tested.
- This was a promises and mechanical read. Independent timing and question-quality judgments belong to the other readers. No outside research was required for these comparisons. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:6.2": {"courses/math-grade-6/u06-2/bar.md": "df5ca6573e0f7d8d", "courses/math-grade-6/u06-2/contrasts.md": "3cc7f6441d673093", "courses/math-grade-6/u06-2/jobs.md": "131a141ce9d0ff8b", "courses/math-grade-6/u06-2/key-103.md": "d708b293f7a3684c", "courses/math-grade-6/u06-2/opener.md": "77333faa52d9f49b", "courses/math-grade-6/u06-2/paper-103-1.md": "59d3049f7b7157ef", "courses/math-grade-6/u06-2/paper-103-2.md": "c6b8260189efb61b", "courses/math-grade-6/u06-2/strip.md": "0c28bc1458b80aba", "docs/courses/math-grade-6/u06-2.md": "e39d6d44db698f89"}} -->
