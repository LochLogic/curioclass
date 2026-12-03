STATUS: FAIL
Line: prog social-and-emotional-learning K,1,2
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/sel.csv, the 120 K to 2 rows, with the grade 3 rows that receive them; the CASEL sub-skills and the three AASL codes placed in SEL; the health K to 2 rows the refusal rows cite (health.csv g1-s-unsafe-feels-wrong, g2-v-my-limits-say-stop); `progression.py check sel` (0 failures); the latest Codex read v69 and the fixes merged since (PR 414).

Verdict: Every CASEL sub-skill has a teaching row in each year and grade 2 owns each code once, with the three library codes. PR 414 fixed most of v69's row findings: the teacher now voices the upset character in every big-feelings row, the school walk and cleanup rows carry their safety notes, the kindergarten movement rows clear the floor, grade 2 names mixed feelings for grade 3, the snap-judgment row checks the child's own guess, and the teamwork row now has the help-a-teammate-learn step its AASL code needs. One row still misquotes another subject: g1-rel-say-no gives health grade 1's steps as "say stop, say it again, move away, tell", but health grade 1 teaches "say stop, move away, tell a trusted adult, keep telling", and saying it again under a second push is grade 2's step in both subjects. A teacher would teach grade 2's owner step a year early under health's name. That fix changes meaning and waits for the owner's OK.

Earlier findings: v69 listed 16 FIRM. Eleven were fixed by PR 414 in the rows. One is the FIRM above. Two are SOFT (the jump-rope example, the grade 2 interests step). Two are course items (the kindergarten leave-out bridge, the class vote count on day 59).

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/sel.csv:55 | g1-rel-say-no | FIRM | cross-subject | the parenthesis credits health grade 1 with "say stop, say it again, move away, tell" and calls "say it again, move away, tell" the shared second-push words; health.csv g1-s-unsafe-feels-wrong teaches "say stop, move away, tell a trusted adult, keep telling", and the second push is grade 2's (g2-rel-say-no, g2-v-my-limits-say-stop) | replace the parenthesis with "(the words of health grade 1's 'say stop, move away, tell a trusted adult'; saying no again under a second push waits for grade 2, g2-rel-say-no)" | unit 3 grade 1 days that rehearse a second push move to the grade 1 form |
| data/progressions/sel.csv:75 | g1-sa-skills-grow | SOFT | safety | a jump-rope count is a live example for a week of practice with no space note | add: "Teacher note: swing ropes only in a cleared area away from tables, or choose a non-rope skill." | unit 12 days |
| data/progressions/sel.csv:108 | g2-sa-what-interests-me | SOFT | ladder | the owner-year row repeats grade 1's step (one interest from the private page, a reason); it names no step up | add: "Step up: name one small next step toward the interest and who could help." | grade 3 row assumes it |

For the lower layers:
- docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:13 | with K unit 2 left out, day 23 opens with the omitted calm-down routine; the first listed bridge is later.
- data/plans/social-and-emotional-learning-grades-k-to-2/days.csv day 59 | the class of 30 counts its own vote; the row keeps each tally to ten and has the teacher combine group counts.
- data/plans/social-and-emotional-learning-grades-k-to-2/days.csv day 119 | jump-rope practice beside tower building in one session, no clear area.
- data/plans/social-and-emotional-learning-grades-k-to-2/days.csv day 29 | requires "practice made it easier" as the answer; the row accepts either observation.
- data/plans/social-and-emotional-learning-grades-k-to-2/days.csv day 170 | repeats the grade 1 interests demand.
- docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md unit 16 | the snap-judgment task still names another character's mistake; the row checks the child's own guess.

For the owner: approve the FIRM row fix as written (it keeps the skill id, standard and unit). With it, this slice passes.

Counts: FIRM 1. SOFT 2. Lower-layer items 6.

<!-- read-hashes {"prog:social-and-emotional-learning:1": {"data/progressions/sel.csv#1": "ad12625cc2d98551"}, "prog:social-and-emotional-learning:2": {"data/progressions/sel.csv#2": "46bb8a02295697a4"}, "prog:social-and-emotional-learning:K": {"data/progressions/sel.csv#K": "1e1e09d9485321ad"}} -->
