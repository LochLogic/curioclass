STATUS: FAIL
Line: frame dance-grades-3-to-5 (trusted final read, align up)

I read the whole frame (430 lines), its frames.csv row, the 24 da grade 3 to 5 progression rows, the 63 words-file lines, the lens, STANDARD.md and the named APPROACH sections, and the seam tables of the K to 2 and 6 to 8 dance frames. Every count, id placement, check week, minute budget and seam holds. One wrong fact fails the frame: Stomp was created in Brighton but was not first staged there.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/dance-grades-3-to-5/frame.md:332 | FIRM | wrong fact (place) | Unit 9 says Stomp was "first staged in Brighton in 1991". The company's own page (stomp.co.uk/about) says it was "Created in Brighton, UK, in the summer of 1991" and premiered officially at the Edinburgh Fringe Festival. Wikipedia adds a preview at London's Bloomsbury Theatre first. It was made in Brighton, not staged there first. | Replace "first staged in Brighton in 1991 by Luke Cresswell and Steve McNicholas" with "created in Brighton in 1991 by Luke Cresswell and Steve McNicholas and first staged that year, premiering at the Edinburgh Festival Fringe" |
| docs/courses/dance-grades-3-to-5/frame.md:84-85 | SOFT | self-contradiction (dates) | The frame says the band's dances run "from 1922 to today". Unit 4 studies Fuji Musume, first staged about 1826 (line 327). Kabuki began in the 1600s and frevo in the late 1800s. | "from Fuji Musume (about 1826) and older living traditions to today, with dances made from 1922 on" |
| docs/courses/dance-grades-3-to-5/frame.md:160-161 vs 341, 345 | SOFT | self-contradiction (check load) | The Course-level checks bullet caps a group turn at two look-fors a student. The year 3 mid-year check scores four look-fors in one group turn (Pr5.1.3a, Pr5.1.3c, Pr4.1.3b, Pr4.1.3c) and year 5 scores three, with no written part. Line 348 restates the cap only for year-end checks, so the bullet's general wording disagrees with the table. | Scope the cap at line 160 to the year-end checks ("At a year-end check, a group turn is scored on at most two look-fors a student"). Alternatively, cut the year 3 mid-year table to two scored look-fors and dance the rest as practice. |
| docs/courses/dance-grades-3-to-5/frame.md:341 | SOFT | minutes | In one 4-minute group turn (24 minutes for six groups), year 3 mid-year asks for a recalled sequence, a second dancing after a coach comment and a self-check, and an improvisation over a new set count. That is tight for a reset included. | Name the improvisation as the second half of the same turn, or drop "danced again after one coach comment" from the scored turn |
| docs/courses/dance-grades-3-to-5/frame.md:329 | SOFT | dated fact (hedge) | The frame says the gumboot dance was made "in the twentieth century". Many sources date it from the late 1800s, after the 1886 Witwatersrand gold rush. Not wrong enough to fail. | "from the late 1800s into the twentieth century", confirmed against the South African cultural body's page the unit plan links |
| docs/courses/dance-grades-3-to-5/frame.md:37-47 | SOFT | once-a-week clarity | The once-a-week path keeps "the showing (the check)" for each unit, singular. Units 1 to 3, 5 to 7 and 9 to 11 have two check days on the full path. The frame does not say whether the once-a-week path merges them into one session or keeps two. Session counts allow either. | Add "units with two check days keep both as one or two sessions as the scope and sequence marks" |

Counts: 1 FIRM, 5 SOFT.

Checked:
- frames.csv row: 12 units, 192 days, 40 minutes, 2 a week. Units table: 16+16+16+12, 16+16+16+12, 17+17+14+12 = 180, plus 12 check and respond days = 192. frame.py check: 0 failures for this course. progression.py check arts: 0 failures.
- Ids: year 3, 4 and 5 each claim exactly their grade's 21 ids (6, 5, 6, 4 a year). Each unit's ids match its two progression rows. Nothing is missing, doubled or placed in the wrong year (STANDARD.md 3.1, 3.2: dance 63). Each unit's evidence line names every owned id. Id actions were compared with the words-file lines.
- Check weeks recomputed from session counts. Mid-year days 33-34 fall in week 17 (years 3 and 4); days 35-36 fall in week 18 (year 5). Year-end days 51-52 fall in week 26. Band days line up: year 4 starts on day 65, year 5 on day 129. Unit check days (30/31, 48/49, 78, 94/95, 112/113, 143/144, 160/161, 176/177) match the third-last and second-last rule. None falls in a core check week listed in the frame.
- Once-a-week path: 8+8+7+5 and 9+8+6+5, plus 4, is 32 a year. Each unit has at least the four kept sessions. Check and respond weeks agree with the full path.
- Minutes: a day-2 session comes to 40, a showing day to 40, a written day to 37, a year-end check to 38 and a mid-year check to 40.
- Cn10 (own life): Cn10.1.3a, Cn10.1.4a and Re7.1.5b's own-culture choice each offer an invented or public option, marked the same, in the units and in the year 3 year-end check. Cn10.1.3b, 4b, 5a and 5b do not ask for the student's own life.
- Sensitive ground: food ids are taught through an invented dancer, and health's steps are named for each section. Safety: no lifts, no inversions, a floor rule, a stop cue, and controls for each unit.
- National time figure (90 minutes; 10 short, 50 on the once-a-week path) matches STANDARD.md 3.4. Supply costs add up to 40, 30 and 25, under the $50 ceiling.
- Seams: the K to 2 grade 2 units and band days (9: 129-146, 10: 147-160, 11: 163-176, 12: 179-192) match the K to 2 Units table and its hand-on table. The 6 to 8 receiving units (technique and elements in 1, ideas and form in 2, revise and respond in 3, stage and connect in 4) match the 6 to 8 Units table and its pick-up table. No ladder gap.
- Facts checked on the web: Stomp's origin (stomp.co.uk/about; Wikipedia), Fuji Musume first staged in 1826 with on-stage costume changes and nagauta shamisen (Wikipedia), and Dancing Earth's 2004 start (Dancers' Group article). Checked from settled knowledge and consistent: Acogny, Pilobolus, Dunham, Taylor, Trisha Brown, Riverdance, Schlemmer, UNESCO years for kabuki, legong and frevo, Lerman, locking and popping, Cunningham, Balanchine, Tallchief and Chagall, Urban Bush Women, Humphrey, Cloud Gate, Primus, Lindy hop and Manning, Pite, and Les Ballets Africains.

For the layer below (not judged): none.

Not checked:
- scope and sequence, days.csv and every layer below (align up)
- the museum and company pages the unit plans will link (none are named by URL in the frame), and the Nova Scotia guide's page 43

<!-- read-hashes {"frame:dance-grades-3-to-5": {"docs/courses/dance-grades-3-to-5/frame.md": "256ce4c158a9ece5"}} -->
