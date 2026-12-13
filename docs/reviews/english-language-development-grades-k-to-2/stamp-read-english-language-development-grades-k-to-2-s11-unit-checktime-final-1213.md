STATUS: PASS
RIPPLE: none

Line read: delta unit:english-language-development-grades-k-to-2:11

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| s11.md:109 | SOFT | The sheet marks are now "shown", "shown with help", "not yet seen" (the house scale in scripts/defaults.py), while the day 270 ledger row copied from days.csv still says "seen" or "not yet". The meanings line up, so it is wording only. | Listed for the layer above. |
| s11.md:41, 62 | SOFT | The silent build happens once, before the first visit, so the tenth child recounts it about 15 minutes later. The order is still recoverable because the finished sketch stays in view for that day's speakers. | Optional: say the sketch stays in view at the teacher's table through every visit that day. |
| s11.md:125 | SOFT | "Rights for both sets are source to check" does not say which two sets it means (hosts and check scripts?). | Name the two sets. |

No FIRM found. What was checked:
- Day 269/270/271 split (about ten a day, one teacher, each child heard once) matches frame "How a check runs in 30 minutes", the scope sentence and the days.csv notes for 269 to 271.
- The talk tasks do not tell about item 1's heard description, so frame and days.csv need no small group on 269. The plan says this and puts the 269 ten into items 1 and 2 on 270. Correct.
- Visit: 5+40+5+40+10 = 100 s; ten visits = 16 min 40 s, inside 17 (269), 18 (270) and 17 (271) minutes.
- Day sums: 269 is 3+2+17+4+4 = 30; 270 is 2+4+2+2+18+2 = 30; 271 is 3+2+17+6+2 = 30.
- New 269 cases. Item 3 shows two beaches with a boat on one, a fresh equivalent of the 270 hills and 271 lakes. Item 4's build order is path, pond, reeds, circle, which differs from 270 (pond, reeds, path, circle) and 271 (path, circle, pond, reeds). Both keys are judged against that day's demonstration. Correct.
- 253 exit: the new message "Our guide counts the packs. By the path a hill rises behind the tents." The key "Places: hill by path behind tents. Roles: guide counts packs", with the miss of putting both facts under Places, is correct.
- 269 goal-map row (practice now runs while the teacher hears ten; the exit goes to a peer) agrees with the 269 day plan.
- Ledger rows 269 to 271 match days.csv kind, goal, codes and note word for word (checked by script).

## Fixed and re-checked
none (no FIRM)

## For the layer above
- days.csv day-1 check notes (and frame.md line 95, the mid-year row) still name the sheet marks "seen" / "not yet". The unit plans now use the house scale "shown, shown with help, not yet seen". An owner call is needed on whether days.csv and the frame wording should follow the scale.

## For the layers below
- The day 269 day file must give the visit ten a screened silent build at the teacher's table and keep the exit peer-to-peer.

## Checked / not checked
Checked: every hunk of the node diff in context (sections 5, 7, 10 and the ledger), and frame.md "How a check runs in 30 minutes". Also the days.csv rows 269 to 272 and the scope paragraph on end-of-unit talk tasks. Not checked: unchanged sections; the rest of the parent diff (it does not touch unit 11 beyond the rows above); host images.

## Late leans
None of the flagged late leans fall in the changed lines.

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:11": {"docs/courses/english-language-development-grades-k-to-2/s11.md": "53cf80a704a0b8cb"}} -->
