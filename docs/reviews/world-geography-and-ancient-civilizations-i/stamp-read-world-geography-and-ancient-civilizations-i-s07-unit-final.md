STATUS: PASS
Line: unit world-geography-and-ancient-civilizations-i 07 (trusted final read)

Read docs/courses/world-geography-and-ancient-civilizations-i/s07.md (Judaism, Christianity and Islam at their origins, days 85 to 99) in full, cold, against the frame's unit 7 row (religion as history, scripture named as its followers' account, no images of Muhammad, period place names, Roman persecution named, Judaism after 70 CE settled), the scope and sequence's unit 7 section, days.csv rows 85 to 99, the progression rows ss6-ancient-israel, ss6-christianity-origins and ss6-islam-origins, and the MA.6.T3e and MA.6.T3f lines. The compelling question is answerable more than one way from attributed scripture cards; the sensitivity note rejects collective blame, asks no devotional practice and keeps communities internally diverse. Assessment minutes (40) sum, and quoted passages match their public-domain translations. As found, the plan had two FIRM faults: the generated day list's day 87 goal did not match days.csv, and the Owner column gave section 7.1 for items taught in sections 7.2 and 7.3. Both fixed. PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s07.md:204 | FIRM | mechanical field | Day list row 87 read "The kingdom of Saul, ... and Solomon, the first temple, ..."; days.csv reads "The Hebrew Bible's account of the kingdom of Saul, David (who made Jerusalem its capital) and Solomon, beside what archaeology shows; the first temple, ..." | Row replaced with the days.csv goal (done by hand; plan.py tables not run so no other unit is touched) |
| s07.md:44-48 | FIRM | contradicts days.csv | Owner "section 7.1" for MA.6.T3e.3c and 3d (taught days 90 to 92, section 7.2) and MA.6.T3f.1, f.2, f.3 (days 93 to 96, section 7.3) | Owners set to section 7.2 and section 7.3 (done) |
| s07.md:151 | SOFT | minutes | Marking stated as "100 minutes for 25 students"; the course plans for about 30 | "120 minutes for 30 students" |
| s07.md:194 | SOFT | check set | Tennessee 2024 not compared | Compare and record |
| s07.md:194-195 | SOFT | format | No blank line between the comparison table and "**Sensitivity study.**" | Insert a blank line |
| s07.md:48 | SOFT | item | Item 10 holds five asks (lifespan, hijra, Qur'an, five pillars, ethics case) in five minutes | Split the ethics case into its own item or trim the pillars to naming only |
| s07.md:73 | SOFT | exit | Day 85 exit has two asks (seven labels and a sourcing card) | Score one; make the other practice |

Counts: 2 FIRM, 5 SOFT.

For the layer above: none
For the layers below: none (no section plans u07-*.md exist yet)

Checked:
- Header days 85 to 99, sections 7.1 to 7.4, kinds (10, 3, 1, 1); every other day list row and the day 98 line match days.csv (script compare).
- Retrieval of D2.His.10 on day 85 as the days.csv note sets; no readiness check due.
- Candidate settled: Judaism after 70 CE on half of day 89, matching scope and frame.
- Facts and quotations: Genesis 11:31, Mark 12:31, John 1:1, 14 and 20:28, Romans 14:5 (World English Bible), Qur'an 5:75 and 112 (Pickthall 1930), Trajan to Pliny 10.97 wording, 586 BCE, 622 hijra, 570 to about 632; 2020 community figures (14.8 million Jews, 2.3 billion Christians at 28.8 percent, Muslims 25.6 percent).
- Unseen sources for item 9 and P reserved from teaching in field 10.
- Minutes: assessment 5+40+5; day 99 5+10+15+15+5.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s07.md line 204: day 87 day-list goal restored to the days.csv text.
2. s07.md lines 44 to 48: Owner column corrected to sections 7.2 and 7.3.
unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.

<!-- read-hashes {"unit:world-geography-and-ancient-civilizations-i:7": {"docs/courses/world-geography-and-ancient-civilizations-i/s07.md": "f259035ba28d91a2"}} -->
