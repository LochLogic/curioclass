STATUS: PASS
Line: prog health-and-pe 3,4,5
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/health.csv and data/progressions/physical-education.csv, the grade 3 to 5 rows (60 health, 49 PE), with the grade 2 rows they assume and the grade 6 rows that receive them; the NHES and SHAPE indicators each row owns; `progression.py check health` and `check physical-education` (0 failures each); the cross-grade read v59 and the row fixes merged since (PR 441, kept from the closed PR 424). No grade-band Codex read of this slice was ever run, so this is a first full read of the rows.

Verdict: Every grade 3 to 5 indicator has one owner in its grade, and each handoff is picked up in the next grade or names the grade where it returns. The facts the rows state hold: the activity guideline (an hour a day, mostly aerobic, muscle and bone strengthening at least three days, with the CDC page and date), the bullying definition (unwanted, power imbalance, repeated or likely to repeat), how germs spread and what vaccines do, and the FITT parts. Sensitive units carry their leave-out and family notes, and help, limits and emergency steps are also taught in non-sensitive rows. PE safety is in the rows (mats, no inverted balances, no roll for a child with a neck or back concern, targets never a person, no fitness scores for grades, no weighing). PR 441 fixed the v59 row faults in this band: the grade 4 underhand strike cues and the survey wording in the tobacco and alcohol rows. No hard fault remains in the rows.

Earlier findings: v59 (cross-grade) FIRM items in grades 3 to 5: g4-hands-strike-levels and the g3-t, g4-t and g5-aod survey claims are fixed by PR 441. "Aim at the chest" in g4-pass-gather is the standard chest-pass cue to a partner's catching zone, not a fault (SOFT below for clarity). The g4 heart-rate item does not apply here: g4-pulse-body counts a pulse and matches an effort face, with no target-zone claim. g3-sh-respect-all-people removability is an owner call (below). The g4-fn-compare-options food-prep mapping is a "Serves" tag, SOFT below.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/health.csv:64 | g3-pa-active-and-invite | SOFT | standard part | the guideline's "vigorous activity at least three days a week" is left out | after "most of it heart-pumping (aerobic)" add "with hard, fast activity on at least three days" | grade 3 health activity day |
| data/progressions/health.csv:83 | g4-fn-food-claims-source-check | SOFT | wording | "does an adult I trust agree" sits among evidence checks, so agreement can read as evidence | "is there evidence, and can I check it with an adult I trust" | grade 4 source-check card |
| data/progressions/health.csv:89 | g4-fn-compare-options | SOFT | mapping | serves HECAT.FN.HBO10 although the row is a food and safety choice chart, not food preparation | drop HECAT.FN.HBO10 or add one food-prep option to the chart | none |
| data/progressions/health.csv:63 | g3-fn-added-sugar-drinks | SOFT | wording | "the sugar line" could mean Total Sugars | "the Added Sugars line" | grade 3 label task |
| data/progressions/physical-education.csv:74 | g4-pass-gather | SOFT | wording | "aim at the chest" without saying whose | "aim at the partner's chest (the catching zone)" | none |
| data/progressions/physical-education.csv:93 | g5-tech | SOFT | handoff | no hands_on, although grade 6 and later fitness rows use activity tools | add the grade 6 row that next uses a tracker, or note that it returns there | none |

For the lower layers:
- Grade 5 health and PE days: g5-pa-habit-practice and g5-goal share one log where PE runs; units must not set two logs.
- Grade 3 health days: g3-active-outside (PE) and g3-pa-active-and-invite (health) must name each other when the units are written.

For the layer above: none.

For the owner: no row fix is needed for this slice to pass. A separate owner call, carried from v59: g3-sh-respect-all-people is marked removable although much of its content is respect and friendship; making it an ordinary unit changes what a school may leave out, so it is yours.

Counts: FIRM 0. SOFT 6. Lower-layer items 2.

<!-- read-hashes {"prog:health-and-pe:3": {"data/progressions/health.csv#3": "f005bb750f0b6d4d", "data/progressions/physical-education.csv#3": "72a0d984c8387cf4"}, "prog:health-and-pe:4": {"data/progressions/health.csv#4": "4041d5c744dad6df", "data/progressions/physical-education.csv#4": "ad8b546f1a02a988"}, "prog:health-and-pe:5": {"data/progressions/health.csv#5": "815ab7cd2be7a939", "data/progressions/physical-education.csv#5": "7e69ca0895f02678"}} -->
