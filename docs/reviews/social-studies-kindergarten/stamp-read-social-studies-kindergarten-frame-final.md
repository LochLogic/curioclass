STATUS: PASS
Line: frame social-studies-kindergarten (trusted final read)

Read docs/courses/social-studies-kindergarten/frame.md in full against its frames.csv and course-list.csv rows, the 19 grade K rows of data/progressions/social-studies.csv (and the grade 1 rows they hand on to, one hop), social-studies-excluded.csv (nothing at K), the social studies lens, DEFAULTS.md, the AGENTS.md read rules, and the named MA 2018 and C3 codes. The frame agrees with frames.csv (6 units, 64 days, 20 to 30 minutes, 2 a week, 30 weeks, year), places every owned row exactly once, claims no other grade's row, carries every MA.K.T1 to T4 standard and every K row's C3 code, matches all 19 hands_on handoffs to grade 1 rows whose assumes answer them, and its facts (flag laws, Great Seal, anthem dates, Barnette, Wampanoag nations, holiday dates) are right. As found, the read has no FIRM fault; the items below are SOFT.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:10-11, 146 | SOFT | precision | "about two lessons a week ... across 30 teaching weeks" and "Weeks are counted at two lessons a week": 64 lessons at exactly two a week is 32 weeks; frames.csv (2 a week, 30 weeks, 64 days) and calendar.csv spread 64 over 30 weeks (about 2.1 a week), so the frame's "needed by" weeks run one late against calendar.csv (position words week 10 there, "about week 11" here; sequence-time week 17, "about week 18" here) | Line 11: "about two lessons a week (64 lessons over 30 weeks, so a few weeks carry three)"; line 146: "Weeks follow data/plans/calendar.csv, which spreads the 64 lessons evenly over 30 weeks" and set the needed-by weeks to 10 and 17 |
| frame.md:111 | SOFT | precision | "Saying the Pledge or singing is a choice (West Virginia State Board of Education v. Barnette, 1943)": Barnette ruled on the flag salute and Pledge; singing is a choice by the same principle, but the citation reads as if the case named it | "Saying the Pledge is a choice (West Virginia State Board of Education v. Barnette, 1943), and so is singing; ..." |
| frame.md:110 | SOFT | wording | Unit 4 question "the biggest difference to everyday work?" while two of the three named pairs are school (slate and tablet) and travel (horse cart and bus); the row (D2.His.2) compares life then and now | "Which change from long ago made the biggest difference to everyday life?" (scope and sequence and calendar label carry the same wording) |
| frame.md:52 | SOFT | precision | "Units 1 to 3 and 6: guidance on children without a stable home (address work) and on teaching money and work": address work is unit 3 and money is unit 6; units 1 and 2 have neither | "Units 3 and 6: ..." |
| frame.md:109 | SOFT | coverage wording | Unit 3 "What students learn" omits ssk-local-maps' picture graph of two kinds of feature and the one connection that shapes a place (the path bending round the pond), which carry D2.Geo.1 and D2.Geo.2 | Add "; counting two kinds of feature in a picture graph and using the map to explain one connection (the path bends round the pond)" |
| frame.md:111 | SOFT | completeness | Why column: "the 8-day block teaches Presidents' Day, the symbols and the traditions" leaves out Independence Day and Memorial Day, which fall outside the school year's units 2 to 4 and so are taught in the block too | "the 8-day block teaches Presidents' Day, Independence Day and Memorial Day, the symbols and the traditions" |
| frame.md:12-13 | SOFT | precision | "more where a row carries a made product (a map, a class store)": unit 3, the map unit, averages 2.5 lessons a row (10 non-respond days, 4 rows), below the stated three | "more where a row carries a made product (the class store) or a sensitive topic; unit 3's map making shares its days with lighter rows" |
| frame.md:3 | SOFT | spelling | "catalogue id" is UK spelling | "catalog id" |

Counts: 0 FIRM, 8 SOFT.

For the layer above: none (frames.csv's 2 a week x 30 weeks = 60 against 64 days is absorbed by frame.py's even spread and "about two"; not a fault that blocks the frame).
For the layers below: if the unit 4 question SOFT is taken, the scope and sequence, s04.md and calendar.csv label change with it.

Checked:
- Units 10 + 9 + 11 + 7 + 11 + 10 = 58; + 4 check days + 2 respond days = 64 (frames.csv 64); checks table 2 + 1 each; frame.py note agrees.
- Unit 5: 3 on-the-day lessons + 8-day block = 11; calendar.csv puts them at weeks 7, 12 and 19, inside units 2, 3 and 4 as stated.
- All 19 K rows placed once; every unit's owned-standard list equals the union of its rows' codes; MA.K.T1.1 to T4.3 all present; no excluded K code.
- No intra-grade assumes among K rows; all 19 hands_on match the seams table and each grade 1 row's assumes names the K row; models table matches model_out/model_in (traditions in and out perspective); grade 1 rows take in all five models.
- Shared K-2 C3 codes reused later (D4.1 at ss2-claim-sources, D2.Geo.1 at ss2-make-map, D2.His.1 at ss1-calendar-time) each carry a depth line, as the frame says.
- Standards text: MA.K.T1.4a to d and T3.3a/b match the frame's listing (T3.3b time words in full); C3 codes exist and fit.
- Facts: 1777 Flag Resolution (13 stripes, 13 stars, no color meaning), 1818 Flag Act (star per state), Great Seal 1782 with the bald eagle, anthem written 1814 and made law 1931, Barnette 1943; Mashpee Wampanoag Tribe and Wampanoag Tribe of Gay Head (Aquinnah) live in Massachusetts; Veterans Day (Nov 11) and Thanksgiving (Nov 22 to 28) always in different weeks.
- Check-set citations: California K.1.2, K.4.3, K.6.3 (earlier times), grade 1 1.2.1, K commemorative holidays incl. Washington's and Lincoln's birthdays; New York K "self and others".
- Cross-subject codes (SL.K.1, SL.K.3, W.K.1, RL.K.3, RI.K.1, RI.K.3, K.CC.B.5, K.G.A.1, 2.MD.C.8) fit; ELA unit 1 (weeks 1 to 7) teaches W.K.1; math teaches K.G.A.1 at the start of its unit 3 and completes K.CC.B.5 in unit 6, before social studies unit 6.
- Safety and sensitivity: school address only, no home or family reporting, no costume play, Pledge and singing optional, religious traditions described not practiced, tokens not money, sensitivity read named for Native and hard-history content; paper path needs no device.
- No em dashes; "Curio Class" in full throughout; no product or company names.
- `python -X utf8 scripts/frame.py check`: "frame social-studies-kindergarten: 0 failure(s)", note 6 units, 64 days (58 in units, 6 for checks and respond days).

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
none (no FIRM found; frame.md not edited)
`frame.py check`: 0 failures for this course.

Final message to the lead: STATUS: PASS. 0 FIRM found, 0 fixed; 8 SOFT (two-a-week arithmetic vs 30 weeks and one-week-late lean weeks, Barnette cited for singing, unit 4 question says "work" for school and travel examples, sensitivity units list, unit 3 omits picture graph, unit 5 block omits Independence and Memorial Day, "more days for a map" not borne out, "catalogue"). For the layer above: none. frame.md not edited; frame.py check 0 failures.
<!-- read-hashes {"frame:social-studies-kindergarten": {"docs/courses/social-studies-kindergarten/frame.md": "ee27787954616d5b"}} -->
