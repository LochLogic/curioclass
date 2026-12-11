STATUS: FAIL
Line: unit physical-education-grades-3-to-5 5

I read docs/courses/physical-education-grades-3-to-5/s05.md in full, along with its plan_facts view. I judged it against the unit 5 row in the frame and the frame lines naming unit 5 (seams, models carried, cross-subject with health and SEL, the grade 3 year-end check). I also checked the scope's unit 5 section, its shared cards (talk turn card, team talk) and its short path, plus days.csv days 46 to 54 and the progression rows g3-foot-skills, g3-hand-dribble, g3-kind-groups, g2-ball-skills-combine and g2-talk-problems. I confirmed in health K to 2 days.csv that day 72 is the grade 2 conflict-steps day. As found, the unit agrees with the layers above. The day list matches days.csv word for word. Kind counts are 4/2/1/1/1. The baselines on days 46 and 48 are repeated at the check. The hand bounce is carried from the day 52 closure watch. Cards are withdrawn on day 52. All of S3.5.3 is covered by items 4a to 4c and the kept round plan. Every timing adds to 35. There was one FIRM in the sources: the heat guidance cited a CDC page as "Heat Illnesses", but the link goes to the CDC travel page on hot climates. That page could not be opened, so the claim did not rest on a source it was shown to come from. It is fixed. Verdict after the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s05.md:120 | FIRM | source | The heat guidance is credited to a CDC page called *Heat Illnesses*, but the link is the CDC "travel to hot climates" travel page (with a tracking tag). The page title does not match the link, and the page could not be opened (robots block) to confirm it supports the claim. | Fixed: "Water, shade and cooler-setting guidance: from memory; source to check, the CDC's hot-climates travel page." The link is relabeled and the tracking tag removed. |
| s05.md:77 | SOFT | time | Day 53 conduct gives 1 minute per group of four. Four passers each invite (about 3 s) and make 3 rolls out and back (about 12 s): 4 x 15 s = 60 s, with no slack. The 30 s skill turns (two kicks, open dribble, five cones) are also tight. | Take 1 minute from the 3-minute slip, or let receivers stay seated and roll back at once. |
| s05.md:3 | SOFT | wording | The header leaves out the course id, grade 3 and school days 92 to 108 that s04 gives. | Add "grade 3, school days 92 to 108". |
| s05.md:17 | SOFT | arc | The kick from a slow roll (item 1b) is first modeled on day 49, the kindness day, and days.csv's day 49 goal does not name it. | Move the roll-kick model to day 50's kick station, or name it inside day 49's passing task. |
| s05.md:118, 122 | SOFT | source | "were read for scope" and "Sensitivity read ... Safety read ..." read as claims that reads were done; no read record is cited. | Say "Covers:" or cite the read. |
| s05.md:118 | SOFT | source | The license tag "(CC BY 4.0)" is not stated in the binding pages I read. | Confirm the house license or drop the tag. |

Counts: 1 FIRM, 5 SOFT.

For the layer above: none.
For the layers below: none.

Checked:
- Header, kind counts, day list against days.csv (script compare, exact); codes per day; retrieval rows on days 46, 47 and 49 match `retrieves`.
- Check day 53 against frame and days.csv (kick and dribble marked apart, hand bounce carried from day 52, plant foot and eyes up, passes to everyone and encouragement); items, samples, error letters A to J.
- Timing: day 52 3+5+13+2+12 (15 pairs x 40 s = 10 min, within 12); day 53 2+3+24+2+3+1 (8 groups x 3 min = 24); day 54 3+5+21+3+3.
- Team talk wording (health K to 2 day 72, grade 2) and SEL listening card wording against scope; seams on days 63, 95, 103, 178 and 181 in days.csv.
- Short path (day 50 Fluency, day 51 Application) folded into day 52; safety (kicks low at empty targets, one direction, foam indoors, contact-free); room with nothing, wet day, $75 cost; family note in English and Spanish.
- Ontario 2019 curriculum PDF: the safety section runs pp. 61 to 63, so the cited pages are plausible (1 WebFetch). CDC page blocked (1 WebFetch).
- unitplan.py check.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s05.md section 10, line 120: the mismatched "Heat Illnesses" citation is replaced with a from-memory, source-to-check line naming the CDC hot-climates travel page, and the link is relabeled without the tracking tag. Word count kept under the 1600 cap.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:physical-education-grades-3-to-5:5": {"docs/courses/physical-education-grades-3-to-5/s05.md": "bb979074bfbd5007"}} -->
