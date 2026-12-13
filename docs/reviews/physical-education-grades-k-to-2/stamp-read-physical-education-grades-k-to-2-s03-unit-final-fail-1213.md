STATUS: FAIL
RIPPLE: yes: the day 32 and 33 day pages, if they copy the assessment timing, need the per-group block (3 minutes including the 15-second position watch, 30-second signed reasons, 540/150/270 split)

Line read: delta unit:physical-education-grades-k-to-2:3

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| s03.md:52 | FIRM | The changed timing gave each group "three minutes ... plus a separate 15-second position watch" (30 roll + 30 collect + 75 tosses + 15 watch + 45 reasons = 195 s). That is over the days.csv day 32/33 note's "two to three minutes a group". | Made: three minutes per group including the 15-second watch. The signed/acted reasons window is now 30 s (30+30+75+15+30 = 180 s). Three groups = 540 s, and the remainder is 150 + 270 s (focus 960 s). |
| s03.md:43 | SOFT | Item 3 now accepts "a clear mime of receiving the scarf" as the explanation. days.csv asks the child to "say its job". A mime can pass by showing the action again instead of explaining it. | Proposed: accept a mime only when it shows the hands waiting before the scarf arrives, or pair it with a sign for "ready". |
| s03.md:43 vs :52 | SOFT | Item 3 says "ask each child privately", but the timing has all five answer at once, held below peer sightlines. It is private in effect, but the wording differs. | Proposed: "each child answers privately (held below peer sightlines)". |
| s03.md:52 | SOFT | "Separate 15-second position watch" and "Watch all five show ready hands for 15 seconds" say the same thing twice. | Optional trim. |

## Fixed and re-checked
- s03.md:52, the per-group block now fits the days.csv limit of two to three minutes a group. Re-added: 30+30+75+15+30 = 180 s per group, 3 × 180 = 540 s, 540+150+270 = 960 s = focus (16). Session 2+3+4+16+2+2+1 = 30 min. The check does not test less: show and explain are still recorded separately, and only the reply window was shortened (the s08 plan uses 22 s for the same kind of held signs). Speech and access answers keep their private 45-second slots.

## For the layer above
none

## For the layers below
- Day 32 and 33 pages: update the timing to 180 s per group as above, if they copy it.
- Day 26 page: the balloon is fully cloth-covered, with a latex-free soft ball for latex concerns or a missing cover (lines 17 and 100). Check that the page matches.

## Checked / not checked
Checked: every changed hunk (lines 17, 43, 52, 100) against days.csv days 24 to 34 (goal, codes, assess, note: cloth-covered balloon, latex check, two to three minutes a group). Re-added the minutes. Item ownership and codes are unchanged. Parent diff empty.
Not checked: unchanged sections, scope-and-sequence.md and frame.md beyond the parent diff (empty).


(Filed as FAIL on the text it read: the FIRMs above were found there; the fixed text is filed next as a fix pass.)

<!-- read-kind delta -->

<!-- read-hashes {"unit:physical-education-grades-k-to-2:3": {"docs/courses/physical-education-grades-k-to-2/s03.md": "c4d9461a0391a5bc"}} -->
