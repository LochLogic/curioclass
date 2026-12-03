STATUS: FAIL
Line: frame media-arts-grades-k-to-2 (trusted final read, align up)

Read the whole frame (352 lines), its frames.csv row, the 24 ma K, 1 and 2 rows of data/progressions/arts.csv, the lens, STANDARD.md and the named APPROACH sections, and both checkers. The frame is fully placed and its arithmetic holds, but it fails on two FIRM faults: one wrong fact about a studied work, and one own-life (Cn10) task with no invented or public option.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/media-arts-grades-k-to-2/frame.md:269 | FIRM | wrong fact (work) | Wendy Red Star, Four Seasons (2006) is described as "four staged photographs of the artist in Apsáalooke dress before plainly painted backdrops". The backdrops are not painted. They are commercially produced 1970s panoramic landscape photomurals, set with artificial props: inflatable animals, plastic or silk flowers, Astroturf, a plaster bison skull and fake deer. Those props carry the work's point, which pokes fun at the natural-history-museum diorama (Met 653768; Hood Museum 2014.50.4). | Replace "before plainly painted backdrops" with "before 1970s photomural landscape backdrops set with artificial props (inflatable animals, plastic flowers, artificial turf), like a museum diorama". |
| docs/courses/media-arts-grades-k-to-2/frame.md:272 | FIRM | Cn10 without an option | Unit 12, MA:Cn10.1.2a: the source card's evidence is "met when the 'I read' box, one of the other two boxes and the example are filled". This forces the child to fill "I know" or "I like" about themselves. Neither box has an invented or story-character option marked the same. The "child's own invented story" covers the tale, not these boxes. This breaks the frame's own claim at line 190-191 (unit 12 is listed) and APPROACH "Ties to the student's own life". | After "(three picture boxes, I know, I like, I read, and an example line)" add "; the I know and I like boxes may be filled for a story character or an invented maker instead, marked the same". Add the same option in the MA:Cn10.1.2a learning sentence. |
| docs/courses/media-arts-grades-k-to-2/frame.md:261 | SOFT | date | Seydou Keïta's studio is dated "about 1949 to 1962". Keïta opened it in 1948 and made studio portraits there until 1962. | "about 1948 to 1962". |
| docs/courses/media-arts-grades-k-to-2/frame.md:268 | SOFT | Cn10 option placement | Unit 8, MA:Cn10.1.1b ("share a meaningful media experience.") names its class-shared option only in the evidence line, not in the learning sentence. | Add "with a class-shared option, marked the same" to the learning sentence. |
| docs/courses/media-arts-grades-k-to-2/frame.md:264, 272 | SOFT | Cn10 option kind | MA:Cn10.1.Kb and MA:Cn10.1.2b offer only a class-shared memory as the alternative. APPROACH names "an invented person, a story character or a public figure". A class-shared moment does protect privacy, but it is not one of the named kinds. | Add "or a story character's" beside the class-shared option in both. |

Counts: 2 FIRM, 3 SOFT.

Checked:
- frames.csv row: 12 units, 192 days, 40 minutes, 2 a week. The frame gives 4 units a year (18 + 22 + 10 + 10 = 60) plus 2 check and 2 respond days = 64, and 3 x 64 = 192. frame.py reports "12 units, 192 days, 0 failures", and progression.py check arts reports 0 failures. No line names this course as failing.
- All 54 ids (18 per year) are each placed once, in the right year, and match the 24 progression rows (K units 1 to 4, grade 1 units 5 to 8, grade 2 units 9 to 12). Each unit pairs its rows' threads and ids. STANDARD.md 3.2 gives 18 + 18 + 18 = 54.
- Check weeks recomputed. Units 1 and 2 are days 1 to 40, so the mid-year check falls on days 41 and 42 (week 21). Unit 3 is days 43 to 52, unit 4 is days 53 to 62 (weeks 27 to 31), and the year-end check falls on days 63 and 64 (week 32). Year 1 starts on day 65 and year 2 on day 129. All in-unit day references (38/39, 51, 103, 115, 167, 179) fall on each unit's next-to-last day.
- Once-a-week path: 8 + 9 + 5 + 6 + 4 = 32 sessions. The week map runs 1-8, 9-17, 18-20, 21, 22, 23-24, 25-30, 31 and 32 with no gap or overlap. The rotating look-fors give 15 children x 1.5 minutes = 22.5 minutes, inside the 30 making minutes.
- Session arithmetic: a talk check day is 5 + 5 + 21 + 4 + 5 slack = 40. A screening day is 5 + 24 + 5 + 4 = 38. A course check day is 5 + 21 + 4 = 30, with the 10-minute table task overlapping the groups.
- Course checks sample earlier units, never the unit just before them. Tool-use ids are checked by a fresh paper task, as the frame's own rule allows.
- Cn10 rows: unit 4 Ka (story character), unit 8 1a (invented, story or class-shared) and 1b (class-shared in the evidence), and unit 12 2b (class-shared) are covered. Unit 12 2a is not (FIRM above).
- Works checked by web or as stable fact: Muybridge 1878; Westerkamp, Kits Beach Soundwalk 1989 (born 1946, Germany); Reiniger 1926 (public domain in the US from 2022); McLaren and Lambart, Begone Dull Care 1949; Pas de deux 1968; Ruttmann, Lichtspiel Opus 1 1921; Atkins 1843 to 1853; Poolaw 1906 to 1984 and the NMAI 2014 exhibition; Lumière, Repas de bébé 1895; Cohl, Fantasmagorie 1908; Linnett's kineograph 1868; Ojeikere from 1968; the Bechers' dates; Morales (Viva Frida 2014, born 1968, Xalapa); Tonatiuh (Dear Primo 2010, born 1984); WPA posters 1936 to 1943 at LOC; Rao, Printed Rainbow 2006; Reynaud, Pauvre Pierrot 1892; Paik 1932 to 2006 and Electronic Superhighway 1995 (SAAM); Villareal, The Bay Lights 2013; McCay, Gertie 1914; Naya patua scrolls. Keïta and Red Star were checked at source (Wikipedia; Met; Hood).
- Safety controls match APPROACH media arts rules: family yes before filming, no flashing (Paik and Villareal shown by still photographs only), screen breaks, blunt scissors, adult-cut card, and no partner contact on the movement day.
- Seams: the grade 3 to 5 frame's four first units retrieve ma-g2-read/society, ideas/craft, make/judge and present/sources, all taught here. Its techniques build on far/middle/close framing, the flip book, stop-motion and sound on cue, all taught here. No ladder gap. There is no earlier frame.

For the layer below (not judged): none noticed.

Not checked:
- scope and sequence, days.csv and every layer below (align up)

<!-- read-hashes {"frame:media-arts-grades-k-to-2": {"docs/courses/media-arts-grades-k-to-2/frame.md": "eb9db1998cda7bb8"}} -->
