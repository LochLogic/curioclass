STATUS: PASS
Line: section social-studies-grade-2 1.4

Read cold: docs/courses/social-studies-grade-2/u01-4.md in full and all 18 pieces in courses/social-studies-grade-2/u01-4/ (opener, the count and graph sheet, the map sheet, the feedback slip, the claim sheet, the self-check strip, the nested outlines, the room photograph, the exit cards and their key, the day 16 fresh tasks, the packet, the response page and the assessment key). I judged them against s01.md (fields 5 to 7 above all), the days.csv rows for days 13 to 16 (with day 15's check_min), sources.csv 15A, and the items, wrongs and handbacks rows.
- Days 13 and 14 run `project` as a named run, with its reason given ("one child's first draft for revision from feedback"): Teach with `Show: jot` and a move, work time 18 of 35 and 20 of 40 minutes (51 and 50 percent), Share, and an exit for every child.
- Day 15 follows check_min exactly (3, 22, 5, 3).
- Day 16 runs `respond`: a fingers sort checked against the record, at most four groups, 10 solo minutes on a parallel case, and an exit.
- The packet, response page and key match s01.md field 5 item by item, and the scoring is by component.

One FIRM was found and fixed: the Vermont read-aloud transcript.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-2/u01-4/packet-assessment.md:24 | FIRM | content | The Vermont transcript, read aloud once as the imprint "from the transcript", began with a title, "Colton's Map of the State of Vermont", that no check supports. It also reworded the verified imprint ("Entered in the year 1855", dropping "according to Act of Congress"). s01.md field 5 says the read-aloud transcript uses the words read off the image (sources.csv 15A). The page contradicted the layer above and quoted a primary source unverified. | Fixed. The transcript is now the verified imprint only: "Published by J. H. Colton and Company, Number 172 William Street, New York. Entered according to Act of Congress, in the year 1855, by J. H. Colton and Company." ("& Co." is read as "and Company".) |
| docs/courses/social-studies-grade-2/u01-4.md:82 | SOFT | timing | 24 claims at 17 s each including switches is 408 s of the 8-minute Share. A claim with map, job, reason and limitation from a seven-year-old runs 12 to 15 s before the switch, so it fits only with no hesitation. The claim sheet backs up every claim in writing (E21 scores both), so this is not FIRM. | Plan for 20 claims on day 14 and 10 on day 15 (day 15's 5-minute slot holds 6 at 40 s; this needs the lead's check_min change), or accept the written sheet alone for a child not heard. Keep as is for now. |

Counts: 1 FIRM (fixed), 1 SOFT.
Items whose printed task or key changed: s01-E15, s01-E16, s01-E17 (only the read-aloud stimulus on packet Card 3; the stems and keys are unchanged). The fix does not change what they test. days.csv goal: "find who made it, when and where". s01.md item 5: "Name the maker, year and place exactly as the imprint gives them: J. H. Colton and Company, 1855, published in New York". The maker, year and place are still in the transcript as printed.
Data fixes for the lead: none
For the layer above: none
For the layers below: none
Checked / not checked:
- Checked: E13, E14 and E16 against the unit rows; errors H, I, O and P with their repair days (12 to 13 H, 13 to 14 I, 14 to 16 P, 16 to 17 C and E/J, which d017 receives); the packet cards against the response page lines 1 to 19; the assessment key; the day 16 fresh cards against P16-1 to P16-8; privacy (the classroom or a school part, never a home).
- Checked: `lesson.py` prints a NOTE on d015 ("respond part names no group" for the end-item letters). That is information only: d016 groups all four components.
- Not checked: the Vermont image itself (taken as sources.csv 15A gives it).
The read found 1 FIRM. Fixed and re-checked: 1. courses/social-studies-grade-2/u01-4/packet-assessment.md:24: the Vermont read-aloud transcript was cut to the verified imprint words of sources.csv 15A.
Checks after fixes: clean (`lesson.py check`: 0 failures on all 64 u01-1 to u01-4 files after the fix, one NOTE on d015 as above; `dayshape.py report --verbose`, `--plans` and `--days` name no u01 day)

<!-- read-hashes {"section:social-studies-grade-2:1.4": {"courses/social-studies-grade-2/u01-4/blank-count-and-graph-sheet.md": "b8e67189b6374420", "courses/social-studies-grade-2/u01-4/blank-familiar-place-map.md": "0f25f3f0bc5ea867", "courses/social-studies-grade-2/u01-4/blank-feedback-slip.md": "30a7d36d2b3abbf8", "courses/social-studies-grade-2/u01-4/blank-purpose-cards.md": "a54cbec18a82e336", "courses/social-studies-grade-2/u01-4/blank-response-page.md": "3d4f52341b0e70d6", "courses/social-studies-grade-2/u01-4/blank-self-check-strip.md": "f7d51e4c0bdc65d2", "courses/social-studies-grade-2/u01-4/cards-exits-13-14-16.md": "47e82722adae6888", "courses/social-studies-grade-2/u01-4/cards-fresh-tasks-day-16.md": "05458b8f34bca96a", "courses/social-studies-grade-2/u01-4/cards-nested-outlines.md": "b3dc7278f7630d3c", "courses/social-studies-grade-2/u01-4/cards-room-photograph.md": "2840b91d1ca15992", "courses/social-studies-grade-2/u01-4/key-assessment.md": "2e3dc13dc1b53e4a", "courses/social-studies-grade-2/u01-4/key-exits-13-14-16.md": "c77a75906a1f62c3", "courses/social-studies-grade-2/u01-4/opener.md": "cd01787d52618e5d", "courses/social-studies-grade-2/u01-4/packet-assessment.md": "d5f32a3b89c2e368", "docs/courses/social-studies-grade-2/u01-4.md": "76b335709af25ee6"}} -->
