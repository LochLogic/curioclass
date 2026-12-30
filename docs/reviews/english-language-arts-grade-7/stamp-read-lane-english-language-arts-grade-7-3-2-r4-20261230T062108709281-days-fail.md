STATUS: FAIL
Line: days english-language-arts-grade-7 64-69

I read days 64 through 69 in order, including the teacher, student, home, shortened and folded routes, their practice and exit rows, source passages, materials and receiving handoffs. All six days have substantive retrieval, an observable teacher check and an individual exit. The day 65 makeup route exceeds the reading limit. The receiving day 70 page also tells returning students part of the E69 answer before their delayed attempt. The section-level reserve and ledger faults are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d065.md:33,47,51–53,61` | FIRM | content | `DEFAULTS.md:7` and `u03-2.md:236–238` cap independent reading at 400 words. A returning reader must reread Arden 5 independently, then test “regular” against the whole B1 paragraph. Using `lesson.words()`, the student page is 82 words, E65 with A4 is 90, the E64 makeup with A3 and B2 is 155, Arden 5 is 49 and B1 is 55. **82 + 90 + 155 + 49 + 55 = 431.** This already exceeds the cap by 31 before the dictionary, cues or the additional partner turn. The forty-minute route retains these tasks. | Give returning readers a bounded opening task on a short marked phrase instead of independently rereading all of Arden 5. Read B1 aloud to everyone during Teach, allowing 28 seconds at 120 words per minute. Read the practice prompts aloud within their existing blocks, then limit independent rechecking to the marked phrases and selected entry. Recount the longest path, including the private reread, on both schedules. Keep the complete makeup and E65. |
| `d069.md:62,92`, receiving `u03-3/d070.md:14–17,31,63` | FIRM | handoff | Day 69 requires an intact preliminary inference before either entry is released. Day 70 opens by reviewing transmission as spread between hosts, then assigns the missed E69 six minutes later in On your own “without cues.” The meaning has already been supplied. The receiving materials and print lines also omit the diagram note and delayed contact entries. This breaks `u03-2.md:54–58`, `s03.md:305` and the two-sided handoff rule in `LESSON-DAY.md:145–149`. | On day 70, reserve the transmission review until all owed guesses are locked. Use silent written repairs while any attempt is pending. Prepare an unused E69 slip, diagram note, Rowan 9's last sentence, pen and separately sealed entries for each returning reader. Preserve two minutes for the guess and four for consultation and collection. Release the review and feedback afterward. Keep the two existing five-minute groups. |
| `d064.md:31,49–51,85–91` | SOFT | content | The E63 makeup leaves very little room for unrestricted rereading. The published allowances total 304 words before individual source checks. Rowan 4 adds 58 and Rowan 9's first three sentences add 33, leaving five words before reference consultation. The folded lesson also requires a private Arden 5 reread. The actual minimum can be lower because P64-4 needs only relevant phrases. | Direct returning readers to the immunity sentence in Rowan 4 and the material-change sentence in Rowan 9. Give other context aloud and identify which short entries and marked phrases they need. Print the folded-route word calculation. |
| `d065.md:35` | SOFT | timing | The two-minute retrieval allocates 60 seconds for writing and 30 × 2 = 60 seconds for scanning. That consumes all 120 seconds before the promised corrective glosses unless they are delivered during the scan. | State that the teacher supplies missing glosses during the scan, or use 45 seconds for writing, 60 for scanning and 15 for the three glosses. |
| `d066.md:35,39` | SOFT | ladder | The opening expects a large writer's name from a heading which names the recipient and place. Earlier reading supplies Montagu, but the identifying information on the source itself is less direct than the key suggests. | Include the editorial author line recommended in the section report and retain the heading-clue requirement. |
| `d068.md:31–33` | SOFT | engine | Returning readers prepare roles in place of the attribution repair, then the page asks everyone to underline a speaker on a returned slip. A student owing E67 has no returned slip. P68-1 can provide genuine visible retrieval for that student, but the scan instructions do not say so. | Have returning readers show their role and deadline during the same scan instead of underlining a nonexistent return. Keep E67 sealed and avoid discussing the attribution. |
| `d069.md:52` | SOFT | key | The spoken correction gives tree as the category, while `items.csv:468` correctly permits another defensible category. The teacher could inadvertently treat the model as exclusive. | Add “Accept another defensible category if both pairs show the same example-to-category relationship.” |

**Counts:** 2 FIRM, 5 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 64 | 0 | 1 |
| 65 | 1 | 1 |
| 66 | 0 | 1 |
| 67 | 0 | 0 |
| 68 | 0 | 1 |
| 69 | 1 | 1 |
| **Total** | **2** | **5** |

The day 69 FIRM is assigned to its outgoing handoff. The defective release occurs on the receiving day 70 page.

**Data fixes for the lead:**

- `materials.csv:78`, `contact entries`, change `used_days` from `69` to `69 70`. Append to `note` that owed E69 retains the separate two-minute inference and delayed four-minute consultation on day 70.
- `materials.csv:67`, `daily half slips`, retain the existing days and append that the E69 makeup includes the diagram note and Rowan 9's final sentence, with the contact entries released separately.
- `handbacks.csv:120`, `69,70,s03-X69`, preserve the five-minute Warm-up allocation. Add `Withhold transmission review and feedback from anyone owing E69 until the six-minute independent attempt is complete.`
- Apply the day 65 practice-row changes listed in the section report once.

**For the layer above:** Preserve the day 69 preliminary inference in the vocabulary schedule, as described in the section report. The day 70 release defect belongs to the receiving lesson. No change to the research goal or reference standard is needed.

**Checked / not checked:**

- **Engine and timing.** The full schedules total 50 minutes and the shortened schedules total 40. Both calendar folds total their advertised minutes. Independent work on the full routes is 18, 16, 25, 25, 16 nominal and 18 minutes respectively. Day 68 retains 14 minutes of individual marking, claim preparation, checking and revision after removing the 105-second reading and 15-second teacher response. This clears the seminar minimum of 13 minutes. The short text days retain the ten-minute minimum.
- **One adult.** Day 66 fits eight one-minute conferences plus seven minutes for movement and logs. Day 67 fits seven plus eight. The day 68 claim scan takes 30 × 6 seconds = 180 seconds. Ten simultaneous trios each use 3 × 3 × 1 minute = 9 minutes for their rounds. Daily marking is budgeted at 30 × 20 seconds = 10 minutes. These are planning calculations, not classroom measurements.
- **Home routes.** The six home blocks total 35, 36, 39, 39, 38 and 36 minutes. The major source warnings, private alternatives, and restrictions on medical demonstrations and family disclosure are present.
- **Mechanical checks.** Both verbose shape reports completed without an in-scope finding. The course frame returned zero failures. The filtered full lesson check stopped at temporary-directory creation. Direct nonprinting checks of the six days and eleven pieces returned zero failures. The five incidental notes about the number 21 are kit metadata, not missing student tasks. Printed sides and exit-slip fit remain unverified.

**Scored-question trace**

| Item | Where the required work was taught | Where I looked for the answer and what I found |
|---|---|---|
| `s03-X64` | `d062.md:41–49` teaches located evidence and inference. `d064.md:33–49` teaches chronology, risk, scale and qualified claims. | History A3, B1–B3 and C1, Rowan 5 and 9, timeline, chart and teacher model. B2 and its matching B3 onset are withheld. The campaign evidence must be connected to the sole-credit claim. No complete answer is supplied. |
| `s03-X65` | `d063.md:39,47–53` teaches partial clues and checked meaning. `d065.md:35–53` teaches context, epi, pan, grammatical function and verification. | Arden 5, History A4 and B1, practice glossary, word notes and `e65.md`. The proposed descriptions supply context, but students must interpret the parts and explain their limits. The authentic-passage reserve problem is counted in the section report. |
| `s03-X66` | `d061.md:37–49` and `d062.md:33–49` teach how selected details carry an interpretation. `d066.md:39–49` applies that work to the letter and articles. | Montagu 1–4, glosses, Arden 6–8, Rowan 5 and the seasonal comparison. The final intention and Arden's selection are released together at the exit. Students must explain the relationship independently. |
| `s03-X67` | `d061.md:45–49` establishes the reporting distinction. `d067.md:33–43` distinguishes record and invention, speaker and reporter, and traces the scar. | Complete Mather excerpt, warning, notes, Arden 3–4, Rowan 5 and `e67.md`. The warning explains enslavement and reporting, but the item still requires an additional independently located judgment or purpose. Arden 4 stays closed. |
| `s03-X68` | `d064.md:37–49` teaches qualification by scope. `d068.md:37–51` teaches the structure of Jenner's inquiry and evidence-based revision. | Jenner 3–4, glosses, Rowan 7, Arden 9, discussion record and `e68.md`. The question identifies a local limit, but the student must locate the wording and apply it to the universal caption and an article. The five-word qualification is withheld from discussion. |
| `s03-X69` | `d063.md:47–53`, `d065.md:39–53` and `d069.md:34–58` teach inference, consultation, pronunciation, grammatical class, precise sense and verification. | Rowan 9, diagram note, print general entry, displayed medical entry, practice glossary and earlier word notes. The diagram gives a strong contextual clue. The initial response still requires application to contacts, followed by independent consultation and verification. The ordinary release works. The day 70 makeup does not preserve it. |

- The historical and vocabulary source checks are listed in the section report. No safety or content-picture fault was found. No rendered image review or full blind key read was performed.
- Anticipated classroom errors are memory-based predictions from the plan. No additional factual judgment rests solely on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:english-language-arts-grade-7:64": {"courses/english-language-arts-grade-7/u03-2/d064.md": "ad4a1fe1009f9977"}, "day:english-language-arts-grade-7:65": {"courses/english-language-arts-grade-7/u03-2/d065.md": "91756c98d7a953cd"}, "day:english-language-arts-grade-7:66": {"courses/english-language-arts-grade-7/u03-2/d066.md": "60dbee714a90f4ce"}, "day:english-language-arts-grade-7:67": {"courses/english-language-arts-grade-7/u03-2/d067.md": "47d984524f05a522"}, "day:english-language-arts-grade-7:68": {"courses/english-language-arts-grade-7/u03-2/d068.md": "9acf51fe612cb05e"}, "day:english-language-arts-grade-7:69": {"courses/english-language-arts-grade-7/u03-2/d069.md": "c54b37359d892642"}} -->
