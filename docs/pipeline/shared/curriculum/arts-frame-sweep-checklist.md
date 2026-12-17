# Arts and Music frame sweep before Claude's final read (2026-12-03)

The K-2 final reads (PR #386) failed all four frames. Before the next final read, sweep each frame, its scope and sequence, and its days.csv for these. Each of them is FIRM, not SOFT.

1. **Cn10 at every layer.** Every row that scores or teaches a Cn10 id must offer the invented or public option, marked the same. That covers the days.csv goal and note, the scope line, and the frame's Units table. The frame having the option is not enough on its own: check every Cn10 day row (`grep Cn10 data/plans/<course>/days.csv`).
2. **Files that agree.** Unit and session counts, once-a-week session lists, the evidence days each unit names, id counts in the frame's prose, and check weeks must match across the frame brief, the frame Units table, the scope and days.csv. Recompute the check weeks from the session counts.
3. **The once-a-week rules.** A making day keeps a session of its own, and no session holds more teaching days than the scope's own cap.
4. **Facts about works.** For every named museum object with a link, open the museum page and confirm that what the frame says about it, including what it does *not* show, is on that page.
5. **Day numbers in prose.** Any "day N" a frame names must be that unit's day in days.csv.

Then file your own passing read as usual.
