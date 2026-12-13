STATUS: PASS
RIPPLE: yes: u13-2 (its T1 timing block runs trios one at a time, about a minute each, spoken only; the plan now calls for parallel pictured exchanges with screened positions and retained strips "in 13.2")

Line read: delta unit:social-and-emotional-learning-grades-k-to-2:13

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/social-and-emotional-learning-grades-k-to-2/s13.md:63 | SOFT | The T1 method now says "verify ... from the retained strip". The T1 row at :68 still describes spoken turns with the talk turn card, and it does not say what goes on the strip. These are compatible, but a teacher has to put the two together. | Proposed: name the strip marks in the T1 row (for example a question mark, a reply mark and a "because" mark). |
| docs/courses/social-and-emotional-learning-grades-k-to-2/s13.md:106 | SOFT | The scale is now shown / shown with help / not yet seen. days.csv day 136 reteaches the step "most marked 'not yet'". The plan says "most missed step first" and rehearses assisted steps, which fits, but unlike s14 to s18 it does not spell out the mapping. | Proposed: add "shown means seen independently" as in s14 to s18. |

No FIRM. Checks made:
- Line 12: the hook still has the crossing guard and the library card, as days.csv day 129 names them. Dropping the library worker keeps P1's helper act unseen.
- Line 59, day 134: 4+3+10+3 = 20. Six trios on 134 plus four on 135 makes ten trios of 3, which is 30 children. Day 135: 4+5+8+3 = 20, and the items take 1.5+2+2.5+2 = 8.
- Line 110, weekly: session three is 4+2+11+2+1 = 20, with two waves of five, which is ten trios. Session four is 4+8+5+3 = 20.
- Lines 106 and 108: T1 gets 7 minutes on 134 (inside the 10) and 5 on 135 (the 5-minute block). Day 136 is 4+12+4 = 20.
- Item 4 at :73: the added context ("friend is first in line", "game starts while the brush needs washing") makes the cost in the key, "may miss the first turn", follow from the scene. Code and owner are unchanged.

## Fixed and re-checked
none (no FIRM)

## For the layer above
none

## For the layers below
- u13-2.md:115 ("T1 timing on both days") runs trios one at a time with spoken 20-second turns. The plan at s13.md:63 now asks for parallel pictured exchanges, a screened position, a blank strip and loose symbols, and checking against the retained strip. u13-2 needs to carry that method (u13-2:110 already sets out "screened talk positions").

## Checked / not checked
Checked: every changed hunk in s13.md against days.csv rows 129 to 136 (goal, codes, kinds), with minutes re-added. Not checked: unchanged lines; the scope and frame, since parent_diff is empty.

<!-- read-kind delta -->

<!-- read-hashes {"unit:social-and-emotional-learning-grades-k-to-2:13": {"docs/courses/social-and-emotional-learning-grades-k-to-2/s13.md": "cbb9b81f81388900"}} -->
