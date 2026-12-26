STATUS: PASS
Line: section math-grade-5 9.1

I read the complete section plan, all seven pieces, the unit plan, the relevant course rules and ledger rows, and the three receiving and sending day connections. The section establishes a sound progression from equivalent lengths to common-denominator expressions and then to the denominator product. Its three exits assess the intended mathematics, and the supplied drawings and keys support them. Two minor discrepancies remain. The section is ready for a final read, with separate day-level corrections needed below.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u09-1.md:16,55 | SOFT | handoff | The statement that section 8.2's number line is planned only is stale. `ledger.csv:789,831` records its written use, and `d114.md:44` actually teaches the endpoint and interior-mark routine. The fresh line on day 119 still works, and the receiving day restores it. | Replace the status statement with “Restore section 8.2's number line on fresh paper, using section 3.4's fraction placements.” Remove the obsolete planned-only wording from the corresponding ledger note. |
| u09-1.md:56 | SOFT | lost | The area model has a restoration and fade date but lacks its withdrawal date. `UNIT-PLAN.md:130–132` asks for both the tie and withdrawal, and `s09.md:25` supplies the later sequence. | Add “Retie the area model to products on day 128 and equivalence on day 131. Withdraw supplied area models on day 132.” |

Counts: 0 FIRM, 2 SOFT.

Data fixes for the lead: In `ledger.csv:831`, the `u09-1,119,model,number-line` row, replace the contradictory note with “review of math-grade-5 u08-2 day 114. Restore the number line on fresh paper using section 3.4's fraction placements. Match lengths to jumps.” Keep its stage `written`.

For the layer above: `s09.md:29` also retains the earlier planning-time statement that lesson files and Tomorrow lines are absent. Update that status to acknowledge the written day 118 handoff at `d118.md:100–102`. The planned mathematical sequence needs no change.

For the layers below: Correct the shared 45-minute path, restore day 120's planned classroom question and restore day 121's specified response to an individual rejection of a valid denominator. See the days report.

Checked / not checked:

- Read the section plan in full and examined `opener.md`, `family.md`, `equal-strips.md`, `drawing-grid.md`, `key-exits.md`, `quick-record.md` and `record.md`. Both records have 30 student rows. The equal strips have identical dimensions, and the two grids are blank and equally spaced.
- Checked the relevant days, items, wrong answers, standard parts, errors, materials, handbacks, hard-to-see ideas, ledger entries, source map and source records. The three exits match the unit's intended questions and evidence. The references to the two blank sheets in the item stems add usable directions.
- The standard schedule totals 8 + 10 + 6 + 23 + 8 + 5 = 60 minutes. The practice and synthesis allocations reconcile with `s09.md:77` as 6 + 21 = 27 practice minutes and 2 + 8 = 10 synthesis minutes.
- Verified the public base lessons [6.8, Add and Subtract Fractions](https://im.kendallhunt.com/k5/teachers/grade-5/unit-6/lesson-8/lesson.html), [6.9, Use Equivalent Expressions](https://im.kendallhunt.com/k5/teachers/grade-5/unit-6/lesson-9/lesson.html) and [6.10, All Sorts of Denominators](https://im.kendallhunt.com/k5/teachers/grade-5/unit-6/lesson-10/lesson.html). Their public instructional content supports the sequence, and each identifies [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The anticipated errors are explicitly identified as from memory in the plan.
- Both requested day-shape reports completed without a finding naming section 9.1 or its three days. The frame check returned zero failures.
- The filtered `lesson.py check` stopped because the sandbox supplied no usable temporary directory. Direct, in-memory calls to its piece checks returned no failures for all seven pieces. Printed pagination and physical classroom timing remain unverified.
- No safety or personal-disclosure fault found. No restricted review material or history consulted. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-5:9.1": {"courses/math-grade-5/u09-1/drawing-grid.md": "eb7e529193a98545", "courses/math-grade-5/u09-1/equal-strips.md": "4907f5ea23156a2d", "courses/math-grade-5/u09-1/family.md": "bce3d4d90fffee00", "courses/math-grade-5/u09-1/key-exits.md": "cefb16132e5748af", "courses/math-grade-5/u09-1/opener.md": "2692e600b872589e", "courses/math-grade-5/u09-1/quick-record.md": "e67a9a7810f1694c", "courses/math-grade-5/u09-1/record.md": "c22d04ff5bb08bc2", "docs/courses/math-grade-5/u09-1.md": "0955c56f0d81f7c6"}} -->
