STATUS: FAIL
Line: frame media-arts-grades-6-to-8 (trusted final read, align up)

Read the whole frame (381 lines), its frames.csv row, the 24 ma grade 6 to 8 progression rows, the arts lens, STANDARD.md (3.1, 3.2 table, 3.4) and the APPROACH sections named in the brief, with the neighbor frames' seam tables. Structure, ids, days, minutes, checks and seams all hold. One work is described wrongly (Ray's Two), so the frame fails on that single FIRM fact.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/media-arts-grades-6-to-8/frame.md:299 | FIRM | wrong fact (work) | Ray's Two is described as "a wordless short film of two boys at two windows". Only the rich boy is at a window. The poor boy plays outside, by his hut in the slum that the rich boy's window overlooks (Wikipedia "Two (1964 film)"; satyajitray.org/two: "The rich boy's window overlooks the slum"). | Replace "a wordless short film of two boys at two windows, told in picture and sound only" with "a wordless short film of a rich boy at his window and a poor boy playing outside in the slum below, told in picture and sound only" |
| docs/courses/media-arts-grades-6-to-8/frame.md:293 | SOFT | loose fact | Raja Harishchandra is called "India's first feature film, entertainment drawn from an epic story", and line 200 calls it "a Hindu epic story". The film comes from the legend of King Harishchandra, a Puranic legend rather than one of the epics. Its "first" status is also debated (Shree Pundalik, 1912), although the Government of India recognizes it. | Change the line 293 wording to "often counted as India's first full-length feature film, drawn from the Hindu legend of King Harishchandra". At line 200 and in the unit 1 notes, change "a Hindu epic story" to "a Hindu legend" |
| docs/courses/media-arts-grades-6-to-8/frame.md:295 | SOFT | incomplete fact | Man with a Movie Camera was filmed in Kyiv, Kharkiv, Moscow and Odesa. The frame names only the three Ukrainian cities and then says "now Ukraine". | Change it to "made in Kyiv, Kharkiv, Odesa and Moscow, then the Soviet Union, by the Ukrainian studio VUFKU" (or drop "now Ukraine") |
| docs/courses/media-arts-grades-6-to-8/frame.md:149 | SOFT | imprecise | The leave-out line says Bey's project is "a memorial to children killed in a church bombing". Line 296 says correctly that it remembers four girls killed in the bombing and two boys killed elsewhere in Birmingham that day. | Change it to "a memorial to six Black children killed in Birmingham on 15 September 1963, four of them in a church bombing" |
| docs/courses/media-arts-grades-6-to-8/frame.md:296 | SOFT | APPROACH "Content notes to families" | Unit 4 studies a work whose subject is children who were killed. APPROACH requires a content note to families for a killing, even when it is only described, but the unit's notes and the Leave-out bullet name no content note. | Add to unit 4's last column: "A content note goes to families before the unit (APPROACH 'Sensitive ground': a killing, described)." |
| docs/courses/media-arts-grades-6-to-8/frame.md:298 | SOFT | APPROACH "Content notes to families" | La Jetee ends with the man being shot dead, and the unit tells that ending. The unit's notes name no content note. | Add: "a content note to families names the ending (a killing, described)", or have the unit plan pick excerpts and leave the ending untold |

Counts: 1 FIRM, 5 SOFT.

Checked:
- frames.csv row: 12 units, 192 days, 40 minutes, 2 a week. The frame agrees: units of 14, 18, 14 and 14 make 60 a year, and 60 plus 4 check and respond days make 64 a year, 192 in all. Each year's unit days in frame.py are 60, 60 and 60.
- Every one of the 24 progression rows is placed once, in the right unit and year. All 54 ids (18 a year: 4 + 5 + 4 + 5) are placed once, in their own grade's year (STANDARD.md 3.1). The count matches the 3.2 table (54), and every id has an id-by-id evidence item.
- Each year touches all four processes, and each unit touches at least two.
- Check weeks recomputed. Units 1 and 2 are 32 days, so the mid-year check falls on course day 33 = school day 83 (2.5 x 33 rounded up), which is week 17, and the respond day 34 = school day 85. The year-end days 63 and 64 = school days 158 and 160, which is week 32. Years 7 and 8 (days 97 and 98, 127 and 128, 161 and 162, 191 and 192) match. The days in the check table for "carried" items (30 and 31, 46 and 47, 94 and 95, 110 and 111, 158 and 159, 174 and 175) fall inside their units.
- Once-a-week path: 7 + 9 + 6 + 6 + 2 + 2 = 32 sessions. The check falls in week 17 (after 16 unit sessions) and in week 31 (after 28 sessions plus 2). Each unit keeps STANDARD 3.4's minimum order. The six sessions of the screening units hold a separate making-and-critique session, revision session, check and respond session.
- Minutes:
  - Written check day: 3 + 5 + 25 + 5 = 38 of 40.
  - Screening day: 5 + 25 + 5 = 35, with 15 one-minute pair pieces in 25 minutes. The self-check moves to the second check day, which is 38 minutes.
  - Production look-fors: 10 students x 1.5 minutes = 15 minutes a session, which covers 30 students over 3 sessions.
- Cn10 (own life): unit 4 (a public or class-chosen event beside a family one), unit 8 (a public, science or class topic beside the student's own) and unit 12 (a school, town or public event beside a family one) are each marked the same. The Cn11 identity tasks (units 1 and 9) carry the same option.
- Seams: the grade 5 units and days of the 3 to 5 frame (units 9 to 12, days 129 to 190) match that frame's Units table. Every hand-on that the 9 to 12 frame's "Picked up from Media Arts, grades 6 to 8" table expects (ideas, make, craft, present, read, judge) is taught here, so there is no ladder gap. The Lumiere revisit matches Baby's Meal in K to 2 unit 5 (grade 1). The cross-frame links (Gold Rush in theater 3 to 5; Ray's Ganashatru in theater 9 to 12; Hine in visual arts and music 3 to 5) exist. No work repeats an earlier media arts band.
- Works checked against sources or verified as well known:
  - Qaggiq (1989, a depiction of 1930s Igloolik life, per Vtape)
  - Two (1964, wordless; the setting is wrong, see FIRM)
  - Raja Harishchandra (1913, two surviving reels, a legend)
  - Bey's Birmingham Project (2012)
  - The other works and dates (Lumiere 1895, Starevich 1913, Lye 1935, Vertov 1929, Ozu 1953, Guy-Blache 1912, Sembene 1963, Marker 1962, Hopinka 2015, Chaplin 1921, Edgerton 1957, Smith 1910, Parks 1942, Earthrise 1968, Diamond 2009, Schaeffer 1948, Kahiu 2009, Havoc in Heaven 1961 and 1964, Moore 2014, Vyarawalla 1913 to 2012)
- Safety rules cover filming consent, flash (WCAG 2.3.1), screen breaks, volume, lamps, cords and blades, and every unit has hazards and controls.
- `scripts/frame.py check`: frame media-arts-grades-6-to-8, 0 failures (notes: unit days by year 6 60, 7 60, 8 60; 12 units, 192 days). `scripts/progression.py check arts`: 498 rows, 0 failures; no line names this course.

For the layer below (not judged): none.

Not checked:
- scope and sequence, days.csv and every layer below (align up)
- docs/reviews/ (blind) and git history
- the CALENDAR.md core-check claims for school days 83 and 84 and for week 31

<!-- read-hashes {"frame:media-arts-grades-6-to-8": {"docs/courses/media-arts-grades-6-to-8/frame.md": "14b458dd42ed28af"}} -->
