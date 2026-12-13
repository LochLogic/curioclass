STATUS: PASS
Small-change read of unit:english-language-arts-kindergarten:2
## unit:english-language-arts-kindergarten:2
**What changed.** G1 was retimed on days 70 and 71 (rows and s02.md:200). The RF.K.2e substitution is now mat to rat across days 70 to 75, F5 and the P1 key. Day 72 time is now 32 topic minutes and C1 is 12 minutes. The day 73 time line and the C1 row changed. The T1 gap and retain rule changed (s02.md:217). Exit cards 58, 68, 69 and 71 changed (s02.md:442-453), and the goal map row 71 now uses flutes.
**Checked and sound.** G1 sums to 30 minutes. Together time is 1 min for the F2 reading, 6×20 s for the questions and 8×30 s for the mats, 7 min in all. Individual turns are 15×90 s = 22.5 min (15+10+20+45 s each), and the move takes 0.5 min. The rows split as 3.75 + 2.5 + (2 + 5) + (4 + 11.25) = 28.5 min, plus F2 and the move. That fits the 30-minute grammar block in the day 70 time line. "Fourteen responses" is 6 + 8. The cycle restarts at roster numbers 9, 17 and 25, matching 8 relations. The rat answer is consistent in the rows, F5, P1 and the key. It is a substitution (initial r), so the isolation-word rule on final l, r and x is not engaged. Day 72 adds up: 10 + 10 + 12 = 32. Day 73 adds up: M2 8 + 12, C1 5 and exit 5 make 30, plus 7 concurrent C1 minutes, 10, 15 and 5, for 60 topic minutes. Exit 58 matches items.csv s02-X58b (rehangs). The day 69 card fits the days.csv goal (add the reaction, ask for a detail). The 01b and 02b text claims were not touched. unitplan.py check: PASS (only (Q, R) notes).
Verdict: PASS. No hard fault was found in the changed parts.

| file:line | FIRM/SOFT | issue | fix |
|---|---|---|---|
| s02.md:217 | SOFT | "Toy questions cannot replace information retells" is carried over from unit 1; unit 2 is about weather. | Say "Weather-story questions" or "Story questions". |
| s02.md:200 | SOFT | "Use two minutes from Model for unfinished cells" does not say which Model part on days 70 and 71, or that it fits the frame. | Name the part and its minutes. |
| s02.md:451 | SOFT | The day 69 card drops "Read the practice card aloud twice", which the neighboring rows keep. Its key "any linked response" is loose for a reaction picture. | Restore the read-twice line and give one sample reaction plus its error. |

RIPPLE: none
## For the layer above
None.
## For the lower layers
- items.csv s02-X68av2 still lists "the orange light alone; the lamp post alone". The plan now has "Yusuf opens the window; the plow backs away".
- items.csv s02-X69a/b still use "grins and waves" with a choose-the-picture format; the plan now asks the child to draw the reaction.
- items.csv s02-X71b still uses "A map, a pen" / "Maps; pens"; the plan now uses flute and flutes.
- s02.md:499 (practice column, day 58) still uses "refills" as its example while the exit card uses rehangs. That is harmless but stale.
## Fixed and re-checked
None.

<!-- read-kind delta -->
<!-- read-hashes {"unit:english-language-arts-kindergarten:2": {"docs/courses/english-language-arts-kindergarten/s02.md": "0e59197823823123"}} -->
