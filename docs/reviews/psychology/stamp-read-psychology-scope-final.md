STATUS: PASS
Line: ss psychology (trusted final read)

Read cold: docs/courses/psychology/scope-and-sequence.md in full and every row of data/plans/psychology/days.csv (scope columns: day, stretch, unit, kind, goal, skills, codes, assess, school_day, note, retrieves), judged against the frame (docs/courses/psychology/frame.md), the course's rows in frames.csv and course-list.csv, the 34 psy- progression rows in data/progressions/social-studies.csv (none in the excluded file), the three us1- rows they assume, DEFAULTS.md, the social studies lens and the named standards. The scope and days.csv agree with the frame on unit count, order, names, per-unit days (14, 11, 11, 10, 8, 8, 9, 9, 10, 11, 8, 10, 9, 10, 10, 8 = 156), course-level days (81, 82, 159, 160), 160 days at 50 minutes, 5 a week, 32 weeks. Every owned APA22 target and theme is taught before it is assessed and is assessed at its unit's end. Readiness checks, retrieval tasks, counselor and family-notice days, and safety and sensitivity controls sit where the frame puts them. The read found one FIRM: a skills field in days.csv that did not match its codes. It is fixed. Verdict: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 13 | FIRM | days.csv internally unsound | codes hold APA22.SI.2.1, which is owned by psy-research-methods and end-assessed only on this day, but skills lists only psy-science-of-mind; psy-data-analysis, so the row disagrees with itself and with the progression's ownership | skills set to "psy-science-of-mind; psy-research-methods; psy-data-analysis" (done) |
| scope-and-sequence.md:28 vs days.csv | SOFT | precision | Models carried names biopsychosocial in units 10, 13, 14 and 16 and claim-evidence-reasoning on day 137, but those days' notes carry no "Model in use" line (the content does use the models) | Add the model line to those days' notes when they are next edited |
| scope-and-sequence.md:35 vs frame unit 1 cell | SOFT | wording | The frame's unit 1 cell scores "SI.2" on the proposal. The scope scores SI.2.2 to SI.2.5 there and samples SI.2.1 (all five methods) in the day 13 sitting. Every target is still assessed, and the change is reasoned (days 12 and 13 notes). | None needed |
| scope-and-sequence.md:178 | SOFT | label | "3, 8 (research harm)": day 3's flag is about who was left out of the early field, not research harm | Relabel day 3 when the line is next edited |
| days.csv (units 2 to 5, 7, 9 to 11, 14 to 16) | SOFT | precision | The frame's "Practiced" C3 indicators per unit are not all named in a day note (for example D3.1 in units 2 and 14). They are practiced, never owned. | None needed |

Counts: 1 FIRM, 4 SOFT.

For the layer above: none.
For the layers below: none. Unit plans should confirm: the day 116 fit (obedience plus prison simulation, with the fallback to day 115); MOT.1.1 sitting on day 96; and the Shorter path folds, which the scope already marks as untried.

Checked:
- Days 1 to 160 numbered with no gaps. Stretch and unit values match 16 units plus C. Kinds: 117 Understanding, 6 Application (10, 11, 12, 75, 137, 138, as the scope says), 1 Fluency (60), 18 Check, 18 Respond. assess: 18 end, 2 course, 2 readiness (days 14 and 25). school_day is blank throughout, and course day = school day.
- Weeks by (day - 1) // 5 + 1. Every unit's week span in the scope headings is right. Day 81 falls in week 17, days 137 and 138 in week 28, and day 159 in week 32.
- Coverage script: all 34 rows and every owned APA22 code is taught on an earlier Understanding or Application day before any end or course assess day. Every code is end-assessed. No code outside the owned rows. Every code exists in apa-hs-psych-2022.txt. The C3 codes (D1.5, D3.1, D3.3, D4.1, D4.7, D4.8 at 9-12) and literacy codes (RST.11-12.2/7/8, WHST.11-12.2/7) exist and sit only in notes, as practiced.
- Assumes order: us1-news-reading (day 2), us1-research-inquiry (day 5), us1-argument-writing (day 10), each with an "if later" line that matches the progression row's text. The progression rows' day pins (days 5, 7, 10, 28 and 76) are honored.
- Retrieval and readiness by the grade 12 count. Biology rows: readiness on day 14, reteach on days 16 and 21. bio-sources-of-variation: retrieval on day 21. s8-senses-brain: readiness on day 25, reteach on day 27. phys-wave-math: day 28. alg2 rows: days 5, 7 and 76. alg1 rows: day 7 and day 108. bio-homeostasis-feedback: days 39 and 131. The grade 11 variants match the frame.
- Counselor told before the course (day 1) and before units 9, 12, 13, 14, 15 and 16 (days 82, 111, 121, 130, 140 and 150). Notice with the 18-or-older line on days 42, 93, 121 and 140. Help named on every page of units 14 to 16. The help list is checked before day 151. The informed action is in week 28 and avoids ELA 12's days and the excluded topics.
- Senior fold (days 90, 96, 107, 116, 124) and the ten-day Shorter path: no readiness, draft, revision, end-of-unit or respond day is folded, and no day of units 14 to 16.
- Facts: Open Science Collaboration 2015 (97 and 36 percent); Polderman 2015; the national pediatrics academy's 2014 policy statement; Sonuga-Barke 2017; Beck, Levinson and Irons 2009; Powell 2014; Bandura, Ross and Ross 1961; Loftus and Palmer 1974; Dunlosky 2013; Steele and Aronson 1995; Flore, Mulder and Wicherts 2018; Flynn 1987; Strack 1988; Wagenmakers 2016 (17 labs); Coles 2022; Ekman and Friesen 1971 (Fore); Gendron 2014 (Himba); Barrett 2019; Mischel, Shoda and Rodriguez 1989; Watts, Duncan and Quan 2018; Roberts, Walton and Viechtbauer 2006; Milgram 1963; Burger 2009; Asch 1956; Bond and Smith 1996; Haney, Banks and Zimbardo 1973; Le Texier 2019; Manning, Levine and Collins 2007; Philpot 2020; Oswald 2013; Meyer 2003; Bolier 2013; White, Uttl and Holder 2019; Moncrieff 2022; Cipriani 2018; 988 since July 2022; Tuskegee 1932 to 1972; the 1979 federal ethics report; Buck v. Bell 1927 with Butler's dissent; Skinner v. Oklahoma 1942 on equal protection; Virginia (apology 2002, compensation 2015); North Carolina (apology 2002, compensation 2013, the first state); the 1973 vote; DSM-5-TR 2022 and ICD-11. All agree with the frame and the record.
- Base-text sections cited in the notes match the retired 1e chapter layout, and the five two-unit sections (7.4, 10.2, 10.3, 11.3, 12.5) are as the scope states.
- sequence.py check psychology: 0 failures. frame.py check: "frame psychology: 0 failure(s)".

Not checked: unit plans, section plans, days, items.

The read found 1 FIRM. Fixed in the scope and re-checked:
1. data/plans/psychology/days.csv day 13: psy-research-methods added to skills (only that field changed; csv-verified, other rows byte-identical).
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:psychology": {"docs/courses/psychology/scope-and-sequence.md": "47cf0e02749e033f", "data/plans/psychology/days.csv": "1cc375edb22dc353"}} -->
