STATUS: PASS
RIPPLE: yes (day files for days 27 to 29 need the ten-a-day talk-task schedule: day 27 side-table visits at 120 s, days 28 and 29 at 100 s)

Line read: delta unit:english-language-development-grades-k-to-2:1

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| s01.md:128, s01.md:78 | SOFT (owner call above) | Changed lines set the record to "shown", "shown with help", "not yet seen" (the course's DEFAULTS.md "one marking scale", used in every ELD unit plan), while frame.md and the days.csv day 28 note copied in this plan's own day table say the sheet shows "seen" or "not yet". The scales map (shown = seen; the respond day groups the rest), so the check still runs, but the mapping is not written anywhere. I first changed this unit to "seen"/"not yet", then restored the original text: a one-unit change would split the course and fight DEFAULTS.md. | Proposed (above): frame.md, or DEFAULTS.md, says how the three marks map onto "seen" / "not yet". |
| s01.md:44 (Mid-unit) | SOFT | "On 18 arrange a second listener for any extra probes" assumes a second adult; the frame's model is one teacher. Day 18 has the same 3+15+9+3 shape as day 15. | Proposed: "Take up to five missing-feature probes in the last four practice minutes on 15 and on 18." |
| s01.md:63 (I2) | SOFT | The new evidence form (a picture question with a question mark, or an exact dictated request) is sound, but the Meets / Still working samples are still spoken; "question mark and feature or an exact dictated request" is hard to parse. | Proposed: add a picture-form sample (swatch plus "?" meets; swatch alone is G). |
| s01.md:128 | SOFT | Day 28's 5 minutes "for listening and initial choices" must hold two readings, I1 and I3; runnable with a three-sentence text, but I3's slot is not named. | Proposed: "5 for two readings, I1 and I3". |
| s01.md:54 | SOFT | The day 27 ten describe the bookend a day early and then rejoin pairs; the cloth keeps the object hidden, but nothing asks them to keep it to themselves. | Proposed: a one-line "keep it a secret till tomorrow" cue. |

## Fixed and re-checked
None needed: no FIRM. (My interim edit to the marking scale was fully reverted; the file's hash is back to the read hash 37fc79cdc43de452.)
Re-added minutes on the changed lines: day 27 3+20+5+2 = 30 (10 x 120 s = 20 min; 20+15+50+20+15 = 120 s); day 28 2+5+4+1+17+1 = 30 (10 x 100 s = 16.7 min; 15+50+20+15 = 100 s); day 29 2+17+9+2 = 30 (8 follow-ups in 6 of 9 revision minutes); days 15 and 18 3+15+9+3 = 30 (15 x 60 s, 45 + 15). Day table rows 15 and 27 to 30 match days.csv goal, codes and note word for word (script check). Keys unchanged and correct: I1 tray / blue / six cups; I3 circle for "round"; T bookend, green, flat foot, holds books up, beside the basket. T is about the new object, not the new page, so the frame's day-before small-group rule correctly does not apply; the day 27 ten take the heard part and W with the class on day 28, as days.csv day 27 note allows.

## For the layer above
- frame.md "How a check runs" and days.csv check notes say "seen" or "not yet"; the course DEFAULTS.md and all ELD unit plans record "shown", "shown with help", "not yet seen". Owner to name the mapping (or align the frame).

## For the layers below
- Day 27: teacher at a side table hears about ten T visits (120 s, with inspection) while pairs run find-it rounds; bookend under a cloth between visits; 5-minute whole-class round and exit clue at the end.
- Day 28: whole-class bookend showing in the 2 setup minutes; I2 now collects a picture or dictated question; 17 minutes of 100 s T visits during W drafting.
- Day 29: last ten T visits; six revision minutes for follow-up / W dictation.

## Checked / not checked
Checked: every hunk of the s01.md diff (Inform paragraph, mid-unit paragraph and M rows, end-of-unit paragraph, I2, T rows, day 29 rows, accommodations, goal map day 27, section 7 minutes, day table rows 27 to 29) against frame.md "How a check runs in 30 minutes", the scope-and-sequence parent diff, and days.csv unit 1 rows 15, 18, 27 to 30. Not checked: unchanged lines outside the hunks; day files.

## Late leans
None of the flagged late leans fall in the changed lines.

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:1": {"docs/courses/english-language-development-grades-k-to-2/s01.md": "37fc79cdc43de452"}} -->
