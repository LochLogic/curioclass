STATUS: PASS
RIPPLE: yes: day 478 and 479 pages should budget one teacher hearing every visit at about 65 seconds (30 fable, 25 relay, 10 strip check, mark and switch), not two listeners

Line read: delta unit:english-language-development-grades-k-to-2:20

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/english-language-development-grades-k-to-2/s20.md:63 | FIRM | Each visit was budgeted at 100 seconds (45 for the fable + 45 for the relay + 10). The text itself says 15 visits then need 25 minutes, but only 17 minutes are set aside on each of 478 and 479. To fit, the plan required “two trained listeners” and said to “flag any staffing gap”. So with one teacher the part cannot run in its minutes. It also contradicts the layer above: days.csv 478 and 479 say “the teacher hears about 15 talk tasks, about a minute each”, the frame (“How a check runs in 30 minutes”) says the same, and frame line 268 says one adult hears every child. | Made: the teacher hears every visit. Each visit gets about 30 s for the fable, 25 s for the relay and 10 s to check the folded strip, mark and switch. 15 × 65 s = 16 min 15 s, which fits in 17. The minute left covers transitions and any private check with a teller. The two-listener sentences and the staffing flag are removed. The access-scribe line is kept. |
| s20.md:52 | SOFT | “collect both faces with item 1” and the next sentence, “Collect item 1 and set aside the fable before item 2”, overlap. | Optional: merge the two sentences. |
| s20.md:59 (item 4) | SOFT | The tools line covers the folded strip the teller marks only as scrap “strips”. The plan does not say what is printed on the strip, for example the card's action steps. | Optional: name the strip's content. |
| s20.md:128 | SOFT | The three-level scale differs from the days.csv and frame wording (“seen” / “not yet”, s20.md:186 and 188). | Wording for the layer above. |

The 461 change is correct. Both “We found it after the search began” and “After the search began, we found it” put the search first. The day still uses the days.csv verbs (found, began). The changes to the tools section and the marking minutes (15; 15 + 15; 15 + 10) keep the old numbers.

## Fixed and re-checked
- s20.md:63, visit budget. The days.csv 478 goal: “the teacher hears the first half of the retells”, with the note “the teacher hears about 15 talk tasks, about a minute each”. The plan line above (s20.md:52): “Hear the first 15 children individually on items 3 and 4 in one visit while the rest write.” The fix does not make the check test less. Items 3 and 4, their prompts, look-fors and error letters are unchanged, and the strip check of the relay is kept. The fix only changes the per-visit budget back to about a minute of talk, as the frame sets it. Re-check: 30 + 25 + 10 = 65 s, × 15 = 975 s = 16 min 15 s ≤ 17. Day totals are unchanged: 478 is 4 + 5 + 2 + 17 + 2 = 30, and 479 is 4 + 2 + 17 + 5 + 2 = 30. Item numbers and days still match days.csv 478 and 479.

## For the layer above
- The marking-scale wording, as in units 16 to 19: the frame and days.csv say “seen” / “not yet”, DEFAULTS.md says the three-level scale.
- If an owner finds that 55 seconds of talk is too short for a grade 2 fable retell plus a relay (the fix job seems to have thought so), that is a decision on the frame's “about a minute each”. It is not something the plan can settle by assuming a second adult.

## For the layers below
- The day 478 and 479 pages should use the one-teacher, roughly 65-second visit, the fable printed on two faces split after “both stuck”, and the teller's folded strip.
- Day 461 should accept “after” attached to the search in either clause order.

## Checked / not checked
Checked: all five changed hunks in context (the 478 read-aloud, item 4, the visit budget, 461, marking time, tools), against days.csv 461 and 477 to 480, the frame's check rules (lines 268 and 275 to 279) and DEFAULTS.md. Minutes re-added. The parent diff is empty. Not checked: the unchanged parts of the plan.

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:20": {"docs/courses/english-language-development-grades-k-to-2/s20.md": "f2232580e3ffd32e"}} -->
