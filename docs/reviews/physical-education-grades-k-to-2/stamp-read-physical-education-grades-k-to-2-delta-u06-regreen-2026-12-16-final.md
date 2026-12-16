STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:6
RIPPLE: none

The change switches the K-2 marking words in the section 5 items, the section 7 marking line and the day list's day 66 note to "shown, shown with help, not yet seen". Item 3's second-signal stop moves from "not yet" to "shown with help", and section 7 now says so too. The day 66 paragraph's per-child 20-second hearing is replaced by group-wide simultaneous signs or mimes at screened spots, with item 1 taken before either move and set slots for speech or access turns. The scale now matches DEFAULTS.md and frame.md (the middle mark covers partial and prompted). The day 66 minutes still add up and no one is heard two at a time. The day list matches days.csv. The section plan (u06-1) already uses the same arrangement. No FIRM finding.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s06.md:47 | SOFT | The paragraph gives the moves, the body question and the group change before it says "For each knowledge prompt use 50 seconds". The 180-second group total (50 + 60 + 50 + 20) is never stated, so a teacher has to work out the order and timing. | Optional: state the per-group order and total in one sentence. |
| s06.md:47 | SOFT | Only one spoken item 1 reply fits each group's window. The unit plan does not say what happens when two children in one group need speech; the section plan's "group by access before class" covers it. | Optional: add "group by access before class". |
| s06.md:47 | SOFT | During the one spoken item 1 reply, the teacher also scans four held signs. This works because the signs are held and no one else is speaking, but it is tight. | none |
| s06.md:47 | SOFT | The two body-report turns "at the day 67 opening" (90 s) share day 67's 3 minutes for setup and the instant activity (s06.md:75). | Optional: say the turns run during the instant activity. |
| s06.md:47, 79 | SOFT | "Screened spots" suggests screens, but section 8 lists none. Facing or spacing may be what is meant. | Optional: say how the spots are screened. |

Counts: 0 FIRM, 5 SOFT.
For the layer above: none
For the lower layers: none (u06-1 lines 160 to 167 already match the 50/60/50/20 split, the 45 + 5 second simultaneous response and the 45-second speech turns)
Checked:
- Scale: section 5 items 1 to 3 and section 7 use shown / shown with help / not yet seen. This matches DEFAULTS.md ("One marking scale") and frame.md's assessment line (the middle mark covers partial and prompted). Item 3's "stops only on a second signal" counts as prompted, so it is shown with help. This agrees with section 7 and with error D.
- Day 66 minutes: 2 + 4 + 18 + 4 + 2 = 30, and frames.csv gives 30. 18 min / 6 groups = 180 s a group = item 1 50 s + moves 60 s + body prompt 50 s + change 20 s. Each 50 s = 45 s of simultaneous signs + 5 s of notes. A spoken item 1 reply (45 s) fits inside the 45 s window while the other four sign silently, so the teacher hears one child at a time.
- Speech fallback: two 45 s turns in closure take 90 s of the 4 min. Two at the day 67 opening and two in each day 67 round's first 90 s fit, and the rest stays open ("Keep unseen evidence open").
- Gameability: item 1 comes before either move is named or shown. Respondents cannot see the other groups or one another. Item 1 asks for recall from memory.
- Day list rows 60 to 67 match days.csv (day, school day, kind, codes; the day 66 note matches word for word). Item codes match day 66's codes. Nothing is assessed that was not taught (days 61 to 65).
Fixed and re-checked: none. unitplan.py check: PASS (docs/courses/physical-education-grades-k-to-2/s06.md).

<!-- read-hashes {"unit:physical-education-grades-k-to-2:6": {"docs/courses/physical-education-grades-k-to-2/s06.md": "4181ee44b763c3f1"}} -->
<!-- read-kind delta -->
