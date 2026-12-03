# Closed fix PRs 406, 420, 424 and 429: what was kept and what moves to other layers

Lead triage, 2026-12-03, under "Layers align up" (AGENTS.md). These four Codex fix PRs were written under the old
progression rubric, which failed a slice when a course page disagreed with it. Three no longer merged with main and
the fourth failed new frame checks. Row fixes for a hard fault in a row were kept on branch lead/salvage-fix-rows.
Everything else is listed here for the read of the layer it belongs to, or for the owner.

## Kept (progression rows; merging the PR is the owner's OK)

| PR | row | why kept |
|---|---|---|
| 420 | cte.csv g8-sub-agriculture-plant-systems | safety: the optional seed tray gets handling rules for growing medium |
| 420 | cte.csv g8-sub-healthcare-human-physical-health | sensitive ground: students match assigned tasks to roles; no diagnosis or treatment choice |
| 429 | cte.csv g10-prac-11-effects | content: evidence decides whether to keep or change the decision, not an assumed change for the better |
| 424 | health.csv k-fn-foods-for-growing | safety: tasting optional, after an allergy check, pictures complete the task |
| 424 | health.csv g1-phw-stop-germs | content: "germs are tiny living things" is not true of viruses |
| 424 | health.csv g3-t-tobacco-facts, g4-t-saying-no, g5-aod-refuse-alcohol-drugs | unsupported claim: no survey describes this age's use; a survey example must name the older group it describes |
| 424 | health.csv g8-v-dating-and-assault, g8-meh-suicide-help, g8-sh-prevention-and-health | standard: S4.8.8, S4.8.9 and S4.8.7 (negotiation, differing views, teamwork) did not describe these rows; now S4.8.4, S4.8.3 and S3.8.3, with the grade 7 rows that own those codes named |
| 424 | physical-education.csv g4-hands-strike-levels | content: the cue mixed the overhead set and the underhand bump |
| 424 | physical-education.csv g8-outdoor-form, g8-outdoor-safety, g10-outdoor | safety: paddling on dry land only; climbing only a low traverse on the school's own equipment with trained staff |

## Not kept: for the lower layers (each read of that layer takes these up)

- PR 406 (world-history-ii): all frame, scope, s03 to s08 and days.csv edits. The row edits (industrial ideas,
  imperialism causes, WWI causes, total war, postwar world, Russian revolutions, totalitarian regimes, road to war,
  WWII consequences, Cold War Europe, Israel and Palestine, 20th-century science, globalization, global problems) are
  the SOFT items of the final read on file (stamp-read-final-read-prog-social-studies-10-2026-12-03.md); they never
  fail the slice. The wh2-imperialism-causes edit had text from another topic and must not be reused. The slice's one
  FIRM (wh2-decolonization's depth cases) was never in this PR and waits for the owner's OK.
- PR 420 (career-exploration-grades-6-to-8): frame, scope and days.csv edits. The same-cluster leave-out wording on
  g8-clu-energy-resources, g8-clu-healthcare-human, g8-clu-public-service and g8-all2-3-own-learning (family note,
  a student 18 or over chooses) is course procedure: it belongs in the frame's leave-out section.
- PR 424 (health and PE 3 to 5, 6 to 8, K to 2, 9 to 12 frames and scopes, APPROACH.md, STANDARD.md): all course
  edits. g9-sh-health-and-consent, g9-v-abuse-and-dating-violence and g9-meh-suicide-and-self-harm-help (18 or over
  receives the note) are course procedure for the health 9 to 12 frame. g6-pa-habits-supports-barriers and
  g7-pa-influence-differs-by-group cross_subject (which math unit comes first) is calendar timing for the frames.
  g4-pass-gather (foot passes) and g6-heart-rate words are SOFT.
- PR 429 (career-pathways-grades-9-to-12): frame, APPROACH.md and days.csv edits (they failed four frame checks in
  unit 2). The "At 64 sessions" short-route notes on g10-prac-5-digital-data, g10-cd2-r2-compare-models,
  g10-cd2-r9-trade-offs, g10-cd3-r4-grouping-that-helps, g10-cd4-carry-over, g10-all1-school-widens,
  g10-all2-full-plan and the short-path half of g10-prac-3-problem-solving are calendar routes for the frame.
  g10-sub-construction-construction-planning (the takeoff inputs) is SOFT.

## For the owner

- PR 424 made g1-sh-families-and-respect and g3-sh-respect-all-people ordinary units with no leave-out, and moved
  g3-sh-respect-all-people to follow g2-meh-people-are-different instead of g2-sh-bodies-grow-respect. That changes
  which units are removable: not kept, and yours to decide.
