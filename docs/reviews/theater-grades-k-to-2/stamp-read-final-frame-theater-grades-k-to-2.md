STATUS: FAIL
Line: frame theater-grades-k-to-2 (trusted final read, align up)

Read the whole frame, its frames.csv row, the 21 theater K to 2 progression rows, the arts lens, STANDARD.md and the named APPROACH sections, the grade 3 to 5 frame's retrieval lines, and both checker scripts; the structure, ids, days, check weeks and Cn10 options all hold, but one named source is wrong: the book given for the mouse-deer tale does not contain it.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/theater-grades-k-to-2/frame.md:259 | FIRM | wrong attribution (work and source) | Unit 4 names W. W. Skeat's Fables and Folk-Tales from an Eastern Forest (1901) as a public domain telling of "How the Mouse-Deer Crossed the River" (Kancil counting the crocodiles). Checked at source (the book's contents page and its mouse-deer and crocodile tales, III "The Mouse-deer's shipwreck", IX "The Tiger's mistake", XIII "Wit wins the day"): the book has no crocodile-counting tale. Its mouse-deer tales are the shipwreck with a shark, the two bulls, and others. A unit plan following the example would cite a source that lacks the tale. | Strike "such as W. W. Skeat's Fables and Folk-Tales from an Eastern Forest, 1901" and leave "from a public domain English telling the unit plan records, checked at source to hold the crocodile-counting tale". Or name a public domain telling only after it is opened and confirmed to hold the tale. |
| docs/courses/theater-grades-k-to-2/frame.md:262 | SOFT | evidence timing versus the row | TH:Cr1.1.1b: the frame keeps the group prop-sketch "begun on the planning day and labeled on the making day, before the props are finished". Row th-g1-design says "made on the last making day". Same artifact, different day. The frame's version is the sounder one, since a plan drawn after making is not a plan. | Lead: change the th-g1-design note to the frame's wording, or the frame to the row's. Recommended: change the row. |
| docs/courses/theater-grades-k-to-2/frame.md:266 | SOFT | evidence timing versus the row | TH:Cr1.1.2b: the frame says the set plan is "drawn on the planning day and labeled on the first making day, before the set is built". Row th-g2-design says "made on the last making day". | Same fix as above, for row th-g2-design. |
| docs/courses/theater-grades-k-to-2/frame.md:157 | SOFT | wording | "each unit teaches its six words in depth", but the units list 6 to 10 words (unit 1 lists nine, unit 6 ten). | Change to "each unit teaches its listed words in depth" (or "six of its words"). |
| docs/courses/theater-grades-k-to-2/frame.md:106 | SOFT | minutes, tight | On the teacher's-table day, 4 minutes a group of five holds two talk items a child (about 24 seconds an item). Unit 11 adds a table item (three uses of a box). The 6 to 9 spare minutes cover it, but only just. | In the Scored evidence bullet, say that unit 11's table item uses the spare minutes, or allow 5 minutes a group in unit 11 (30 + 3 + 4 = 37). |

Counts: 1 FIRM, 4 SOFT.

Checked:
- frames.csv row: 12 units, 192 days, 40 minutes, 2 a week. Unit days: K 18+18+14+10, year 1 16+22+12+10, year 2 16+16+18+10, so 60 a year plus 4 check and respond days, 64 a year. frame.py reports 0 failures for this course; progression.py check arts reports 0 failures.
- Id placement: K 5+4+4+4 = 17, year 1 6+8+6+4 = 24, year 2 7+7+6+4 = 24. That is 65, matching STANDARD.md 3.2. Each of the 21 rows is placed once, in its own grade's year. Every evidence line names every owned id once, and it matches each row's "Assessed by" item.
- Showing, table and respond days for all 12 units, and the band day ranges in the Seams and Cross-subject tables, all recomputed. Check weeks (ceil(day/2)): year K days 37 and 38 fall in week 19, years 1 and 2 days 39/40 and 33/34 fall in weeks 20 and 17, and days 53 and 54 fall in week 27 in every year. All are off the stated core weeks.
- Once-a-week path: K 8+8+7+5, year 1 7+9+7+5, year 2 8+8+7+5. That is 28 unit sessions plus 4 check and respond sessions, 32 a year. Each unit has at least 5 sessions, in the frame's own order. The check sessions recompute to weeks 17 and 26.
- Minutes: a showing day comes to 39, a teacher's-table day to 31 (34 in units 6 and 10), a course-level check day to 36. Every evidence line holds at most two talk items. Supplies come to $40, $30 and $35 against the $40 ceiling.
- Cn10: units 3, 7 and 11 each offer a story friend or an invented child, marked the same. The self-comparison in unit 6 (Re8.1.1c) carries the same option.
- Every year covers all four processes, and every unit touches at least two. The range claim holds across the band's works.
- Ladder: every grade 3 retrieval (a what-if detail and a made-up line, the agreements, one character two ways, an audience card on a performer's choice, a prop-sketch of a place, the two-ties card, the because-arrow story map, a character's problem) is taught here. The seven models hand on as the grade 3 rows' model_in.
- Facts checked: Asbjornsen and Moe (1840s); Dasent (1859); Rattray (1930, Sky-god tale); Afanasyev (1850s to 1860s); Townsend (1867); Ryder's Panchatantra (1925); Rizal's Monkey and Turtle (London, 1889); Mooney (1900, terrapin and rabbit); Marceau (1923 to 2007) and The Mask Maker; UNESCO inscriptions (Chinese shadow puppetry 2011, bunraku 2008, Peking opera 2010, Karagoz 2009); Paper Bag Players (1958); Basil Twist (b. 1969, Symphonie Fantastique 1998); Handspring's horse; mamulengo; kamishibai. The Skeat attribution was opened at source (elfinspell.com transcription of the 1901 book) and fails.
- Safety rules match APPROACH "Safe use" for theater (no weapons, no contact fights, props checked, falls not rehearsed). There is no once-a-week making day sharing a session against the frame's rule.

For the layer below (not judged): none.

Not checked:
- scope and sequence, days.csv and every layer below (align up)

<!-- read-hashes {"frame:theater-grades-k-to-2": {"docs/courses/theater-grades-k-to-2/frame.md": "4ef76f8282f9e198"}} -->
