STATUS: PASS
Line: delta unit:social-and-emotional-learning-grades-k-to-2:16
RIPPLE: none

The change rewrites the day 166 RS6 setup into screened waves where only the teacher voices the dare and a live second push, with partners on separate boards. It recasts the day 166 time as four waves of three pairs at 165 seconds and the once-weekly session four as five waves. It rewrites the two SA3 care scenes (Bo's game record, Lee's only clip), adds Sol's blue shirt to make the photo exclusion visible, and moves marking onto the DEFAULTS.md scale. The arithmetic holds, the safety line (teacher voices every push) is kept, the keys stay right and the errors still match. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/social-and-emotional-learning-grades-k-to-2/s16.md:92 | SOFT | "using 16.2's independent directed pictures": RS6 is owned by section 16.1, but the wave procedure lives in u16-2. The pointer is right but reads oddly against the Owner column. | Optional: "the wave procedure in 16.2". |
| docs/courses/social-and-emotional-learning-grades-k-to-2/s16.md:50 | SOFT | The SA3 cost "I'll finish my game record later" is a delay rather than a loss. It is concrete enough for the look-for. | none |
| docs/courses/social-and-emotional-learning-grades-k-to-2/s16.md:96 | SOFT | The scale sentence is appended after "Discard the class sheet ... at unit end", so it reads out of order. | Optional: move it after "Record shown ...". |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Day 166: 4 + 2 + 11 + 3 = 20. Four waves × 165 s = 660 s = 11 min. That is 12 pairs. Day 167 takes the last three pairs as one 165 s wave inside its 3 minutes, so 15 pairs = 30 children, each with one observed dare. This matches the u16-2 wave timeline (20 + 45 + 15 + 5 + 45 + 30 + 5 = 165 s).
- Once weekly: five waves × 2.5 min = 12.5 min. This matches u16-2 session four.
- Safety: only the teacher voices the dare and push. This matches the days.csv 166 and 167 notes.
- The SA3 Bo key: the helper offers company, which fits Bo's wish, and gives a concrete cost. The miss goes straight to the desk (D). For Lee, lending the only clip and taking down the helper's own picture is a real cost. "Draw another bird" ignores Lee's wish (D).
- In the Sol item, the blue shirt makes the red-only rule visibly exclude Sol. The key is unchanged.
- The scale matches DEFAULTS.md and the frame's Evidence line.
Fixed and re-checked: none. unitplan.py check: PASS (no edit; s16.md PASS).

<!-- read-hashes {"unit:social-and-emotional-learning-grades-k-to-2:16": {"docs/courses/social-and-emotional-learning-grades-k-to-2/s16.md": "7a0ccc81eb1145c2"}} -->
<!-- read-kind delta -->
