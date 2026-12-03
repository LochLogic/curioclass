STATUS: PASS
Line: prog computer-science 3,4,5
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/computer-science.csv, the grade 3 to 5 rows, with the K to 2 rows they build on and the grade 6 rows that receive them; the grade 3 to 5 standards each row owns; `progression.py check computer-science` (0 failures); the latest Codex read v78 and the fixes merged since (PR 427).

Verdict: Every grade 3 to 5 standard has one owner in its grade. PR 427 fixed the row faults v78 found: programs credit authors by teacher-held codes, not names; the troubleshooting row keeps students off power cords and outlets; the three act-out network rows carry their trip controls; the grade 5 variables row has each student build or modify the blocks; the data report row names the digital report and marks a handwritten one part met; the machine-learning row no longer says a machine needs many examples; the integrity side of the triad is protection against improper change, not truth; and the benefits row asks for an effect on the community. No row states something false or unsafe. Six SOFT items remain.

Earlier findings: v78 listed 13 FIRM and 11 SOFT. Nine FIRM were fixed by PR 427 in the rows; four were course items. Of the SOFT, six still apply to the rows and are below.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/computer-science.csv:70 | g4-debug-increment | SOFT | content | "the bug is found because the last piece is the only change" teaches that the bug is always in the newest piece; a new input can expose an older mistake | "the newest piece is the first place to look, because it is the only change; if it is clean, retest the earlier pieces with the new input" | grade 4 debugging days |
| data/progressions/computer-science.csv:46 | g3-algorithm-effects | SOFT | sensitive ground | "carried out on the class" and compared by students with different needs can make real classmates the examples | "carried out with invented people on case cards and compared by their effect on people with different needs" | grade 3 unit days |
| data/progressions/computer-science.csv:64 | g4-table-tool | SOFT | content | "sort a column" can be done on one column alone, which breaks records apart | "sort the table by one column, keeping each record's row together" (and the same words in g5-collect-tools, line 80) | grade 4 and 5 table days |
| data/progressions/computer-science.csv:79 | g5-visual-algorithm | SOFT | cross-subject | the math lean m5-two-patterns compares two rules; the counter uses one rule | name the grade 4 one-rule pattern row instead, or drop the lean | none |
| data/progressions/computer-science.csv:85 | g5-systematic-debug | SOFT | evidence | the last action named is saying which strategy found the bug; the fix and retest are not asked | add: "then fix it, retest, and record the result on the test-table" | grade 5 debugging days |
| data/progressions/computer-science.csv:77 | g5-human-centered | SOFT | evidence | finding each idea in a finished product cannot show that users were asked or tested with | "find where each idea shows in it, and say what evidence would show the designers asked or tested with users" | grade 5 unit days |

For the lower layers:
- docs/courses/computer-science-grade-3/frame.md:112, :268; days.csv:16, :20 | the saved-comment author credit, scoring PD-05 on saying a change instead of making one, and the debug collection of separate programs.
- docs/courses/computer-science-grade-4/frame.md:252; days.csv:27 | infers every red shape will be called one label.
- docs/courses/computer-science-grade-5/scope-and-sequence.md:54 | guarantees a small tilted triangle is mislabeled and the count changes.
- docs/courses/computer-science-grade-5/scope-and-sequence.md:176 | the 30-minute path for days 18 and 25 needs 34 minutes.
- docs/courses/computer-science-grade-5/scope-and-sequence.md:148 | two views with one dated source per case.

Counts: FIRM 0. SOFT 6. Lower-layer items 5.

<!-- read-hashes {"prog:computer-science:3": {"data/progressions/computer-science.csv#3": "4f458388e77dc9bd"}, "prog:computer-science:4": {"data/progressions/computer-science.csv#4": "3efa309052110e74"}, "prog:computer-science:5": {"data/progressions/computer-science.csv#5": "eb1378860b4f88f4"}} -->
