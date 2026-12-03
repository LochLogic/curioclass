STATUS: PASS
Line: prog computer-science K,1,2
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/computer-science.csv, the K to 2 rows, with the grade 3 rows that receive them; the K to 2 standards each row owns; `progression.py check computer-science` (0 failures); the latest Codex read v77 and the fixes merged since (PR 425).

Verdict: Every K to 2 standard has one owner in its grade and all five concepts appear each year. PR 425 fixed the row faults v77 found: the password stays with its holder and a request is told to a trusted adult without giving it, the floor-path rows carry their space controls with a desk-mat option, the fast-runner game became a desk map with invented players, "a name" left the stays-the-same pile, the debugging row plants a wrong-event fault instead of calling a missed event a loop bug, the touchscreen serves both roles, and the explain-build row asks what the child made and what a classmate helped with. No row states something false or unsafe. Two SOFT items remain.

Earlier findings: v77 listed 14 FIRM. Seven were fixed by PR 425 in the rows. Two are SOFT below. Five are course items.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/computer-science.csv:25 | g1-computing-around | SOFT | ladder | naming a device and its use at home, school and town is k-devices-places's task; the grade 1 row adds only a drawing | add: "Grade 1 adds how a person uses computing to finish a task in each place, step by step (find the book, check it out, take it home)." | grade 1 unit days 29 and 31 |
| data/progressions/computer-science.csv:41 | g2-people-solve | SOFT | standards | the row owns E2-SOC-HI-14 and HU-15, but the child's response is only the problem each tool solved; expression (sharing an idea, making music) is shown, not asked | "Children place the tools on the timeline and say what problem each solved or what idea it helped people share." | grade 2 history days |

For the lower layers:
- docs/courses/computer-science-kindergarten/frame.md:190 | the trusted-adult pile still lists a password; the row keeps a password with its holder.
- data/plans/computer-science-grade-2/days.csv:11; docs/courses/computer-science-grade-2/frame.md:244 | live fast-runner play; the row is a desk map with invented players.
- docs/courses/computer-science-grade-2/scope-and-sequence.md:84; frame.md:94, :245; days.csv:18 | E2-PRO-RD-06 is scored on explaining a supplied program; the row asks how the child made theirs.
- docs/courses/computer-science-kindergarten/scope-and-sequence.md:48 | day 27 credits placing supplied answer cards as collecting data; the row has children place their own answers.
- docs/courses/computer-science-grade-1/scope-and-sequence.md:136 | "one person's feeling is not data"; the row sorts how a question is answered.
- docs/courses/computer-science-grade-1/frame.md:236; days.csv:22 | "a name" is still in the stays-the-same sort.
- docs/courses/computer-science-grade-2/frame.md:243, :254; scope-and-sequence.md:125, :166 | the two-way touchscreen sort, the training-data year-end key, the abacus ranked longest on the timeline, and the short-path period that cannot hold its tasks.

Counts: FIRM 0. SOFT 2. Lower-layer items 7.

<!-- read-hashes {"prog:computer-science:1": {"data/progressions/computer-science.csv#1": "868649f0eb8be133"}, "prog:computer-science:2": {"data/progressions/computer-science.csv#2": "645aa534727b1a5f"}, "prog:computer-science:K": {"data/progressions/computer-science.csv#K": "db826d4d04e5a93b"}} -->
