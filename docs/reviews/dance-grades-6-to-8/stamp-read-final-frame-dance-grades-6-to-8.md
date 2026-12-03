STATUS: FAIL
Line: frame dance-grades-6-to-8 (trusted final read, align up)

I read the whole frame, its frames.csv row, the 24 da grade 6 to 8 progression rows, the arts lens, STANDARD.md 3.1 to 3.4 and 6, and the named APPROACH sections, and I skimmed the 3 to 5 and 9 to 12 dance seams. I also checked the uncertain works at source. Ids, days, weeks, Cn10 options and seams all hold. One FIRM fault: on the once-a-week path, the opening session of units 4, 8 and 12 cannot hold what the frame puts in it.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/dance-grades-6-to-8/frame.md:50-51 (with :21-22, :37-39) | FIRM | minutes | On the once-a-week path, line 22 keeps the ten-minute retrieval block (with the year 6 reteach) "inside the unit's opening session." Lines 37-39 make that session the step-card demonstration, opened by the study of a dance. Lines 50-51 then add the research card in "the last ten minutes of the opening session" in units 4, 8 and 12. The minutes: set-up 3 + warm-up 5 + retrieval 10 + research card 10 + cool-down 4 + room back 3 = 35 of 40. That leaves 5 minutes for the hook, the study of The Green Table, Weave or the court ballet with its response and connecting sentence, and the step-card demonstration. It cannot run. | Replace "In units 4, 8 and 12 the research card begins in the last ten minutes of the opening session, after the hook" with "In units 4, 8 and 12 the research card begins in the first ten minutes of teaching in the unit's second session (these units have 6 sessions, two above the four kept), so the opening session keeps its demonstration and dance study." |
| frame.md:88-89 | SOFT | self-contradiction (fact) | "from 1653 to today" leaves out unit 4's Tang tomb figurines (7th to 8th century, line 342). | Change "from 1653 to today" to "from the 7th century (the Tang figurines) and 1653 to today". |
| frame.md:356, 358, 360 | SOFT | wording | Each mid-year check "Samples units 1 and 2" (5 and 6, 9 and 10), but every item is from the first unit, and the row itself says no unit 2 (6, 10) id is scored again. | Change to "Samples unit 1 (unit 2's records carried unscored)", and the same for 5/6 and 9/10. |
| frame.md:350 | SOFT | self-contradiction | Unit 12's "Showing: the two pieces staged in two spaces" disagrees with DA:Cn10.1.8b in the same cell: "choreograph one study with a contrasting section for each" topic. | Change to "Showing: the two-section study staged in two spaces for families". |
| frame.md:341, 342 | SOFT | sensitivity rule | APPROACH "Sensitive ground" requires a content note to families when a studied work's subject includes a killing or violence against a person. The Green Table (war, Death and soldiers) and Rome & Jewels (rival crews and a death) carry no content-note line. | In each unit's last column, add "A content note goes to families (APPROACH 'Content notes to families')." |
| frame.md:342 | SOFT | fact risk | "Figurines of dancers from Tang dynasty tombs ... with the whirling dance ... from Sogdiana," and DA:Cn11.1.6a reads "the Tang figurines' whirl." Most Tang dancer figurines show long-sleeved court dancers, not the Sogdian whirl. | Add: "the unit plan picks a figurine whose museum page names it a Sogdian or Central Asian dancer, or sources the whirl from a written source beside it, never from the figurine alone." |
| frame.md:341 | SOFT | fact | Rennie Harris "born 1964": Wikipedia gives 28 January 1964, but BlackPast gives 1963. | Write "born in Philadelphia in the 1960s; the unit plan confirms the year on the company's page," or keep 1964 with that check added. |
| frame.md:344 | SOFT | precision | Shen Wei's Rite of Spring is danced to Fazil Say's four-hand piano version of the score, per the company's page. The painted floor cloth is "gridded and swirled." | Change "Stravinsky's score" to "Stravinsky's score in its four-hand piano version". |
| frame.md:356 | SOFT | minutes | The mid-year check's new material is "taught, unscored, in the last ten minutes of day 32." By the frame's own rule, day 32 is unit 2's respond day, so the respond day loses a quarter of its time. Years 7 and 8 do the same (days 96, 160). | Name the respond day's split (for example respond 21, new material 10, with set-up, warm-up, cool-down and room back), or move the ten minutes into the unit's last rehearsal day. |
| frame.md:36-51, 341, 345, 349 | SOFT | once-a-week fit | On the once-a-week path, units 3, 7 and 11 have 6 sessions. Each holds a drafted, fed-back and revised written product, a notation task, a revised study and three to four written items in at most two 12-minute blocks. This is tight and not shown. | Add one line naming the six sessions in order for these units. |

Counts: 1 FIRM, 9 SOFT.

Checked:
- frames.csv row: 12 units, 192 days, 40 minutes, 2 a week. The frame matches: 18+14+14+14 = 60 a year, plus 4 check and respond days, gives 64; times 3 is 192. scripts/frame.py reports 0 failures for this course (unit days 60, 60, 60). progression.py check arts reports 0 failures.
- Band-year rule: years 6, 7 and 8 each claim exactly their grade's 21 ids (63 in all). Every progression row's standard ids sit in its own year's unit, once each, with none misplaced.
- Prose against the Units table: unit counts, owned-id counts (6, 4, 6, 5), once-a-week sessions (8, 8, 6, 6, matching weeks 1-8, 9-16, 19-24, 25-30, 17-18, 31-32 = 32), and each unit's two kinds of check day.
- Check weeks recomputed: days 33-34 fall in week 17 and 63-64 in week 32. Unit 4 runs days 49-62 (weeks 25-31), so the family showing in weeks 30-31 holds. Seam course days (65-82, 83-96, 99-112, 113-126) are right, and week 17 is clear of the listed core-check weeks in grades 6, 7 and 8.
- Session minutes: the normal day, day 2 (3+5+10+15+4+3 = 40), the showing day (3+5+24+5+3 = 40) and the written day (2+4+28+3 = 37) all fit.
- Cn10: DA:Cn10.1.6a, 7a and 8a each offer an invented dancer's option marked the same. Cn10.1.6b, 7b and 8b use class-list topics with an invented or public option. Cr2 personal studies carry the same option.
- Sensitive ground: diet, body and growth go through an invented dancer. Every unit has a safety read, and its floor, lift, jump and contact rules agree with APPROACH. Sacred works are watched only (Kaha:wi, Weave, fancy shawl, khon).
- National time figure (90 minutes; we are 10 short, 50 on the once-a-week path) matches STANDARD.md 3.4.
- Seams: the 3 to 5 "Handed on" table matches this frame's pick-up table row for row. The 9 to 12 "Picked up" table matches, and its bridge assumes no earlier dance, so there is no ladder gap. Trisha Brown is in 3 to 5 units 3 and 12, as claimed. No dance repeats from K to 2 or 3 to 5 (searched by name).
- Models carried: 25 rows, with the new-model claims (style-menu, dance-criteria-card, performance-etiquette, accent-and-timing, dance-notation) matching the rows' model_out.
- Facts checked at source: the Nova Scotia guide (September 2021; dance on page 43 in its contents), Línea Recta (2016), Weave (2019 premiere), the Shen Wei Rite of Spring page (2003; gridded painted floor in a review), Linyekula (born 1974; the work 2009) and Klunchun (born 1971; the collaboration began in 2004, coproduced 2005).
- Facts checked from settled knowledge, with no web check: Blue Danube 1867, Sankai Juku 1975 under Amagatsu, Childs and Glass and LeWitt 1979, Fancy Free 1944, The Green Table 1932, Stormy Weather 1943, DTH 1969, Deuce Coupe 1973, Labanotation 1928, the DNB 1940, L'Allegro 1988, Moiseyev 1937 (1906 to 2007), capoeira circle on UNESCO's list 2014, tango 2009, Juice 1969, Rosas danst Rosas 1983, Grand Union 1970 to 1976, Ballet royal de la nuit 1653, BLACK GIRL 2015.

For the layer below (not judged): none.

Not checked:
- scope and sequence, days.csv and every layer below (align up)

<!-- read-hashes {"frame:dance-grades-6-to-8": {"docs/courses/dance-grades-6-to-8/frame.md": "eb888015fe784e24"}} -->
