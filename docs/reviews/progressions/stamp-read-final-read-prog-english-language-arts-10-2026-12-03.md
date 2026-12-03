STATUS: PASS
Line: prog english-language-arts 10
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/ela.csv, the 26 grade 10 rows in full, with the grade 9 rows they grow from and the grade 11 rows that receive them; the grades 9-10 Common Core ELA list; `progression.py check ela` (0 failures); the latest Codex read v41 and the row fixes merged since (PR 398).

Verdict: All 26 grade 10 rows have one owner and all band codes are accounted for. The row-level items in v41 are fixed on main: e10-rl-theme scores one theme across a whole work in grade 10 and sends theme interaction to grade 11, the poetry row no longer sets a line range that excludes the Teasdale poem, and e10-sl-presentation sets a spoken peer explanation beside the formal panel talk for SL.9-10.6 with an account-free shared device. The rows sit at grade 10 depth and hand on cleanly to grade 11.

Earlier findings: v41 listed 12 FIRM. Two were row text and are fixed. Ten are course items, below. The theme ladder break is now the course's: the frame, scope and unit 1 still require two themes where the row scores one.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |

For the lower layers:
- docs/courses/english-language-arts-grade-10/frame.md:29, :132, scope-and-sequence.md:61, s01.md:144, :157, :353 | score one theme across the whole novel (R2); a second theme in tension is an extension, as the row says.
- docs/courses/english-language-arts-grade-10/s07.md:238, :153, :162 | the day 152 fallback must keep a second spoken register; a written piece cannot show SL.9-10.6.
- docs/courses/english-language-arts-grade-10/s07.md:238 | add an adult-student route: a student 18 or older approves their own outside listener.
- docs/courses/english-language-arts-grade-10/s06.md:125, :33 | unit 6 requires a home internet device; the row uses shared school-day access and records an unfinished digital part.
- data/plans/english-language-arts-grade-10/days.csv:88 | day 87 calls grade 10 work (cumulative diction, interacting moves) a grade 9 baseline.
- docs/courses/english-language-arts-grade-10/s02.md:128 | day 41 on one shared device runs 50 minutes; the 40-minute route needs an override.
- docs/courses/english-language-arts-grade-10/scope-and-sequence.md:169, s07.md:77 | the shorter year removes day 149, which holds the last of the whole book and six conferences.
- docs/courses/english-language-arts-grade-10/s03.md:34, :93-94 | W.9-10.9a and W.9-10.10 sit on one row placed in unit 1; unit 5 does not "complete" them.
- docs/courses/english-language-arts-grade-10/frame.md:213 | act 5 of Julius Caesar has three suicides (Cassius, Titinius, Brutus), as frame.md:135 says.
- docs/courses/english-language-arts-grade-10/frame.md:94, :54 | RI.11-12.9 covers 17th, 18th and 19th century documents, not 18th to 20th.
- docs/courses/english-language-arts-grade-10/s02.md:101 | day 41 C1 credits two passages on different topics for comparing how two authors order the same material.

Counts: FIRM 0. SOFT 0. Lower-layer items 11.

<!-- read-hashes {"prog:english-language-arts:10": {"data/progressions/ela.csv#10": "b0408a1778da22d7"}} -->
