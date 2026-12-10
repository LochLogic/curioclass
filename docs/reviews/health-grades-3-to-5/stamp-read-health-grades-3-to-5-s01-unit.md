STATUS: PASS
Line: unit health-grades-3-to-5 1

Codex contributor read, December 10, 2026. Read the rendered Unit 1 plan against the grade 3 progression and its handoffs, the course frame, the scope and sequence, the four day rows, the NHES indicator text and the health planning guidance. The repaired plan has no remaining FIRM findings. The four days teach, rehearse and check the intended work within their 30-minute sessions.

| File and line | Severity | Kind | Finding on first read | Fix verified |
|---|---|---|---|---|
| docs/courses/health-grades-3-to-5/s01.md:30 | FIRM | Accuracy | “Talking takes breaths” would also describe ordinary speech and did not distinguish the vigorous effort used in item 9. | Use the CDC cue that a speaker can usually say only a few words before pausing to breathe. Apply the same cue in item 9. |
| docs/courses/health-grades-3-to-5/s01.md:69 | FIRM | Assessment key | “Only seated games” did not establish intensity, so the key could exclude activity that qualifies while seated. | Make the case quiet card games and ask what movement Sam could add tomorrow. |
| docs/courses/health-grades-3-to-5/s01.md:87 | SOFT | Exit prompt | Naming the cool-down cued the opening step of the habit check. | Give Eli the moment when fast play ends and have the student supply the habit and its benefit. |

Counts: 2 FIRM found and fixed, 1 SOFT found and fixed, 0 FIRM remaining.

## For the layer above

The note on `g3-pa-active-and-invite` in `data/progressions/health.csv:64` gives the daily target and the muscle and bone days but omits the vigorous days. The frame's Unit 1 row and day 3 of `days.csv` already include them. In the progression note, add “include some vigorous aerobic activity on at least three days each week.” The plan follows the frame and ledger. [CDC, Child Activity: An Overview, December 4, 2025](https://www.cdc.gov/physical-activity-basics/guidelines/children.html).

## For the layers below

None.

## Checked

- The generated Day list matches the starter exactly. The readiness rule calls for three grade 2 retrievals and no start-of-year readiness check.
- Day 2 supplies the model, a paired attempt with the card, and feedback. Day 3 withdraws the card for paired practice and ends with the first solo try. Day 4 tests both owned indicators on unseen scenarios and samples the invitation for feedback.
- Day 3 budgets 5 + 7 + 5 + 5 + 3 + 5 = 30 minutes, including the accessible movement setup and cleanup. Day 4 budgets 3 + 7 + 13 + 5 + 2 = 30 minutes. The eleven facts-in-use prompts in the 13-minute block use short phrases or pointing. The teacher marks after class and returns feedback for the day 5 exit as the ledger directs.
- Checked the activity amounts, examples and safety reasons, hygiene, sun, sound, dental care, sleep and belonging against the dated sources in field 10. The anticipated student errors in field 6 are marked from memory. No plan fact required a browser check.
- Fictional cases protect home and health information. The plan includes an accessible movement option, the stop rule, a disclosure procedure, and a bilingual family note on day 4.

Not checked: section plans, built days, item files, or local school procedures.

Re-read the corrected health cue, item key and unaided exit in the rendered plan. `unitplan.py check health-grades-3-to-5` reported zero failures on `s01.md` and separately flagged the Unit 2 starter. `check_safety.py` passed. Result after fixes: PASS.

<!-- read-hashes {"unit:health-grades-3-to-5:1":{"docs/courses/health-grades-3-to-5/s01.md":"3c92c46e53c730f3"}} -->
