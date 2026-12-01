<!-- Added 2026-12-01 by a Claude thread working for the lead. Codex night re-read (runner v3, requeue r40), recorded with `keyread.py accept` on the owner's word (DESK-ANSWERS 2026-12-01). EXPOSED here means card-making notes showed through keyread view (later.csv L198); no key was seen before reveal. -->

# Science grade 3, unit 6: Codex re-read 2, raw report

STATUS: EXPOSED
Run: science-grade-3-u06-20261201-3
Course: science-grade-3  Unit: 6

35 items checked. 21 PASS, 14 FAIL.

## Opened before reveal

1. Ran the specified `python -X utf8 scripts/keyread.py pack science-grade-3 6 --ids ...` command with the 35 IDs in the requested order. It returned the run above.
2. Read `_scratch/keyread/science-grade-3-u06-20261201-3/packet.md`. Its embedded course pages appeared in this order: `u06-1/cards-exits-98-102.md`, `u06-2/cards-exits-103-107.md`, `u06-3/cards-exits-108-112.md`, `u06-4/cards-exit-114.md`, `u06-4/d115.md`, `u06-4/d116.md`. These six paths are under `courses/science-grade-3/`.
3. Viewed `courses/science-grade-3/u06-4/item-w-fresh-card.md` with `--for s06-E1,s06-E2,s06-E3,s06-E4,s06-E5,s06-E6`.
4. Viewed `courses/science-grade-3/u06-4/item-c-fresh-card.md` with `--for s06-E7,s06-E8,s06-E9,s06-E10,s06-E11,s06-E12`.
5. Viewed `courses/science-grade-3/u06-4/item-h-fresh-card.md` with `--for s06-E13,s06-E14,s06-E15,s06-E16,s06-E17,s06-E18`.
6. Viewed `courses/science-grade-3/u06-4/recheck-cards-117.md` with `--for s06-X117f`.
7. Viewed `courses/science-grade-3/u06-4/d117.md` with `--for s06-X117f`.
8. Viewed `courses/science-grade-3/u06-1/cards-exits-98-102.md` with `--for s06-X98b,s06-X100,s06-X101,s06-X102`.
9. Viewed `courses/science-grade-3/u06-2/cards-exits-103-107.md` with `--for s06-X103,s06-X104,s06-X106,s06-X107`.
10. Viewed `courses/science-grade-3/u06-3/cards-exits-108-112.md` with `--for s06-X109,s06-X110,s06-X111,s06-X111b,s06-X112c`.
11. Viewed `courses/science-grade-3/u06-4/cards-exit-114.md` with `--for s06-X114,s06-X113,s06-X113b`.
12. Viewed `courses/science-grade-3/u06-4/d114.md` with `--for s06-X114`.
13. Viewed `courses/science-grade-3/u06-3/arrows-sheet-108.md` with `--for s06-X114`.
14. Viewed `courses/science-grade-3/u06-4/d115.md` with `--for s06-E1,s06-E2,s06-E3,s06-E4,s06-E5,s06-E6,s06-E7,s06-E8,s06-E9,s06-E10,s06-E11,s06-E12`.
15. Viewed `courses/science-grade-3/u06-4/d116.md` with `--for s06-E13,s06-E14,s06-E15,s06-E16,s06-E17,s06-E18`.
16. Read `_scratch/keyread/science-grade-3-u06-20261201-3/answers.csv` to obtain its headers and row order, then filled it.
17. Reopened the same `answers.csv` to verify 35 distinct IDs and zero empty answers or methods. Then ran reveal.

## Item comparison

| item | my answer | key | PASS or FAIL | why |
|---|---|---|---|---|
| s06-X98b | Usually cold. Four of six entries say cold. | Usually cold because most entries say cold. | PASS | Four explicit cold entries make a majority without guessing the temperature on the snow day. |
| s06-X100 | Key first, one circle means 3 rainy days. May ○○○, June ○, July ○○. | 9, 3, 6 using any stated key or scale, with both sides labeled. | FAIL | My graph meets the key. The wrong-answer example and day directions reject a different valid choice, one cloud per day. |
| s06-X102 | Usually cold. There were 27 cold days and 3 warm ones. One warm day fits that pattern. | Usually cold, 27 out of 30. One warm day does not change the usual pattern. | PASS | The comparison uses all 30 days. |
| s06-X101 | Autumn was usually cool (8 of 10). Winter was usually cold (9 of 10) and was colder. | Autumn usually cool, winter usually cold. | PASS | Both groups have ten observations. The most frequent descriptions support the comparison. |
| s06-X103 | Town B. Its low and high counts are 17 days apart, compared with 2 for A. | B has the wider range, 3 to 20 against 12 to 14. | PASS | Either comparing endpoints or subtracting them works. |
| s06-X104 | R is hot and dry all year. The station counted 1 to 4 rainy days per month. | Hot all year and dry from the atlas, plus 1 to 4 rainy days per month from the station. | FAIL | The scoring steps require both atlas details. The child is asked for evidence from each card. One atlas detail plus the station range answers that question. |
| s06-X106 | I read the station numbers as a usual year's counts. M is a cold, high plateau with 7 months below freezing and 2 wet months in such a year. | Cold, dry plateau, with 7 months below freezing and 2 wet months. | FAIL | The time unit is missing. The wording also supports a total of 7 and 2 months across 30 years. Two wet months alone do not establish the year's total rainfall. |
| s06-X107 | Warm year-round, with 11 to 25 rainy September days in the 30-year record. The count varies. | Warm year-round, 11 to 25 rainy September days. The positive sample says “different each year.” | FAIL | The range shows variation. Nothing shows that the count changed every single year. |
| s06-X109 | Ditch. It kept 9, 8, 9 dry for 7 tokens. The trench kept 10 dry but cost 12. | The ditch meets the goal in every trial within 9 tokens. The trench exceeds the limit. | PASS | The trial with exactly 8 dry meets the goal. The trench exceeds the limit by 3 tokens. |
| s06-X110 | B stayed on 3 of 3 times with 2 pieces. A stayed on just once. C used 4 pieces. | B meets both conditions. Explain either A's failed trial goal or C's excess tape. | PASS | The key accepts either requested comparison. |
| s06-X111 | Net with frame and slope. Cracks were 2, 3, 2 for 8 tokens. The roof costs 12 against a limit of 9. | Framed, sloped net meets both conditions. Solid roof breaks the limit. | FAIL | The child reads “Say why the solid roof does not.” This gives away the decision about the roof. `courses/science-grade-3/u06-3/cards-exits-108-112.md:27`, `data/plans/science-grade-3/items.csv:701`. |
| s06-X111b | The frame and slope were tested together. We cannot tell which helped more, or what a stronger hailstorm would do. | One limit, including heavier hail, real greenhouse safety, or which part of the design helped. | PASS | The scoring steps explicitly accept the missing one-part comparison. |
| s06-X112c | We cannot tell how the fastening holds up in stronger wind or on every real roof. | Stronger wind was untested. The scoring steps also accept “that wind still happens” as something the trials cannot show. | FAIL | Wind occurred in the trials. That observation cannot earn credit as an untested condition. |
| s06-X114 | Spring 20°C, 8 rainy days, east wind. Summer 28°C, 4, west. Graph lengths 4 and 2 units at 2 days per unit. Summers usually warm, 2 to 9 rainy days. Wind → shelter → fewer markers move. Six stayed each time versus 2, 1, 2, at the 6-token limit. Stronger wind untested. | Table, bars at 8 and 4, all three weather comparisons, both climate sources, merit with counts and cost, and an evidence limit. | FAIL | A correctly scaled picture graph also fits the printed directions. The key requires bars. The card also leaves the meaning of the arrows unspecified. |
| s06-X117f | Stone Hill bars represent 16, 6, 12, 2 days at 2 per unit. Cover kept 5, 5, 4 dry versus 1, 1, 2. Its cost of 7 meets the limit. Heavier rain untested. | Labeled bars at 16, 6, 12, 2 by twos. Cover meets the goal each time within the limit. Give one limit of the evidence. | PASS | Bar lengths are 8, 3, 6, 1 units. The third covered trial meets the goal exactly. |
| s06-E1 | Average °C by season, spring 16, summer 26, autumn 32, winter 20. | Four supplied temperatures in season order in a labeled table. | PASS | Each value is paired with its season and temperature unit. |
| s06-E2 | Rain-or-snow days and usual wind from, by season. Spring 6 north, summer 8 north, autumn 2 west, winter 4 east. | Counts 6, 8, 2, 4 and most frequent winds north, north, west, east. | PASS | Both columns match the four 30-day samples. |
| s06-E3 | Spring through winter, bars of 3, 4, 1, 2 units at 2 days per unit. | Bar values 6, 8, 2, 4 days with rain or snow. | PASS | Each bar reads the correct count on the chosen scale. |
| s06-E4 | Seasons down the left, days with rain or snow across the bottom, with equal ticks at 0, 2, 4, 6, 8. | Both axes labeled, scale stated and used. “No scale on the side” is classified as wrong. | FAIL | My horizontal graph has the numeric scale along the bottom. The wrong-answer note treats lack of a side scale as lack of any scale. |
| s06-E5 | Summer averaged 26°C versus winter's 20°C, with 8 versus 4 rain-or-snow days. The usual wind came from north versus east. | Compare all three measures. The positive sample says summer “has more rainy days.” | FAIL | The station combines rain and snow. The sample claims a rain-only comparison the data cannot establish. |
| s06-E6 | I would expect a warmer summer with more rain-or-snow days. A particular day or a new sample could differ. | A qualified expectation and a limit such as a day that differs. | PASS | The answer ties the expectation to the samples and leaves room for variation. |
| s06-E7 | The atlas describes M's and N's seasonal temperatures. The station counts rainy July days over 30 years. | Name both sources and use evidence from each. | PASS | The regional descriptions in the same work name each card and use its evidence. |
| s06-E8 | M is warm all year and had 14 to 26 rainy July days. | Warm year-round and 14 to 26 rainy July days. | PASS | The description uses one fact from each source. |
| s06-E9 | N has cold winters and mild summers, with 1 to 9 rainy July days. | Cold winters, mild summers and 1 to 9 rainy July days. | PASS | The full range belongs to N. |
| s06-E10 | M had more rainy July days. Its range also spanned 12 days versus 8 for N. | M is wetter in July. The key also awards the point for N having a greater seasonal temperature swing. | FAIL | The fresh card asks for a comparison of the ranges. A statement about temperature alone never compares the rainy-day ranges, and no temperature ranges were measured on the cards. |
| s06-E11 | Selected July counts were 15, 23, 19 for M and 3, 8, 5 for N. Counts vary across years. | Use the selected years to show variation. The positive sample says “They change each year.” | FAIL | Three selected years cannot establish a change every year. |
| s06-E12 | A dry July day in M could still fit its record. One day's weather cannot establish the many-year climate. | Distinguish one day's or one year's weather from climate. | PASS | The example is identified as a possibility. It needs no invented observation. |
| s06-E13 | The screen has merit. At least 7 of 9 stayed every time, at 12 tokens within 13. | A merit claim linked to the goal of at least 7 of 9 markers. | FAIL | The card says the screen “protects” the area. The class score sheet can award the claim point for repeating that verdict without checking the goal. `courses/science-grade-3/u06-4/item-h-fresh-card.md:15`, `courses/science-grade-3/u06-4/score-sheet.md:35`. |
| s06-E14 | With screen 7, 8, 7 stayed. Without it 2, 3, 2 stayed. | Use repeated counts from both conditions. | PASS | Both sets count markers kept in place. |
| s06-E15 | 12 tokens is 1 below the limit of 13. | Compare the 12-token price with the 13-token limit. | PASS | The design fits the budget. |
| s06-E16 | 7, 8 and 7 all meet the goal of at least 7 of 9. | Check the goal separately for every trial. | PASS | The first and third trials count as successes at the threshold. |
| s06-E17 | The screen sheltered the markers. Only 2, 1, 2 blew away versus 7, 6, 7 without it. The wind still blew. | Less wind reaches the markers, fewer move, and the wind still blows. | PASS | The counts identify the harm reduced. The explanation keeps the wind in the model. |
| s06-E18 | Stronger wind and a full-size waiting area were untested. | One untested condition, such as stronger wind or a real waiting area. | PASS | Either example earns the point. |
| s06-X113 | No. Eleven exceeds the previous high of 9, but one unusual July is too little to show a climate change. | No. One July above the earlier 3 to 9 is insufficient. Wrong-answer feedback calls this July one of the 30. | FAIL | The stem says 30 Julys came before this one. Including this July gives 31 observations. |
| s06-X113b | Scorched benches fell from 7 to 2 for 5 tokens within 6. Performance on a hotter day is unknown. | Less scorching within budget. The steps specifically require saying that real playgrounds are not proven safe. | FAIL | A child can name a valid limit, such as hotter conditions, and still miss the only limit the scoring step names. |

## Blocking faults

1. **s06-X100. A valid one-day graph can be marked wrong.** A child can write “one cloud = 1 rainy day” first and draw 9, 3 and 6 clouds. The positive key permits this. The wrong-answer note assumes a scale of 2, and the day directions call one picture per day an error.
   - `data/plans/science-grade-3/wrongs.csv:475`. Replace `shown` with “My key says one cloud is 2 rainy days. I drew 9 clouds for May.” Replace `note` with “Nine clouds at 2 days each show 18 days. May had 9 rainy days.”
   - `data/plans/science-grade-3/items.csv:657`. Use the same wording for the wrong sample.
   - `courses/science-grade-3/u06-1/d100.md:45`. Replace the “Look for” and “Error A” sentences with “For (a), check the child's own key or scale. The graph must show 9, 3 and 6 rainy days. A key of one cloud for 1 day works. For (b), the answer is 8 rainy days. Mark error A when the marks disagree with the child's stated key or when the child counts the lines instead of reading the scale.”

2. **s06-E4. The wrong-answer note rules out a horizontal bar graph.** A horizontal number axis with a stated scale meets the main key and the class score sheet. Its vertical axis carries season names.
   - `data/plans/science-grade-3/wrongs.csv:521`. Replace `shown` with “My graph has season names but no numbers or scale to tell how many days each bar shows.” Replace `note` with “The reader needs a scale on the number axis. That axis can run across or up the page.”
   - `data/plans/science-grade-3/items.csv:714`. Use that same wrong sample. Add this correct sample to show the other orientation. “Seasons down the left. Days with rain or snow along the bottom, marked 0, 2, 4, 6, 8 at equal spaces.”

3. **s06-X113b. The scoring steps exclude valid limits of the test.** A child who gives the bench counts, the cost and “we didn't try it on a hotter day” has answered both parts. Only a statement about real playground safety appears in the second scoring step.
   - `data/plans/science-grade-3/items.csv:790`. Replace `steps` with “uses the model results and the token limit to explain what the sail did | gives one limit of the test, such as hotter weather, another kind of sail, or how well it would work on a real playground”.
   - `courses/science-grade-3/u06-4/d113.md:54`. Replace the part (b) look-for with “(b) fewer model benches were scorched, the cost fits the limit, and the child names one thing the trial cannot tell us.”
   - `courses/science-grade-3/u06-4/cards-exit-114.md:23`. Replace the final question with “(b) What did the shade-sail test show about the benches and the cost? Name one thing that test could not tell you.”

4. **s06-X104. The rubric demands more atlas details than the question does.** “R is hot all year, and the station counts 1 to 4 rainy days per month” uses both cards exactly as directed. A child could also choose the atlas's dry map area as the atlas evidence.
   - `data/plans/science-grade-3/items.csv:690`. Replace `steps` with “uses an accurate atlas detail about R, such as hot all year or in a dry part of the map | includes the station's 1 to 4 rainy days each month in the same description”.
   - `courses/science-grade-3/u06-2/d104.md:49`. Replace the look-for and error D sentences with “Look for one atlas detail about R and the station's 1 to 4 rainy days per month. Mark error D when the response uses only one card.”

5. **s06-X106. The station's counts have no clear time unit.** Seven months below freezing in 30 years and seven in a usual year describe different climates. The station gives the number of wet months, with no measurement of total rainfall.
   - `courses/science-grade-3/u06-2/cards-exits-103-107.md:27` and `data/plans/science-grade-3/items.csv:693`. Replace the station description with “The station kept records for 30 years. In a usual year, 7 months are below freezing and 2 months are wet. This year there were 3 wet months.”
   - At `items.csv:693`, replace the model answer and positive sample with “M is a cold, high plateau where a usual year has 7 months below freezing and only 2 wet months.” Replace `steps` with “describes the cold plateau from the atlas | uses the station's 7 months below freezing and 2 wet months in a usual year”.
   - `courses/science-grade-3/u06-2/d106.md:49`. Replace “M is cold and dry, from both cards (7 months below freezing, 2 wet months)” with “M is a cold plateau with 7 months below freezing and 2 wet months in a usual year”.

6. **s06-E13. The child is given the verdict, and the two scoring directions set different thresholds.** The card says the screen “protects” the area before the trials. The score sheet asks only for a merit claim, while the item key requires a claim supported by the seven-marker goal. The same bare “yes” could receive two different scores.
   - `courses/science-grade-3/u06-4/item-h-fresh-card.md:15`. Replace the first sentence with “The class tested a wind screen beside a model waiting area.”
   - `courses/science-grade-3/u06-4/score-sheet.md:35`. Replace the criterion with “13. Makes a claim about the screen and uses the trial results to say whether it met the goal of keeping at least 7 of 9 markers in place.”
   - `courses/science-grade-3/u06-4/d116.md:61`. Replace the sentence frame with “My claim about the screen is ___. The trial results that helped me decide were ___. The trials did not test ___.”

7. **s06-X111. The prompt gives away one of the decisions being scored.** “Say why the solid roof does not” eliminates a design before the child uses its results and price. The oral question about the framed net follows the independent written response on day 111.
   - `courses/science-grade-3/u06-3/cards-exits-108-112.md:27` and `data/plans/science-grade-3/items.csv:701`. Replace “Which design has merit? Say why the solid roof does not.” with “How many squares cracked with the solid roof, and what did it cost? Use the goal and the limit to choose the design that has merit. Explain your choice.”

8. **s06-X114. The card permits a graph the key excludes, and the arrows have no named endpoints.** Four symbols and two symbols with a key of 2 days is a correct graph of the rain counts. “Draw arrows for the shelter” could also mean arrows showing wind direction, which the child has just put in a table.
   - `courses/science-grade-3/u06-4/cards-exit-114.md:15` and part (a) at `data/plans/science-grade-3/items.csv:706`. Replace the graph and comparison directions with “Draw a bar graph of the rainy days. Label both axes and count by 2 days on the number axis. Compare spring and summer temperatures, rainy days and wind directions.”
   - `courses/science-grade-3/u06-4/cards-exit-114.md:17` and part (b) at `items.csv:706`. Replace part (b) with “Draw arrows from the wind to the shelter and then to what happens to the markers. Use the goal, trial counts and cost to decide whether the shelter has merit. Name one thing the trials did not test.”
   - `items.csv:706`. Add this scoring step for the drawing. “uses arrows or a labeled drawing to connect the wind, the shelter and the change in markers moved”. For work already completed under the original wording, add “Accept a correctly labeled picture graph with one symbol for 2 rainy days.”

9. **s06-X112c. The key credits an observation as something the trials could not show.** The fastening was tested in wind. “Wind still happens” alone answers a different question. A valid response about stronger wind already earns credit.
   - `data/plans/science-grade-3/items.csv:705`. Replace `answer` with “The three trials do not tell us whether the fastening would hold in stronger wind. Teacher note: ask 3 to 4 children.” Replace `steps` with “names one thing the trials did not test, such as stronger wind, a different roof, or how the fastening holds up over time”.
   - `courses/science-grade-3/u06-3/d112.md:43`. Replace “wind still happens, or stronger wind was not tested” with “for the last question, names an untested condition, such as stronger wind”.

10. **s06-E5. The positive sample changes what was measured.** Eight summer days and four winter days had rain *or snow*. The card never separates those counts. We cannot count rain-only days for either season.
    - `data/plans/science-grade-3/items.csv:715`. Replace the positive sample with “In these samples, summer averaged 26°C and winter averaged 20°C. Summer had 8 days with rain or snow and winter had 4. Wind came most often from the north in summer and the east in winter.”

11. **s06-E10. The key awards the range-comparison point for an answer about a different quantity.** The fresh card asks children to compare the ranges. Its measured ranges are rainy July days. The atlas gives qualitative seasonal descriptions. A response comparing the widths of the rain ranges is also valid.
    - `data/plans/science-grade-3/items.csv:720`. Replace `answer` with “Compare the July rain records. For example, M's lowest count of 14 rainy days is higher than N's highest of 9. Also accept that M's counts are farther apart, 14 to 26 compared with 1 to 9. Score 1.” Replace `steps` with “(1 point) makes a correct comparison using the two July rain ranges”.
    - `courses/science-grade-3/u06-4/score-sheet.md:29`. Replace the criterion with “10. Uses the July rainy-day ranges to compare M and N.”

12. **s06-X107 and s06-E11. The positive samples claim a change every year.** The range and selected counts show that some years differed. No sequence for every consecutive pair of years is given. For T there are only 15 possible whole-number counts from 11 through 25 for 30 Septembers.
    - `data/plans/science-grade-3/items.csv:695`, s06-X107. Replace the positive sample with “T is warm all year. In the 30-year record, September had as few as 11 rainy days and as many as 25.”
    - `data/plans/science-grade-3/items.csv:721`, s06-E11. Replace the positive sample with “In three selected Julys, M had 15, 23 and 19 rainy days. N had 3, 8 and 5. Each region had more rainy days in some Julys than in others.”

13. **s06-X113. The wrong-answer feedback miscounts the Julys.** The child compares this July with 30 earlier Julys. The main answer is correct, but the feedback puts this July inside that earlier set.
    - `data/plans/science-grade-3/wrongs.csv:531`. Replace `note` with “This July's 11 hot days are above the highest count in the 30 earlier Julys. One new July is too little to show that the usual pattern changed.”

## Small faults

- `data/plans/science-grade-3/items.csv:702`, s06-X111b. “A net with frame and slope cracked 2, 3 and 2 squares” makes the cover sound like the cause of the damage. Use “With the framed, sloped net in place, hail cracked 2, 3 and 2 squares in three model tests.”
- `courses/science-grade-3/u06-4/item-c-fresh-card.md:23`. “Show how the years change” leaves out the measurement. Use “Use the selected years to show how the number of rainy July days can change.”
- `courses/science-grade-3/u06-4/item-h-fresh-card.md:23`. For grade 3, replace “Annotate the hazard model” with “Add labels and arrows to your drawing.”

## Exposed before reveal

The blind materials displayed directions for the adult preparing or administering the cards. The day 117 view was explicit about which two questions go on a child's quarter sheet, which other questions the adult reads to groups, and how long to allow. This is the reason for EXPOSED. The answer values, teacher scoring criteria and wrong-answer feedback used in the comparison were first opened after the answers were locked.

| Affected items | File and line shown before reveal | Adult text visible |
|---|---|---|
| s06-X98b, s06-X100, s06-X101, s06-X102 | `courses/science-grade-3/u06-1/cards-exits-98-102.md:11`, reproduced at `packet.md:266` | Directions about printing the footer and reading each card aloud once. |
| s06-X103, s06-X104, s06-X106, s06-X107 | `courses/science-grade-3/u06-2/cards-exits-103-107.md:11`, `packet.md:292` | The same preparation and read-aloud directions. |
| s06-X109, s06-X110, s06-X111, s06-X111b, s06-X112c | `courses/science-grade-3/u06-3/cards-exits-108-112.md:11`, `packet.md:318` | The same preparation and read-aloud directions. |
| s06-X114, s06-X113, s06-X113b | `courses/science-grade-3/u06-4/cards-exit-114.md:11` and `:21`, `packet.md:344` and `:354` | Directions for administering the Marlow and Harlow cards. |
| s06-E1, s06-E2, s06-E3, s06-E4, s06-E5, s06-E6 | `courses/science-grade-3/u06-4/item-w-fresh-card.md:11` (view line 3) | Production directions about the footer, artwork and names. |
| s06-E7, s06-E8, s06-E9, s06-E10, s06-E11, s06-E12 | `courses/science-grade-3/u06-4/item-c-fresh-card.md:11` (view line 3) | The same production directions. |
| s06-E13, s06-E14, s06-E15, s06-E16, s06-E17, s06-E18 | `courses/science-grade-3/u06-4/item-h-fresh-card.md:11` (view line 3) | The same production directions. |
| s06-X117f | `courses/science-grade-3/u06-4/recheck-cards-117.md:9` and `:11` (view lines 1 and 3) | The heading identifies the task as unscored. The adult directions specify assembly, group assignments and timing. |

The E1 through E18 direction “Scored from today's work. Write nothing here.” appears on student pages at `d115.md:89` through `:94`, `d115.md:110` through `:115`, and `d116.md:97` through `:102`. It directs the child to leave those spaces blank. The two student-facing cues that affect scoring are identified in the item table and blocking faults.

## Refused by keyread

None. All 13 requested views returned content.

## Held back

None. The held-back list in `reveal.md` was empty.

## Not checked

This review covers the 35 named items. The day 115 and 116 student pages showed the practice prompts as placeholders. I used the three fresh student cards for the blind solutions. I did not open the separate ledger rows for those practice prompts or assess their wording. Printed copies and actual read-aloud delivery were not observed.
