STATUS: PASS
Line: delta unit:social-and-emotional-learning-grades-k-to-2:12
RIPPLE: none

The change makes O3's paired turns run in parallel (both partners build their plan privately at once, then each reveals it quietly in a timed 45-second slot, and only step ticks are kept), rewrites item 4 (Friday's three tables with two pencils, one and none, and "Show the check on Friday's result"), restates field 7's minutes and the weekly path, puts the DEFAULTS scale in field 7, and lists the eight grade 1 IDs by name in the leave-out line. The slot adds up, keeping only ticks fits the days.csv rule that SA7 answers are never recorded, the IDs match the frame's unit 12 row, and item 4 still tests SM4's check, taught on days 121 and 123. Section plan u12-2 already carries the new item 4. Verdict: pass, no hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s12.md:44 | SOFT | "Schedule longer oral turns individually outside the rotation before feedback" does not say for whom or how long; read as every child it is unbudgeted time. | "For a child who needs a longer or private turn". |
| s12.md:44 | SOFT | Six seconds per reveal fits only if the plan is shown with pieces; a spoken plan with a helper takes longer for a six-year-old. | Say "show the pieces, naming them briefly". |
| s12.md:44 | SOFT | "revealing the fixed plans quietly to a listener" does not say the listener is the teacher. | "to the teacher". |
| s12.md:59 | SOFT | Item 4's Meets is a look-for, not a child-voice sample ("Find the empty table despite the extra pencil elsewhere"). | Add a sample: "This table has none, so the goal is not done yet." |

Counts: 0 FIRM, 4 SOFT.
For the layer above: none
For the lower layers: none (u12-2 item 4 already matches).
Checked:
- 45-second slot: 7 + 22 + 6 + 6 + 4 = 45.
- Day 126: 4 + 6 + 8:15 + 1:45 = 20; 11 pairs x 45 s = 8 min 15 s. Day 127: 4 + 3 + 12 + 1 = 20; four pairs x 45 s = 3 min; eight panels x 90 s = 12 min. 11 + 4 = 15 pairs. 30 sets x 2 min = 60 min.
- Weekly path: eight pairs x 45 s = 6 min, seven x 45 s = 5 min 15 s; Check/Respond 4 + 12 + 4 = 20. Day 128: 4 + 5 + 8 + 3 = 20.
- Scale on line 102 is shown, shown with help, not yet seen (DEFAULTS.md).
- "Retain only step ticks" fits days.csv day 118 ("SA7 and SA9 answers are never recorded") and field 5.
- Leave-out IDs on line 122 equal the frame's unit 12 list (g1-rds-careful-thinking, g1-rds-check-facts, g1-rds-good-for-us, g1-rds-who-is-affected, g1-sa-i-can-try, g1-sa-skills-grow, g1-sa-what-interests-me, g1-sm-set-goal) and data/progressions/sel.csv.
- Item 4 asks the check on a result against the goal (SM4, frame unit 12 group 2: "checked after a week"); comparing a saved goal with the result is taught on day 121 (exit) and day 123 (practice). The miss "Put out pencils again" is still error E.
Fixed and re-checked: none. unitplan.py check: PASS (s12.md, no edit).

<!-- read-hashes {"unit:social-and-emotional-learning-grades-k-to-2:12": {"docs/courses/social-and-emotional-learning-grades-k-to-2/s12.md": "7a42d4ad768f4db0"}} -->
<!-- read-kind delta -->
