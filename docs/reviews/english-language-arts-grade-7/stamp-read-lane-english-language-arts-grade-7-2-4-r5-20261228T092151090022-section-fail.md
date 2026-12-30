STATUS: FAIL
Line: section english-language-arts-grade-7 2.4

I read the complete section plan, all four pieces, the unit plan, the relevant course rules, source texts and CSV rows. The writing sequence preserves the five narrative components and builds toward the informative product. Two faults remain. The short day 46 loses a required source, and day 47 does not reserve the promised repair time. The section needs a fix round before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u02-4.md:49,125 | FIRM | timing | Field 4 promises a five-minute opening contrast for a common miss and five separate independent minutes for a smaller need. `handbacks.csv:91` reserves five minutes for X46. The opening spends 75 seconds reading the assignment, 45 returning papers and checking headings, and 180 planning. Even counting the entire heading check toward repair gives 225 seconds, 75 short. The same conflict survives both shorter paths. No separate five-minute small-group repair is specified. | Make the entire opening an H repair when needed. Start with the returned preview and heading mismatch, use the assignment read-aloud to demonstrate matching the promised parts, and have writers repair and test their own headings. For smaller needs, reserve the first five evidence-planning minutes for coaching while everyone else tags evidence. Specify both branches on day 47. |
| u02-4.md:103,108 | FIRM | lost | `days.csv:47` explicitly requires both g7-u2-02 and g7-u2-01. On the 40-minute common-repair path the plan expressly drops A3, the only federal selection used that day. The remaining feature and course model cannot supply that reading. The scope and sequence, line 255, protects the original anchor on the shorter route. | Keep A3 sentence 3. Read it beside the model’s distance statement during Teach. Its 22 prose words take about 11 seconds at the course allowance. Substitute that comparison for the repeated explanation of distance. Retain the four organizing strategies, Show, repair, reading and exit. Update d046.md:85 identically. |
| u02-4.md:81–83 | SOFT | engine | Partners precedes individual drafting without the reason required by `ENGINES.md:72` and `LESSON-DAY.md:185–186`. The sequence itself is permitted. | State that the private accuracy and expression reread comes first so writers can hear the original interruption before changing its viewpoint. |
| u02-4.md:122,128–129 | SOFT | engine | The five-minute Partners part explicitly prohibits exchange or joint decisions. Its actual work is individual organization. The surrounding individual minutes already meet I3. | Call these five minutes optional individual source-table work and combine them with the adjacent solo planning allocation. Alternatively, have each partner trace one source location and give private feedback, keeping the remaining minutes individual. Match the day and `drop_first` line. |
| items.csv:193 | SOFT | key | X46 uses vertical bars inside the meeting chart sample. `lesson.py:2553,2686` splits samples at every vertical bar, so the home and teacher versions separate individual chart cells into apparent answer samples. The actual scoring criterion remains sound. | Replace the chart's internal separators with prose or commas. Keep just one vertical bar between the meeting and nonmeeting samples. |

Counts: 2 FIRM, 3 SOFT

Data fixes for the lead:

- `items.csv`, `s02-X46`, `samples` cell. Replace `Before | crop | sale. After | grass | lasting cover.` with `Before, crop for sale. After, grass for lasting cover.` Preserve the final separator before `Farms, government, grass.`
- `handbacks.csv`, `46,47,s02-X46`, retain the five-minute warm-up for a common H miss. Give smaller H misses a conditional five-minute `own` row during evidence planning, with the two routes explicitly mutually exclusive. Preserve the private cue.

For the layer above: `s02.md:222` still identifies the original NRCS editions. The actual `g7-u2-01.md:14,59–60`, `sources.csv:10–11` and `ela-texts.csv:683` identify alternate federal editions after the original links refused access. Update the unit source descriptions and passage boundaries to the registered [USDA history, page 1](https://danr.sd.gov/Conservation/docs/HistoryConservationDistricts/111%20USDA%20NRCS.pdf) and [Rainford biography](https://www.farmers.gov/blog/dr-hugh-hammond-bennett-sparked-creation-conservation-agency). Both support the work here. The section should retain its registered selections.

For the layers below:

- Carry both FIRM corrections into d046.md and d047.md.
- Repair the day 45 opening conflict reported below.
- The receiving plan `u02-5.md:81–85` currently gives day 48 only one five-minute coaching interval. Implement the two distinct conditional intervals promised by `u02-4.md:130` and `handbacks.csv:92,106`. The common-miss route needs seven opening and 34 drafting minutes. The other route retains two opening and 39 drafting minutes. Day 48 itself is unwritten.

Checked / not checked:

- Read `lessons.txt` first, the complete section and unit plans, opener, scene map, informative guide and planning sheet, relevant course rules, item and error records, materials, source records, ledger and handbacks.
- Verified the five day 53 narrative components against `s02-A16` through `s02-A20` and the revised-scene requirements in `s02.md:112–123`. The student map asks for each component without printing a completed scene.
- Verified cloud height and speed against the [National Weather Service account](https://www.weather.gov/ddc/BlackSunday1935), grain movement against [Principles of Wind Erosion and its Control](https://www.ars.usda.gov/ARSUserFiles/30200525/419PrinciplesofWinderosionanditscontrol.pdf), and the land purchase and restoration against the [Encyclopedia of the Great Plains](https://plainshumanities.unl.edu/encyclopedia/doc/egp.pe.022.html).
- Both requested dayshape reports produced no finding for this section or its days. The frame check returned zero failures.
- The normal lesson check stopped because the sandbox had no usable temporary directory. The non-rendering retry reported zero failures for the three days. Direct non-rendering checks of all four pieces also returned zero failures. The repository-wide retry had not finished at reporting time. Printed fit remains unverified.
- The anticipated errors are marked from memory in the plan. No historical finding above rests on memory. Classroom timing is calculated, untested.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:english-language-arts-grade-7:2.4": {"courses/english-language-arts-grade-7/u02-4/guide.md": "acdc6a4a9b81edcd", "courses/english-language-arts-grade-7/u02-4/opener.md": "d71ea8d2768eb98f", "courses/english-language-arts-grade-7/u02-4/plan.md": "24b61afc61b61ad9", "courses/english-language-arts-grade-7/u02-4/scene.md": "6db3dac058494c1c", "docs/courses/english-language-arts-grade-7/u02-4.md": "713d63c4a0cac479"}} -->
