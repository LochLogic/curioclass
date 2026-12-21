STATUS: PASS
Line: delta unit:world-geography-and-ancient-civilizations-i:4
RIPPLE: none

The Codex plan-fix changed five places in docs/courses/world-geography-and-ancient-civilizations-i/s04.md, and the parent is unchanged. (1) The Owner cell of eleven day 53 rows (1a to 4b) gained "Separate each response as numbered in the 4.4 print grid." (2) The town dossier now reads "Some free people owe labor. Enslavers claim ownership of other people and force them to work", and "each worker's opinion" became "each person's opinion". (3) The day 43 exit's account now has women weaving as their main task for households that supply their food, and a person sold for debt and forced to carry supplies. (4) The day 51 exit was rewritten as invented Workshop Cards: weavers skip repairs, officials collect the increase, and students argue who gained and who paid. The day 52 exit now shows the cylinder seal impression and keys a technology link. (5) The day 54 Productivity retry is now an invented milling record: three millers, nine then fifteen sacks, four extra sacks to a public store and two to households A and B, with the instruction to issue only the matching question in section 4.4. I read every changed line in context and checked each one against days.csv (days 43, 51, 52 and 53), items.csv (all day 53 items owned by 4.4, numbered), the section plans u04-2.md (E43) and u04-4.md (the print master with its common grid, E51, E52, the E54 milling retry with C, L, D and AI prompts, and the panel 3 dossier), and the pieces u04-4/panel-3.md, key.md and mill.md. Every change agrees with those pages. The arithmetic holds: 15 minus 9 is 6, split 4 and 2, and 9/3 and 15/3 give three and five sacks per worker-day. The day 53 minutes still total 46 with 4c counted once, and every error letter cited exists in the register. The new enslavement wording matches the unit's Limits line and the section and day pages, and it is accurate and age-fit for grade 6. I found no em dashes, product names or UK spellings in the changed lines. `unitplan.py check` passes s04.md, with notes only. No day page is in my list, so daycheck was not run. Verdict: PASS, with no FIRM.

| File:line | Severity | What | Fix |
|---|---|---|---|
| s04.md:53-64 | SOFT | A print direction ("Separate each response as numbered in the 4.4 print grid.") sits inside the Owner cell after "section 4.x", so the cell reads oddly. It points to u04-4's real print master and items.csv numbering, so a teacher can follow it. | not fixed (taste) |
| s04.md:113 | SOFT | The day 51 key is terser than u04-4 E51. It says "productivity rises" but drops the output-per-worker-hour mechanism (more cloth or freed time) that D2.Eco.13 asks for. The section key carries it in full. | not fixed |
| s04.md:121 | SOFT | The Productivity retry is now a shorthand pointer to section 4.4 ("C, three to five sacks per worker-day. L, other access unknown. D, cart repair lost.") with no student-facing questions. u04-4 E54 holds them, so it can be run. | not fixed |

For the layer above: none.
Data fixes for the lead: none.

<!-- read-kind delta -->
<!-- read-hashes {"unit:world-geography-and-ancient-civilizations-i:4": {"docs/courses/world-geography-and-ancient-civilizations-i/s04.md": "a9743385d5d9f3b0"}} -->

<!-- read-kind delta -->
<!-- read-hashes {"unit:world-geography-and-ancient-civilizations-i:4": {"docs/courses/world-geography-and-ancient-civilizations-i/s04.md": "a9743385d5d9f3b0"}} -->
