STATUS: PASS
Line: delta unit:english-language-arts-grade-4:4
RIPPLE: none

Two changes, to the day 152 timing row and the H1/H2 paragraph. H3 listening now happens during the assigned peer's speech in the child's own speaking round, and partner rereading uses three nonperforming rounds. The minutes still work: 5 + 30 + 25 + 15 = 75, plus 15 of skills = 90 (days.csv 152). Thirty children each get a 1-minute H1 slot, and each also gets 45 seconds in H2 plus 2.5 minutes of handovers. The change added one fault: line 341 had children "finish the two lines" in H2 waiting time, while the SL.4.3 code row (line 250) said the notes were made during the thirty H1 minutes. One unit plan gave two times for the same scored note. I fixed both lines to match the section plan: jot during the assigned speech, and finish any last line in H2 waiting time. Verdict after the fix: PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s04.md:341 vs 250 | FIRM (fixed) | The unit plan contradicted itself on when the scored H3 note is written: during the thirty H1 minutes (code row) or in H2 (changed paragraph). | Line 341: "Finish any last line during H2 waiting time." Line 250: "listening notes jotted during the same thirty minutes; any last line is finished in H2 waiting time." |
| s04.md:337 | SOFT | "any three nonperforming rounds" reads as each child's choice. Partners in paired groups need the fixed schedule that u04-6 sets (1/2 in rounds 3 to 5, 3/4 in 1, 2 and 6, 5/6 in 1 to 3). | "in the three nonperforming rounds set for your group pair" |

Counts: 1 FIRM (fixed), 1 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- days.csv 152: launch 5, formal rounds 30, informal rounds 25, feedback 15, known words 10, grammar 5 = 90 minutes. The row in the unit plan matches.
- H1: six groups x 5 children x 1 minute = 30 minutes. H2: 30 x 45 seconds = 22.5 minutes + 2.5 minutes of handovers = 25. The teacher hears one child at a time in both.
- The assigned peer is two places ahead in the same group (u04-6 launch), so listening falls in the child's own round. That leaves the other five rounds free, and three rereading rounds fit.
- days.csv 152 says "Pair rereading uses waiting time" and "two lines of the same assigned peer note". The fixed lines agree.
Fixed and re-checked:
1. s04.md:341: "Finish the two lines during H2 waiting time." became "Finish any last line during H2 waiting time."
2. s04.md:250: "H3, listening notes made during the same thirty minutes." became "H3, listening notes jotted during the same thirty minutes; any last line is finished in H2 waiting time."
I re-read both lines against u04-6.md:286 and they agree. unitplan.py check: PASS docs/courses/english-language-arts-grade-4/s04.md.

<!-- read-hashes {"unit:english-language-arts-grade-4:4": {"docs/courses/english-language-arts-grade-4/s04.md": "008d9289b131f21e"}} -->
<!-- read-kind delta -->
