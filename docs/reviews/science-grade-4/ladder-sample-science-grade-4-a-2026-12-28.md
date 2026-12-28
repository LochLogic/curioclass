# Grade-close ladder sample: science-grade-4, set a (days 7, 33, 50, 80, 104)

Date: 2026-12-28. Reader: a fresh Claude reader who wrote none of these days. Read only; nothing was fixed.

## Days read

- courses/science-grade-4/u01-3/d007.md, Understanding: runs in 45 minutes with a sound exit and key; the single roll and the missing arrow pictures weaken the practice.
- courses/science-grade-4/u02-4/d033.md, Understanding: the filter lesson is clear and its fact checks out, but the exit stem prints both answers it asks for.
- courses/science-grade-4/u03-3/d050.md, Application: the exit and its key are right, but the team build gives no time for choosing the two systems it builds.
- courses/science-grade-4/u05-1/d080.md, Understanding: safe, correct counts and a fair exit; the faults are small.
- courses/science-grade-4/u06-3/d104.md, Understanding: a good opening, with one safety conflict with the unit plan and an exit question children can copy from the class question board.

## Findings

| Day | Severity | Kind | What is wrong | The exact fix | Stage that made it | Script gate? |
|---|---|---|---|---|---|---|
| 104 | FIRM | safety | In "Together: sealed comparison" the adult sets up and seals a fresh dyed pair during class, and only the adult wears splash goggles. The unit plan (s06.md, days 104 and 107 row) says the adult prepares pairs before class. The materials.csv row for splash goggles includes day 104 and says all present wear them from setup through cleanup. The three files disagree, and children are in the room unprotected while dyed water is handled. | Prepare and seal the fresh pair before class with the overnight pair. Replace the two in-class minutes with: "Show the sealed fresh pair. Everyone records its date, water conditions and start color." Make the same change in the Day 104 block of u06-3.md, and take day 104 off the all-present goggles row or give the adult-only row its own line. | section plan, then day and data | no |
| 33 | FIRM | exit-goal | The stem of s02-X33 says "less noise afterward" and "Bird collisions stay unchanged", then asks for the improvement and a remaining effect. Both answers are copied from the stem. The source contributions the key also wants can be copied from the held sources. | Print records, not verdicts: "Invented for practice. A wind generator supplies clinic lights. Its blades were changed. Listeners heard noise at 9 of 10 checks before and 3 of 10 after. The site covered 6 fields before and 6 after. Use both sources and the record to explain what improved and one effect that remains." Key: noise fell from 9 to 3 checks; land covered stayed at 6 fields; A supplies wind to generator to electricity; B supplies blade noise as an effect. Component production stays an accepted remaining effect. | unit plan (E33 row), then data and exit-33.md | no |
| 50 | FIRM | timing | "Groups: assemble" builds the team's chosen card and sound systems in six two-minute visits, but no part gives a team time to choose. The day only says "Keep both proposals before team selection". The first team is called at minute zero. In two minutes a team of five would have to pick two systems from all its members' proposals, make three cards, agree three tap groups and check meanings and endings. | Keep 12 minutes: "3 min: every team, at its table, picks one card rule and one sound rule and writes both on Side 2. 9 min: teams make cards at their tables; each team has 90 seconds at the drum to check its tap groups." | section plan, then day | no |
| 104 | FIRM | exit-goal | s06-X104-question asks for one question the record leaves unanswered. The board question reopened at Launch, how a plant gets water without walking, already is one, and the key would accept it. A child can copy it and be marked as having asked a question. | Cover the question board at the exit. Change the stem to: "Use the intact-plant record. Name one plant part from the record. Ask a new question about it that the record leaves unanswered. Do not use the question on our board." Add to the key: "The board question copied: not yet." | data, then day | no |
| 7 | SOFT | content | The class sees one roll. Children must record approach speed as slower or faster and "match actual motion to the question", which compares speeds. One roll has nothing to compare with. | In the three trial minutes do one slower and one faster roll, or change the page line to "What the car did before contact". | section plan | no |
| 7 | SOFT | other | Student page item 3 says "Classify each supplied car-and-block arrow", but arrows X and Y are not on the page. The print line calls car-arrows.md and crate-pushes.md references only, while materials.csv lists them per student. The home route has no arrows to classify. | Print the X and Y lines from car-arrows.md under item 3 with "X: ____ Y: ____". Add car-arrows.md and crate-pushes.md to the home swap line. | day | partly: materials.csv per student against the print line |
| 7 | SOFT | handoff | "Before class" says "Keep C separate", but Car record C is printed on Side 2 of every page, where its results can be read before the prediction s01-Pp7. | Move C to one displayed copy, or add "Fold Side 2 under until the prediction is made". | day | no |
| 7 | SOFT | key | The key for s01-Po7 begins "Predict possible block motion", but the stem asks only for what both objects do. The prediction is the separate item s01-Pp7. | Key: "Honest notes of car and block motion after contact, with unclear marked as unclear." | data | no |
| 7 | SOFT | exit-goal | The goal says children ask a testable question. They only sort two supplied questions and read one aloud. No child writes one, and days.csv sends that part of the goal to day 14. | In the ten minutes alone add: "Write one more question this lane could test. Underline what you would watch." | section plan | no |
| 7 | SOFT | timing | Fitting eye protection on everyone and placing six children gets two minutes. Days 1 and 8 allow three for protection. | Take one minute from "On your own", or fit protection at the end of the question clinic. | section plan | no |
| 7 | SOFT | rule4 | The board drawings of X (push starts on the block) and Y (car motion energy to block motion) are the whole model the exit asks for, with the names changed. Nothing says to cover them. | Add to the exit part: "Cover the car and block arrows." | day | no |
| 33 | SOFT | content | On the student page the filtered path reads "particle filter -> gas path -> stack". The teacher master says "gas with fewer particles". A child marking escaping particles sees none leave, which feeds error F. | Print "Coal burned -> particle filter -> gas with fewer particles -> stack". | day | no |
| 33 | SOFT | source | The teacher is told to read "Source U2-coal, surface removal", and children need a mining detail with its title and section. The piece that holds that text, environment-cards.md, is in neither materials nor leans_on. The returned day 32 tables rescue it. | Add environment-cards.md, surface-mine detail, to materials and leans_on, and name it in "Together". | day | yes, if a "Read Source" line had to match a named piece |
| 33 | SOFT | rule4 | The exit names bird collisions as a wind effect. On day 34, s02-X34 asks children to find that effect in a source the unit plan reserves for that day. | The fix above for s02-X33 removes birds. | unit plan | no |
| 33 | SOFT | other | The `opens` cell in days.csv lists 5, 8, 15 and 10 minutes, including "Source notes: 10". The day and section plan run 5, 5, 8, 15 and 5. Day 7 has the same kind of mismatch ("Return and repair: 10" against a five-minute Warm-up). | Rewrite both cells from the written day blocks. | data | yes |
| 50 | SOFT | timing | Six rules, the endings, the materials and the criterion get five guided minutes. Day 49 gave twelve minutes for a table of the same size. These proposals are scored on day 55. | Have children write the card column and one shared ending first, then the sound column. Move the materials line to Side 2, where it is asked again. | section plan | no |
| 50 | SOFT | key | The wrong answer on file for s03-P50-encode and s03-P50-decode is "Any receiver understands marks without a shared rule". No child writes that when encoding a strip. | Encode wrong: 011, read bottom first. Decode wrong: black-white-white, read bottom first. Both error E. | data | no |
| 80 | SOFT | content | The teacher line says to ignore mountain symbols, and the steps for s05-K80-1 say "not mountain triangles". The earthquake layer has no mountain marks, as teaching-maps.md states. | Delete both phrases, or say "Use only the earthquake layer". | data and day | no |
| 80 | SOFT | other | Share asks volunteers about "keeping or moving a strip". No strip is used on day 80; that work is on day 81. The section plan asks for talk about a claim. | "Hear up to six volunteers for 45 seconds each on the mark that challenges the all-on-land claim." | day | no |
| 80 | SOFT | key | The table asks for feature and location, but the key's third row, "isolated volcano, entered separately", gives no location. | Key row 3: "One volcano: on the continent, inland, away from the chain." | data | no |
| 80 | SOFT | words | The half slip says "Add this map's observations to the feature and location table" but has no map or table. Both are in the covered box on Side 2. | Add to the slip: "Use Map J and the table in your Exit box." | data or slip | no |
| 80 | SOFT | rule4 | Map J, a chain with one isolated mark, has the same picture idea as the day 77 exit, a curved chain with one isolated dot. The symbols, map and question differ. | Put two volcanoes off the chain, in different places, and change the key to match. | unit plan | no |
| 104 | SOFT | content | The stem of s06-X104 says "Matched intact plants are shown", but the Exit box has only a blank sketch space. The words alone carry the record. | "Here is a record of matched intact plants." | data | no |
| 104 | SOFT | other | Children work items 1, 3, 4, 5, 3, 6, 2, then 7, turning the page three times with a loose cover on the Exit box. | Put items 1 to 3 and 6 on Side 1 and items 4 and 5 with the Exit box on Side 2, or number them in the order used. | day | yes, item order against the day's order |
| 104 | SOFT | exit-goal | s06-P104-label prints its own answer: "Label an outside flower view external. Label its opened stem view internal." | "Label each view internal or external." | data | no |
| 104 | SOFT | timing | One minute, six ninety-second turns and two minutes fill all twelve minutes, with nothing for groups to change places. | The safety fix above frees time for the changes. | section plan | no |
| 104 | SOFT | exit-goal | The goal names water, protection and new young. The exit record is about water only. | Narrow the days.csv `shows` cell to the water question and name day 105 for the rest. | data | no |
| All | TEMPLATE | timing | AGENTS.md sets about 15 minutes of marking after class on an ordinary day. These days print 25 (day 7), 40 (day 33), 52.5 (day 50), 17.5 (day 80) and 25 (day 104). | Decide for the grade: either mark the exit only and glance at practice, or state the longer time as allowed. | kit | yes, the minutes are printed |

## Exit and check questions: where taught, and where I looked for the answer

| Item | Where taught | Answer on view? |
|---|---|---|
| s01-X7 | Faster means more motion energy: days 4 to 6. Push and energy arrows: day 7, both Teach parts. | Not for the tile and screen. The board arrows are a class model (SOFT above). |
| s02-X33 | Wind to generator: days 30 and 31. Effects that remain after a change: day 33, Together and Share. | Yes, in the stem (FIRM above). |
| s03-X50a | Digits, key and order: day 48 and the day 50 strip. Reading by rows is given in the stem. | No. Practice shows 110 and 001 only. |
| s03-X50b | Message boundary: day 49 and day 50 proposals. | No. The no-silence rule is new. |
| s05-X80-table | Three-row feature and location table: day 79 exit. Dot and triangle keys: days 77 and 80. | No. |
| s05-X80-exception | Belt with exceptions: day 77. Exception: day 80 Teach. | No. |
| s06-X104 (first model, unscored) | Roots take in water: grade 1 and s06-P104-jobs. Inside and outside: day 104. | Partly, from Plant P's inside bands. Fair for a first model. |
| s06-X104-question | Asking about a record: day 104 Launch. | Yes, the board question (FIRM above). |

## Facts, numbers and safety

- Reworked by hand and correct: 0100 for the day 50 exit, and 0010 for the column-order error; 110 and white-white-black for the strips; three land and four ocean dots, counted in the map file; zero land and two ocean volcanoes in record T. All five days add up to 45 minutes.
- Checked against a source today: bag-house filters catch particles, under the heading the day's master names; wind turbines make noise and can harm birds and bats, and making their parts affects the environment (both pages from the U.S. Energy Information Administration).
- Judged from general knowledge, not checked against a source: the force and energy statements on day 7, the ridge and trench statements on day 80, the coal mining statement on day 33, and dyed water rising in cut snapdragons on day 104.
- Gates: `lesson_course.py` was run on each of the five days and reported 0 failures in 1 day each time. The day 104 run also printed "FAIL day 56: no exit question in items.csv", which is outside this set.

## Ladder

- The grade gap caused no FIRM finding. I found nothing in these days that relies on an idea no earlier grade or unit taught.
- Lower grades are used well. Day 7 reviews balanced, unbalanced and cancel in grade 3's words and reuses the grade 3 crate as a named review, not as an exit. Day 50 keeps grade 3's need, criterion and limit. Day 80 takes "exception" from grade 3 day 102 and moves it to a map. Day 104 uses grade 3's seed, seedling, flowering adult, and "pollen is not a seed" from grade 2.
- Review claims I checked in the ledger hold: force arrow and balanced pushes (grade 3 u01-1), testable question (grade 3 day 22), criterion (grade 3 day 26), exception (grade 3 day 102), life cycle stages (grade 3 u03-1), part and job (grade 1 day 10, extended in grade 3 day 64).
- New words are taught on their day before use: contact, destination, particle, particle filter, internal, external, transport.
- No lower-grade case comes back as an exit. No piece children hold prints a key or right-answer line.

## For the layer above

- Unit plan s02.md, E33 row: the stem that gives its answers away is written there, so the day 33 fix has to be decided there first.
- Section plan u03-3.md, Day 50: the six two-minute visits are set there with no time to choose systems.
- Section plan u06-3.md, Day 104: the in-class fresh pair is set there and conflicts with s06.md above it. The unit plan stands; the section plan and day change.

## Counts

| Day | FIRM | SOFT | TEMPLATE |
|---|---|---|---|
| 7 | 0 | 7 | 0 |
| 33 | 1 | 4 | 0 |
| 50 | 1 | 2 | 0 |
| 80 | 0 | 5 | 0 |
| 104 | 2 | 5 | 0 |
| All days | 0 | 0 | 1 |
| Total | 4 | 23 | 1 |
