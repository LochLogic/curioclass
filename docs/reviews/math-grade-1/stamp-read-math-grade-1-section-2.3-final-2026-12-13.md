STATUS: PASS
Line: section math-grade-1 2.3

Read in full: the section plan docs/courses/math-grade-1/u02-3.md and its 17 pieces (opener, matching-mat, retrieval-spacing, comparison-cards, art-display, exit-27 to exit-32, key-exits, story-booklet-30, story-booklet-31a to 31d). They were judged against s02.md, the days.csv rows for days 27 to 32, the items, wrongs, materials and errors rows they use, DEFAULTS.md, UNIT-PLAN.md, LESSON-DAY.md and the math lens. As found, the plan agrees with days.csv and items.csv on days, kinds, goals, codes, exits, the S30 and S31 items, readiness and retrieval, tools, supplies and safety. Every pictured count on every piece matches its item: 13 triangles and 1 square; 11 brushes and 2 covers; 16 red, 1 blue, 3 green; 18 leaves over 10 flowers with 10 links; 10 plus 10 cups; 20 spoons and 10 forks; 10 triangles and 7 circles; clips 15 and tags 11; pegs 14 and holes 12; lines 12, dots 2, curls 3; spacing 5 and 2; flags 11 and 3, 16 and 7, 8 and 14, 17 and 9. No child page prints a key. Every key in key-exits.md and the plan is correct. The plan disagrees with the unit plan in three places, and in each one data (items.csv) agrees with the plan, so the unit plan is stale. These go under "For the layer above". The section layer has no FIRM fault. The day faults it found are listed under "For the layers below" and were fixed in the days.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/u02-3.md:30 | SOFT | other | S30d's wrong answer reads "twelve rung as the difference". "rung" is a typo for "ringed". | Change "rung" to "ringed". |
| courses/math-grade-1/u02-3/story-booklet-30.md:11 | SOFT | content | The plan's day 30 block says "Preprint two aligned rows of empty spots". The page prints two plain row lines, with no spots. The lines still serve as the row guides field 3 asks for. | Optional: add 12 and 8 light spots on the two lines, or reword the plan to say "row guides". |
| courses/math-grade-1/u02-3/exit-31.md:13 | SOFT | key | The cups card is captioned "First" and "Arrive". The word "Arrive" names the joining clue on the child's slip. Most grade 1 children cannot read it, so it weakens the exit rather than giving the answer away. | Optional: replace the word with an arrow into the second box. |
| docs/courses/math-grade-1/u02-3.md:81 (field 6) and every day's exit hand-back | SOFT | one-adult | Each hand-back cue is a written sentence ("ring only the ones with no partner"), and six-year-olds mostly cannot read it. The cue is the same for every child, so the teacher can say it aloud. | Optional: add "say the cue aloud once as the papers go out" to field 6. |
| data (materials.csv, days.csv) | SOFT | other | Day 29 uses the clips and tags comparison card (s02-Ret29), and day 31 uses the day 25 ticket pocket picture. Neither appears in its days.csv supplies or leans_on, and comparison cards are missing from materials.csv used_days for day 29. | See "Data fixes for the lead". |

Counts: 0 FIRM, 5 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead:
- materials.csv, "comparison picture cards": used_days "28 30 31 32" becomes "28 29 30 31 32".
- days.csv day 29: add "comparison picture cards" to supplies and courses/math-grade-1/u02-3/comparison-cards.md to leans_on.
- days.csv day 31: add "ticket pocket picture" to supplies and courses/math-grade-1/u02-2/ticket-pockets.md to leans_on.
- days.csv notes for days 29, 30 and 31 repeat the same sentences three times (cosmetic): keep one copy each.
For the layer above (docs/courses/math-grade-1/s02.md):
- U3 row 27 is stale. It says "eight triangles and one square ... Seven unmatched triangles. Answer eight is E". Data says otherwise: items.csv s02-X27 (version 2) has thirteen triangles and one square, twelve unmatched, and thirteen as error E. The section plan and exit-27.md follow the data. Change the row to "A picture shows thirteen triangles and one square, unpaired. Match pairs and mark the triangles with no partner. | Twelve unmatched triangles. Ringing all thirteen is E."
- U3 row 29 is stale. It says "nine choices for stars, one for moons and two for suns ... Eight fewer ... Answer nine is E". Data (s02-X29) has 16 red, 1 blue and 3 green, fifteen fewer, with sixteen as error E. Change the row to match.
- Field 4 retrieval row 27 says "six tightly spaced circles and four widely spaced squares ... two unmatched". Data (s02-P27a) has five circles and two squares, three extra. The section plan's field 11 gives the reason: six and four are kept off practice for E21 (2 + 4 = 6). Change the row to five and two, three extra.
- U10 says "At home, use 35 minutes". DEFAULTS.md says At home is 15 to 30 minutes. Change it to "about 30 minutes", or drop the number. The days use 25 to 30.
For the layers below (day faults found; all fixed in the days, see days-2.3.md):
- d028 Model language drew six brushes. Brushes are E28's exit picture and S30's check picture, and plan field 3 says to withhold them from all teaching (FIRM, rule 4).
- d028 spacing repair sent "all" 30 children to one matching mat when more than 10 missed (FIRM, one-adult).
- d028, d030 and d032 At home swaps named buttons and coins, which are choking-size and break the section's small-parts rule (FIRM, safety).
- d031 Return S30 and d032 Return S31 relied on children reading written cues. One adult cannot read 30 (or 120) cues aloud in 4 or 5 minutes (FIRM, one-adult).
Checked / not checked:
- Checked: every field of the plan against s02.md, the days.csv rows and the items, wrongs and errors rows; every piece against its item, with every SVG count tallied by script; the math in every key; the safety and sensitivity lines; that no child page carries a key; the hand-offs E26 to day 27 and E32 to day 33.
- Not checked: other sections' pieces beyond the d025 ticket pockets and the u02-1 keys named in leans_on (read only for their use); the base text, which could not be reached; the build output.
The read found 0 FIRM. Fixed and re-checked: none (the section's own files needed no FIRM fix)
daycheck.py after fixes: clean

<!-- read-hashes {"section:math-grade-1:2.3": {"courses/math-grade-1/u02-3/art-display.md": "53eb4baddb45bb87", "courses/math-grade-1/u02-3/comparison-cards.md": "dceb30f6512820b3", "courses/math-grade-1/u02-3/exit-27.md": "39f6aa255209d4df", "courses/math-grade-1/u02-3/exit-28.md": "16817ffd02dc4575", "courses/math-grade-1/u02-3/exit-29.md": "6a42f4ab59d675f7", "courses/math-grade-1/u02-3/exit-30.md": "6a71f4a94f49c9f5", "courses/math-grade-1/u02-3/exit-31.md": "c0d17772b9b12e2e", "courses/math-grade-1/u02-3/exit-32.md": "85365dda8eddd8a3", "courses/math-grade-1/u02-3/key-exits.md": "09fd3a9ace4221f2", "courses/math-grade-1/u02-3/matching-mat.md": "013631d5312185b4", "courses/math-grade-1/u02-3/opener.md": "60c620742aea74c2", "courses/math-grade-1/u02-3/retrieval-spacing.md": "2678d5d80868857d", "courses/math-grade-1/u02-3/story-booklet-30.md": "ca45873d67dc41a8", "courses/math-grade-1/u02-3/story-booklet-31a.md": "4b8e78700cf196b7", "courses/math-grade-1/u02-3/story-booklet-31b.md": "b1cfad3c007b3b68", "courses/math-grade-1/u02-3/story-booklet-31c.md": "a65b2eb038236834", "courses/math-grade-1/u02-3/story-booklet-31d.md": "f3dcb4c7298b0a63", "docs/courses/math-grade-1/u02-3.md": "89320f46c7ddf1a0"}} -->
