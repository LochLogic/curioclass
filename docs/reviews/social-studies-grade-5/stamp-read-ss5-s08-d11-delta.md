STATUS: PASS
RIPPLE: none

delta unit:social-studies-grade-5:8

The diff in docs/courses/social-studies-grade-5/s08.md has four changes:
- The Owner cells of the day 125 table now name each code's own section. The MA.5.T5.6a and 6b handoffs moved to section 9.2.
- A new row records the D1.1 observation on day 113 (X113a, X113b).
- The Proclamation law card no longer prints "excluding loyal slave states and specified occupied areas".
- Day 126 groups are now set from the marked component evidence, not by hands up.

No FIRM found.

| file:line | FIRM or SOFT | what is wrong | exact fix |
|---|---|---|---|
| docs/courses/social-studies-grade-5/s08.md:138 | SOFT | The exit table gives day 113 one prompt: "Why might our question matter to someone outside our class?" The new row at line 68, items s08-X113a and s08-X113b, and u08-1.md all give the observation two prompts: a smaller question, then why that inquiry matters to visitors. The two are compatible (line 138 matches X113b) but not the same. | Replace the line 138 prompt cell with: `X113a and X113b, the D1.1 observation (final six minutes): write one smaller question that helps answer our unit question, then explain why that inquiry matters to visitors. Name a historical or civic reason concerning others.` |
| docs/courses/social-studies-grade-5/s08.md:68 | SOFT | The new row's wrong answer has no error letter, though every other row names one. The register (A to K) has no D1.1 error. Line 93's "Does not" example ("I like battles") also differs from line 68's ("I enjoy battle stories"). | Use one example in both places. Optionally add register row L: `A personal preference stands in for why the question matters to others.` Then cite (L) on line 68. |
| docs/courses/social-studies-grade-5/s08.md:80 | SOFT | The timing note says only the two handoff rows take no minutes on 125. The D1.1 row also takes none on 125, because it runs on 113. | Append: `The D1.1 row is observed on 113 and takes none of day 125's minutes.` |

## For the layer above

None. days.csv day 113 is assess=observe with code D1.1.3-5, matching the new row. Day 125's code list does not include D1.1, and the table does not add it to 125.

## For the layers below

None. Items s08-X113a and s08-X113b (day 113, end, D1.1.3-5, part importance) match line 68's prompts and key. The new law card still lets students answer Q4(a). The card says the order "covered designated areas in rebellion", and Q4(a) names Kentucky as loyal. Section 8.2 teaches the loyal-state exclusion (u08-2.md:15), and register D's repair on 119 covers it. The withheld card no longer hands over the answer.

## Checked and not checked

Checked:
- The Owner cells against days.csv, using the last section that teaches each code:
  - MA.5.T5.2: last day 122, section 8.3.
  - MA.5.T5.4: 8.2.
  - MA.5.T5.5: last day 118, 8.2.
  - MA.5.T5.6 and D2.Civ.12: last day 121, 8.3.
  - D2.His.14: 116, 8.1.
  - D2.His.17, D2.His.16 and D4.1: 123 to 124, 8.4.
  - MA.5.T5.6a and 6b: days 131 and 132, 9.2.
  - D1.1: 113, 8.1.
  All correct.
- The Q4 key and the "meets" example at line 88 still follow from the edited card.
- The 13th, 14th and 15th card text did not change.
- Day 126 still totals 40 minutes (5 + 5 + 30). Groups A to K match the register letters.
- No section page prints the old card text (grep of u08-*.md).
- `scripts/unitplan.py check social-studies-grade-5`: PASS.

Not checked: the sources of unchanged packet items.

## Fixed and re-checked

Nothing fixed.

<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-5:8": {"docs/courses/social-studies-grade-5/s08.md": "7522ece594f47a01"}} -->
