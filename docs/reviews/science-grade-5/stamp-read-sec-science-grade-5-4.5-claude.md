STATUS: PASS
Line: section science-grade-5 4.5

Read cold: the section plan docs/courses/science-grade-5/u04-5.md and all 13 pieces in courses/science-grade-5/u04-5/ (opener, end-day79, end-day80, score-record, repair-components, fresh-retry, earlier-earth, teacher-only-answer-keys, check2-station, check2-record, check2-teacher-keys, check2-day83-keys, check2-day84-keys). I judged them against s04.md, the days.csv rows for days 79 to 84, and the items, handbacks and materials rows. I also used DEFAULTS, ENGINES, LESSON-DAY, UNIT-PLAN and the lenses. The plan agrees with the unit plan and data: minutes 3/12/12/12/4/2, 3/20/20/2 and 5/20/15/5, points 16 + 20 = 36, the owners, the letters A to I, and the retry routes. Every key line in the pieces matches items.csv except one. That one was FIRM and is fixed. After the fix both mechanical checks are clean.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/science-grade-5/u04-5/check2-day84-keys.md, c2-R84-climate | FIRM | key | The key labeled "Yesterday makes P dry climate and Q wet climate" as error AE. items.csv gives AD for that claim. d084 and check2-record define AD as one-day reasoning and AE as a reversed key. The key piece contradicted its own data, so a teacher would log the wrong letter. | Changed "(error AE)" to "(error AD)". Added to the answer: "Mark AD when the child lets one day replace the long-term pattern; mark AE only when the child reads the key backward (dots dry, stripes wet)." |
| repair-components.md, A and B cards | SOFT | key | Card A prints "Correct arrow points toward center" under a drawn centerward arrow. Card B prints the time-direction pairs already matched. The items ask the child to "locate" and "match", so the answer can be copied. The plan intends wrong-beside-right repair, so this is not a hard fault. | Not changed. Optional: drop the caption on A and print B's arrows unlabeled. |
| earlier-earth.md, s04-P81-rain | SOFT | other | The diagram already draws a rain arrow and a grain arrow, and the item says "trace the carrying arrow". The task can be passed by pointing. | Not changed. The item and key are data. |
| fresh-retry.md | SOFT | other | Nothing says which route a child with no gap gets. The plan only says secure children "strengthen one model limit". | Not changed. Add a line to the plan or opener, such as "a child with no gap takes the route of the lowest component score". |
| u04-5.md section 6 | SOFT | other | The plan's day 81 exit is the five-minute earlier-Earth ticket (items.csv check=practice). The days.csv exit column is the R81 retry. The plan follows the days.csv note, which says the retry is an exit, but it labels the retry "On your own". | Not changed. See "For the layer above". |

Counts: 1 FIRM (fixed), 4 SOFT.
Items whose printed task or key changed: none (key piece wording only; no item stem or CSV key changed).
Data fixes for the lead: none. items.csv already holds AD for c2-R84-climate.
For the layer above:
- s04.md field 7 says "Day 81: ... fresh retry 20". The unit plan's own day list (from days.csv row 81) gives retry 15 and earlier-Earth exit 5, which makes 45. Change the field 7 sentence to "fresh retry 15, earlier-Earth exit 5". The section plan follows days.csv.
- days.csv row 81: the `exit` column lists the R81 retries, which items.csv marks check=exit, but the day's Exit ticket part is the P81-rain and P81-map practice items. Either mark those two items check=exit, or move the R81 retries to the `exit` role and the earlier-Earth review to a named part. Informational only.
For the layers below: none beyond the day report (d084 "day 53" fixed to "day 68").
Checked / not checked:
- Checked: all pieces in full; keys against items.csv (Meets lines and Answer lines compared by script); arithmetic of marking minutes (30 x 2 = 60; 30 x 60 + 120 x 10 + 60 x 10 = 3600 s); the lean files for 81 (L75, orbit locator, moon pieces, lamp frames) all exist and say what the repair cards need; the grade 4 and grade 2 review phrases exist in their unit plans; the At home minutes for assessment and respond days.
- Not checked: images and art (out of scope); every item solved blind (only keys that looked wrong were checked, and all agree).
The read found 1 FIRM. Fixed and re-checked:
1. check2-day84-keys.md, c2-R84-climate: AE changed to AD, with the AE (reversed key) note added. The file's CRLF line endings were kept.
Checks after fixes: clean (daycheck 0 FAIL lines; dayshape triage names none of these days).

<!-- read-hashes {"section:science-grade-5:4.5": {"courses/science-grade-5/u04-5/check2-day83-keys.md": "d5018b0d15de56d3", "courses/science-grade-5/u04-5/check2-day84-keys.md": "ed8fb034c99caa89", "courses/science-grade-5/u04-5/check2-record.md": "ee35d3564ee76e55", "courses/science-grade-5/u04-5/check2-station.md": "1d06f52aabf49a48", "courses/science-grade-5/u04-5/check2-teacher-keys.md": "28445fc097927e59", "courses/science-grade-5/u04-5/earlier-earth.md": "b98338c24301c911", "courses/science-grade-5/u04-5/end-day79.md": "686bfc150bf4cc59", "courses/science-grade-5/u04-5/end-day80.md": "e00924cb19fdc1f0", "courses/science-grade-5/u04-5/fresh-retry.md": "529b514b1c11b645", "courses/science-grade-5/u04-5/opener.md": "2499881ad93b6dbe", "courses/science-grade-5/u04-5/repair-components.md": "4a5aee7b9d2f9a47", "courses/science-grade-5/u04-5/score-record.md": "f003b042bbd51f49", "courses/science-grade-5/u04-5/teacher-only-answer-keys.md": "55d904d9a2d1dd10", "docs/courses/science-grade-5/u04-5.md": "c63c769a5b2fc413"}} -->
