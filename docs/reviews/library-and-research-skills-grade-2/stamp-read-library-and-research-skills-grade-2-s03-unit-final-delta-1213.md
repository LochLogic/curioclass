STATUS: PASS
RIPPLE: yes (section 3.1, u03-1.md still prints the old rain case for item 2: line 26 "Both rain reports... Accept noon, gauge or gate", line 28 "rain gauges", line 146 "5 min. Rain". It needs the flower-count case. The day 16 exit case and the day 16 seed-shop page wording also changed.)

Line read: delta unit:library-and-research-skills-grade-2:3

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/library-and-research-skills-grade-2/s03.md:110 | SOFT | "Reserve the packet wording and picture for E17" uses shorthand (E17 = the day 17 exit) that the plan does not define. | Optional: "for the day 17 exit". |
| s03.md:33 | SOFT | "Retrieval only: Review, planned only." doubles the label. | Optional: drop "Review, planned only." here. |
| s03.md:23 | SOFT | The fallback names u02-1's shell guide ("Edge" to page 3) and *In the Sand* by Kai Bell without saying where they are. Both are in u02-1.md (lines 106, 117) and s02.md, so the claim is supported. | Optional: add "(unit 2, days 8 and 9)". |

The checks that found nothing wrong:
- Item 2's new flower case (two observers, same vine, same noon, two versus three open flowers). It keeps a match, a difference and the "check a third source" tick, as days.csv day 19 asks. The key, the error letters C, D and E, and the register rows (now "flower case") agree.
- Item 1. It is split into two prompts, and the key is unchanged.
- The day 16 exit (four versus seven birds at the same bell, check by an independent record of that moment). It fits the goal map row and letter E.
- The day 16 store page ("asks for an order", "Buy seeds here") still sells seed packets, as days.csv day 16 names.
- Timings. Day 19 is still 3+17+2+3; day 20 is unchanged.

## Fixed and re-checked
None. No FIRM was found.

## For the layer above
None.

## For the layers below
- u03-1.md lines 26, 28 and 146 still use the rain-gauge case for item 2 ("Accept noon, gauge or gate"). They should take the flower-count case (*Blooms by the Gate* / *The Gate Vine*, noon, the vine, two and three open flowers).
- u03-1.md: check the day 16 exit (the same-bell bird slips) and the day 16 store page ("Buy seeds here" plus an order form, with the packet wording kept for the day 17 exit).

## Checked / not checked
Checked:
- every changed hunk in context
- days.csv days 15 to 20
- the scope-and-sequence shorter path
- the source of the section-3 fallback names (u02-1.md, s02.md)
- the error register

Not checked:
- unchanged lines
- the frame (no parent diff)
- the day files

<!-- read-kind delta -->

<!-- read-hashes {"unit:library-and-research-skills-grade-2:3": {"docs/courses/library-and-research-skills-grade-2/s03.md": "02b403368160b61a"}} -->
