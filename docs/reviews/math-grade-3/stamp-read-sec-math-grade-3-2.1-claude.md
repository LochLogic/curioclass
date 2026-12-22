STATUS: PASS
Line: section math-grade-3 2.1

Read in full: the section plan docs/courses/math-grade-3/u02-1.md and its thirteen pieces (opener, birds, rectangle-hook, rin-scraps, steps, edge-starts, reed-and-rush, order-cards, lift-panel, bracketed-rows, record, cue, family), against s02.md, the days.csv rows of days 23 to 26, the items, wrongs, handbacks, materials and errors rows, DEFAULTS.md, ENGINES.md and the math lens. I re-derived every printed figure from the SVG coordinates: hook 13-by-2 vs 9-by-3 (26 vs 27, one bare patch with two 4-by-1 strips); Rin pieces 32x16 + 16x16 fit the 48x16 outline exactly and leave a 16x16 patch in the 32x32 outline; Birds (Gull's tail tab 8x6, congruent body and wing); Edge starts 6, 20, 14; Steps 8+6+5 = 19 with the fixed tile in row 2; Reed 7+4+2 = 13, Rush 6+6+2 = 14, both with 24 vertices; Order cards 15, 16, 18 (corner counts 24, 25, 30); Bracketed rows 7 by 13 = 91 (8 lines of 14 = 112), 4 by 11 = 44, 3 by 12 = 36; Lift panel 3 by 17 = 51 (4 lines of 18 = 72). All agree with the plan, items, wrongs and keys. Day minutes match the plan and days.csv by_hand and opens columns (60 each). The error repairs (B, C, A, D, E) land in the slots handbacks.csv names. No FIRM found; the plan passes unitplan.py (PASS) and daycheck shows 0 FAIL lines.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-3/u02-1.md, Day 25 On your own | SOFT | one-adult / engine | 15 of the 24 minutes are three pulled five-minute rounds; the other children "rotate their strips, recount and check the order" on three strips already ordered in Together. That is under 5 minutes of real work for 15 minutes. | Optional: give those children the three spare strips to re-order with one strip changed, or a second record line on Order cards. |
| docs/courses/math-grade-3/u02-1.md, Day 23 On your own | SOFT | one-adult | The ten minutes the others "make and check a new arrangement of the same scraps" is thin solo work. | Optional: name a product ("trace three different arrangements and mark the bare patch each leaves"). |
| docs/courses/math-grade-3/u02-1.md, Day 23 Warm-up | SOFT | engine | The Warm-up is the hook (set by s02.md); its retrieval is only "align two edges and mark the match". The partition retrieval sits in Teach. Allowed by the unit plan and days.csv note, so not FIRM. | None needed. |
| docs/courses/math-grade-3/u02-1.md, Day 26 Teach | SOFT | timing | Seven minutes to place seven rows, pair them (26, 26, 26 + 13), write 78 + 13 = 91 and 7 × 13 = 91, then show contrasts E and D. Tight but it runs: about 1 minute per row stage, 2 for the contrasts. | None needed. |
| docs/courses/math-grade-3/u02-1.md, section 8 | SOFT | other | "Review grade 2 day 141." is a bare reference with no object. | Optional: name what is reviewed or delete the sentence. |
| docs/courses/math-grade-3/u02-1.md, Day 23 and 24 prep | SOFT | one-adult | The adult cuts a Finch set, hook and scrap pieces per child (day 23) and 24 squares per child (day 24, 720 squares). Large but done before class, stated as adult prep. | None needed. |

Counts: 0 FIRM, 6 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead:
- data/plans/math-grade-3/items.csv rows s02-E1a to s02-E2c have unit 2.3. Section 2.1's plan, unit field 5 and days.csv (days 24 and 25 shows) put items 1 and 2 with section 2.1. Change unit to 2.1 on those five rows.
- data/plans/math-grade-3/days.csv day 25 `shows`: remove s02-E3a, E3b, E3c, E3d (cm, inch, foot, meter items). Named units are taught on days 28 and 29 (section plan 1: "Named measurement units follow in section 2.2"); day 25 uses improvised squares. s02-E3e (stamp squares) may stay.
- data/plans/math-grade-3/days.csv day 26 `shows`: s02-E4b asks for a side-length product, which the plan defers to day 27 ("Side-length products follow on day 27"). Remove E4b (E4c may stay).
- data/plans/math-grade-3/items.csv s02-X26: code 3.MD.C.6 but the ask (product, factor meanings) is 3.OA.A.1, which day 26's goal and codes include. Consider 3.OA.A.1 (SOFT).
- items.csv s02-P23-2 carries 3.OA.A.1, which is not in day 23's codes (3.MD.C.5a; 3.OA.C.7). It is earlier-grade retrieval (SOFT).
For the layer above:
- docs/courses/math-grade-3/s02.md section 5, Owner column: items 1 and 2 read "section 2.3", 3 and 4 read "section 2.3", 5 and 6 read "section 2.3". Section plans say 2.1 owns 1 and 2, 2.2 owns 3 and 4, 2.3 owns 5 and 6 (u02-1.md line 22, u02-2.md line 21, u02-3.md line 22). Change the Owner of items 1 and 2 to "section 2.1" and of items 3 and 4 to "section 2.2". The unit plan file was not edited by me.
For the layers below: none (day faults are in the days report).
Checked / not checked:
- Checked: plan fields against s02.md and days.csv (days, kinds, goals, codes, minutes, exits, handbacks, materials, safety, tools none, family note); all pieces for content, size and key leakage; the error register and repairs; rules for wording (no em dashes, US spelling).
- Checked: pieces' numbers by coordinates (above).
- Not checked: unit-plan items 3 to 6, other sections' pieces beyond d027's cue return line, art quality.
The read found 0 FIRM. Fixed and re-checked: none
Checks after fixes: clean (daycheck 0 FAIL, unitplan.py PASS for u02-1.md; no files changed)

<!-- read-hashes {"section:math-grade-3:2.1": {"courses/math-grade-3/u02-1/birds.md": "25ea163620564197", "courses/math-grade-3/u02-1/bracketed-rows.md": "26f81d433c133cba", "courses/math-grade-3/u02-1/cue.md": "701d2363042aa084", "courses/math-grade-3/u02-1/edge-starts.md": "14af3dea931a2893", "courses/math-grade-3/u02-1/family.md": "83fa20e8cbffd8d0", "courses/math-grade-3/u02-1/lift-panel.md": "f684fc464d05c25c", "courses/math-grade-3/u02-1/opener.md": "fd592b825bcb76ae", "courses/math-grade-3/u02-1/order-cards.md": "c33839b811e6fadf", "courses/math-grade-3/u02-1/record.md": "658ad85de9f224a0", "courses/math-grade-3/u02-1/rectangle-hook.md": "122a1e3e8d13c9e7", "courses/math-grade-3/u02-1/reed-and-rush.md": "f5009933b9fdc201", "courses/math-grade-3/u02-1/rin-scraps.md": "6c9056a3c43a996b", "courses/math-grade-3/u02-1/steps.md": "660f101f148593d8", "docs/courses/math-grade-3/u02-1.md": "e8766d4a408cad38"}} -->
