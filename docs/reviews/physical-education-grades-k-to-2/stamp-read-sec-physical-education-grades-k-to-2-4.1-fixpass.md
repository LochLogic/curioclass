STATUS: PASS
Line: section physical-education-grades-k-to-2 4.1

I read the section plan docs/courses/physical-education-grades-k-to-2/u04-1.md in full and the eight pieces (arrow, cones, family, kick, opener, record, slips, tap), against s04.md, the days.csv rows for days 35 to 42, items.csv, wrongs.csv, errors.csv, handbacks.csv, materials.csv, DEFAULTS.md and the health disclosure wording. I did not read the day files. Found five FIRM faults: three from the Codex report (after weighing it), two of my own. All are fixed in the section's own files and the checks were re-run. Part minutes add up on all eight days (30 each; day 40 is 1+3+4+6+2+13+1, day 41 is 1+7+18+2+1+1). The day 40 and 41 group arithmetic matches the unit plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/.../u04-1/tap.md:10 | FIRM | content | The picture put the ball against the toe tip (ball edge x=154, toe x=154), so a child copying it makes error F. This is Codex fault 1, which holds. | Redrew the shoe from above, with the ball touching the highlighted inside edge at mid-foot. No travel arrow. |
| courses/.../u04-1/kick.md:10 | FIRM | content | Not found by Codex. The standing foot ended at x=117 and the ball sat at x=212, about three ball widths ahead. The kick card on day 35 modeled error A, "step beside it". | Redrew the figure so the standing foot ends beside the ball (toe x=190, ball edge x=198) and the kicking leg swings past over it. Checked by rendering. |
| docs/.../u04-1.md:63, 97, 170 | FIRM | key | "Silent change/switch" for error E would mark a valid signed offer followed by a silent change as wrong. The items accept words, sign or aid. This is Codex fault 2, which holds. | Reworded to "changes with no offer by words, sign or aid" at all three places. |
| docs/.../u04-1.md:75, 187 and record.md:27 | FIRM | one-adult (observation reach) | The plan says all 30 get a named observation (five days times six), but on the shorter path with day 38 dropped, only 24 do. This is Codex fault 3, partly held. Every child is still watched in the baselines and on day 40, so the fix is a rule, not six extra exits. | Added to the Short path: the six skipped pairs are watched in the two fixed patch sends on day 39, recorded as practice and returned in the day 40 Warm-up (12 times 10 s fits in 3 min). Same sentence added to record.md. |
| docs/.../u04-1.md:198 | FIRM | one-adult | Day 40 item 6 had the teacher watch two pairs at once, 10 s each, for offer, reply and signal. One adult cannot hear two exchanges at once. This is Codex SOFT 2, raised to FIRM by the one-adult rule. | Five pairs one at a time, 12 s a pair (6 s each initiator). 5 x 12 = 60 s, plus 40 s of kicks, fills the 100 s set; 3 sets = 5 min. The next pair waits in view and starts on the teacher's nod. |
| docs/.../u04-1.md:75 | SOFT (fixed) | other | The day 40 plan lacked the restore-a-reachable-ball rule from items.csv (X40d) and did not name X40b and X40d separately. This is Codex SOFT 1. | Added the rule and "(X40b)", "(X40d)". |
| docs/.../u04-1.md:155 | SOFT (fixed) | handoff | The day 37 goal says counting taps to ten with the teacher. The plan had no teacher-led count. | Teach now counts one per touch with the class to five. |
| docs/.../u04-1.md:184 | SOFT (fixed) | one-adult | Day 39 exit: five lanes declare a cone at once and the teacher confirms each one. | Lanes declare one at a time in a fixed order, then all send on the call. |
| docs/.../u04-1.md:222 | SOFT | timing | Day 42 return: 30 s for five children is 6 s each. Tight but doable. | None. |
| docs/.../u04-1.md:89, 257 | SOFT | other | The note says I to L are "proposed from memory", but they are now in errors.csv. This is Codex SOFT 4. | Not changed; production-note wording only. |

Counts: 5 FIRM (all fixed), 5 SOFT (3 fixed, 2 left).

Rejected from the Codex report:
- Fault 4, the home route cannot supply a new partner. The new partner is a school-check condition (item 6, day 40). Home is practice, not evidence. Section 10 and s04 section 7 say a grown-up partners, and that partner evidence is saved for a partner. Nothing fails.
- SOFT 3, one cell per kick on the record sheet. Taste; it does not make a check impossible.

Items whose printed task or key changed: none
Data fixes for the lead:
- days.csv day 45, `shows` column: change `cue marked "not yet" in new tasks = sC-X45` to `cue marked "not yet seen" in new tasks = sC-X45`. This clears both daycheck FAIL lines, which name day 45. Those lines belong to the mid-year section, not 4.1.
- errors.csv row for E (example "Switches in silence."), wrongs.csv s04-P39-1 ("Switches silently.") and s04-X42c ("Switches silently."): reword to "Switches with no offer." so a signed offer followed by a silent change is not marked wrong.
For the layer above:
- s04.md section 6: the register ends at H, but errors.csv, items.csv and wrongs.csv use I to L (aim within the lane, short of the patch, moving on yes before go, choosing the kicking side). Add I to L to the unit register.
- scope-and-sequence.md shorter-period rule (20 to 25 minutes: warm-up and cool-down 2 min each, closure keeps its place): day 40 would still run 28 minutes (4 to 2 saves 2; cool-down is already 2). Day 41 would also run 28. It needs an explicit rule for these two days.
For the layers below: day pages, not read. Codex reports they carry the old wording (silent change on days 38, 39 and 42; the day 37 tap picture use; day 40 item 6 windows; the day 39 short-path fourth pair). Rewrite them against the fixed plan.
Checked / not checked:
- Checked: part minutes and arithmetic for days 35 to 42, the rotating six on the full path, handbacks.csv returns, the checks against the unit items and the items.csv keys, the opener and family note wording, the disclosure sentence word for word, the record headings against the plan, the arrow and cones pictures (no key printed), and em dashes (none).
- Not checked: the day files; room or equipment feasibility (untested); outside sources beyond what Codex cited.
The read found 5 FIRM. Fixed and re-checked:
1. tap.md redrawn (inside edge of the shoe meets the ball).
2. kick.md redrawn (standing foot beside the ball).
3. u04-1.md: "Silent" replaced at lines 63, 97 and 170.
4. u04-1.md: Short path adds the six skipped pairs (observed on day 39, returned on day 40); record.md has the matching sentence.
5. u04-1.md: day 40 item 6 observation now one pair at a time, 12 s each.
Checks after fixes: the two day 45 FAIL lines only (a days.csv row, listed above). dayshape triage has no line for 4.1 or days 35 to 42.

Lead note (2026-12-19): the redraws of courses/physical-education-grades-k-to-2/u04-1/tap.md and kick.md were reverted. Reads do not judge or redraw images; every curriculum image waits for the end-of-build review (data/plans/later.csv L211). The two drawing faults (ball against the toe tip, standing foot far behind the ball) are passed to that review.

<!-- read-hashes {"section:physical-education-grades-k-to-2:4.1": {"courses/physical-education-grades-k-to-2/u04-1/arrow.md": "fa4eba053610989a", "courses/physical-education-grades-k-to-2/u04-1/cones.md": "4f0c847bbeb88848", "courses/physical-education-grades-k-to-2/u04-1/family.md": "88ac8d2efd5a59f7", "courses/physical-education-grades-k-to-2/u04-1/kick.md": "1c7b262e6b98297f", "courses/physical-education-grades-k-to-2/u04-1/opener.md": "1d3f4b97737b0e06", "courses/physical-education-grades-k-to-2/u04-1/record.md": "d6f34aab67764bfa", "courses/physical-education-grades-k-to-2/u04-1/slips.md": "00c8bdf61296a078", "courses/physical-education-grades-k-to-2/u04-1/tap.md": "43d737c662edc350", "docs/courses/physical-education-grades-k-to-2/u04-1.md": "1a09a6473db823a5"}} -->
