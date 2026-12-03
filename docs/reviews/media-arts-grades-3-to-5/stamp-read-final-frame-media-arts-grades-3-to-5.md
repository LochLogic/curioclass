STATUS: FAIL
Line: frame media-arts-grades-3-to-5 (trusted final read, align up)

I read the whole frame (388 lines), its row in frames.csv, the 24 ma grade 3 to 5 progression rows, the arts lens, STANDARD.md and the named APPROACH sections, and the Units and seam tables of the neighbor frames (K to 2 and 6 to 8). Ids, totals, check weeks and minutes all hold, but one dated fact about a maker is wrong: Gabriel Osorio was born in 1984, not 1979. That one FIRM fault fails the read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/media-arts-grades-3-to-5/frame.md:294 | FIRM | wrong fact (maker's date) | "Osorio born 1979" is wrong. Two independent sources give 1984: elcinema's biography says born 25 February 1984, and in a 2016 interview (mirrormedia.mg, 2016-12-12) Osorio says "I was born in 1984" and is called a 32-year-old director. | Replace "Osorio born 1979" with "Osorio born 1984". |
| docs/courses/media-arts-grades-3-to-5/frame.md:295 and :382 | SOFT | safety and content note risk on a pick | La Mort du Gandji: one scholarly account (Animation Studies blog, "Frogs as counterclaim") says a praying mantis kills the monster by crushing its head with a boulder, shown in scratched-on-film animation with flickering black and white frames. That would clash with the frame's no-flashing rule (WCAG 2.3.1) and could trigger APPROACH "Content notes to families" (a killing). Sources also disagree on the year (1965 or 1966) and the plot (IFFR gives a satire set at King Toad's court). | In For the lead item 5, add: the unit plan confirms the film has no flashing sequence under WCAG 2.3.1 and checks whether the killing scene needs a content note; if it fails either, swap the work and keep the ids. Write the date as "1965 or 1966; the unit plan confirms". |
| docs/courses/media-arts-grades-3-to-5/frame.md:294 | SOFT | imprecise place | "the first scroll ... kept at the Tokyo and Kyoto National Museums": a single scroll is kept at one museum. Wikipedia puts the first two scrolls at Tokyo and the last two at Kyoto, and Japanese museum captions credit only Kōzan-ji. | Write "the four scrolls deposited between the Tokyo and Kyoto National Museums; the unit plan names, from the museum's page, which holds the first scroll". |
| docs/courses/media-arts-grades-3-to-5/frame.md:294 | SOFT | scene description | No source I found lists a race scene in the first scroll. It shows bathing, archery, a chase after a monkey thief, wrestling, and a funeral rite with a frog Buddha. | Change "animals racing and wrestling" to "animals chasing, shooting arrows and wrestling", and "the racing and wrestling scenes" to "the chase, archery and wrestling scenes". |
| docs/courses/media-arts-grades-3-to-5/frame.md:301 | SOFT | Cn10 option explicitness | In unit 8, the invented or public option is stated for the cultural knowledge but not for the "interest" in MA:Cn10.1.4a. Only the general line 206 covers the interest. | In the unit 8 MA:Cn10.1.4a cell, write "look into an interest (the student's own, or a public or invented one, marked the same)". |
| docs/courses/media-arts-grades-3-to-5/frame.md:295 | SOFT | fact hedge | "twelve drawings" is stated as fact for a strip the unit plan has not picked yet, and many surviving strips carry 13 drawings. | Write "a strip of a dozen or so drawings". |
| docs/courses/media-arts-grades-3-to-5/frame.md:312 and :314 | SOFT | internal clarity | Units 3 and 7 have their check days at days 47 and 48 and days 109 and 110, which leaves two days after them (49 and 50, 111 and 112) where the frame names only one respond day. Unit 11's check days (174 and 175) fall just before its last day. | Name what the last day of units 3 and 7 holds (for example, the class viewing after respond), or move the check days to 48 and 49 and 110 and 111. |

Counts: 1 FIRM, 6 SOFT.

Checked:
- frames.csv row: 12 units, 192 days, 40 minutes, 2 a week, 96 weeks. The unit days add to 14+18+16+12, 14+18+14+14 and 16+18+12+14, which is 60 a year and 180 in all, plus 12 check and respond days, for 192. The table matches the prose (14/14/16, 18, 16/14/12, 12/14/14). frame.py check shows 0 failures for this course, and progression.py check arts shows 0 failures.
- All 24 progression rows are placed once each, in the right year (grade 3 rows in units 1 to 4, grade 4 rows in units 5 to 8, grade 5 rows in units 9 to 12). Each unit's owned ids equal its rows' ids exactly: 54 distinct ids, 18 a year, none placed twice, matching STANDARD.md 3.2.
- Each id's action, as worded in the unit cells, matches the words-file lines 269 to 469.
- Check weeks: course days 33 and 34 fall in week 17, 35 and 36 in week 18, and 63 and 64 in week 32. The screening weeks (26 to 31 in year 3; 25 to 31 in years 4 and 5) and unit 3's weeks 18 to 25 all hold. The once-a-week sessions add to 7+9+6+6 (year 3), 7+9+6+6 (year 4) and 8+9+5+6 (year 5), each plus 4, for 32 a year. The mid-year checks fall in weeks 17 and 17 and 18 with respond in 18 and 18 and 19, and the screening in weeks 25 to 30. These agree with For the lead item 2.
- Minutes: the talk-and-written unit check day is 4+10+18+3 = 35 planned, plus 5 of slack. The screening check day is 5+24+5+4 = 38. The course-level check day is 4+10+8+5+3, plus about 10 of slack, for 40, with the 18 minutes of talk running alongside. Rotating look-fors take 10 students x 1.5 minutes = 15 minutes a day over three days. Every part fits in 40 minutes.
- Cn10 tasks in units 4, 8 and 12 each carry an invented, public or class-shared option marked the same (unit 8's interest is covered only by line 206; see the SOFT row).
- Seams: the K to 2 "Handed on" table and K to 2 unit days (unit 9 days 129 to 146, unit 10 days 147 to 168, unit 11 days 171 to 180, unit 12 days 181 to 190) match. The 6 to 8 "Picked up" table names the same eight pairs in units 1 to 4. Every hand-on is taught here, so there is no ladder gap.
- Works checked by web search:
  - Bear Story (2014, Chile; the bear is taken to a circus, escapes and reunites with his family in the diorama tale): correct. Osorio's birth year is wrong (the FIRM row).
  - El hotel eléctrico: France, Pathé, 1908 (Wikipedia; BnF record): correct.
  - Sigwan (2005, Obomsawin; a girl counseled by forest animals): correct.
  - Chōjū-giga first scroll, mid twelfth century, Kōzan-ji: correct, apart from the SOFT rows.
  - Alassane (1942 to 2015): correct.
- Works checked from my own knowledge, no fault seen: Marey, Zaramella, Méliès, Muluneh, Ōfuji, Plateau, Iturbide, Adams, Skawennati, Painlevé, Te Wei, PES, Keaton, Kiarostami, Posada and Dianshizhai. None of these has a museum link to open.
- Safety rules (no flashing, adult blades, no glass, food or sharp objects, screen breaks, family yes for recording) agree with APPROACH "Tools, supplies and safe use". Supply costs add to $45, $50 and $50, within the $50 ceiling.

For the layer below (not judged): the two days after the check days in units 3 and 7 (see the SOFT row) are something the scope and sequence should name. Nothing else.

Not checked:
- scope and sequence, days.csv and every layer below (align up)
- docs/reviews/ (blind)

<!-- read-hashes {"frame:media-arts-grades-3-to-5": {"docs/courses/media-arts-grades-3-to-5/frame.md": "edfd5a76731aacfa"}} -->
