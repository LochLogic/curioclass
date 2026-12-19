STATUS: PASS
Line: section science-grade-1 7.1

Read cold: the section plan docs/courses/science-grade-1/u07-1.md in full and all 21 pieces in courses/science-grade-1/u07-1/ (opener, story, two sequences, three pages plus the fresh robin page, two charts, three-box sheet, exit cards, repair, chain, familiar and cue cards, held ducks and sunflower, response sheet, record, family note), judged against the unit plan s07.md, days.csv rows 56 to 61, items.csv and wrongs.csv rows s07-*, DEFAULTS.md, ENGINES.md and `dayshape.py shape`. Verdict as found: the retrofit plan is sound. Every `## Day N` block uses role words in the engine's order. Days 56 to 58 run `investigation` with `Run:`/`Phase:` lines. Day 59 is the run's explain day on `explicit`, with `Engine:` and a reason. Day 60 is a Check and day 61 a Respond. Each teaching block carries a `Show:` line with a teacher move, On your own minutes are at or above the floors, and the plan minutes match the days part for part (30, 30, 35, 35, 30, 33). Hand-backs (A to 57 and 59, D and E to 58, C to 59, A and B and day 60 gaps to 61) agree across the plan, opener, repair cards and days. The keys in the opener, cards and record agree with items.csv: the ten points are 6 + 1 + 1 + 2, and E60c carries no point. Facts check out: robin begging and feeding one chick at a time, the fawn hiding and nursing, alligator calls, nest opening and carrying, otter kelp wrapping, penguin brood fold, and bat pups found by call and smell. No FIRM found. There is one SOFT on the plan's day 57 line, now fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/science-grade-1/u07-1.md:90 | SOFT | engine | Day 57 On your own named its small group from the Together scan ("children still missing the young action"), not from the last exit (day 56's error A, handed to day 57). | Fixed: "Meet first with children whose day 56 exit showed error A, then any still missing the young action. Have them locate it before drawing alone." |

Counts: 0 FIRM, 1 SOFT.

Items whose printed task or key changed: none

Data fixes for the lead:
- data/plans/science-grade-1/days.csv day 58 `exit`: replace "s07-X58a: touch the new picture we would need to show what only the words tell about a sea otter mother (invented for practice)" with "s07-X58a: say one thing the words tell that our picture does not show, and draw that detail about the otters (invented for practice)". That is what items.csv s07-X58a, the plan and the exit card ask.
- data/plans/science-grade-1/days.csv day 59 `exit`: replace "touch why staying under the fold helps a penguin chick stay alive" with "say how staying under the fold helps a penguin chick stay alive and draw how both penguins help". That matches items.csv s07-X59a.

For the layer above:
- docs/courses/science-grade-1/s07.md, field U6, first line: "Days 56 to 59 take 30 minutes: opening 4, source work 15, model revision 5, exit 4, cleanup 2" no longer describes the retrofit days. Days 58 and 59 run 35 minutes, and days 56 and 57 have 5-minute exits. All are within the 30 to 35 minutes of frames.csv and DEFAULTS.md. Suggested text: "Days 56 to 59 take 30 to 35 minutes in the engine's parts (section plan, field 6)." The section plan is not wrong: the unit plan's own line predates the engine kit.

For the layers below: day faults are all SOFT and are listed in the days report. The ones fixed: d056 exit wording, d057 small group from the exit, d058 the load of marks in On your own.

Checked / not checked:
- Checked: the plan in full against s07.md fields 2 to 10 and U3 to U11, days.csv rows 56 to 61 (all columns), items and wrongs rows s07-*, ENGINES.md (engines, `Show:` list, invariants, rules), dayshape shape and report (`--plans` too), plan and day minutes part by part, every piece against the days and keys, and facts against the cited accounts as summarized in the plan (the web pages were not reopened).
- Not checked: images and photograph rights (the fawn photograph stays a drawing unless its notice is confirmed, as the plan says), the handbacks.csv and parts.csv rows beyond the gate's checks, and other sections' pieces (none is leaned on except u03-1/cards-m22.md, by name only).

The read found 0 FIRM. Fixed and re-checked: none (one SOFT fixed, the plan's day 57 line, above).

Checks after fixes: clean (dayshape report and `--plans`: 0 off their engine. lesson.py check: 0 FAIL on u07-1 pieces).

<!-- read-hashes {"section:science-grade-1:7.1": {"courses/science-grade-1/u07-1/cards-chain.md": "9d85c94254ff4b32", "courses/science-grade-1/u07-1/cards-exits-56-61.md": "b3ee15b193bdc3c3", "courses/science-grade-1/u07-1/cards-familiar.md": "441cadc88dc16ec8", "courses/science-grade-1/u07-1/cards-repair.md": "32c5feea0ba158e2", "courses/science-grade-1/u07-1/chart-signal-response.md": "9d112a70a016ad0f", "courses/science-grade-1/u07-1/chart-source.md": "8f2bf45535f358f1", "courses/science-grade-1/u07-1/cue-cards.md": "3a3d2c2f75dbafb5", "courses/science-grade-1/u07-1/family.md": "a21839844663178b", "courses/science-grade-1/u07-1/held-ducks.md": "a69a9b92bf2a9975", "courses/science-grade-1/u07-1/held-sunflower.md": "0f6aecd96b5c0eca", "courses/science-grade-1/u07-1/opener.md": "3dd0b1593a8fae79", "courses/science-grade-1/u07-1/page-bean.md": "98669ed93dd0f804", "courses/science-grade-1/u07-1/page-fawn.md": "7287ae1c0e78edca", "courses/science-grade-1/u07-1/page-robin-fresh.md": "5eb80f13c1daf2cb", "courses/science-grade-1/u07-1/page-robin.md": "186c5413ccd1202b", "courses/science-grade-1/u07-1/record.md": "07e2679c8adf2dd8", "courses/science-grade-1/u07-1/sequence-fawn.md": "5140b4649dd7b66a", "courses/science-grade-1/u07-1/sequence-robin-nest.md": "a05176d9333c7906", "courses/science-grade-1/u07-1/sheet-response.md": "d75ea8dc62c845e5", "courses/science-grade-1/u07-1/sheet-three-box.md": "b163df402caafa4b", "courses/science-grade-1/u07-1/story-cheep-at-the-nest.md": "aea1eefdbd231a59", "docs/courses/science-grade-1/u07-1.md": "d6b5d07fc4c6cdde"}} -->
