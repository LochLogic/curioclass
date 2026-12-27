STATUS: FAIL
Line: days physical-education-grades-k-to-2 171-180

I read days 171–180 in full and in order, including their home versions, student pages, linked pieces and all 36 associated item rows. Every normal schedule totals 30 minutes and agrees with its section block. The movement days have retrieval, a permitted Show with a teacher response, individual or partner practice under the movement engine, and an all-child exit. The check and response preserve separate evidence. Three additional FIRM handoff findings remain on days 171 and 173. The repeated section-level findings above are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d171.md:17–22,37–49,71–73,103` | FIRM | handoff | `s15.md:20` and `u15-1.md:14` promise the reason for stretching in unit 16's warm-up and cool-down beginning on 171. `ledger.csv:1716–1717` carries the stretch picture and `g2-stretch-why`. Section field 8, line 312, specifies the picture daily. The page recalls the movement from memory and directs a reach, but never retrieves or explains the reason. The other nine pages also omit the specified picture. | Bring the existing `u15-1/reach.md` picture into the reusable kit. During the moving portion of 171 recall that warmed muscles stretch more easily. At the slow reach recall that gentle stretching can help the body settle. Preserve both on the shortened route. Use the picture during daily warm-up or cool-down, removing it before independent evidence. Add the material and dependency to the affected headers and rows. |
| `d173.md:17–22,31,43–49` | FIRM | handoff | `u14-1/d160.md:106`, `u14-1.md:16` and `materials.csv:161` explicitly save each child's star-and-wish card for 173 and 235. Day 173 has the adult draw a new star and wish. It never retrieves the saved cards or uses their individual evidence. | Place each saved, folded `u14-1/reflection.md` card at its owner's spot before entry. Use the two-minute reflection interval for the heel taps, a brief private look at the earlier card and the two 45-second responses. Keep the cards for 235. Supply a blank equivalent for newcomers. Add the existing material and dependency to 173. |
| `d173.md:37–39` | FIRM | handoff | On the 64-session route, day 172 is omitted. `handbacks.csv:291` directs the day 171 response to 173, and `u16-1.md:124,167` provides private reminders plus the pattern repair. The page still directs the six ten-second reminders from the nonexistent day 172 step records. Its conditional replaces only the subsequent five-minute exercise. | Put the conditional before the first minute. When 172 drops, use the six day 171 second-mark observations for the reminders, then repair the whole pattern for five minutes and watch the corresponding independent retries. Otherwise use the existing day 172 route. |
| `d171.md:59–61` | SOFT | engine | The page specifies a whole-class repeat for many front-facing starts. The section's line 138 specifies a response for anyone facing front. The scan and later baseline support exist. | Add a quiet shoulder reminder and an empty-hand retry for the few before releasing the first group. |
| `d173.md:63–67,83` | SOFT | one-adult | The six individual explanations use `6 × 45 = 270 seconds`. The other children are asked to repeat their counter tests quietly for that entire interval. The task exists, but a single short test gives little variation for four and a half minutes. | Have the others alternate a pretend hit and miss, reset the pieces and test a different order against the same personal goal. Keep the teacher's six explanations and the original scored response. |
| `d175.md:37–43` | SOFT | handoff | The conditional returns the counter test when 174 drops, but the opening sentence still names 174's finish observations. The intended substitution is clearer in the section plan. | Explicitly route the first six reminders and five-minute repair to 173's counter evidence when 174 is omitted. |
| `d178.md:57–59,99` | SOFT | timing | The normal wall cycle uses all `6 × (15 + 15 + 15 + 15) = 360 seconds`. The folded route adds a distance change and finish comment without placing them inside those intervals. The section's optional practice allowance provides room, so a hard overrun is not established. | Assign the finish comment to the first practice interval and change marks during the first drawing visit. If the reset needs longer, explicitly move a minute from optional Groups to the six wall visits, giving ten extra seconds per group. |
| `d179.md:64–70` | SOFT | one-adult | A 45-second drawing period begins after each 30-second watch. Consecutive drawers overlap for 15 seconds. The page names a separate spot but does not specify how many private drawing places to prepare. | Set out two screened drawing places behind the line, with pencils, and alternate them. Preserve the 45 seconds and the teacher's separate observation sequence. |

Counts: 3 FIRM, 5 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 171 | 1 | 1 |
| 172 | 0 | 0 |
| 173 | 2 | 1 |
| 174 | 0 | 0 |
| 175 | 0 | 1 |
| 176 | 0 | 0 |
| 177 | 0 | 0 |
| 178 | 0 | 1 |
| 179 | 0 | 1 |
| 180 | 0 | 0 |
| **Total** | **3** | **5** |

Data fixes for the lead:

- `materials.csv:170`, material `stretch picture`, extend `used_days` to `164 165 166 167 170 171 172 173 174 175 176 177 178 179 180`. Append `stretch picture` to `days.csv` supplies for 171–180 and match the headers and `leans_on` paths.
- `materials.csv:161`, material `star and wish card`, extend `used_days` to `157 158 159 160 173`, retaining the existing reservation for 235. Append `star and wish card` to day 173's supplies and list `courses/physical-education-grades-k-to-2/u14-1/reflection.md` in its dependencies.
- Keep `handbacks.csv:291–294` intact. Correct the receiving instructions on the shorter route.
- No scored item, key, wrong-answer letter or progression change requested.

For the layer above: The shorter-period allocation requires the unit-plan decision recorded in the section report. No additional upstream changes.

Checked / not checked:

- **Mechanical checks.** Both required dayshape reports ran. The three daily findings concern 73, 75 and 76, outside this read. The prescribed full `lesson.py check` stopped because the sandbox provided no usable temporary directory. A nonprinting full rerun remained unfinished and was stopped. The equivalent scoped `lesson_course.py` check with printing disabled returned zero failures for all ten days and ten pieces. `frame.py check physical-education-grades-k-to-2` returned zero failures.
- **Agreement.** Compared every section/day part heading and minute allocation, Show, `drop_first`, `look_back`, school day, kind, supplies and safety text. All 36 referenced item IDs correspond to the day's CSV rows. Checked the relevant letter register, wrong answers, materials, returns, ledger entries, standards parts and source records.
- **Reading.** Every page directs the teacher to read aloud. No required independent reading exceeds the 60-word limit. The linked blanks are short labels and drawing spaces. Day 180's complete collection of linked blanks plus the student page contains 61 words before excluding read-aloud material, so the read-aloud instruction matters. Kit 21's teacher-length rule takes precedence over the older DEFAULTS cap.
- **Timing.** Checked the normal schedules and the 64-session and ten-school-day-short folds. The separate 20 to 25-minute period problem is counted in the section report. The baseline uses `6 × (5 × 18 + 30) = 720 seconds`. The five-minute lane cycles use `6 × (45 + 5) = 300 seconds`. The day 176 retry order gives five minutes between each child's turns. The day 178 partner watch uses `6 × (15 + 60 + 25) = 600 seconds`. The day 179 rotation uses `6 × (5 × 30 + 30) = 1,080 seconds`, with preparation and independent drawing overlapping other work. Day 180's two deferred replies and station orientation use `2 × 45 + 30 = 120 seconds`. Each required round holds six 50-second visits. These are paper calculations. No classroom trial was performed.
- **Handoffs.** Checked incoming day 170, the earlier saved records, all intervening returns and the day 181 receiving section plan at `u17-1.md:142,307`. The day 181 page was not yet written. Its future pickup remains unverified.
- **Safety and access.** Checked the stated clearances, direction, stationary receiver, stop and fetch sequence, dry-space alternatives, private records, movement adaptations and disclosure wording against the sources named in the section report. Local room suitability and individual medical clearance remain unverified.
- **Keys and answer exposure.** Checked each exit and end item against the teaching lines and the actual prompts, examples, student pages, cards, sheets and records. No additional FIRM key error or copyable answer to the same scored question was found. The teaching and exposure trace follows.

| Item | Teaching evidence | Where the answer was checked |
|---|---|---|
| `s16-X171` | `d171:53–61,65–67` | Broad-panel demonstration, overhand picture and student page. The narrower panel and second start are reserved. |
| `s16-X172` | `d171:53–55`, `d172:43–55,59–61` | Hand-switch example, marked bands and cue card. The plain-wall landing step is independently performed. |
| `s16-X173` | `d173:55–67,109` | Adult six-throw example, shared steps and blank counters. The child invents the new test. |
| `s16-X174` | `d171:53`, `d174:55–65` | Original receiving patch, feedback and cue picture. The closer patch is reserved and the receiver stays silent. |
| `s16-X175a` | `d172:43–61`, `d175:49–59` | Shared pictures and practice sets. The final split-target step is observed independently. |
| `s16-X175b` | `d173:57–67`, `d175:49–63` | Practice tally, helper sheet and fingers. The helper supplies the actual count without the verdict. See the section SOFT concerning interpretation. |
| `s16-X176a` | `d171:53–61`, `d176:48–66` | Throwing picture, first set and private rehearsal. Both teaching models are hidden for the retry. |
| `s16-X176b` | `d173:63–67`, `d176:54–70` | Six blank plan boxes, personal results and helper count. The future decision remains the child's. |
| `s16-X177` | `d171:53`, `d177:51–67` | Outer distances, finish model and partner comment. The middle mark is reserved. |
| `s16-X178a` | `d171:53–67`, `d174:55–65` | Wall practice, new receiver and patch, hidden cue cards. No technique prompt accompanies the carried send. |
| `s16-X178b` | `d171:53–61`, `d172:43–51`, `d177:55–67` | Student page, prior send and empty-hand recall. No cue list is displayed. |
| `s16-X178c` | `d173:63–67`, `d175:49–63`, `d176:66–82` | Blank wall rows and personal marks. Drawing links specifies the response method and leaves the comparison open. |
| `s16-E1` | `d171:53–67`, `d172:43–61`, `d174:55–65`, `d177:59–67` | Striped target, baseline conditions, carried send and concealed models. The actual three throws supply the evidence. |
| `s16-E2a` | `d173:55–67,109`, `d176:58–66` | Warm-up prompt and blank round slip. No target amount or example goal is supplied. |
| `s16-E2b` | `d173:57–67`, `d176:54–70` | Private preparation, hidden prior plan and teacher prompt. The student recalls a relevant practiced action. |
| `s16-E2c` | `d173:63–67`, `d175:63–79`, `d178:73–77` | Teacher's neutral event marks, blank comparison space and student prompt. The teacher does not provide the conclusion. |
| `s16-E3` | `d171:19,37–49`, `d174:53–61` | `d178:67–69` and the safety directions. Conduct is observed during an actual send and varied pause. Safety reminders do not perform the behavior for the child. |
| `s16-X180` | `d180:51–67` | Repair pictures, pretend series, fresh low target and final gesture. The reminder is removed before the independent retry. |

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:physical-education-grades-k-to-2:171": {"courses/physical-education-grades-k-to-2/u16-1/d171.md": "f2698ecb3fddb4f1"}, "day:physical-education-grades-k-to-2:172": {"courses/physical-education-grades-k-to-2/u16-1/d172.md": "a3a4a2388120c070"}, "day:physical-education-grades-k-to-2:173": {"courses/physical-education-grades-k-to-2/u16-1/d173.md": "bc8d530ed2dc12ee"}, "day:physical-education-grades-k-to-2:174": {"courses/physical-education-grades-k-to-2/u16-1/d174.md": "1d78f25fe13dd4fc"}, "day:physical-education-grades-k-to-2:175": {"courses/physical-education-grades-k-to-2/u16-1/d175.md": "f1e590c6a2fa8559"}, "day:physical-education-grades-k-to-2:176": {"courses/physical-education-grades-k-to-2/u16-1/d176.md": "28b9dbef4f68f5bf"}, "day:physical-education-grades-k-to-2:177": {"courses/physical-education-grades-k-to-2/u16-1/d177.md": "ffbd0b0e31d26d81"}, "day:physical-education-grades-k-to-2:178": {"courses/physical-education-grades-k-to-2/u16-1/d178.md": "d5be018bd42dcc11"}, "day:physical-education-grades-k-to-2:179": {"courses/physical-education-grades-k-to-2/u16-1/d179.md": "87ee31e60153785f"}, "day:physical-education-grades-k-to-2:180": {"courses/physical-education-grades-k-to-2/u16-1/d180.md": "3798c454b0d16467"}} -->
