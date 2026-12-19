STATUS: PASS
Line: unit dance-grades-6-to-8 05 (trusted final re-check of the fixed text)

The first reader's fixes (drift 0.082) removed the section-break proposal from field 1, replaced the unverified Library of Congress/NMAAHC pointer with the AFI Catalog page for *Stormy Weather*, pinned Sankai Juku's work to *KŌSA* (2022) to match unit 1, named Ragamala's only visible dance (*Children of Dharma*) with a looking-only rule and content note, marked the Dance Theatre of Harlem rehearsal page as still to name, added minute arithmetic for days 80, 81 and 82, switched the Meets sample's asymmetrical shape from Bharatanatyam-inspired to ballet-inspired (no imitation of a sacred form, and day 66 borrows from tap, jazz and ballet), narrowed Builds on to the day 66 retrieval ids, widened the floor check to every moving day, and added a Bharatanatyam line to both family notes. Every changed line agrees with the frame, scope and days.csv, the minutes add up, and the changed facts check out on the web. Verdict: PASS, no FIRM.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| docs/courses/dance-grades-6-to-8/s05.md:116-117 | SOFT | The family note hedges ("named here first if it shows any") while field 2 already says *Children of Dharma* names war and violence against women. | Once the dance is named, write its content note plainly in both languages. |
| docs/courses/dance-grades-6-to-8/s05.md:17 | SOFT | "the only piece its pages show" may be too strong. The site also has a Written in Water page that links to *Children of Dharma*. | Say "the piece its pages feature". |
| docs/courses/dance-grades-6-to-8/s05.md:112 | SOFT | The parenthetical "(each opens with a warm-up)" reads oddly after "Every day but day 81". | Use "Every day but day 81 (the written day) opens with a floor check and the anatomy warm-up." |
| docs/courses/dance-grades-6-to-8/s05.md:83 | SOFT | The day 73 exit cites "Dance Theatre of Harlem's rehearsal page", which is still to be named (fields 2 and 10). | Leave as is until the page is named in field 10. |

Counts: 0 FIRM, 4 SOFT.
For the layer above: Section 5.1 runs 18 days, over the 15-day section cap. The unit plan's split proposal was removed, rightly, since it belongs to the lead. The lead may still want to split the section in scope and days.csv (days 65 to 71 and 72 to 82). Days.csv day 73's line "founded in 1969 to open ballet to Black dancers" is only partly backed by DTH's own history page, which calls the company a "beacon for black dancers" but quotes Virginia Johnson that it was not meant as a "black ballet company". Worth a lighter wording upstream.
For the layers below: none
Checked:
- AFI Catalog moviedetails/690 is *Stormy Weather* (1943, Twentieth Century-Fox, all-Black cast, the second from a major studio in the 1940s) (web search; direct fetch returned 403).
- Sankai Juku: founded 1975 by Ushio Amagatsu (1949 to 2024, died 25 March 2024). *KŌSA* is listed as 2022 on sankaijuku.com, and the company has 2026 dates through November 2026, so it is active (sankaijuku.com, Wikipedia, Pomegranate Arts).
- Ragamala Dance Company is in Minneapolis, with Ranee and Aparna Ramaswamy. *Children of Dharma* premiered in 2024 at Northrop, draws on Mahabharata figures, and ragamaladance.org/children-of-dharma names "unjust wars" and "violence against women" (web).
- Dance Theatre of Harlem /our-history/ page exists and gives 1969 and Arthur Mitchell and Karel Shook (web fetch).
- Minutes: day 80 3+4+12+15+3+3 = 40 (6 groups x 2 min; 30 children x 30 s); day 81 3+31+3+3 = 40; day 82 3+5+22+7+3 = 40.
- The header school days 3 to 45 match scope. The Builds on ids match scope's day 66 retrieval. *KŌSA* matches unit 1's s01 work. The Day list was not touched.
Fixed and re-checked: none. unitplan.py check: 0 failures on s05.md (PASS). The course's only failure is s07.md at 1,621 words, which is not my file.

<!-- read-hashes {"unit:dance-grades-6-to-8:5": {"docs/courses/dance-grades-6-to-8/s05.md": "ea88619f09e535a3"}} -->
