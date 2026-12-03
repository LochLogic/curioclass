STATUS: DONE
Source: _scratch\codex-night\reports\v69-prog-social-and-emotional-learning-K12.md
Counts: align 13, owner 3, stale 0, disagree 0.

### 1. data/progressions/sel.csv:55 g1-rel-say-no | owner | cross-subject

Why: Grade 1 health gives the immediate exit in data/progressions/health.csv:31 and docs/courses/health-grades-k-to-2/frame.md:249, but its day 35 expressly teaches a second refusal (data/plans/health-grades-k-to-2/days.csv:36 and docs/courses/health-grades-k-to-2/scope-and-sequence.md:103). Dropping that rehearsal changes a scheduled safety lesson, even though the grade 2 SEL owner and the grade 1 offer of another activity are already explicit in data/progressions/sel.csv:101 and docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:58.

Edit: data/progressions/sel.csv:55 [g1-rel-say-no, notes] | `The child rehearses "No, I don't want to, let's ___ instead", then moving away and telling (the words of health grade 1's "say stop, say it again, move away, tell"; the shared second-push words are "say it again, move away, tell"), when a card character urges a rule break (taking another child's snack).` | `A card character urges a rule break (taking another child's snack). On the first push, refuse ("No, I don't want to"), offer another activity if safe ("let's ___ instead"), move away and tell a trusted adult. Grade 1 health adds: keep telling until help comes. Holding a no under a second push is the grade 2 SEL rehearsal.`

Edit: data/progressions/sel.csv:55 [g1-rel-say-no, cross_subject] | `health:g1-s-choose-and-ask (health applies choosing and asking to safety topics)` | `health:g1-s-unsafe-feels-wrong (moving away, telling a trusted adult and keeping on telling until help comes)`

Edit: data/progressions/sel-edges.md:25 | `- g1-rel-say-no -> health:g1-s-choose-and-ask (health applies choosing and asking to safety topics)` | `- g1-rel-say-no -> health:g1-s-unsafe-feels-wrong (moving away, telling a trusted adult and keeping on telling until help comes)`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:152 | `"No, I don't want to, let's ___ instead", then moving away and telling, when a card character urges taking another child's snack` | `"No, I don't want to", offering "let's ___ instead" if safe, then moving away and telling a trusted adult when a card character urges taking another child's snack`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:152 | `the refusal opens with its "say stop, say it again, move away, tell" as retrieval` | `the refusal opens with its "say stop, move away, tell a trusted adult, keep telling until help comes" as retrieval`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:222 | `health:g1-s-choose-and-ask, health:g1-s-ask-for-help` | `health:g1-s-choose-and-ask, health:g1-s-ask-for-help, health:g1-s-unsafe-feels-wrong`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:222 | `its help-steps and "say stop, say it again, move away, tell"` | `its help-steps and "say stop, move away, tell a trusted adult, keep telling until help comes"`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:57 | `day 89 with its "say stop, say it again, move away, tell" (the shared second-push words)` | `day 89 with its "say stop, move away, tell a trusted adult, keep telling until help comes"`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:90 [day 89, goal] | `Model "No, I don't want to, let's ___ instead", then moving away and telling` | `Model "No, I don't want to", offering "let's ___ instead" if safe, then moving away and telling a trusted adult`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:90 [day 89, note] | `the refusal opens with its "say stop, say it again, move away, tell" (the shared second-push words, "say it again, move away, tell")` | `the refusal opens with its "say stop, move away, tell a trusted adult, keep telling until help comes"`

Edit: data/plans/health-grades-k-to-2/days.csv:36 [day 35, goal] | `say stop, say it again, move away, tell, and keep telling` | `say stop, move away, tell a trusted adult and keep telling until help comes`

Edit: data/plans/health-grades-k-to-2/days.csv:36 [day 35, note] | `Refusal second push in the shared words (SEL STANDARD section 7): say it again, move away, tell.` | `On the first push, move away and get help. If the first adult does not help, tell another.`

Edit: docs/courses/health-grades-k-to-2/scope-and-sequence.md:103 | `say stop, then the shared second push` | `say stop, move away, tell a trusted adult and keep telling until help comes`

Ripple: `data/plans/health-grades-k-to-2/days.csv:36`, `data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:90`, `data/progressions/sel-edges.md:25`, `docs/courses/health-grades-k-to-2/scope-and-sequence.md:103`, `docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:152,222`, `docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:57`. Related wording already covered by the course rule in `docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:16`. Historical copies in `data/plans/defects.csv:2286`, `docs/reviews/frame-social-and-emotional-learning-grades-6-to-8-codex-2026-11-25.md.log:2070`, `docs/reviews/frame-social-and-emotional-learning-grades-9-to-12-codex-2026-11-25.md.log:2361`, `docs/reviews/frame-social-and-emotional-learning-grades-k-to-2-2026-11-25.md:48`, `docs/reviews/sequence-social-and-emotional-learning-grades-k-to-2-2026-11-26.md:194,195,196,197,242`, `docs/reviews/sequence-social-and-emotional-learning-grades-k-to-2-fixes-2026-11-26.md:47,48,91,92,93`.

Options: Keep the repeated refusal as grade 1 health instruction and conditional SEL retrieval, naming its correct health row, or teach the immediate exit in grade 1 and rehearse a second push in grade 2.

Recommend: Use the immediate exit in grade 1 and reserve a second push for grade 2, so the child can leave and get help on the first push.

### 2. data/progressions/sel.csv:78, 115 g1-rds-check-facts, g2-rel-teamwork | align | safety

Why: A vote can lead to children handling litter on grade 1 day 126 or during the grade 2 project. The inspection, gloves, exclusions and chemical restriction already govern both units in docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:22.

Edit: data/progressions/sel.csv:78 [g1-rds-check-facts, notes] | `Step up: three choices and what others prefer.` | `Step up: three choices and what others prefer. Teacher note: for cleanup, inspect the work area first, give children gloves and use no cleaning chemicals. Leave glass, sharp objects and medical waste for staff. Choose an indoor helping task if the area cannot be cleared.`

Edit: data/progressions/sel.csv:115 [g2-rel-teamwork, notes] | `Also owns AASL.III.D.2 (the group's learning as one's own job), placed in SEL by library (docs/courses/library/STANDARD.md section 4).` | `Also owns AASL.III.D.2 (the group's learning as one's own job), placed in SEL by library (docs/courses/library/STANDARD.md section 4). Teacher note: for cleanup, inspect the work area first, give children gloves and use no cleaning chemicals. Leave glass, sharp objects and medical waste for staff. Choose an indoor helping task if the area cannot be cleared.`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:161 | `Clean-up work uses no cleaning chemicals, with gloves.` | `For cleanup, inspect the work area first, give children gloves and use no cleaning chemicals. Leave glass, sharp objects and medical waste for staff. Choose an indoor helping task if the area cannot be cleared.`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:187 [day 186, note] | `Gloves for clean-up, no cleaning chemicals.` | `For cleanup, inspect the work area first, give children gloves and use no cleaning chemicals. Leave glass, sharp objects and medical waste for staff. Choose an indoor helping task if the area cannot be cleared.`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:188 [day 187, note] | `Gloves for clean-up, no cleaning chemicals.` | `For cleanup, inspect the work area first, give children gloves and use no cleaning chemicals. Leave glass, sharp objects and medical waste for staff. Choose an indoor helping task if the area cannot be cleared.`

Ripple: `data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:187,188`, `docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:161`. Related wording already covered by the course rule in `data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:125,127`, `docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:155`, `docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:69`. Historical copies in `docs/reviews/frame-social-and-emotional-learning-grades-6-to-8-codex-2026-11-25.md.log:2093,2130`, `docs/reviews/frame-social-and-emotional-learning-grades-9-to-12-codex-2026-11-25.md.log:2384,2421`.

### 3. data/progressions/sel.csv:66 g1-soc-why-rules | align | safety

Why: The crossing is an example of a sign, and the route already stays on school grounds with an adult at each end in docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:153, docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:61 and data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:103.

Edit: data/progressions/sel.csv:66 [g1-soc-why-rules, notes] | `Step up: rules beyond the classroom, in the whole school.` | `Step up: rules beyond the classroom, in the whole school. Teacher note: plan a route inside school grounds with the class together and an adult at the front and back. View the crossing sign from inside the grounds or use a picture of it.`

Ripple: Related wording already covered by the course rule in `data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:103`, `docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:153`, `docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:61`. Historical copies in `docs/reviews/frame-social-and-emotional-learning-grades-6-to-8-codex-2026-11-25.md.log:2081`, `docs/reviews/frame-social-and-emotional-learning-grades-9-to-12-codex-2026-11-25.md.log:2372`.

### 4. data/progressions/sel.csv:9, 47, 90 k-sm-big-feelings, g1-sm-big-feelings, g2-sm-big-feelings | align | sensitive ground

Why: The three rows assign the upset character to the child. The course assigns the emotion to the teacher or a teacher-held puppet and the response to the child in docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:15, as day 142 already demonstrates in data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:143.

Edit: data/progressions/sel.csv:9 [k-sm-big-feelings, notes] | `The child acts out, with a puppet, a character with a big mad feeling who stops before grabbing, using the pictured step "stop" from the calm-down steps; checked by showing the stop step on a scene card.` | `The teacher voices the character's strong feeling. Each child demonstrates the character's next action from the card. The teacher holds the mad puppet. The child shows the pictured "stop" step instead of grabbing, including on the check card.`

Edit: data/progressions/sel.csv:47 [g1-sm-big-feelings, notes] | `The child acts a character with a big frustrated feeling who uses "stop, breathe" and then picks what to do, and hears how the other character in the scene felt.` | `The teacher voices the character's strong feeling. Each child demonstrates the character's next action from the card. The teacher voices frustration. The child shows "stop, breathe", chooses an action and hears how the other character felt.`

Edit: data/progressions/sel.csv:90 [g2-sm-big-feelings, notes] | `The child acts a character with a strong feeling under a pressure (losing a game in front of friends), uses the calm-down steps and chooses an action, then says what the other choice would have cost.` | `The teacher voices the character's strong feeling. Each child demonstrates the character's next action from the card. After a game loss in front of friends, the child uses the calm-down steps, chooses an action and says what the other choice would have cost.`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:47 | `acts a character with a strong feeling under a pressure (losing a game in front of friends), uses the calm-down steps and chooses an action` | `hears the teacher voice a character upset at losing a game in front of friends, uses the calm-down steps and chooses an action`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:145 | `a puppet with a big mad feeling who stops before grabbing` | `a teacher-held puppet voices a big mad feeling and the child shows the stop before grabbing`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:151 | `a character with a big frustrated feeling who uses "stop, breathe", picks what to do and hears how the other character felt` | `the teacher voices frustration and the child shows "stop, breathe", picks what to do and hears how the other character felt`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:157 | `a character with a strong feeling under a pressure (losing a game in front of friends) who uses the calm-down steps, chooses an action and says what the other choice would have cost` | `the teacher voices a character upset at losing a game in front of friends and the child uses the calm-down steps, chooses an action and says what the other choice would have cost`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:13 [day 12, goal] | `then a puppet with a big mad feeling who stops before grabbing` | `then voice a big mad feeling with a teacher-held puppet while each child shows the stop before grabbing`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:14 [day 13, goal] | `then rehearse the puppet's stop before grabbing with a partner` | `then show the stop before grabbing while the teacher voices the upset puppet and the partner holds the card`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:74 [day 73, goal] | `and a character with a big frustrated feeling who uses "stop, breathe", picks what to do and hears how the other character felt` | `and the teacher voicing a frustrated character while each child shows "stop, breathe", picks what to do and hears how the other character felt`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:141 [day 140, goal] | `and a character losing a game in front of friends who uses the steps, chooses an action and says what the other choice would have cost` | `and the teacher voicing a character upset at losing a game in front of friends while the children use the steps, choose an action and say what the other choice would have cost`

Ripple: `data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:13,14,74,141`, `docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:47,145,151,157`. Related wording already covered by the course rule in `docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:27`. Historical copies in `docs/reviews/frame-social-and-emotional-learning-grades-6-to-8-codex-2026-11-25.md.log:2024,2062,2105`, `docs/reviews/frame-social-and-emotional-learning-grades-9-to-12-codex-2026-11-25.md.log:2315,2353,2396`.

### 5. data/progressions/sel.csv:75 g1-sa-skills-grow | owner | safety

Why: The weeklong chart and the live tower task share grade 1 day 119, and its instructions give no space for swinging a rope (data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:120). The frame actually names the rope in unit 12, so changing the activity or adding a separate rope area calls for a choice (docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:155).

Edit: data/progressions/sel.csv:75 [g1-sa-skills-grow, notes] | `a jump-rope count, writing a letter shape` | `a hand-clapping pattern, writing a letter shape`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:155 | `a jump-rope count, a letter shape` | `a hand-clapping pattern, a letter shape`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:120 [day 119, goal] | `a jump-rope count or a letter shape` | `a hand-clapping pattern or a letter shape`

Ripple: `data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:120`, `docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:155`. Historical copies in `docs/reviews/frame-social-and-emotional-learning-grades-6-to-8-codex-2026-11-25.md.log:2090`, `docs/reviews/frame-social-and-emotional-learning-grades-9-to-12-codex-2026-11-25.md.log:2381`.

Options: Keep jump-rope practice with a cleared, supervised space separate from the tower, or use a hand-clapping pattern and a letter shape at the table.

Recommend: Use the two seated choices so the class can complete the existing session and practice chart in one space.

### 6. data/progressions/sel.csv:2, 26, 30 k-rel-talk-listen, k-rel-different-ways, k-rel-lead-follow | align | safety

Why: The row notes name active games. The cleared floor, walking, no pushing and marked landing spot already apply in docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:22,144,148 and data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:2,41,48.

Edit: data/progressions/sel.csv:2 [k-rel-talk-listen, notes] | `First year: school-day talk only, one listener and one speaker.` | `First year: school-day talk only, one listener and one speaker. Teacher note: clear the floor, leave space between children, and walk without pushing.`

Edit: data/progressions/sel.csv:26 [k-rel-different-ways, notes] | `Teacher note: no child is asked to teach or explain their own culture; offering is the child's choice.` | `Teacher note: no child is asked to teach or explain their own culture; offering is the child's choice. Teacher note: place partners on separate marked spots on a clear floor. For the clapping and jumping game, jump and land on your own spot, without touching.`

Edit: data/progressions/sel.csv:30 [k-rel-lead-follow, notes] | `The band begins with leading and following in a movement game.` | `The band begins with leading and following in a movement game. Teacher note: clear the floor, leave space between children, and walk without pushing.`

Ripple: Related wording already covered by the course rule in `data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:2,41,48`, `docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:144,148`, `docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:23,39`. Historical copies in `docs/reviews/frame-social-and-emotional-learning-grades-6-to-8-codex-2026-11-25.md.log:2017,2041,2045`, `docs/reviews/frame-social-and-emotional-learning-grades-9-to-12-codex-2026-11-25.md.log:2308,2332,2336,4724`.

### 7. data/progressions/sel.csv:43 g1-rel-teamwork | align | safety

Why: The bridge has a holder and a taper. Unit 7 already supplies child-safe scissors and assigns cutting to the table in docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:150 and data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:68.

Edit: data/progressions/sel.csv:43 [g1-rel-teamwork, notes] | `Step up: each teammate has a different view of the task.` | `Step up: each teammate has a different view of the task. Teacher note: supply precut strips or use child-safe scissors at tables. Cut strips on the table before a partner holds them for taping.`

Ripple: Related wording already covered by the course rule in `data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:68`, `docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:150`, `docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:49`. Historical copies in `docs/reviews/frame-social-and-emotional-learning-grades-6-to-8-codex-2026-11-25.md.log:2058`, `docs/reviews/frame-social-and-emotional-learning-grades-9-to-12-codex-2026-11-25.md.log:2349`.

### 8. data/progressions/sel.csv:112 g2-sa-my-strengths | align | sensitive ground

Why: The teacher models an invented bilingual teammate, but the child must then name a personal strength on day 171. The invented option extends to the child's own response under docs/courses/sel/STANDARD.md:174-175.

Edit: data/progressions/sel.csv:112 [g2-sa-my-strengths, notes] | `The child names a strength they can use toward a goal and one a teammate brings, modeled first on an invented teammate whose strength comes from speaking two languages (she helps a new classmate with a word).` | `On an invented team, the child names one strength the main character can use toward a goal and one a teammate brings. The bilingual teammate helps someone with a word. Children may use their own example if they choose.`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:63 | `names a strength they can use toward a goal and one a teammate brings, including an invented teammate's strength that comes from speaking two languages` | `names a strength the main character can use toward a goal and one an invented bilingual teammate brings, with the child's own example optional`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:160 | `a strength the child can use toward a goal and one a teammate brings, modeled first on an invented teammate whose strength comes from speaking two languages (she helps a new classmate with a word)` | `a strength the main character can use toward a goal and one the invented bilingual teammate brings (she helps a new classmate with a word), with the child's own example optional`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:170 [day 169, goal] | `a strength used toward a goal and one a teammate brings (an invented teammate whose strength comes from speaking two languages)` | `a strength an invented character uses toward a goal and one a bilingual teammate brings (she helps a new classmate with a word)`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:172 [day 171, goal] | `After a group task, each child names a strength they used and one a teammate brought, and gives the teammate specific feedback.` | `After a group task, each child names one strength the main character of an invented team can use toward a goal and one a teammate brings. Children may use their own example if they choose. Each gives their teammate specific feedback on the group task.`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:179 [day 178, goal] | `a strength and a teammate's` | `a strength the main character can use toward a goal and one an invented teammate brings`

Ripple: `data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:170,172,179`, `docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:63,160`. Historical copies in `docs/reviews/frame-social-and-emotional-learning-grades-6-to-8-codex-2026-11-25.md.log:2127`, `docs/reviews/frame-social-and-emotional-learning-grades-9-to-12-codex-2026-11-25.md.log:2418`.

### 9. docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:13 k-sm-calm-down, k-sm-stay-on-task | align | downstream agreement

Why: Day 21 calls for a unit 2 record, day 23 retrieves the calm cue and day 26 retrieves the focus cue before the first listed bridge on day 31. The first-ten-minute bridge and the rule against claiming omitted skills already apply under docs/courses/sel/STANDARD.md:279-285, including at the year-end check.

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:9 | `the calm-down routine from kindergarten unit 2 onward and one retrieval item or returning skill with its card, together, never two openings` | `the calm-down routine once introduced and one retrieval item or returning skill with its card, together, never two openings. When K unit 2 was left out, start the calm cue in the first later unit taught`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:13 | `feelings faces and calm-down steps (unit 2; first needed by units 4 and 5, then 8 and 14)` | `the one-step calm cue (unit 2; first needed in unit 3, normally day 23) and feelings faces (unit 2; first needed again in unit 4, day 31), with later bridges in units 5, 8 and 14`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:13 | `Kindergarten has no earlier year, so these bridges are the only fallback there.` | `Kindergarten has no earlier year, so these bridges are the only fallback there. If K unit 2 was left out, omit its evidence from day 21. At the first later unit taught, use the first ten minutes to show the one-step calm cue before use. On day 26 model "eyes on my work" if needed. Do not score or claim the omitted unit.`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:132 | `Units 5, 8, 14` | `Unit 3, then later units including 4, 5, 6, 8 and 14`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:146 | `Retrieval: the calm-down steps (unit 2) in the openings.` | `Retrieval: the calm-down steps (unit 2) in the openings. If unit 2 was left out, teach the one-step calm cue before first use. Model "eyes on my work" on day 26 if needed.`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:169 | `unit 2's record of both steps done on the card (sessions 18 and 19, the same task form within two weeks) stands for it, its column kept until the respond session.` | `unit 2's record of both steps done on the card (sessions 18 and 19, the same task form within two weeks) stands for it, its column kept until the respond session. If unit 2 was left out, use only the unit 1 items and omit the calm-down opening on days 21 and 22.`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:170 | `one item each from units 1 and 2 (a turn, the calm-down steps)` | `a turn from unit 1 and, only if unit 2 was taught, the calm-down steps`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:11 | `from day 12 the calm-down routine together with one retrieval item, never two openings` | `from day 12 the calm-down routine together with one retrieval item, or from the first later unit taught if K unit 2 was left out`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:17 | `the feelings faces and calm-down steps (unit 2) on days 31, 39, 73 and 140` | `the one-step calm cue (unit 2) before its first later use, normally on day 23, and feelings faces on day 31, with the existing card bridges on days 39, 73 and 140`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:17 | `Each is named in the day's note.` | `Each is named in the day's note. If K unit 2 was left out, omit its evidence from day 21. At the first later unit taught, use the first ten minutes to show the one-step calm cue before use. On day 26 model "eyes on my work" if needed. Do not score or claim the omitted unit.`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:31 | `The calm-down routine and "eyes on my work" return as retrieval.` | `If unit 2 was taught, retrieve the calm-down routine and "eyes on my work". Otherwise introduce the calm cue on day 23 and model "eyes on my work" on day 26.`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:103 | `its column kept until day 22.` | `its column kept until day 22. If unit 2 was left out, use only the unit 1 items and omit the calm-down opening on days 21 and 22.`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:104 | `one item each from units 1 and 2 (a turn, the calm-down steps)` | `a turn from unit 1 and, only if unit 2 was taught, the calm-down steps`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:22 [day 21, note] | `The frame's calm-down item is not collected again: the unit 2 record of both steps done on the card (days 18 and 19, within ten school days, same task form) stands for it (collect once).` | `If unit 2 was taught, reuse its record from days 18 and 19 (collect once, same task form within ten school days). If it was left out, use only the unit 1 items and omit the calm-down opening today and on day 22.`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:24 [day 23, note] | `Opening: the calm-down routine as retrieval.` | `Opening: if unit 2 was taught, retrieve the calm-down routine. If it was left out, use the first ten minutes in place of the opening and part of rehearsal to model and try the one-step calm cue before use. Claim no unit 2 skill.`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:27 [day 26, note] | `The keep-going step ("eyes on my work") returns in the opening.` | `In the opening, retrieve "eyes on my work" if unit 2 was taught. Otherwise model it once before use and leave it unscored.`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:32 [day 31, note] | `the first ten minutes teach the feelings faces and "stop, breathe" in their one-step form and claim none of unit 2's sub-skills` | `use the first ten minutes for the feelings faces and any one-step calm cue children have yet to learn. Claim none of unit 2's sub-skills`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:52 [day 51, goal] | `one item each from units 1 and 2 (a turn, the calm-down steps)` | `a turn from unit 1 and, only if unit 2 was taught, the calm-down steps`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:54 [day 53, note] | `Opening: the calm-down routine and "everyone can join" as retrieval.` | `Opening: retrieve the calm-down routine and "everyone can join" where taught. If this is the first unit taught after an omitted unit 2, use the first ten minutes to model and try the one-step calm cue before use.`

Ripple: `data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:22,24,27,32,52,54`, `docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:9,132,146,169,170`, `docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:11,17,31,103,104`. Historical copies in `docs/reviews/sequence-social-and-emotional-learning-grades-k-to-2-2026-11-26.md:97,98`, `docs/reviews/sequence-social-and-emotional-learning-grades-k-to-2-fixes-2026-11-26.md:30,65,66`.

### 10. data/progressions/sel.csv:88 g2-sa-name-feelings | align | ladder

Why: Two feelings at the same time are already assigned to unit 14 in docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:90,145 and assumed by grade 3 in data/progressions/sel.csv:122. Hidden feelings, feelings that change, and feelings in different places do not supply that rehearsal or its evidence.

Edit: data/progressions/sel.csv:88 [g2-sa-name-feelings, notes] | `Owner year for K to 2: mixed or hidden feelings.` | `On another pictured card, an invented child is proud to join the team and nervous about the first game at the same time. Name both feelings and match each to a story clue. Owner year for K to 2: mixed and hidden feelings.`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:45 | `Grade 2: mixed or hidden feelings.` | `Grade 2: mixed and hidden feelings.`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:157 | `and the clue that shows a character's feeling when the face hides it (SA3)` | `and the clue that shows a character's feeling when the face hides it, then two feelings at once (proud to join a team and nervous about the first game), with one story clue for each (SA3)`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:157 | `the hidden-feeling clue; the changed thought` | `the hidden-feeling clue, both feelings and their clues on a new mixed-feeling card, and the changed thought`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:79 | `Hidden and changing feelings, with what the character cares about in the chain` | `Hidden feelings, two feelings at once with a clue for each, and changing feelings with what the character cares about in the chain`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:79 | `one prompt for each part of the codes, AASL.V.D.1 included` | `one prompt for each part of the codes, including a new picture for both feelings at once and their clues, and AASL.V.D.1`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:138 [day 137, goal] | `and the clue when a face hides a feeling` | `and the clue when a face hides a feeling, then both feelings and their clues for a child proud to join a team and nervous about its first game`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:139 [day 138, goal] | `finding the hidden-feeling clue on picture cards` | `finding a hidden-feeling clue on one card and naming two feelings at once with a clue for each on another`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:147 [day 146, goal] | `the hidden-feeling clue` | `the hidden-feeling clue and, on a new picture, both feelings the character has at once with a clue for each`

Ripple: `data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:138,139,147`, `docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:45,157`, `docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:79`. Historical copies in `docs/reviews/frame-social-and-emotional-learning-grades-6-to-8-codex-2026-11-25.md.log:2103`, `docs/reviews/frame-social-and-emotional-learning-grades-9-to-12-codex-2026-11-25.md.log:2394`.

### 11. data/progressions/sel.csv:115 g2-rel-teamwork | align | standard alignment

Why: Solving a materials or turn-taking problem meets the teamwork requirement but can leave the learning part unobserved. Both are already owned here: docs/courses/library/STANDARD.md:140 assigns responsibility for the group's learning to SEL, and docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:161 applies it to this project.

Edit: data/progressions/sel.csv:115 [g2-rel-teamwork, notes] | `The group plans and carries out a class helping project with roles, and the child solves one team problem with the talk turn card.` | `The group plans and carries out a class helping project with roles, and the child solves one team problem with the talk turn card. Each child helps a teammate learn one project step: ask which step needs explaining, show it or explain it, and give the teammate a turn to try. The teacher watches for that exchange as well as the team's solution.`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:161 | `the group plans and carries out the project with roles and solves one team problem with the talk turn card` | `the group plans and carries out the project with roles and solves one team problem with the talk turn card. Each child asks which step a teammate needs help with, shows or explains it, and gives the teammate a turn to try`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:161 | `a team problem solved with the talk turn card, watched against the look-fors` | `a team problem solved with the talk turn card, with each child observed helping a teammate learn a step and giving the teammate a turn`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:12 | `RS4 and AASL.III.D.2 on day 191` | `RS4 for the team solution and AASL.III.D.2 for each child helping a teammate learn a step on day 191`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:95 | `a team problem solved with the talk turn card` | `a team problem solved with the talk turn card and each child helping a teammate learn a step`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:95 | `the watched team problem standing for RS4 and AASL.III.D.2` | `the watched team solution standing for RS4 and the watched help with learning for AASL.III.D.2`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:186 [day 185, goal] | `solving one team problem with the talk turn card` | `solving one team problem with the talk turn card, including how to ask which step a teammate needs, show or explain it and give the teammate a turn`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:187 [day 186, goal] | `solving one team problem with the talk turn card` | `solving one team problem with the talk turn card. Partners take turns asking which step needs explaining, showing or explaining it and letting the teammate try`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:188 [day 187, goal] | `groups finish the project and say what the story partner's way added` | `groups finish the project, switching who helps and who tries so every child teaches a teammate one step, and say what the story partner's way added`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:191 [day 190, goal] | `the teacher marks the first groups solving a team problem with the talk turn card` | `on an unseen project card the teacher marks the first groups solving a team problem with the talk turn card and each child helping a teammate learn one step, with a turn to try`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:192 [day 191, goal] | `a team problem solved with the talk turn card for groups not yet seen` | `the same two look-fors on a fresh project card for groups not yet seen: a team solution with the talk turn card and each child helping a teammate learn one step, with a turn to try`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:192 [day 191, goal] | `The watched team problem stands for RS4 and AASL.III.D.2, so the page does not ask them.` | `The watched team solution stands for RS4. The watched exchange in which a teammate learns a step stands for AASL.III.D.2.`

Ripple: `data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:186,187,188,191,192`, `docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:161`, `docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:12,95`. The separate grade 3 teamwork task uses the same phrase in `data/plans/social-and-emotional-learning-grades-3-to-5/days.csv:64`, `docs/courses/social-and-emotional-learning-grades-3-to-5/frame.md:198`, `docs/reviews/frame-health-grades-3-to-5-codex-2026-11-25.md.log:6504`, `docs/reviews/frame-social-and-emotional-learning-grades-3-to-5-codex-2026-11-25.md.log:1170,1939,2285`. Historical copies in `docs/reviews/frame-social-and-emotional-learning-grades-6-to-8-codex-2026-11-25.md.log:2130`, `docs/reviews/frame-social-and-emotional-learning-grades-9-to-12-codex-2026-11-25.md.log:2421`, `docs/reviews/sequence-social-and-emotional-learning-grades-k-to-2-2026-11-26.md:88`, `docs/reviews/sequence-social-and-emotional-learning-grades-k-to-2-fixes-2026-11-26.md:27,28`.

### 12. data/progressions/sel.csv:104 g2-sa-snap-judgments | align | standard alignment

Why: The row and unit describe correcting a character's guess, while data/standards/casel-5.txt:15 and docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:19 expressly require checking one's own. The same lunch case, question and cost can show whose first idea the child checked.

Edit: data/progressions/sel.csv:104 [g2-sa-snap-judgments, notes] | `The child catches a character's snap judgment about a classmate who is quiet at lunch, checks it by asking, and names what the wrong guess cost that classmate.` | `Show an invented classmate sitting quietly at lunch. Each child privately picks a possible explanation, asks the teacher-held character an open question, and uses the answer to confirm or change their first idea. Name one cost of acting on an unchecked guess. Children may point to pictures for the idea, question and response.`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:60 | `catches a character's snap judgment about a classmate who is quiet at lunch, checks it by asking, and names what the wrong guess cost that classmate` | `privately picks a possible explanation for a classmate sitting quietly at lunch, asks an open question, confirms or changes the first idea and names a cost of acting on an unchecked guess`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:159 | `a snap judgment about a classmate who is quiet at lunch caught, checked by asking, and what the wrong guess cost that classmate` | `each child privately picks a possible reason an invented classmate is quiet at lunch, asks the teacher-held character an open question, confirms or changes the first idea and names one cost of acting on an unchecked guess`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:87 | `the snap judgment rests on a classmate who is quiet at lunch` | `each child checks their own first idea about an invented classmate who is quiet at lunch`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:165 [day 164, goal] | `a snap judgment about a classmate who is quiet at lunch caught, checked by asking, with what the wrong guess cost` | `how to privately pick a possible reason a classmate is quiet at lunch, ask the teacher-held character an open question, confirm or change the first idea, and name one cost of acting on an unchecked guess`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:166 [day 165, goal] | `the asking check on two new cards, each on a neutral trait` | `the asking check on two new cards, each on a neutral trait: each child privately picks a first idea and asks or points to an open question. The teacher voices the character's answer for all pairs. Each child uses it to confirm or change the first idea`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:168 [day 167, goal] | `the checked guess and its cost` | `choose a first idea from an unseen scene, ask or point to an open question, use the character's pictured answer to confirm or change the first idea, and name one cost of leaving it unchecked`

Ripple: `data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:165,166,168`, `docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:60,159`, `docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:87`. Historical copies in `data/plans/defects.csv:2288`, `docs/reviews/frame-social-and-emotional-learning-grades-6-to-8-codex-2026-11-25.md.log:2119`, `docs/reviews/frame-social-and-emotional-learning-grades-9-to-12-codex-2026-11-25.md.log:2410`, `docs/reviews/sequence-social-and-emotional-learning-grades-k-to-2-fixes-2026-11-26.md:98,99,100`.

### 13. data/progressions/sel.csv:82 g2-soc-fair-rules | align | standard alignment

Why: The grade 2 check compares different groups' rules for the same thing, but two unrelated games with stated rules can satisfy the lesson. Unwritten group rules are explicit in data/standards/casel-5.txt:31, and data/progressions/sel.csv:82 keeps historical cases in grade 5.

Edit: data/progressions/sel.csv:82 [g2-soc-fair-rules, notes] | `The child compares a fair and an unfair recess game rule in two invented games (grade 1 rewrote a club rule), says who each leaves out and what it costs them, and the class rewrites the unfair one.` | `Show two invented groups playing the same recess game. In one, children silently make room for the next player. In the other, regular players always choose their friends first. Name each unspoken rule, who can join, who may be left out and the cost. Change the unfair rule and try it.`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:156 | `a fair and an unfair recess game rule in two invented games, who each leaves out and what it costs them, and the class rewrites the unfair one` | `two invented groups play the same recess game. One silently makes room for the next player and the other picks friends first. Children name each unspoken rule, who can join, who may be left out and the cost, then change the unfair rule and try it`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:156 | `who the rule leaves out and the cost; the honest action` | `the two unspoken rules, who may be left out and the cost; the honest action`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:75 | `fair and honest with a recess game rule` | `fair and honest with two groups' unspoken rules for the same recess game`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:133 [day 132, goal] | `Model a fair and an unfair recess game rule in two invented games and who each leaves out at what cost, the true action` | `Model two invented groups playing the same recess game: one silently makes room for the next player and the other picks friends first. Name the unspoken rules, who can join, who may be left out and the cost. Then model the true action`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:134 [day 133, goal] | `naming who a recess game rule leaves out and its cost` | `inferring the two unspoken rules from what the players do, who may be left out and the cost`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:135 [day 134, goal] | `rewrites the unfair recess game rule` | `changes the unfair rule and tries the fair version`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:136 [day 135, goal] | `two places or groups with different rules for the same thing; who an unfair rule leaves out and the cost` | `what two groups do in the same recess game, the unspoken rule in each, who may be left out and the cost`

Ripple: `data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:133,134,135,136`, `docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:156`, `docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:75`. Historical copies in `data/plans/defects.csv:2288`, `docs/reviews/sequence-social-and-emotional-learning-grades-k-to-2-fixes-2026-11-26.md:95,96,97`.

### 14. data/progressions/sel.csv:108 g2-sa-what-interests-me | owner | ladder

Why: Grade 1 already asks for an interest and a reason that can include helping someone (data/progressions/sel.csv:76). Choosing between two activities for a purpose introduces a distinct grade 2 performance, while grade 3 already owns the two-week log in data/progressions/sel.csv:131.

Edit: data/progressions/sel.csv:108 [g2-sa-what-interests-me, notes] | `The child picks one interest from their private page and names a reason to work at it. Checked only that the steps were followed.` | `From two pictured things an invented child could do for the same interest, choose the one that serves the child's purpose and show why. A child may use their own private page instead. Check only that a choice was linked to a purpose.`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:65 | `picks one interest from their private page and names a reason to work at it` | `chooses between two activities for the same interest and shows which serves the stated purpose and why`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:160 | `one interest picked from the private page and a reason to work at it, checked only that the steps were followed` | `one of two pictured activities chosen for the same interest to fit an invented child's purpose, with why shown. Children may use their own private page. Check only that a choice was linked to a purpose`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:91 | `What I want to grow, with the invented bilingual teammate and specific feedback` | `What I want to grow, with a choice between two activities for one purpose, the invented bilingual teammate and specific feedback`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:170 [day 169, goal] | `one interest picked from the private page with a reason to work at it` | `two activities for an invented child's interest and how to choose the one that serves the child's purpose`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:171 [day 170, goal] | `each child picks an interest and a reason on the private page` | `each child chooses between two pictured activities for one interest and shows which fits the invented child's purpose and why. Children may use their own private page instead`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:179 [day 178, goal] | `circle the page that shows a reason for an interest` | `choose between two pictured activities for one interest and show why the choice fits the invented child's purpose`

Ripple: `data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:170,171,179`, `docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:65,160`, `docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:91`. Historical copies in `docs/reviews/frame-social-and-emotional-learning-grades-6-to-8-codex-2026-11-25.md.log:2123`, `docs/reviews/frame-social-and-emotional-learning-grades-9-to-12-codex-2026-11-25.md.log:2414`.

Options: Have grade 2 choose between two activities for one interest according to purpose, or keep one activity and ask how it serves a named purpose in a concrete example. Either creates a step beyond grade 1.

Recommend: Choose between two pictured activities because the choice shows how the purpose guided the decision and leaves the two-week log in grade 3.

### 15. data/progressions/sel.csv:35 k-rds-check-facts | align | downstream agreement

Why: Kindergarten math limits each category to ten (data/progressions/math.csv:17). In the planned class of 30, a two-choice vote of 16 to 14 exceeds that limit in both piles, and a 15 to 15 vote makes the required “more chose” answer false.

Edit: data/progressions/sel.csv:35 [k-rds-check-facts, notes] | `The class picks a class game by counting picture votes, and the child says "we checked, more chose ___"; checked by reading which group is bigger on a sorted tally. First year: counting small groups only.` | `Children independently sort and compare picture tallies with at most ten votes per choice. For a whole-class vote, the teacher combines small groups' counts and announces the class result. If the counts tie, say "the same number" and use the agreed tiebreaker. Check the child on a sorted tally within the same limit: more or the same number.`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:149 | `picking a class game by counting picture votes, "we checked, more chose ___"` | `picking a class game with picture votes in groups of at most ten. Children compare their piles. The teacher combines the groups' counts and announces the class result, using an agreed tiebreaker for equal counts`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:149 | `which group is bigger on a sorted tally` | `which group has more or whether they have the same number, with at most ten pictures in either category`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:43 | `the picture-vote count leaning on kindergarten math's sorting, taught before` | `children sorting and comparing picture votes with at most ten per choice, and the teacher combining group counts for the class result`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:43 | `a pictured page, one prompt for each of the eight sub-skills, and stop-think-choose on an unseen card` | `a pictured page, one prompt for each of the eight sub-skills, including a more-or-same tally with at most ten per choice, and stop-think-choose on an unseen card`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:58 [day 57, goal] | `picking a class game by counting picture votes ("we checked, more chose ___")` | `comparing picture votes for a class game (at most ten per choice), saying which has more or "the same number"`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:59 [day 58, goal] | `count a picture vote` | `compare a picture vote, each child sorting and counting at most ten per choice and showing which has more or whether the counts are equal`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:60 [day 59, goal] | `The class counts its own picture vote on which game to play and says "we checked, more chose ___"; pairs act a fix` | `In groups of at most ten, children sort picture votes on which game to play and compare their piles. The teacher combines the group counts and announces the class result. If the totals tie, say "the same number" and use the agreed tiebreaker. Pairs act a fix`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:64 [day 63, goal] | `which group is bigger on a sorted tally` | `which group has more or whether the groups have the same number on a sorted tally with at most ten pictures per choice`

Ripple: `data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:58,59,60,64`, `docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:149`, `docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:43`. Historical copies in `docs/reviews/frame-social-and-emotional-learning-grades-6-to-8-codex-2026-11-25.md.log:2050`, `docs/reviews/frame-social-and-emotional-learning-grades-9-to-12-codex-2026-11-25.md.log:2341`.

### 16. data/progressions/sel.csv:18 k-sa-skills-grow | align | content

Why: An invented character can improve after practice and help, but the result of a child's three tries is open. Giving credit for an accurate observation and using the story for evidence of learning preserves the skill in data/standards/casel-5.txt:17.

Edit: data/progressions/sel.csv:18 [k-sa-skills-grow, notes] | `The child sees a character who could not hop on one foot, practiced, got help, and then could; the class tries a short new skill (a clapping pattern) three times and sees it get easier. Taught as practice and help making you better, never as a promise that believing raises results. Where K to 2 starts: a skill seen getting easier over three tries.` | `The child sees a character who could not hop on one foot, practiced, got help, and then could. Try the clap three times with a modeled tip. Say or show what changed or stayed hard and one thing to try next. In the invented story, identify how practice and help supported the character. Accept either observation about the clap. The next try is for practice.`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:146 | `the class tries a clapping pattern three times and sees it get easier` | `the class tries a clapping pattern three times with a modeled tip, says or shows what changed or stayed hard and picks one thing to try next`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:146 | `the clapping pattern tried again, said as "practice made it easier"` | `the clapping pattern tried again, with an honest observation accepted either way and a pictured prompt on how practice and help supported the hopping character`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:31 | `practice that makes a clapping pattern easier, never belief alone` | `three tries at a clapping pattern with a modeled tip and an observation of what changed or stayed hard`

Edit: docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:31 | `the clapping pattern said as "practice made it easier"` | `the clapping pattern tried again, either observation accepted, with the child showing how practice and help supported the hopping character`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:27 [day 26, goal] | `the class tries a clapping pattern for the first of three tries` | `the teacher models a tip and the class tries a clapping pattern for the first of three tries`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:28 [day 27, goal] | `the class tries the clapping pattern twice more and says how it got easier` | `the class tries the clapping pattern twice more and each child says or shows what changed or stayed hard and one thing to try next`

Edit: data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:30 [day 29, goal] | `the clapping pattern tried again, said as "practice made it easier"` | `the clapping pattern tried again. Accept what changed or stayed hard. On the pictured check the child shows how practice and help supported the hopping character`

Ripple: `data/plans/social-and-emotional-learning-grades-k-to-2/days.csv:27,28,30`, `docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:146`, `docs/courses/social-and-emotional-learning-grades-k-to-2/scope-and-sequence.md:31`. Historical copies in `docs/reviews/frame-social-and-emotional-learning-grades-6-to-8-codex-2026-11-25.md.log:2033`, `docs/reviews/frame-social-and-emotional-learning-grades-9-to-12-codex-2026-11-25.md.log:2324`.

Owner list:

- Finding 1. Should first graders rehearse saying no twice, or leave and get help on the first push? Recommend leaving on the first push.
- Finding 5. Should grade 1 set up a separate rope area or use a hand-clapping pattern at the table? Recommend the seated pattern.
- Finding 14. Should second graders choose between two activities to fit a purpose, or explain how one activity serves it? Recommend choosing between two.
