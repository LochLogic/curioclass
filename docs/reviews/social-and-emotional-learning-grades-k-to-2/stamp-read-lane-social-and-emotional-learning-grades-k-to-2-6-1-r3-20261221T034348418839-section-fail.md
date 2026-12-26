STATUS: FAIL
Line: section social-and-emotional-learning-grades-k-to-2 6.1

I read the full section plan, all 15 pieces, the unit plan, the relevant course rules and data rows, and days 53 through 56. The four ordinary sessions teach the intended kindergarten skills, and their rehearsal and exit designs are workable. The class sheet has a numbering fault that conflicts with the unit assessment. The first day's small-group selection also needs an explicit connection to the preceding exit where relevant.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `record.md:7-14`, `items.csv:259-268` | FIRM | content | All ten end-item rows have `n=1`. The record generator in `scripts/lesson.py:3332-3346` consequently labels six different sets of look-fors `End 1`, including items 5 and 6 owned here. The unit plan assigns item 1 to separate, feedback-only evidence. The generated sheet contradicts the assessment numbering and teacher key. | Set the end-item `n` cells to their actual assessment numbers as listed below. Preserve the IDs, stems, answers and separate evidence for 9a and 9b. Regenerate the sheet and verify its headings against unit field 5. |
| `u06-1.md:16,64` | FIRM | engine | Day 53 selects the group exclusively from today's cue scan. The last exit includes a relevant pause-and-breathe retry, `sC-X52a`, where used. The plan gives no route from that result into the flexible group required by ENGINES lines 35 and 70. | Where the day 52 calm retry was used, recheck its missed pause during the opening and include children still missing it in the solo coaching group. Add children who skipped thinking in Together. Use the current scan alone when there was no relevant previous observation. Keep the day 52 disposal rule. |
| `u06-1.md:50-67,107` | SOFT | timing | The shortened-year fold is explicit, but the separate once-weekly path in `s06.md:104` has no corresponding first-session directions. A teacher has to decide how to combine the three teaching days. | Add a once-weekly paragraph with a 20-minute first session. Use 4 minutes for retrieval, 3 for the models, 2 for Together, 5 for paired decision, puzzle and wonder turns, 3 for independent practice and 3 for the exit. Identify which remaining rehearsal cases move to the next openings and retain the unit assessment. |
| `u06-1.md:115`, `materials.csv:7` | SOFT | other | The conditional talk turn card review is absent from the day 53 materials and dependency records. The card exists and the ledger names it as a review. | Add the existing talk turn card to the day 53 supply and dependency lists, or supply its exact spoken cue and a drawn substitute in the day 53 directions. |
| `record.md:9-14` | SOFT | other | The generated record has one `Heard` column for day 53, while the plan asks for the six heard and the step tried on each rehearsal day. The direction to use another copy leaves the daily recording convention unclear. | Add `Heard54=54`, `Heard55=55` and `Heard56=56` to `factcols`, or specify one dated copy per rehearsal day and how to enter the heard step. |

Counts: 2 FIRM, 3 SOFT.

Data fixes for the lead:

- `items.csv:259-268`, change only `n` on `s06-E3`, `s06-E4`, `s06-E5`, `s06-E6`, `s06-E7`, `s06-E8`, `s06-E9a`, `s06-E9b`, `s06-E10`, `s06-E11` to `3`, `4`, `5`, `6`, `7`, `8`, `9a`, `9b`, `10`, `11`, respectively. I checked the resulting label calculation in memory. It gives ten distinct, correctly numbered headings.
- If retaining the physical talk turn card review, append `53` to `materials.csv:7` `used_days`. Add `talk turn card` to `days.csv:54` `supplies` and `courses/social-and-emotional-learning-grades-k-to-2/u01-1/turn.md` to `leans_on`. Match the day header.

For the layer above:

- `scope-and-sequence.md:11,13` and `s06.md:29` specify a four-minute opening. `days.csv:55-57` and `handbacks.csv:54-56` allocate five minutes to these returns. Clarify the shared rule to allow a five-minute opening containing a scheduled repair, consistent with `frame.md:9` and `DEFAULTS.md:15`. The existing sessions still total 20 minutes. No retrieval or repair needs to be removed.

For the layers below:

- Day 53 needs the same conditional previous-exit group selection identified above.
- Day 53 should identify the talk turn cue or its supplied card.
- Days 55 and 56 would benefit from clearer return and shortened-year directions, detailed below.

Checked / not checked:

- Both verbose `dayshape.py` reports passed with zero exceptions. The course shape specifies the people-skill engine, a three-minute individual floor and a five-minute partner floor.
- `lesson.py check` could not use a temporary directory in the sandbox. The rerun without print rendering returned zero failures on all 19 files in this section. The repository-wide command exited 1 outside the filtered results. `frame.py check` passed with zero failures.
- Checked item ownership, stems, error letters, teacher key copies, handbacks, materials, stories, ledger entries, section fields, conditional routes and picture content. The printed page fit was not checked.
- Checked safety and privacy directions. Running and scissors remain pictured, the adult voices exclusion, and the tasks concern invented characters. The optional home vote requires no report back.
- The stories and pictures are recorded as Curio Class originals. No outside source was required for this section. The error hypotheses are marked from memory in the unit register and section plan. No independent classroom trial or translation review was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:social-and-emotional-learning-grades-k-to-2:6.1": {"courses/social-and-emotional-learning-grades-k-to-2/u06-1/bank.md": "73f5d2199d359dea", "courses/social-and-emotional-learning-grades-k-to-2/u06-1/decision.md": "dcbbd1e07a0d58b6", "courses/social-and-emotional-learning-grades-k-to-2/u06-1/family.md": "c87d0b95f0e9e965", "courses/social-and-emotional-learning-grades-k-to-2/u06-1/key.md": "a095291ab9452507", "courses/social-and-emotional-learning-grades-k-to-2/u06-1/log.md": "b75d0476b955b90b", "courses/social-and-emotional-learning-grades-k-to-2/u06-1/opener.md": "0ad24f216473b9ec", "courses/social-and-emotional-learning-grades-k-to-2/u06-1/puzzle.md": "9055a5cee87b3cbe", "courses/social-and-emotional-learning-grades-k-to-2/u06-1/recall.md": "b32d5a5b1f9b5a40", "courses/social-and-emotional-learning-grades-k-to-2/u06-1/record.md": "05d469c1cfe60c59", "courses/social-and-emotional-learning-grades-k-to-2/u06-1/scene53.md": "15f2f2f320d58783", "courses/social-and-emotional-learning-grades-k-to-2/u06-1/scene54.md": "0b4d7f0baa32b128", "courses/social-and-emotional-learning-grades-k-to-2/u06-1/scene55.md": "9b026e2424911553", "courses/social-and-emotional-learning-grades-k-to-2/u06-1/scene56.md": "e94f034511fa57d5", "courses/social-and-emotional-learning-grades-k-to-2/u06-1/sketch.md": "2fbf87120d79dda1", "courses/social-and-emotional-learning-grades-k-to-2/u06-1/spill.md": "cfcbd8ea846fd499", "docs/courses/social-and-emotional-learning-grades-k-to-2/u06-1.md": "194cfd1965199e83"}} -->
