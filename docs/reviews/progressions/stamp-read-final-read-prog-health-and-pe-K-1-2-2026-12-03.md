STATUS: FAIL
Line: prog health-and-pe K,1,2
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/health.csv and data/progressions/physical-education.csv, the K to 2 rows (52 health, 48 PE), with the grade 3 rows that receive them; the NHES and SHAPE indicators each row owns; `progression.py check health` and `check physical-education` (0 failures each); the cross-grade read v59 and the row fixes merged since (PR 441, kept from the closed PR 424). No grade-band Codex read of this slice was ever run, so this is a first full read of the rows.

Verdict: Every K to 2 indicator has one owner in its grade and each handoff is picked up in grade 3. PR 441 fixed two v59 row faults here: the kindergarten food row makes tasting optional after an allergy check, with pictures completing the task, and the grade 1 germ row no longer says germs are living things that all spread person to person. The rows are careful about sensitive ground (body safety and family notes, no home questions, no body-size talk) and about PE space and equipment. One hard fault remains, a safety one: the kindergarten catching and striking rows use balloons with no note at all, and the grade 1 striking row's note covers allergy only. Burst or uninflated balloon pieces are a choking risk for children under 8, which is every child in this band.

Earlier findings: v59 (cross-grade) listed seven FIRM items in K to 2 rows. Two are fixed by PR 441. The balloon item stands. The grade 1 families-and-respect removability is an owner call (below). The others were in later grades. Of the v59 SOFT, three touch K to 2 rows and are below.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/physical-education.csv:7, 10, 22 | k-catch, k-short-strike, g1-hand-strike | FIRM | safety | balloons are used for catching and striking with children under 8 and no rule on burst pieces; only g1-hand-strike has a note, and it covers allergy | in each row, "a balloon" becomes "a light beach ball or a balloon in a cloth cover"; add to each teacher note: "Bare balloons are not used under age 8 (choking risk from burst pieces); check latex allergy." | K and grade 1 PE striking and catching days |
| data/progressions/physical-education.csv:42 | g2-chase-flee | SOFT | activity design | "a tagged child does a task and rejoins" lets the most-tagged children do the most extra work and play least | "a tagged child changes role or rejoins at once from a set spot" | grade 2 tag days |
| data/progressions/physical-education.csv:37 | g2-rope-fixed | SOFT | skill evidence | the row owns the self-turned rope, but a long-rope jump with a turner also completes the check | keep the long rope as practice; the check is the self-turned rope, or marked part met | grade 2 rope check |
| data/progressions/health.csv:50 | g2-pa-invite-friends-to-move | SOFT | model continuity | the row applies the goal plan to the movement break but leaves both model cells empty | model_in: goal-plan | none |

For the lower layers:
- K to 2 PE frames and days: the balloon wording copies the rows and changes with the row fix.
- K to 2 PE day 215: the tag game uses jumping as the price of rejoining (see g2-chase-flee).

For the layer above: none.

For the owner: approve the FIRM row fix as written. With it, this slice passes. A separate owner call, carried from the closed PR 424: g1-sh-families-and-respect is marked removable although its content is family respect and kindness; PR 424 would have made it an ordinary unit. That changes what a school may leave out, so it is yours.

Counts: FIRM 1. SOFT 3. Lower-layer items 2.

<!-- read-hashes {"prog:health-and-pe:1": {"data/progressions/health.csv#1": "5afa8de34cacc5d1", "data/progressions/physical-education.csv#1": "654cd8a6aefa0414"}, "prog:health-and-pe:2": {"data/progressions/health.csv#2": "a6f96e54644253c5", "data/progressions/physical-education.csv#2": "7b59617bd25260cc"}, "prog:health-and-pe:K": {"data/progressions/health.csv#K": "36764a13e5c28510", "data/progressions/physical-education.csv#K": "9f259be00d5d165d"}} -->
