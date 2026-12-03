STATUS: PASS
Line: prog social-and-emotional-learning 6,7,8
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/sel.csv, the 120 grade 6 to 8 rows, with the grade 3 to 5 rows they build on and the grade 9 rows and sel-edges.md handoffs that receive them; the CASEL sub-skills; `progression.py check sel` (0 failures); the latest Codex read v71 and the fixes merged since (PR 423).

Verdict: Every CASEL sub-skill is placed once a grade and grade 8 owns all 40. PR 423 fixed the row faults v71 found: the grade 6 calm-down moments are all school settings, the stay-on-task row now has its try-again choice, the grade 8 help row rehearses both the ask and the offer, and the edges note gives the true start year of each model. No row states something false or unsafe, and no row needs a personal disclosure (g7-sa-who-i-am is on invented seventh graders). The SOFT items are owner rows whose stated advance an earlier row already made, two grade 8 owners that leave out part of their code, and the grade 6 upstander card that drops one earlier option. Most of v71's FIRM findings were course pages that disagree with the rows; they are listed for the frame and scope reads.

Earlier findings: v71 listed 20 FIRM. Five were fixed by PR 423 in the rows. Eight are SOFT below. Seven are course items.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/sel.csv:280 | g6-rel-stand-up | SOFT | model | the card "gains report online, for four options" and drops grade 3's "stand with the one left out" without saying so | "gains 'report online', for five options (speak up, stand with the person, support them afterward, get an adult, report online)" | unit 6 grade 6 card |
| data/progressions/sel.csv:292 | g7-rds-think-ahead | SOFT | ladder | "puts the other person's results into the weighing" is g4-rds-think-ahead's step | "Grade 7 adds a second-order result: how the other person's reaction changes what happens to the chooser next" | unit 2 grade 7 days |
| data/progressions/sel.csv:351 | g8-rel-settle-disagreements | SOFT | ladder | a deal where both sides give something up is the grade 5 owner performance | "Each partner states an interest, the pair compares two feasible deals against both interests and writes why the chosen one is fair" | unit 5 grade 8 days |
| data/progressions/sel.csv:359 | g8-rel-stand-up | SOFT | ladder | the safest option at a cost to standing is g5-rel-stand-up's performance | add: "and plans what to do if the friends turn on the student afterward" | unit 6 grade 8 days |
| data/progressions/sel.csv:353 | g8-soc-thankful | SOFT | ladder | thanks for help that cost the helper is grade 5's owner step | "thanks someone whose help also cost the student something (accepting help after refusing it), choosing words and timing" | unit 5 grade 8 days |
| data/progressions/sel.csv:334 | g8-sa-what-interests-me | SOFT | ladder | keep or drop one interest against its cost is grade 5's owner step | "weighs two commitments that serve different purposes and chooses one with a purpose for each" | unit 2 grade 8 days |
| data/progressions/sel.csv:360 | g8-rds-solve-problems | SOFT | standards | the owner of RD3 has only a class community problem; the code also covers an obstacle in one's own life | add: "Then each student applies the same steps privately to an obstacle of their own choosing, real or invented." | unit 6 grade 8 days |
| data/progressions/sel.csv:325 | g8-rds-careful-thinking | SOFT | standards | the owner of RD5 never carries careful thinking from school to outside it, as the grade 4 and 5 owners did | add: "and names one decision outside school where the same pause would help" | unit 1 grade 8 days |

For the lower layers:
- docs/courses/social-and-emotional-learning-grades-6-to-8/frame.md:200; days.csv day 75 | the unit 7 family activity asks each person to name a real group membership; the row is on invented students.
- docs/courses/social-and-emotional-learning-grades-6-to-8/frame.md:11; days.csv day 91 | the base-text note says Native American women were not citizens until 1924; some were, and the 1924 law extended citizenship to those still excluded (social-studies.csv grade 8 rows).
- docs/courses/social-and-emotional-learning-grades-6-to-8/scope-and-sequence.md:182, :188; frame.md:16, :224 | the weekly path puts eight parts on the unit 18 written check, above the six-part limit.
- docs/courses/social-and-emotional-learning-grades-6-to-8/scope-and-sequence.md:149; days.csv:187 to :191 | the scored judgment comes before the class finishes and judges the improvement.
- docs/courses/social-and-emotional-learning-grades-6-to-8/frame.md:198, :339 | the frame removes Brown v. Board from the band; g6-soc-fair-rules compares with the grade 5 history.
- docs/courses/social-and-emotional-learning-grades-6-to-8/frame.md:202; days 91, 93, 94 | the unit 9 rehearsal requires partner-confirmed listening before unit 11 teaches it.
- docs/courses/social-and-emotional-learning-grades-6-to-8/frame.md:8, :194; scope-and-sequence.md:23 | session 1 readiness task and retrieval opening disagree.

Counts: FIRM 0. SOFT 8. Lower-layer items 7.

<!-- read-hashes {"prog:social-and-emotional-learning:6": {"data/progressions/sel.csv#6": "75cb1949d5461c50"}, "prog:social-and-emotional-learning:7": {"data/progressions/sel.csv#7": "be0cd2d854cdfdf9"}, "prog:social-and-emotional-learning:8": {"data/progressions/sel.csv#8": "da624a7b586c627c"}} -->
