STATUS: PASS
Line: frame music-grades-k-to-2 (trusted final read, align up)

I read the whole frame, the course's row in frames.csv, the 24 mu rows for grades K, 1 and 2, the lens, STANDARD.md, the listed APPROACH sections and the music 3 to 5 Units table and seams. Neither script reports a failure. I found no FIRM fault, so the frame passes. Five small SOFT fixes are listed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/music-grades-k-to-2/frame.md:24 | SOFT | self-consistency | "the first unit of year K is longest", and unit 1's Why cell (line 261) says "Longest kindergarten unit". Units 1 and 2 are both 18 days, so they tie. | Replace with "the first two units of year K are longest (18 days each); unit 1 also sets up the steady beat, the singing voice, the listening routine and the sound rules for the first time". |
| docs/courses/music-grades-k-to-2/frame.md:264 | SOFT | self-consistency | Unit 4 says "The practice-plan and critique-protocol models begin". The Models carried table (line 252) says critique-protocol is first modeled in unit 1 and reused in units 2 and 3. | Change to "The practice-plan model begins; the critique-protocol model, modeled since unit 1, is first used here for the owned revising ids." |
| docs/courses/music-grades-k-to-2/frame.md:263 | SOFT | fact phrasing | Beethoven, Symphony No. 5 is given as "(Germany, 1808)". The work was written and first played in Vienna. Haydn's entry gives the place the work was written for. | Write "(Vienna, Austria, by a German-born composer; first played 1808)". |
| docs/courses/music-grades-k-to-2/frame.md:271 | SOFT | fact phrasing | Olatunji's Drums of Passion is dated 1959. That is the year it was recorded; it was released in 1960. | Write "Drums of Passion (recorded 1959, released 1960)". |
| docs/courses/music-grades-k-to-2/frame.md:101 | SOFT | minutes | On the unit 2 check (line 262), each child does a three-prompt performance item and two talk items. A group of five gets four minutes, which is about 48 seconds a child. The total minutes fit (36 of 40), but the slot is tight. | Add: "in a unit with a multi-prompt performance item, the group sings the prompts together and each child answers the talk items in a quick turn; any child not heard finishes on the respond day". |

Counts: 0 FIRM, 5 SOFT.

Checked:
- Totals agree with frames.csv: 12 units and 192 days, at 64 a year (60 in units, 2 check days and 2 respond days). Unit days: year K 18+18+10+14, years 1 and 2 16+16+14+14.
- Course day ranges agree in the Seams table, the checks table and the 3 to 5 frame's picked-up table (year 2 units on days 129 to 144, 145 to 160, 163 to 176 and 179 to 192).
- I recomputed the check weeks from the session counts:
  - Mid-year: year K days 37 and 38 fall in week 19. Years 1 and 2 days 33 and 34 fall in week 17.
  - Year-end: days 49 and 50 fall in week 25 in every year.
  - The concert check falls in week 32.
- Once-a-week path: units of 9, 9, 4, 6 (year K) and 8, 8, 6, 6 (years 1 and 2), plus 4 check sessions, make 32 a year. The check weeks match the full path.
- All 24 progression rows are placed once, each in its own grade's year. All 59 ids are placed once and match each row's standard cell: 19 (K), 20 and 20, as in STANDARD.md 3.1 and 3.2. No pre-kindergarten id is claimed.
- Every owned id has an item in its unit's evidence line. Each check day has at most two talk items a child. Check-day minutes: 3 + 5 + 24 + 4 = 36 of 40.
- Units 2, 6 and 10 are the Cn10 units. Each Cn10 task has a story-character or public option marked the same, in the task and in its evidence line. Unit 2's interests list carries the same option.
- Safety: volume, no headphones, voice rules, no solo, sealed shakers, no shared mouth instruments, moving in a cleared space.
- Sensitive ground: no sacred or ceremonial works, listen-only for named traditions, no costume, the health steps on the teacher page.
- Facts. Web-checked:
  - Mariachi Los Camperos, Nati Cano, 1961.
  - Nakai's Canyon Trilogy, 1989.
  - Kye Kye Kule's origin is contested; the frame hedges it as "taught as from Ghana" with a check of its history.
- Facts checked from memory and consistent:
  - Haydn's "Surprise" symphony, 1791. Grieg's Peer Gynt, 1875. Sousa, 1896. Brahms's Op. 49 No. 4, 1868. Strauss, 1866. Mahler 1, first played 1889. Joplin, 1902. Boléro, 1928.
  - Ella Jenkins, 1924 to 2024. Raffi, Cairo, 1948. McFerrin, 1950. Reich, 1936, and Clapping Music, 1972. Shenandoah, 1957 to 2021. Price's Symphony No. 1, 1932, first played 1933.
  - UNESCO lists: mariachi 2011, Arirang 2012.
- Ladder: the 3 to 5 frame's grade 3 units use only what K to 2 teaches (so, mi and la on a staff in unit 9, the given tonality and meter in unit 11, the listening log, the expression map, the practice card). Every one of the 8 models goes on to grade 3, and the frame's model chain matches the rows' model_in and model_out.
- `scripts/frame.py check`: music-grades-k-to-2 has 0 failures. `scripts/progression.py check arts`: 0 failures, with no line naming this course.

For the layer below (not judged): none.

Not checked:
- scope and sequence, days.csv and every layer below (align up)

<!-- read-hashes {"frame:music-grades-k-to-2": {"docs/courses/music-grades-k-to-2/frame.md": "ce78dd4da663cc27"}} -->
