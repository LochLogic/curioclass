STATUS: FAIL
Line: days world-geography-and-ancient-civilizations-ii 78-81

I read days 78 through 81 in full and in order, including the student and home paths, and traced the incoming and outgoing hand-offs. All four days have their required engine parts, visible retrieval, individual response checks with teacher action, sufficient protected solo minutes and individual exits. One shared FIRM concerns answer disclosure on the generated display path. I counted it once at its first occurrence. The separate problem with the E81 blank key is counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d078.md:30–32`, `d079.md:30–36`, `d080.md:31–33`, `d081.md:31–37` | FIRM | key | The warm-ups call for an early answer reveal, but the generated warm-up answer screen combines all the referenced practice answers. `lesson.py:2938–2965,3090–3095` groups these rows. On 78 revealing the trail answer also supplies the upcoming island and zero answers. On 79 `s07-P79-9` displays both route distances, including the later Route 2 retry, and the screen supplies the upcoming coordinate-order answer. On 80 the Cedar reveal supplies the upcoming density answer. On 81 `s07-P81-9` and `s07-P81-10` give both the first attempt and the later retry in their answer cells. These are answers to the same questions students have yet to attempt. They defeat the promised retrieval or fresh retry on the display path. | In all four warm-ups explicitly prohibit showing the combined answer screen until every included question and retry is complete. Give the scheduled early corrections orally from the private key, covering later answers. On 79 and 81 give only the first route, distribution or detour answer at the first reveal. Hold the second answer through the actual Teach or small-group retry. Apply the same sequencing to the parent instructions for the combined items. |
| `d079.md:50–52` | SOFT | engine | Students outside the repair group answer `s07-P79-10` immediately before `s07-P79-7`. Both require the same two observations about the same road. The preliminary task substantially reduces the new reasoning in the thirteen-minute block for those students. They still produce their own first inference, so this is a weaker independent task rather than a supplied answer. | Give the preliminary group a different boundary-reading task. Have them compare the positions of Elm and Hill within the frame and determine what the missing district line would hide about those cities. Reserve the road crossing for `s07-P79-7`. |
| `d080.md:39–53` | SOFT | content | The teacher models cart access and seasonal heating, but the mild-climate connection to farm production is mostly left for independent inference. The exit requires that connection alongside transport, food and population size. Prior instruction provides a foundation, so this is not an untaught step. | During the existing shelf comparison, add one explicit causal link using that fictional case. Explain that a longer period of suitable warmth can allow crops more time to grow when water is available. Preserve the unseen inlet and Nantes evidence. |
| `d081.md:39,53` | SOFT | lost | The day's symbol review addresses the supporting question in substance, but the page does not explicitly return to the dated question-board entry as section plan lines 159 and 173 intend. The independent map directions require title and north, while the `s07-P81-6` look-fors omit both. | Reopen the day 78 symbol question during the existing two-minute review. Include title and north in the map verification alongside scale, feature placement and key. |

**Counts:** 1 FIRM, 3 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 78 | 1 | 0 |
| 79 | 0 | 1 |
| 80 | 0 | 1 |
| 81 | 0 | 1 |
| **Total** | **1** | **3** |

The shared disclosure finding is counted on day 78 and requires correction on all four days.

**Data fixes for the lead:**

- No CSV change is necessary to resolve the FIRM if the teacher and parent explicitly withhold the combined answers.
- For the optional day 79 improvement, change `items.csv` row `s07-P79-10`, stem to “Imagine the dashed line inside Luma disappears. What could you still tell about Elm and Hill? What could you no longer tell about their districts?” Update `answer`, `steps` and the meeting sample to accept that both cities remain inside Luma but their placement in different districts can no longer be established. Keep the existing country-boundary misconception in `wrongs.csv` and update its correction to refer to the two city marks. Increment the item version.
- For the optional day 81 improvement, add “Include a title and show north” to the required look-fors and meeting sample of `items.csv` row `s07-P81-6`. Retain all existing geographic and inset requirements. Increment the item version.

**For the layer above:** None. The E81 piece correction belongs to the section report.

**Checked / not checked:**

- **Mechanical checks.** `dayshape.py shape` confirms `sources` on 78, 80 and 81 and `explicit` on 79. Both verbose reports returned zero deviations. `frame.py check` returned zero failures. The filtered lesson check returned zero failures and informational notes about plan metadata numbers 20 and 21. Chrome printing was disabled for the read-only check.
- **Engine and timing arithmetic.** The following budgets include the short route. Every shortened day drops only Partners.

| Day | Warm-up | Teach | Together | On your own | Partners | Exit | Full / short |
|---|---|---|---|---|---|---|---|
| 78 | 1 + 4 + 3 | 4 + 2 + 3 | 0.5 + 0.5 + 1 + 0.5 + 2 + 0.5 | 5 + 13 | 2 + 2 + 1 | 5 | 50 / 45 |
| 79 | 1 + 4 + 3 | 5 + 3 | 0.25 + 0.5 + 3 + 0.25 + 2 | 5 + 13 | 2 + 2 + 1 | 5 | 50 / 45 |
| 80 | 1 + 2 + 0.5 + 1.5 + 3 | 5 + 2 + 2 | 0.5 + 0.5 + 1 + 0.5 + 2 + 0.5 | 5 + 13 | 2 + 2 + 1 | 5 | 50 / 45 |
| 81 | 1 + 4 + 3 | 5 + 2 + 1 | 0.25 + 0.5 + 3 + 0.25 + 2 | 5 + 4.5 + 2.5 + 1 + 5 | 2 + 2 + 1 | 5 | 50 / 45 |

- **One adult.** Thirty two-second scans take 60 seconds. Two rounds of thirty three-second scans take 180 seconds. Thirty ten-second checks take five minutes while students continue writing. The day 79 smaller group allows 120 seconds to write, 150 seconds for ten checks and 30 seconds to correct. Fifteen pairs work simultaneously. Each exit allows 15 seconds to switch, 240 seconds to answer, 15 seconds to pass and 30 seconds to collect six stacks. Preparation is six plus three minutes. Evening marking is 30 × 20 seconds on 78 and 79 and 30 × 40 seconds on 80 and 81. These budgets have little spare time but no demonstrated arithmetic overrun.
- **I1–I4.** The trail, map margins, coordinate order, dot counts and competing causes provide retrieval. The mandated `Show:` lines and responses occur at `d078:44–46`, `d079:44–46`, `d080:45–47` and `d081:45–47`. Each protected solo block retains thirteen minutes after grouping. Day 79 has fourteen combined Teach and Together minutes, within its required range. The display disclosure finding affects the validity of some retrieval and retry evidence.
- **Reading and home paths.** The lesson check counted 191, 207, 199 and 290 student-page words. The additional workshop and case counts were respectively 69 + 23, 85 + 26, 137 + 38 and 101 + 32. The four exit stems add 20, 18, 18 and 16 words. Day 81's all-options total is 439, but only assigned repairs are read. The longest assigned repair combination removes at least 92 words, before excluding the two reports read aloud. The required paths fit the 400-word cap with the specified oral directions. Home totals are 35, 35, 36 and 35 minutes, with 116, 127, 131 and 141 words.
- **Hand-offs.** Checked day 77 lines 143–145 and the section opener's alternate ordering, all four Tomorrow blocks, `handbacks.csv` rows 143–150, and day 82 lines 31–37 and 51. The slips, linked corrections, smaller-group routes and subsequent map-to-longitude transition have receiving slots. The Route 2 and distribution retries need the answer protection described above.
- **Safety and access.** No required personal disclosure, unsafe handling or compulsory public correction found. Checked the paper, written-exchange, enlarged-copy, reader and scribe routes. No classroom trial or rendered-image quality review was performed.

**Exit and check evidence, item by item**

| Item | Where the required knowledge and operation are taught | Answer search and result |
|---|---|---|
| `s07-X78` | `d078.md:36–38,42–46,86` teaches the river and range conventions, a downstream course past a nearer bay, and following a channel to its outlet. | Checked the teacher model, island, practice window, map card, student questions, home prompts and Forks. The teaching card stops inland on the Rhine. The new crop supplies evidence for tracing. No completed Rhine trace or response is supplied. |
| `s07-X79` | `d002.md:39` models estimation between coordinate ticks. `d079.md:32,38,42–46,52,86` teaches coordinate order, national roles, compass reference and extending a text. | Checked Luma, the two pond repairs, student prompts, partner work, home directions and Portugal. The Lisbon point supports approximately 39° N, 9° W. Its star and position support the stated role and direction. No completed Lisbon sentence is supplied. |
| `s07-X80` | `d029.md:39–43` connects climate, farm work and population while distinguishing counts from causes. `d070.md:40–46` revisits ports, irrigation and river access. `d080.md:33,39,43–47,51–53,87` supplies the density, shelter, navigability, water, food and population reasoning. | Checked the freight and farming accounts, invented panels, map card, oral model, practice keys, home directions and Inlet. The coast requires a new synthesis. The Nantes count is correctly separated from the invented settlement. No completed explanation is present. |
| `s07-X81` | `d078.md:36–46` establishes feature identities and symbol use. `d080.md:33,39,53` establishes counts, passes and limits on causal claims. `d081.md:37–47,53,87` teaches distinct key marks, aligned layers, exceptions and an evidence-based qualification. | Checked both European references, the reverse outline, valley windows, farming notes, assigned repair cases, home directions and Crossing. The new line styles and separate crossing require reconstruction and inference. The route caption is evidence students must interpret. It does not supply the full explanation. The writing-space fault is recorded in the section report. |

- The four exits were checked for teaching coverage and answer exposure individually. I also checked the practice rows against their maps and the section's reservation of assessment items 1–3. This was a contributor page read, not a blind key read or a final read.
- External verification and its limits are recorded in the section report. No finding relies on memory of prior reviews.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-ii:78": {"courses/world-geography-and-ancient-civilizations-ii/u07-1/d078.md": "76a6023c7bee7175"}, "day:world-geography-and-ancient-civilizations-ii:79": {"courses/world-geography-and-ancient-civilizations-ii/u07-1/d079.md": "1713f6c16ec1ab70"}, "day:world-geography-and-ancient-civilizations-ii:80": {"courses/world-geography-and-ancient-civilizations-ii/u07-1/d080.md": "6f21d1739201b512"}, "day:world-geography-and-ancient-civilizations-ii:81": {"courses/world-geography-and-ancient-civilizations-ii/u07-1/d081.md": "fd0408c9a74f3446"}} -->
