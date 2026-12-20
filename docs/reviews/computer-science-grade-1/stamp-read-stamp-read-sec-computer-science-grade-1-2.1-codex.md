STATUS: FAIL
RIPPLE: yes (days 11, 12 and 14 need corresponding changes to practice, timing or assessment directions)

# Computer Science, Grade 1, section 2.1

## FIRM faults

1. **The assessment directions specify the wrong pictures.** `docs/courses/computer-science-grade-1/u02-1.md:61,71-73`. Items 3a and 3b name a mitten box. Item 5 asks children to draw a notched ticket. The unit plan (`s02.md:47-50`), `items.csv:56-59`, `ledger.csv:177-179`, `pack.md:13`, `packet.md:13` and `tickets.md:11-13` establish a crayon box and a spotted, fork-tailed flag. A teacher following the section plan prepares different items from those keyed.

   **Fix.** Replace “open mitten box” with “open crayon box.” Replace the item 5 directions with “Draw this new flag in the box you predict. Print both pairs of flags and the new spotted flag with a forked tail. Use the same sizes across boxes.” Reserve flags and forked tails in the following practice restriction. Keep the existing item IDs and keys.

2. **The partner game omits the required prediction.** `u02-1.md:190,194-196`, `folds.md:7,11`, `opener.md:22`. The day 11 goal in `days.csv:12` requires that “a partner who has seen a few sorted examples guesses a new card's group by the pattern.” The unit plan (`s02.md:14`) calls for the child's own guess on fresh cards. Partners instead identify a misplaced card among visible examples. The teacher-led striped-square prediction does not supply the missing partner task. Also, the reserved solo row reproduces the first practice row exactly.

   **Fix.** Give each partner a turn with two correctly sorted example groups and a previously unseen loose card. Have the partner predict its group before revealing its placement. Retain an outline correction as another turn. Replace the seventh row with a distinct combination of outlines and markings. Update the corresponding practice row and ledger entry.

3. **The shorter path has no time for the required repair.** `u02-1.md:95,196,209-214`, `handbacks.csv:23-24`. Days 11 and 12 require five minutes of teacher-led repair after observation visits. On the 25-minute path, `s02.md:101` allocates 3 minutes for retrieval, 5 for modeling, 2 for observation preparation, 6 for visits, 2 for revisions, 3 for exit and 4 for packing. That totals 25 before the repair. The teacher cannot run the repair while hearing the 15 individual explanations.

   **Fix.** Supply a separate 25-minute schedule that protects the five-minute repair and identifies who leads it. The present upper-layer allocation leaves no such slot. Resolve the allocation above before claiming this path works. Preserve the observations, independent revisions and exit evidence.

4. **Six children can receive the same assessment and retry.** `key-folds.md:14,36-38`, `ribbons.md:7-11`, `u02-1.md:113-115`. On the short path the fifth table answers the ribbon question during day 14 retrieval. The teacher then hears all five tables using that same ribbon question. A child who misses the delayed assessment gets a repeat of the identical placement and reason instead of the fresh evidence required by `days.csv:15` and `frame.md:104,245`.

   **Fix.** Supply a separate fresh activity card for the delayed assessment, with its own placement, reason key and record entry. For example, ask who can find the repeated picture in a short row of animal pictures. Accept both with a sound comparison reason. Reserve the ribbons for the subsequent independent retry.

5. **The worked calculation reappears in the check.** `systems.md:11`, `machines.md:13`, `key-midyear.md:17`. Day 11 shows `2 + 1` as the fixed-rule example. Item 4 uses the same operands as prices. This violates `UNIT-PLAN.md:98-106`. The goal does not require that particular pair.

   **Fix.** Change the teaching display to `4 + 2`. Keep the assessment prices, alternatives and key unchanged.

## SOFT notes

- `replay.md:11` and `again.md:11` use the same triangle, circle and heart sign-in sequence. The poster and mask provide a different setting, but changing the practice sequence would make the independent retry stronger.
- `u02-1.md:101` would explain the tower more accurately with “I removed the thin brick, then put the taller cube on last.” The current contrast can suggest that the cube was already present during removal.
- The 30-minute observation schedule has little margin. Fifteen visits at 24 seconds each consume exactly six minutes. The extra minute in Partners is useful. Retain it when revising the guessing game.

## For the layer above

- `s02.md:95,101` and `days.csv:12-13` allocate the observation days differently. The section follows the CSV on the full path. Reconcile the unit's 14-minute partner block and separate collection time with the CSV's guided turns, partner work and individual repair. The shorter-path conflict in finding 3 needs an allocation decision.
- `s02.md:46` calls the frog's destination a pond. `items.csv:55` and `ledger.csv:176` explicitly support the printed log. The movement and answer are correct. Standardize the destination wording in the unit plan.
- The generated facts view supplies full standard statements through `scripts/section_skeleton.py:272-277`. The authored section uses its own words correctly. The shared generator needs attention under `UNIT-PLAN.md:137` and `computer-science/STANDARD.md:47-49`.

## For the lower layers

- `d011.md:37-63` needs the required one-time spoken and displayed name AI and the partner prediction from finding 2.
- `d012.md:14,65` covers the clue box and prohibits writing. `dots.md:7` and `u02-1.md:45,210` require a private mark and drawn reminder. Reconcile the day and the conflicting instructions in `ledger.csv:175`. Retain the separate spoken or signed reason.
- `d013.md:31-33` already uses crayons and flags. Keep those cases when correcting the section plan.
- `d014.md:50,63,93` needs the distinct delayed assessment form from finding 4.

## What I checked and did not check

**Gates.** Frame, sequence, unit-plan, skills, lint and subject-ledger checks reported zero failures. The filtered plan check stopped at missing Python module `markdown`. The full course gate writes and replaces output directories, so I did not run it in the read-only sandbox.

- Read all 41 named pieces and the section plan in the requested order, against the named reference layers.
- Checked all 46 item rows, 52 wrong-answer rows, eleven registered errors, assessment coverage and handbacks. All seven exit items and twelve end-item rows have registered letters for their listed wrong answers. The practice exceptions use the permitted `x` or explanatory note.
- Traced the tower orders, route, case edit, counter and frog runs, machine histories, flag grouping and retry keys. All eight full schedules total 30 minutes. The folded year retains 30 minutes on day 10.
- Checked paper alternatives, access, private responses, family wording, disclosure instructions and both teaching rooms. Found no separate safety or personal-disclosure fault.
- Verified the archived [Year 2 algorithm sequence](https://www.raspberrypi.org/curriculum/archived/key-stage-1/programming-a-robot-algorithms), [Speciale et al. on library recommendations](https://arxiv.org/abs/2303.11746), [Lee et al., figure 3, on generated cat pictures](https://openaccess.thecvf.com/content/CVPR2022/papers/Lee_Autoregressive_Image_Generation_Using_Residual_Quantization_CVPR_2022_paper.pdf#page=6) and the [2026 elementary standards guidance](https://csteachers.org/wp-content/uploads/2026/07/Elementary-Implementation-Guidance.pdf#page=26). The cited [Lee supplement](https://openaccess.thecvf.com/content/CVPR2022/supplemental/Lee_Autoregressive_Image_Generation_CVPR_2022_supplemental.pdf#page=4) did not open. The main paper supports the claim. Individual archive-file rights remain provisional.
- Did not build pages, judge drawing quality, conduct a separate blind key read or test with children. Classroom feasibility judgments are estimates. The anticipated errors are labeled from memory in the plan. No external factual finding here relies on memory.

No files changed.

<!-- read-hashes {"section:computer-science-grade-1:2.1": {"courses/computer-science-grade-1/u02-1/again.md": "32e0ae787ef71006", "courses/computer-science-grade-1/u02-1/artist.md": "d155128953f5dbcf", "courses/computer-science-grade-1/u02-1/brush.md": "a1c163d514915b2f", "courses/computer-science-grade-1/u02-1/build.md": "a6606bd1c6c8f30d", "courses/computer-science-grade-1/u02-1/case.md": "adb0226f706599ac", "courses/computer-science-grade-1/u02-1/choices.md": "c1f794bbf67ddf62", "courses/computer-science-grade-1/u02-1/dots.md": "f55caf56580d9c75", "courses/computer-science-grade-1/u02-1/effect.md": "59d3b1c56a3d6c87", "courses/computer-science-grade-1/u02-1/family.md": "705e03f494c4ed84", "courses/computer-science-grade-1/u02-1/folds.md": "638ee238cecbb796", "courses/computer-science-grade-1/u02-1/game.md": "9d341e6428b63eb1", "courses/computer-science-grade-1/u02-1/guess.md": "ae33e58f53da0861", "courses/computer-science-grade-1/u02-1/hop.md": "67a4016e68582e32", "courses/computer-science-grade-1/u02-1/jobs.md": "f1763f24fd0841df", "courses/computer-science-grade-1/u02-1/key-folds.md": "7cd9cd99ac2bdeaa", "courses/computer-science-grade-1/u02-1/key-midyear.md": "417127f0aaa2374f", "courses/computer-science-grade-1/u02-1/line.md": "a978e80f54b3e20b", "courses/computer-science-grade-1/u02-1/login.md": "3c57bce477916225", "courses/computer-science-grade-1/u02-1/machines.md": "92bf4421586c98d8", "courses/computer-science-grade-1/u02-1/mask.md": "4a0e18fd9c244f2f", "courses/computer-science-grade-1/u02-1/mat.md": "4e1105d409597ffc", "courses/computer-science-grade-1/u02-1/moves.md": "1301f2c55b3d8f01", "courses/computer-science-grade-1/u02-1/mural.md": "2a0df0c0f4ac1d19", "courses/computer-science-grade-1/u02-1/opener.md": "32074bbae6d1f495", "courses/computer-science-grade-1/u02-1/pack.md": "7462879891958254", "courses/computer-science-grade-1/u02-1/packet.md": "36f08b74a19b145a", "courses/computer-science-grade-1/u02-1/pocket.md": "216f8f8dac727a46", "courses/computer-science-grade-1/u02-1/record.md": "2ae80321536cce94", "courses/computer-science-grade-1/u02-1/replay.md": "49e9fb9545dbb799", "courses/computer-science-grade-1/u02-1/request.md": "8f8909df072421c4", "courses/computer-science-grade-1/u02-1/retry.md": "a3af2312d0efb76a", "courses/computer-science-grade-1/u02-1/ribbons.md": "e1ed29156943c03f", "courses/computer-science-grade-1/u02-1/route.md": "b09b2f5a0f675673", "courses/computer-science-grade-1/u02-1/rows.md": "cf1b265e9883dd7b", "courses/computer-science-grade-1/u02-1/spot.md": "4115c0521d09894f", "courses/computer-science-grade-1/u02-1/stage.md": "3300d543e45ee256", "courses/computer-science-grade-1/u02-1/stamp.md": "86f24e6620e884d0", "courses/computer-science-grade-1/u02-1/systems.md": "3e3652a7e1028f36", "courses/computer-science-grade-1/u02-1/tickets.md": "5999c12076080693", "courses/computer-science-grade-1/u02-1/trial.md": "57c0651305505f71", "courses/computer-science-grade-1/u02-1/welcome.md": "ddbfcb0df9431886", "docs/courses/computer-science-grade-1/u02-1.md": "ef72c0df01878e4c"}} -->
