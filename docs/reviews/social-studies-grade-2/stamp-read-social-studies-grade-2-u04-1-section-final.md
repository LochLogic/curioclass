STATUS: PASS
Line: section social-studies-grade-2 4.1 (trusted final read)

Read in full: the section plan docs/courses/social-studies-grade-2/u04-1.md and all 21 pieces in courses/social-studies-grade-2/u04-1/ (opener, family note, record sheet, the exit cards and their built key, the repair cards, Africa Map Pair A, the Tanzania Crop, the leader cards, the object label, the Kelda Characteristic Cards, the Tarn eight cards, the Kelda island pair, the purpose cards, the how-chosen chart, the Tarn school and road-crew cards, the date and photograph cards, Country Cards A, and the four-row chart, purpose strip and six-box chart blanks). I judged them against s04.md, the days.csv rows for days 48 to 51, the items.csv and wrongs.csv rows for s04-X48 to X51, s04-P48 to P51 and s04-E1 to E9, the ss2-countries and ss2-source-maker progression rows, DEFAULTS.md, the frame's unit 4 row, UNIT-PLAN.md and the AGENTS.md read rules. The section is sound. Its facts are right (Africa's country count, Kilimanjaro, Tanzania's lakes and Dodoma, Edo renamed Tokyo in 1868, Saudi Arabia named in 1932, Bunraku, Al-Sadu, the emperor's role, the Navajo Nation's elected President and Vice President), its minutes fit (35, 35, 36 and 36), and its exit keys credit every right answer. Three hard faults were found and fixed. First, a day 48 note described an exit the data does not have. Second, the plan's quote of a spoken exit gave its answer away. Third, Country Cards A left out the present-day life that the unit plan requires as a sensitivity control.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-2/u04-1.md:73 | FIRM | contradicts itself | The day 48 shared-shape note says the exit "asks only to box the country and circle the river". But s04-X48 and s04-X48b (field 3, items.csv, the exit card) box the country and finish the line "the political map shows ___"; nothing circles the river. | Fixed: "...which asks only to box the country and finish the line on what the political map shows." |
| docs/courses/social-studies-grade-2/u04-1.md:33 | FIRM | gives the answer away; differs from the data | Field 3 quotes s04-X51b as "On the broom caption no date is printed. Say what we write for the date." Read aloud, that tells the child the answer ("the card does not say"). The item stem is "Look at the Kelda broom caption. Say what we write for the date." | Fixed: the quote now matches the stem, and "(No date is printed on it.)" follows outside the quote as a note for the teacher. |
| courses/social-studies-grade-2/u04-1/cards-country-a.md:17-26 | FIRM | contradicts the layer above (sensitivity) | s04.md:61 says each card includes "people living varied present-day lives" and the Saudi Arabia card "also shows present-day work, school and city life there". The cards held only a history date, a traditional craft, a language and a government diagram, so both countries read as pictures of the past. | Fixed: a "Today" picture panel on each card, which is not a row of the chart. Japan: cities, towns and countryside, many jobs, school, and Tokyo as the biggest city, where the government meets. Saudi Arabia: the same, with Riyadh as the capital. Both are marked "source to check". The people pictured differ from the day 56 Japan people card. The teacher key notes the panel. |
| cards-africa-map-pair-a.md:28; cards-country-a.md:14-24; cards-how-chosen.md:14-15; cards-tanzania-crop.md:24; key-exits-48-51.md:14; cards-repairs-48-51.md:35 | SOFT | sources | The pieces cite "source 48A" to "51G", "50D", "50E" and so on, but the course has no sources.csv, so these ids resolve to nothing a producer can open. | Add a short source list to each teacher key that maps each id to a page named in s04.md field 10 (Japan Kids Web pages, the Imperial Household Agency page, the Saudi Basic Law, the foreign ministry pages, the Natural Earth terms, the United Nations list), or replace the id with "source to check". |
| key-exits-48-51.md:26 (built) | SOFT | key wrong-answer does not fit the task | The s04-X48b wrong answer reads "The dashed border line is circled." But X48b is a fill-in line, and nothing is circled. | For the layer above: change the wrongs.csv row (see below). |
| items.csv s04-X51 (prints on cards-exits-48-51.md:35) | SOFT | two asks in one stem | X51 asks the child to circle the checkable sentence and also to finish the Tarn and Kelda row. DEFAULTS.md says an item asks one thing. | For the layer above (see below). |
| u04-1.md:70,72 | SOFT | exit card seen early | The six are heard on s04-X48d ("On the Nigeria Crop, point to the key line...") during pairs work, before the class marks the reserved Nigeria Crop. | Hear the six after the paper mark, as days 49 and 51 do, or show the six the key line only after they have marked. |
| cards-tanzania-crop.md:14,24 | SOFT | map detail | The three lakes are said to lie "along the west and north edges", but Lake Nyasa is on the southwest edge. The Tanzania-Malawi line on Lake Nyasa is disputed. | Say "west, north and southwest edges". Add "the lake boundary with Malawi is drawn as a plain lake edge, no border line" so production applies the no-disputed-border rule here. |
| record.md:13 | SOFT | slot missing | "Each child gives one spoken reason on item 3, item 4 or item 5, by thirds" has no minutes or part on day 56 in u04-2.md. | Either name the part of the day 56 sitting where each third is heard, or drop the line now that every child writes on the response page. |

Counts: 3 FIRM, 6 SOFT.

Items whose printed task or key changed: none. Country Cards A gains a picture panel, but no check item prints on it.

For the layer above:
- wrongs.csv s04-X48b: replace "The dashed border line is circled." with "The political map shows more colors." (error B, note "color taken for the key"). This matches the plan's wrong answer.
- items.csv s04-X51: split it into s04-X51 (circle the sentence you can check) and a new item for the Tarn and Kelda row. Or record an owner call that the two parts are one ask.
- s04.md daily evidence table, lines 86-94: its exits for days 48 to 51 (circle the river; a flag-club comparison; a vote-or-family exit; Japanese flower arrangement and Saudi jewelry captions) are not the items.csv exits s04-X48 to X51. The section follows items.csv. Align the table to items.csv.

For the layers below: Day files that print Country Cards A (d051, and any day after it) may want to mention the new Today panel. If d048 hears the six on the Nigeria Crop before the paper exit, it should move them to after the mark.

Checked:
- Every day's parts, minutes and evidence against days.csv, items.csv and s04.md.
- All 11 exit items in 4.1 against their built key and wrongs.
- Every piece a day of 48 to 51 names exists and says what the plan says.
- Invented places are marked "invented for practice".
- Real facts are checked from general knowledge: no web search was needed.
- Sensitivity: no religion line, no disclosure ask, and no ranking of peoples.
- Inherited and elected leadership are both stated neutrally.
- Reading load of the child-facing pieces.

Not checked: day files.

The read found 3 FIRM. Fixed and re-checked:
1. u04-1.md day 48 shared-shape note now names the real exit.
2. u04-1.md field 3 quote of s04-X51b now matches the stem, with no giveaway.
3. cards-country-a.md has a Today panel on each card, and its key notes it.
Not a FIRM but fixed: "colours" changed to "colors" in u04-1.md, cards-africa-map-pair-a.md and cards-repairs-48-51.md (US spelling).

Checks: unitplan.py PASS for u04-1.md. plan.py: no line names u04-1.md. printday.py: every item prints on its own day. keypages.py: 0 lines. gate.py: 0 failing findings against the baseline and no "changed upstream" line. The new orphan lines name other units' pieces. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-2:4.1": {"courses/social-studies-grade-2/u04-1/blank-four-row-chart.md": "f05003dc2d8bde9a", "courses/social-studies-grade-2/u04-1/blank-frame-strip-purpose.md": "9c0165fc66f27491", "courses/social-studies-grade-2/u04-1/blank-six-box-chart.md": "f99d623a1f151b2c", "courses/social-studies-grade-2/u04-1/cards-africa-map-pair-a.md": "9b6229a2b8f8d82b", "courses/social-studies-grade-2/u04-1/cards-characteristics-kelda.md": "20a8ea07a58f21a6", "courses/social-studies-grade-2/u04-1/cards-country-a.md": "402556d7519c28ea", "courses/social-studies-grade-2/u04-1/cards-date-photograph.md": "d7adea4568a4baf3", "courses/social-studies-grade-2/u04-1/cards-exits-48-51.md": "55bc7f291e57c3cc", "courses/social-studies-grade-2/u04-1/cards-how-chosen.md": "5ffa20666677682d", "courses/social-studies-grade-2/u04-1/cards-kelda-island-pair.md": "2a10b49f7900552f", "courses/social-studies-grade-2/u04-1/cards-leader-retrieval.md": "51dd3e5225f769a1", "courses/social-studies-grade-2/u04-1/cards-object-label.md": "b8dbe765db68273e", "courses/social-studies-grade-2/u04-1/cards-purposes-kelda.md": "025ab669d62c7475", "courses/social-studies-grade-2/u04-1/cards-repairs-48-51.md": "3f509e73131a73e5", "courses/social-studies-grade-2/u04-1/cards-tanzania-crop.md": "3928254bf4288f64", "courses/social-studies-grade-2/u04-1/cards-tarn-eight.md": "8ae389d8f2a45ad3", "courses/social-studies-grade-2/u04-1/cards-tarn-school-road.md": "55c1bf049316b0b4", "courses/social-studies-grade-2/u04-1/family.md": "662a2783248c3b00", "courses/social-studies-grade-2/u04-1/key-exits-48-51.md": "b7d5d302d9071412", "courses/social-studies-grade-2/u04-1/opener.md": "5ab89751ea9a522f", "courses/social-studies-grade-2/u04-1/record.md": "c14f187ab57388fe", "docs/courses/social-studies-grade-2/u04-1.md": "326077d4f4a6f4b1"}} -->
