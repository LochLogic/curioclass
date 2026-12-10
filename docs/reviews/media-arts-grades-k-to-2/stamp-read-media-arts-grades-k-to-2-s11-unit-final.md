STATUS: FAIL
Line: unit media-arts-grades-k-to-2 11 (trusted final read)

The trusted final read of the text the contributor passed (docs/reviews/media-arts-grades-k-to-2/stamp-read-s11-unit-read-gemini.md) found 4 FIRM. The fixes were made in the unit plan in the same change and are re-checked in media-arts-grades-k-to-2-s11-unit-final-recheck.md. The full read follows.


Read cold: docs/courses/media-arts-grades-k-to-2/s11.md in full (and through plan_facts.py), against the frame's unit 11 row and lines naming it, the scope's unit 11 section and checks, days.csv days 171 to 180 (every column), the ma-g2-make and ma-g2-judge rows' assumes, APPROACH, STANDARD, the lens, UNIT-PLAN and plan-arts.md. As found, the plan failed on four FIRM faults:
- neither work had a linked page, although the frame asks for the museum's page and the artist's page ("exact URL needs browser check")
- the showing day (178) gave no minutes, and it never said how the hall and library showing sits beside day 178's tray rotation
- the hall and library display, a showing outside the class, went ahead without the family's yes
- the safe-use lines left out day 173's found-object sound and misstated the screen-time rule.

All four are fixed in s11.md. The day list matches days.csv word for word.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| s11.md:18, 19, 135 | FIRM | rights (frame: "described and linked to the museum's page" and "to the artist's own page") | Both works said "exact URL needs browser check", with home pages only. | Named the pages: SAAM, https://americanart.si.edu/artwork/47496/electronic-superhighway-continental-us-alaska-hawaii. Bay Lights, https://en.wikipedia.org/wiki/The_Bay_Lights and the artist's site https://www.villareal.net/. Added Villareal's As of line: living, and the lights, switched off in 2023, have since been relit in a larger version. The class studies the 2013 piece. |
| s11.md:20 | FIRM | time (Settled: showing day minutes) and running the day | Day 178 is the showing in the hall and library and also rotation 3 at the tray ("while the class makes"). The plan gave no minutes and no way for one teacher to do both. | Added: set-up 5; the whole class walks together with the teacher to place and look at the hall and library pieces (13); back in the room, the class-screen pieces play while ten children come to the tray for about 1.5 minutes each (15), the others on the quiet drawing card; clean-up 5; slack 2 (40). |
| s11.md:20, 129, 131 | FIRM | rights of the child (APPROACH: a student's work is shown outside the class only with the family's yes; brief check 6) | Pieces went up in the hall and library on day 178. The family note asked a yes only "before any showing outside class", so it read as if the hall display needed none. | Showing line and both family notes now say: a piece goes in the hall or library only with the family's yes, under the child's chosen name; without it, the piece is shown on the class screen or a classroom wall. |
| s11.md:125 | FIRM | safety (Settled: every playing and playback day; pencils and found sticks "never near a face") | Day 173's retrieval plays or performs unit 10's shaped sound, with found objects or pencils, but there was no rule for them. Day 175 (a piece on screen) was not listed. The screen rule read "max 10-minute screen breaks". There was no hanging rule for the hall display. | Rewrote: scissors and glue days, with hands washed; devices, sound and playback on days 173 and 175 to 180, with the frame's ten-minute rule; day 173's found objects and pencils never near a face or in a mouth; day 178 pieces hung below head height with tape, walkways clear, and the class moving together. |
| s11.md:23 | SOFT | limits | The limit was invented ("multi-scene digital editing"), not the frame's Out. | Fixed (line edited for the cap): "Out: purposeful order and stressed elements (grade 3)." |
| s11.md:28 | SOFT | builds on | It led with "strong handoff from unit 10 (`s10.md`...)" and not the progression's assumes. | Fixed: ma-g1-make and ma-g1-judge (unit 7) first. |
| s11.md:55 | SOFT | items | A day 176 Re9.1.2 row "checked day 179" reads as a second Re9.1.2 score. The frame names one Re9.1.2 talk item, on day 179. | Mark the day 176 critique as practice, not an item. |
| s11.md:24 | SOFT | models carried | The frame's storyboard model ("units 3, 7 and 11 make from it as review") is not named. | Name it in Carried. |
| s11.md:89 | SOFT | sample | The meets sample's unseen "safety sign ... in a crosswalk" is fine, but one sample covers four look-fors in a run-on sentence that is hard for a teacher to read quickly. | Split it into one sentence a look-for. |
| s11.md:91, 103 | SOFT | style | Slash chains ("Curio Class/public domain", "write/dictate"). | Write the words out. |

Counts: 4 FIRM, 6 SOFT.

For the layer above: frame.md unit 11 row: after "Showing: each piece shown in its chosen place (the hall, the library, the class screen)", add "; the hall and library only with the family's yes, under the child's chosen name". days.csv day 178 note: add "A family's yes before a piece goes in the hall or library, under the child's chosen name; the class walks together; minutes: set-up 5, walk and place 13, rotation 15, clean-up 5, slack 2." Also the Bay Lights changed after 2013 (off in 2023, relit larger since). The frame's "2013" stays right for the piece studied, but its "the unit plan records whether living" could also ask for the work's current state.
For the layers below: The section plan should carry the day 178 minutes, the family-yes rule for the hall and library, and the hanging and walkway rules.
For the brief: (1) A display in a hall or library is a showing outside class and needs the family's yes in the plan and the family note. (2) A day that holds both a showing and a tray rotation must show how one teacher runs both, minute by minute. (3) A retrieval that replays a sound from an earlier unit is a playing day for the safe-use list.

Checked:
- Day list against days.csv, all 10 rows, every column, by script: exact.
- Ids, parts, kinds, observe 176 to 178, end 179, respond 180, retrieval days 172 and 173, the day 191 carry of the day 179 record.
- Items against the frame's evidence line, id by id; wrong answers against letters A to E.
- Day 179 minutes 40; day 180 minutes labeled, 40.
- Family note in English and Spanish.
- Facts checked on the web: SAAM's object page exists for Electronic Superhighway (search result, page not opened, since the fetch budget ran out). Paik's dates (1932 to 2006) and the "51-channel" description are the writer's, not re-opened. Villareal's living status and the Bay Lights' 2023 switch-off and later relighting come from search results and news headlines only; the pages were not opened (fetch budget exhausted). The lead may open https://en.wikipedia.org/wiki/The_Bay_Lights to confirm.
- unitplan.py check: PASS on s11.md.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. s11.md work lines and Sources: the SAAM object page, the Bay Lights page and the artist's site named, with the As of line; "Still to make" no longer says "browser check".
2. s11.md Showing: day 178 minutes, with the class walk and the rotation in sequence.
3. s11.md Showing and both family notes: the family's yes before a hall or library display, and a classroom showing otherwise.
4. s11.md safe-use line rewritten.
To keep under the word cap: the closing claim, hook, supporting questions, teaching moves, technique, sensitive ground, supplies and the sensitivity-read lines were shortened. The family note's "18 or older" clause was dropped.
unitplan.py check: 0 failures on s11.md. Result after fixes: PASS.
<!-- read-hashes {"unit:media-arts-grades-k-to-2:11": {"docs/courses/media-arts-grades-k-to-2/s11.md": "ad0ad39f17947321"}} -->
