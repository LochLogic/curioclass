STATUS: PASS
Line: prog social-and-emotional-learning 3,4,5
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/sel.csv, the 120 grade 3 to 5 rows, with the K to 2 rows they build on and the grade 6 rows that receive them; the CASEL sub-skills and AASL.III.D.2; `progression.py check sel` (0 failures); the latest Codex read v70 and the fixes merged since (PR 416).

Verdict: Every CASEL sub-skill has one row a grade, grades 3 and 4 begin them and grade 5 owns each once. PR 416 put the safety controls into the rows that prescribe an activity: the cartwheel is gone from the practice record, the stretch rows make room and offer breathing instead, the book tower stays low on desks, the grade 4 build names child-safe scissors, and the park litter row plans on paper and acts only on checked school grounds. The library-schedule row now checks a dated source. No row states something false or unsafe. What remains is SOFT: three owner-year rows claim an advance an earlier row already made, and two grade 5 owner rows leave out part of the code they own.

Earlier findings: v70 listed 17 FIRM. Eight were fixed by PR 416 in the rows. Five are SOFT below. Four are course items (the unit 5 refusal reason, once-a-week load, the classroom-only path for the school proposal, the frame's snack claim).

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/sel.csv:199 | g4-rds-think-ahead | SOFT | ladder | "Grade 4 adds the second person", but g1-rds-think-ahead already names results for one other person and g2 for each person | "Grade 4 adds comparing two people's forecasts with what happened and revising the forecast" | unit 6 grade 4 days |
| data/progressions/sel.csv:227 | g5-soc-thankful | SOFT | ladder | the owner-year advance, thanks naming what help cost, is g4-soc-thankful's step | "Owner year for 3 to 5: thanks given in person or in writing to someone the group disagreed with, naming the cost and the difference" | unit 5 grade 5 days |
| data/progressions/sel.csv:241 | g5-rds-who-is-affected | SOFT | ladder | "the map reaches people outside the school" repeats g2-rds-who-is-affected (families, neighbors) | "Owner year for 3 to 5: weigh which affected group bears the largest cost and how the choice could lower it" | unit 6 grade 5 days |
| data/progressions/sel.csv:217 | g5-soc-fair-rules | SOFT | standards | CASEL Social Awareness 6 includes unwritten expectations that differ by group or place; the owner task uses one written, legally enforced case | add: "Then compare one unwritten expectation that differs between two invented groups (how a club greets newcomers) and who it leaves out." | unit 3 grade 5 days |
| data/progressions/sel.csv:233 | g5-rel-teamwork | SOFT | standards | the row owns AASL.III.D.2, the group's learning as one's own job; solving a deadline problem can be done without helping anyone learn (grade 2's row has that step) | add: "Each student explains one step to the teammate who fell behind and checks that they can do it." | unit 5 grade 5 days |
| data/progressions/sel.csv:139 | g3-soc-why-rules | SOFT | ladder | the three steps (rule, what it makes people do, what happens without it) are grade 2's; following one system is breadth, not a new performance | add: "and trace a second effect: who the rule helps that the line itself does not show (the cooks, the next class)" | unit 3 grade 3 days |

For the lower layers:
- docs/courses/social-and-emotional-learning-grades-3-to-5/frame.md:197 | unit 5 asks for a reason in every refusal; the row allows a plain no.
- docs/courses/social-and-emotional-learning-grades-3-to-5/frame.md:9, :15; scope-and-sequence.md:33, :250 | on the once-a-week path, the watched rehearsals do not fit the minutes the frame gives.
- docs/courses/social-and-emotional-learning-grades-3-to-5/frame.md:209; scope-and-sequence.md:198; days.csv:171 | the classroom-only path swaps the school proposal for a class improvement; the row is a school proposal.
- docs/courses/social-and-emotional-learning-grades-3-to-5/frame.md:204, :287; days.csv:118 | the frame still names a snack claim; the row is now the library schedule.
- data/plans/social-and-emotional-learning-grades-3-to-5/days.csv:188 | park litter action without the row's paper-plan and school-grounds limits.
- data/plans/social-and-emotional-learning-grades-3-to-5/days.csv:38, :107 | the ask-and-offer rehearsals cast the partner differently from the rows.

Counts: FIRM 0. SOFT 6. Lower-layer items 6.

<!-- read-hashes {"prog:social-and-emotional-learning:3": {"data/progressions/sel.csv#3": "d7f37cc45f7e263a"}, "prog:social-and-emotional-learning:4": {"data/progressions/sel.csv#4": "bad6a83035ba07a2"}, "prog:social-and-emotional-learning:5": {"data/progressions/sel.csv#5": "53b66a669a80be7e"}} -->
