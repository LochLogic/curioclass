STATUS: PASS
Line: frame dance-grades-k-to-2 (trusted final read, align up)

Read docs/courses/dance-grades-k-to-2/frame.md in full against its frames.csv row, the 24 da K, 1 and 2 rows of data/progressions/arts.csv, the 63 words-file lines, the arts lens, STANDARD.md and the named APPROACH sections, plus the dance 3 to 5 frame's seams and Units table. No hard fault found: ids, totals, sessions, check weeks, Cn10 options, minutes and the dated facts checked all hold; four small wording fixes remain.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/dance-grades-k-to-2/frame.md:120 | SOFT | self-consistency (wording) | "Units 1 to 9 and 11 have two check days; unit 10 has one showing day and a kept card" leaves out unit 12, whose row (line 292) has two check days (day A at the teacher's spot, day B the family showing). | Write "Units 1 to 9, 11 and 12 have two check days; unit 10 has one showing day and a kept card." |
| docs/courses/dance-grades-k-to-2/frame.md:301 | SOFT | self-consistency (course check) | The year 1 year-end check takes DA:Re7.1.1a (unit 7, the unit just ended) live as a new task. Lines 307 to 309 say the ids of the unit just ended are reused from its record and the live sample comes from the units before it. The id is not placed twice, so this does not fail. | Either drop the DA:Re7.1.1a show item from line 301 and reuse it from unit 7's record (day 111), or add to line 309: "except year 1's year-end, which also takes DA:Re7.1.1a as a new retention task on unit 5's work card." |
| docs/courses/dance-grades-k-to-2/frame.md:310 | SOFT | self-consistency (wording) | "the unit record days named are the unit's last two days before its respond day" does not fit unit 10, which has one showing day (159) and a kept card (line 302 names only day 159). | Add "(unit 10: its one showing day, day 159)". |
| docs/courses/dance-grades-k-to-2/frame.md:58 | SOFT | process residue | "(the second read's additions of 2026-11-26 are in units 1, 5 and 9)" is review history in the frame body. "Its line near 287" at line 362 is a stale line pointer into another file. | Delete the parenthesis at line 58. At line 362, name the physical education frame's section instead of "near 287". |

Counts: 0 FIRM, 4 SOFT.

Checked:
- frames.csv row: 12 units, 192 days, 40 minutes, 2 a week. Frame: 20+14+14+12 = 60 (year K) and 18+14+14+14 = 60 (years 1 and 2), plus 4 check and respond days a year = 64 x 3 = 192. `frame.py check` reports 0 failures for this course (unit days K 60, 1 60, 2 60). `progression.py check arts` reports 0 failures.
- Every one of the 63 ids (21 a year, STANDARD.md 3.2) is placed once, in its own grade's year, each unit's owned ids matching the paired rows exactly: units 1/5/9 Pr4+Pr5 (6), 2/6/10 Cr1+Cr2 (4), 3/7/11 Cr3+Re7/8/9 (6), 4/8/12 Pr6+Cn10+Cn11 (5). Each id's action matches its words-file line, and each has an id-by-id evidence item.
- Band days: K 1-20, 21-34, checks 35/36, 37-50, checks 51/52, 53-64. Year 1 65-82, 83-96, 97/98, 99-112, 113/114, 115-128. Year 2 129-146, 147-160, 161/162, 163-176, 177/178, 179-192. These agree with the Seams, Cross-subject and course-check tables. The record days (32/33, 48/49, 95, 110, 159, 174/175) all fall inside their units.
- Check weeks recomputed: K days 35 and 51 fall in weeks 18 and 26; years 1 and 2 days 33 and 49 fall in weeks 17 and 25. All are off the core weeks listed (K 14-17, 29-32; grade 1 14-16, 19, 29-32; grade 2 14-16, 18-20, 28, 29, 31, 32).
- Once-a-week path: K 10+7+6+5+4 = 32 and years 1/2 9+7+6+6+4 = 32. The check sessions (K sessions 18/26, years 1/2 17/25) agree with the stated weeks. Unit 4's five merged sessions keep the critique, the rehearsal of the change and the respond day, as the frame's own rule requires.
- Minutes: day 2 is 3+5+10+15+4+3 = 40. A showing day is 3+5+24+5+3 = 40. A watching day is 3+3+24+3 = 33. No check day has more than two talk items for a child.
- Cn10: own-life tasks are DA:Cn10.1.Ka (unit 4), DA:Cn10.1.1a (unit 8) and DA:Cn10.1.2a (unit 12). Each offers an invented or public option marked the same, in the action and in the evidence item. DA:Cn10.1.Kb, 1b and 2b are about a painting, a story and set questions, not the child's life.
- Safety: the floor rule, no inverted moves (breaking), tinikling between tape lines only, tap stamped softly in bare feet, ribbons limited to arm span, stretch cloth not used, partner contact only by agreement. Sensitive ground: the hoop dance is watched only, devotional Bharatanatyam is avoided, Revelations and Lamentation are handled without personal questions.
- Facts checked: Annabelle Serpentine Dance (Edison, 1895); Carmencita (Edison, 1894); Nikolais's Noumenon (1953) and his death in 1993; Yang Liping's Spirit of the Peacock (1986) and her birth year 1958; Saint-Saens (1886); Savion Glover (born 1973); Buchaechum, created by Kim Baek-bong in 1954 (checked by web search, Wikipedia); Singin' in the Rain (1952); Matisse's Dance (I) (1909, MoMA); Ballet Folklorico de Mexico (Amalia Hernandez, 1952); Revelations (1960) and Ailey's death in 1989; Chotto Desh (2015) and Akram Khan (born 1974); Kpanlogo (Ga, Accra, early 1960s); Peter Rabbit (1902); Ivanov's Swan Lake (1895, Tchaikovsky's 1876 score); tinikling in three-beat time; Lamentation (1930) and Graham's death in 1991; Ito's Pizzicati (1916, Delibes, checked by web search, BU Learning to Kneel clip page) and Ito's death in 1961; breaking at the 2024 Olympics; flamenco on UNESCO's list (2010); the Heard Museum hoop contest (since 1991); the NDEO K to 2 figure of 60 minutes (90 at quality), matching STANDARD.md 3.4. The Nova Scotia guide URL exists.
- Ladder: all eight grade 2 rows hand on to the 3 to 5 frame's units 1 to 4. Its retrieval lines and Models carried name exactly the K to 2 rows, units and models this frame teaches, so there is no gap. There is no frame before this one.
- Lens: all four processes run every year; technique gets harder K to 1 to 2; works come from many times and places, with living makers each year; each unit has a protocol critique and a revision; no child dances alone.

For the layer below (not judged): none.

Not checked:
- scope and sequence, days.csv and every layer below (align up)
- the Nova Scotia guide's printed page 43 and the museum pages (the frame gives no museum URL for any named object)

<!-- read-hashes {"frame:dance-grades-k-to-2": {"docs/courses/dance-grades-k-to-2/frame.md": "92b9bc4fdacfc993"}} -->
