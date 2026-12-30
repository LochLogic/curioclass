STATUS: FAIL  
Line: days english-language-arts-grade-7 45-47

I read days 45, 46 and 47 in order, including their teacher, home and student pages, and traced their questions through the source files, earlier teaching, retained materials, feedback arrangements and receiving plans. All three days have genuine independent work, individual exits and teacher responses to visible student work. The day 45 check comes too late, as recorded in the section report. Three additional day-level FIRMs remain. The two writing days change the planned allocation, and day 45 incompletely receives the previous day's language repair.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d045.md:42-48` | FIRM | engine | The section assigns 35 minutes On your own at `u02-4.md:82`. The lesson gives 30 minutes independently and five minutes to Share, including two minutes with a neighbor or teacher. The written parts therefore disagree. `lessons.txt:7` excludes partner time from individual work. The required margin inspection also costs 30 × 10 seconds = 300 seconds, or five teacher minutes. | Restore the section's individual scene allocation, allowing for the shared pre-pair check specified in the section report. Make the pacing annotations individual work within that allocation. Inspect the margin notes over the final five independent minutes. Remove the required neighbor exchange and synchronize the drop instructions. |
| `d045.md:32-34,44` | FIRM | handoff | `d044.md:95` sends a sentence gap to a test of the actor **or relationship**. `u02-3.md:70-73` distinguishes function, relationship, attachment and actor. The receiving page only tells the group to locate support or test who acts. An E student who can already identify the actor receives no test of the relationship expressed by the clause. | Preserve the priority group. Give reading students a source-limit cue. Give D a phrase-or-clause function test, E a connector-and-meaning test, F a modifier-to-noun test and G an actor test, using each student's planning line. Check the corresponding repair in the draft. |
| `d047.md:41-55` | FIRM | engine | `u02-4.md:124` assigns 37 individual minutes, including 17 for selecting evidence and planning the chart. The day assigns 5 + 12 + 15 = 32 individual minutes, followed by five minutes of comparison. Even counting the opening's five planning minutes, the assigned evidence-and-plan sequence gets 5 + 12 = 17 minutes before comparison, against the unit's 22-minute allocation in `s02.md:326`. The shorter path deletes the comparison without restoring the missing planning time. | Restore the 17-minute evidence-and-chart block between five minutes of revision and 15 minutes of reading. Use any extra comparison as an optional individual check after the complete plan. Keep both conferences and revision. Synchronize the day heading, drop instruction and section block. |
| `d045.md:38-40` | SOFT | timing | The second reading turn has 123 prose words in story paragraphs 13 to 16. At the course allowance of approximately 120 words per minute, that is 61.5 seconds before a pause or changeover. The first turn has 106 words. The uneven split leaves little room for expressive rereading. | Balance the two selections at a natural sentence boundary and have students locate both starting points before the four-minute routine. Preserve private feedback for both readers. |
| `d045.md:52-54`; `items.csv:192` | SOFT | key | `s02-X45` has an empty `answer` and its `samples` cell starts with an empty meeting example. The generated key consequently prints only the failing example. Its look-fors also omit the required invention label. The successful example exists at `u02-4.md:33`. The remaining criteria are usable, so this does not establish that a correct response would be rejected. | Populate both the answer and the meeting half of `samples` with the private example from the section plan. Add the invention label, time, place and characters to the first look-for. Preserve the existing flexibility on length. |
| `d046.md:33,104`; `items.csv:278` | SOFT | other | The student page is displayed, while `s02-P46-1` asks every student to circle a word. Students have notebooks, but the page never tells them to copy the four-word sentence or write the selected word there. | Say “Copy the four-word sentence in your notebook and circle your choice,” or change the practice stem to ask for the chosen word in the notebook. |
| `d046.md:51-53` | SOFT | one-adult | The teacher is assigned the whole five-minute annotation interval with the smaller scene group, then asked to check each writer's source location. Even a two-second scan of 30 locations adds 60 seconds. The following 15-minute block has capacity for that minute after eight one-minute conferences. | Explicitly place the one-minute location scan at the beginning of the reading interval. Use the remaining six nonconference minutes for the private draft returns and transitions. |
| `items.csv:193`; `d046.md:59-61` | SOFT | key | The E46 example uses vertical bars inside the chart and again between the meeting and failing samples. `scripts/lesson.py:2684-2686` splits every bar into a separate sample. The answer text remains accurate, but the generated sample list fragments one successful response. | Replace the chart's internal bars with commas or complete row descriptions. Keep exactly one sample separator between the successful and unsuccessful responses. |
| `d047.md:37-39,105-107` | SOFT | other | The student page is display-only, and the two alternatives to mark occur in the displayed question. The reused A1 text contains only one alternative. The page does not identify which physical surface supplies every writer's mark. | Have students underline the matching words directly in A1 and hold that line available for the scan. Use the displayed alternatives only as the question. |
| `d047.md:45,49,113-115` | SOFT | handoff | The student directions retain changes generally, but do not explicitly request the dated trial, both readers' comments and the reason a change helps the audience. These feed `s02-A21` and are stated in `u02-5.md:19`. | Carry the revised folder directions from `plan.md` into the assignment read-aloud and the student-page closing line. |

**Counts: 3 FIRM, 7 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 45 | 2 | 2 |
| 46 | 0 | 3 |
| 47 | 1 | 2 |

The section-origin findings are counted in the section report only. Day 46 still needs the restored informative-organization retrieval before a passing reread.

**Data fixes for the lead**

- `items.csv`, `s02-X45`, `answer` — copy the complete private meeting example from `u02-4.md:33`.
- `items.csv`, `s02-X45`, `samples` — use that same meeting example, followed by the existing separator and failing example.
- `items.csv`, `s02-X45`, `steps` — change the first look-for to “Invented-for-practice label, time, place, older viewpoint, characters and plausible speed effect.” Retain the other four look-fors and the existing no-counting-penalty direction.
- `items.csv`, `s02-X46`, `samples` — replace the internal chart separators with “Before, crop, sale. After, grass, lasting cover.” Retain one separator before “Farms, government, grass.”
- Make the `s02-P47-4` changes specified in the section report. No change to the three `days.csv` goals, error letters or scored requirements is needed.

**For the layer above**

See the section report for the source-edition and E47 repair-allocation discrepancies. No additional change to the unit plan is required by the three day-level FIRMs.

**Checked / not checked**

- **Mechanical checks.** Both day-shape reports completed without a finding on these days. The filtered `lesson.py check` stopped at the sandbox's unavailable temporary directory. The fallback frame check passed with zero failures. Direct `check_day` calls returned NOTE lines only. The course plan check returned no matching failures.
- **Engine and timing arithmetic.** The schedules below are the written schedules before correction.

| Day | Full classroom schedule | Written shorter schedule | Home | Individual floor |
|---|---|---|---|---|
| 45 | 5 + 4 + 30 + 5 + 6 = 50 | 5 + 4 + 30 + 6 = 45 | 5 + 4 + 25 + 6 = 40 | 30 ≥ 20 |
| 46 | 6 + 9 + 7 + 20 + 5 + 3 = 50 | 6 + 9 + 7 + 20 + 3 = 45 | 6 + 10 + 5 + 14 + 3 = 38 | 20 ≥ 10 |
| 47 | 5 + 3 + 2 + 32 + 5 + 3 = 50 | 5 + 3 + 2 + 32 + 3 = 45 | 5 + 5 + 5 + 12 + 10 + 3 = 40 | 32 ≥ 20 |

- **One adult.** Day 45's first scan costs 30 × 2 seconds = 60 seconds. A full second scan costs another minute. The section finding addresses its placement. Day 46 allows 120 seconds for 30 labels, four seconds per student. Day 47 allows 60 seconds for 30 marks, two seconds per student. Its initial 30-second response and 60-second scan leave 30 seconds for correction and a targeted recheck. The conference allocations are eight minutes out of 15 on day 46 and seven out of 15 on day 47. Folder preparation precedes class, and each exit reserves its last 30 seconds for collection.
- **Marking.** Day 45 requires 30 × 60 seconds for the draft cues plus 30 × 30 seconds for the exits, totaling 45 minutes as declared. Days 46 and 47 each require 30 × 20 seconds = 10 minutes. The written day 45 cue is returned during day 46 reading before the five-minute day 47 revision.
- **Reading load.** `lesson.words()` gives expanded student-page counts of 59, 74 and 96 words and exit stems of 48, 22 and 25. Day 45's two story turns total 229 words. Day 46's feature exit adds 47 words. Day 47's feature 15 and 18, A3 sentences 2 and 7, and B4 sentences 2 and 3 total 198 independently read source words. The directed map, model, guide and other specified read-alouds keep the required independent selections within the stated limits. Teacher prose counts are 718, 749 and 749. The latter two need replacement wording or cuts when corrected.
- **Exit and assessment evidence.** I checked the following separately for prior teaching and answers available to students.

| Question | Teaching located | Answer exposure and key check |
|---|---|---|
| `s02-X45` | `d021.md:38-52,114-116` establishes context, viewpoint and order. `d022.md:40,48` teaches purposeful speech and pacing. `d023.md:36-50` teaches varied signals and sensory detail. `d024.md:37-45` teaches reflection. `d038.md:36-46` and `d045.md:32-44,78` establish the historical boundary. | Checked story 9 to 16, the map, displayed practice, weather selections, oral prompts and home directions. The speed clause remains separate from the height-based kitchen draft. No completed speed incident is supplied to students. The private key needs the sample repair above. |
| `s02-X46` | `d046.md:37-47,51` models the preview, headings, organizing relationships and chart, then asks students to trace a source choice. | Checked the model, six-row guide, feature 4 and 5, A3, practice questions, home directions and feature 34. `d032.md:24,40` reserved paragraph 34 from analysis. Its factual change is the evidence students must organize. The finished preview and chart are absent from student materials. |
| `s02-X47` | `d046.md:39-47` teaches the preview and order. `d047.md:31-45,85` distinguishes quotation, paraphrase and explanation and locates supporting evidence. | Checked A1, A3, B6, the planning sheet, prior guide, practice questions, oral model and home directions. `d035.md:14` withheld B4 sentences 2 and 3. The source supplies the words students must quote, while the preview and arrangement remain theirs. The [USDA biography](https://www.farmers.gov/blog/dr-hugh-hammond-bennett-sparked-creation-conservation-agency) supports the key. |
| `s02-A16` | `d021.md:38-52,114`; `d045.md:32-44`; `scene.md:12-19`. | Checked the story, map, directions and revision cue. The situation is supplied appropriately. Students must construct the older perspective and order. |
| `s02-A17` | `d022.md:40,48`; `d045.md:32,44,48`. | The story demonstrates dialogue. No completed older-teller encounter is provided. The key requires a technique that develops events. |
| `s02-A18` | `d023.md:36,50`; `d045.md:34,78`. | The skill was taught. The current guide omits the full requirement, recorded as a section FIRM. No completed transition sequence is supplied. |
| `s02-A19` | `d023.md:38,46,50`; `d045.md:32-34`. | The story supplies observations, while writers select and integrate a sensation from the older perspective. No matching finished response is provided. |
| `s02-A20` | `d024.md:37-45,57`; `d045.md:34,78`; `d047.md:43`. | The map asks for a backward-looking thought without supplying a conclusion. The key requires reflection connected to the event. |

- **Hand-offs.** Checked day 44's Tomorrow, `handbacks.csv:85,89-92,100`, the day 48 receiving plan and the day 53 submission plan. Days 48 and 53 are unwritten in this checkout, so their eventual lesson-level reception remains unverified.
- **Safety and access.** The opener and teacher pages give appropriate notice of loss, illness and prejudice, avoid reenactment and personal disclosure, permit private responses and provide print, reading and dictation supports. No hands-on hazard or factually incorrect figure was found.
- **Limits.** Printed page and slip fit could not be rendered in the read-only sandbox. No classroom pacing trial or full independent blind key solve was performed. No factual verdict depends solely on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:english-language-arts-grade-7:45": {"courses/english-language-arts-grade-7/u02-4/d045.md": "6cca9160ab8c8116"}, "day:english-language-arts-grade-7:46": {"courses/english-language-arts-grade-7/u02-4/d046.md": "59ab66efe576f441"}, "day:english-language-arts-grade-7:47": {"courses/english-language-arts-grade-7/u02-4/d047.md": "e2aaa499f652c3e6"}} -->
