STATUS: FAIL
Line: days social-and-emotional-learning-grades-k-to-2 137-139

## Reader: clock (its own verdict: fail)

I read days 137, 138 and 139 in order, including their print directions, teacher and student pages, shortened versions and home alternatives. Day 137 lacks the materials needed to deliver its assigned weekly repair from section 13.2. Days 138 and 139 inherit the individual-check overruns counted in the section report. I counted each underlying fault once.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d137.md:18,20,22 | FIRM | lost | The weekly opening assigns 30 seconds to the pause, 30 to pictured feedback, 60 to the contrast and **120 seconds to a fresh private attempt**. Neither the materials nor the print directions identify or supply the matching retry pictures and prompts. `u13-2.md:171,186` assigns these by missed step. `materials.csv:607–612` ends the retry pictures at 136. The numbered blank scraps in the new desk kit cannot supply the missing situation. The entire two-minute response has no specified case in hand. | Add a weekly-only repair packet to the materials and print line. Carry forward the numbered picture feedback, section 13's record and the applicable Retry 2 through Retry 6 masters with their `s13-X136b` through `s13-X136g` prompts. Prefile the assigned picture and numbered scrap for each child, including Retry 3 for children with no miss. Budget the case readings separately before the two-minute response, using the earlier section's supervised preparation time or an explicitly retimed weekly session. Keep the earlier record through follow-up. |
| d138.md:18,22,37; d139.md:19,23,38 | SOFT | other | Both days direct the adult to preplace yesterday's marked work, so simultaneous opening in 30 seconds is possible. The materials lists and the corresponding View rows stop at the original exit day. Someone assembling only the receiving day's named materials could leave the marked papers behind. | Name the returned numbered Min slip on 138 and the returned Cam slip with both links on 139. Extend the corresponding View rows through their return day, specifying that the existing marked copy comes back privately. |
| d138.md:51–55 | SOFT | timing | The required partner block uses 10 + 55 + 55 + 40 + 20 = **180 seconds exactly**. The last 20 seconds hold clearing the models, revealing the individual case and reading approximately 39 words including the prompt and release instruction. That is about 117 words per minute before allowing any separate handling time. It can work if children clear their own materials while the teacher speaks. | State that partners close their own kits together on the signal while the teacher reads from the already positioned page. Leave numbered scraps and pencils accessible. Preserve this transition on the short path and in the revised timing above. |

Counts: 1 FIRM, 2 SOFT

- Day 137: 1 FIRM, 0 SOFT.
- Day 138: 0 additional FIRM, 2 SOFT.
- Day 139: 0 additional FIRM, 0 additional SOFT. The shared return-list finding is counted on 138.

Data fixes for the lead:

- `materials.csv:579,608–612` — append `137` to `used_days` for Rules and places record and Retry 2 through Retry 6. Specify weekly use only on 137.
- `materials.csv:648` — change View X137 `used_days` from `137` to `137 138`. Add “Return the marked numbered copy privately on 138.”
- `materials.csv:649` — change View X138 `used_days` from `138` to `138 139`. Add “Return the marked numbered copy with both links privately on 139.”
- `days.csv:138` — append the weekly Rules and places record and Retry 2 through Retry 6 to `supplies`, with their existing source paths in `leans_on`. Include the prefiled section 13 picture feedback in the desk-kit directions.
- `days.csv:139–140` — append the returned View X137 and View X138 respectively to `supplies` and their existing paths to `leans_on`.

For the layer above: The day 138 and 139 check overruns originate in `u14-1.md:87,100`. The section report gives the arithmetic and replacement schedules. No change to the unit plan or course minutes is needed.

Checked / not checked:

- **Day 137.** The ordinary opening totals 30 + 20 + 90 + 10 + 30 + 60 = 240 seconds. The core partner work totals 60 + 30 + 90 + 60 = 240. Six pair observations can fit within the simultaneous turns. The exit retains 120 seconds for the response and 60 for table collection on both paths.
- **Day 138.** Checked the prefiled return, B repair, H repair, individual release order and both duet paths. The shelf check totals 25 + 90 + 15 + 30 + 20 = 180 seconds. The exit retains three minutes for both links and one for collection.
- **Day 139.** Checked the A repair, Kim contrast, two narrator turns, reserved Ren introduction, independent drawing and collection of both papers. The required partner block totals 30 + 90 + 60 = 180 seconds. Ren's introduction survives the replay cut.
- **Home and shorter calendars.** The home alternatives total 18, 19 and 19 minutes respectively. Each ordinary replay cut saves two minutes. The shortened school year folds day 141 elsewhere and leaves these three sessions intact.
- **Marking.** Thirty slips at 20 seconds each take ten minutes. Day 139 adds 30 × 10 seconds for Ren, yielding the stated 15 minutes.
- Checked seated and figure alternatives, adult handling of upset scenes and the stated supervision during private work. No additional unsafe action identified.
- No mechanical reports or independent question review, as directed by the narrowed assignment. No outside factual claim or memory-based timing estimate was needed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read days 137 through 139 in order and independently answered all 14 recorded practice questions and four exit prompts, together with the partner, independent and home directions. I checked the earlier teaching, visible materials, spoken examples and scoring requirements. Two additional FIRM findings remain on the day pages. The four faults originating in the section report are counted there only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d137.md:45 | FIRM | key | `s14-P137-2` asks what feeling the camera might miss and what in the story supports it. `items.csv:782` requires canceled practice or the folded shirt. “Lee might be worried about getting wet because it's raining” uses the pictured rain and answers both questions. The key excludes that evidence even though s14.md:144 requires acceptance of supported interpretations. | Change the required evidence to “Support a possible feeling with a story or picture clue beyond the smile, such as the rain, canceled practice or unused shirt.” Keep the existing disappointment example. |
| d139.md:76,80 | FIRM | content | The home return asks what besides the soloist's smile gives information and then requires two feeling matches. The home preparation supplies loops, list, book, Ren and Sal. It never supplies or directs the adult to show the soloist. Day 138's home preparation names a flute and sheet but does not require a smiling soloist with the flute raised and sheet shaking. On the skippable home path the child can have none of the evidence the key requires. This breaks DEFAULTS.md's independently skippable home-day rule. | Add “Show the soloist card from Steady Me, or draw a smiling player holding a flute high with a trembling music sheet.” Show it silently before the question. |
| d138.md:51,90 | SOFT | key | The support tells the teacher to review proud and nervous with the flute and sheet. Nervous is the sample answer to `s14-P138-3`. The partner directions offer pride first, but the support does not specify when to introduce nervous. | Say “After children offer a second reading, review proud and nervous with the flute and sheet.” |
| d138.md:79 | SOFT | key | The home direction expects waiting nearby. `items.csv:787` accepts any move that fits the possibility of another round. Asking to play or moving closer also fits. The home wording could encourage an unnecessarily narrow judgment. | Replace “Expect waiting nearby” with “Accept waiting nearby, asking to play or another move that fits another round.” |
| d139.md:44,48 | SOFT | key | `s14-P139-2` asks which event could change the ending. The scan accepts the book alone. The full list could also change the narrator's plans. The intended distinction is the new opportunity after finding the list full. | Ask “Which event gives the narrator another chance to read with the group?” Keep the book as the expected point. |

Counts: 2 FIRM, 3 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 137 | 1 | 0 |
| 138 | 0 | 2 |
| 139 | 1 | 1 |

Data fixes for the lead:

- `items.csv:782`, `s14-P137-2`, replace the required evidence in `steps` with the wording above and raise `version` from 2 to 3. Update `wrongs.csv:941` `note` to match. Retain the existing wrong example and error A.
- `items.csv:792`, `s14-P139-2`, if taking the SOFT clarification, replace `stem` with the wording above and raise `version` from 1 to 2.
- Raise the affected day versions when revising their text. The section report lists the shared item changes.

For the layer above: none.

Checked / not checked:

- Checked every recorded practice and exit stem, answer, required step, sample and wrong-answer entry against the student-facing text and pictures.
- Checked prior teaching at d073.md:43-45, d074.md:39-53, d094.md:45-55 and d105.md:40-44. Checked the new thought model at d137.md:55-59, mixed-feeling work at d137.md:45-51 and d138.md:43-53, and the inclusion chain at d139.md:44-54.
- Checked Min's blank bubble, Cam's bent photo corner and doorway, Ren's two pictured settings, and Sal's chalk, empty square and blank speech bubble. The exit drawings do not label the answers.
- Checked classroom and home paths, including optional replays and the supported response forms. No additional unsafe question or unsupported external factual claim was found.
- Mechanical reports, timing and handoff audits were assigned to the other readers. No outside sources or memory-derived factual claims were needed for these findings.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read all three days in order and checked their dependencies, preceding and receiving pages, item references, regular handbacks, weekly alternatives and repair routes. Every classroom practice and exit item resolves to its ledger row, and every home block retains its exit. The weekly transition from section 13.2 lacks the materials needed to run it, the home versions assume earlier papers or pictures, and two explicitly promised teaching contrasts are missing from the teacher directions.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d137.md:18-22` | FIRM | handoff | `u13-2.md:186` and `u14-1.md:108` promise a four-minute weekly return with prefiled picture feedback, a modeled contrast and a fresh assigned private picture retry. Day 137 repeats the allocation but supplies neither the previous record nor the assigned retry materials or their matching directions. The applicable record and retry masters end at day 136 in `materials.csv:579,606-612`. A teacher preparing from the day page has no identified picture to put in each folder. | Add a weekly-only preparation instruction naming the Rules and places record, returned feedback, School fair foldouts and assigned Retry 2-6 pictures for the applicable page steps. Give the matching assignments from day 136, preserve the separate live talk work, and name the supervised follow-up for outstanding steps. List the dependencies and weekly uses in the materials records. |
| `d138.md:75-81`, `d139.md:76-80` | FIRM | handoff | The home return on 138 assumes Min's earlier bubble. On 139 it assumes both Cam links and asks about the soloist's smile, flute and shaking sheet without supplying the soloist picture in the home materials. `DEFAULTS.md:13` permits any day to be skipped, and `LESSON-DAY.md:250-255,272-273` requires the home version to identify the materials or substitutions it needs. The day 139 question has no pictured evidence when the family starts there. | On 138 name the earlier Min slip or give a short substitute using the spare-mitt scene. On 139 name the earlier Cam slip and the soloist panel from *Steady Me story cards*, with brief sketch substitutes for both. Keep the actual exit pictures covered and preserve all exit prompts. |
| `d138.md:55-63`, `d139.md:52` | FIRM | lost | The section's error table explicitly promises wrong-beside-right contrasts. `u14-1.md:45` pairs the unchanged cancellation thought with a new possibility. Day 138 checks sketches but never supplies that corrective contrast to a child who repeats the old thought. `u14-1.md:47,102` promises a changed-person contrast for C, while day 139 shows only the correct Kim move. The signed-up repair slots exist, but their specified contrasts are absent. | On 138, after the child's first sketch and before release to act, contrast “Still canceled” with “Maybe we can play together” for an H miss, then ask the child to revise. On 139 briefly show two different figures, replace them with one Kim moving through both groups, and clear the example. Keep the existing separate repair slots. |
| `d139.md:52-60,81` | FIRM | lost | `u14-1.md:27,98,102` expressly reserves character speech for Sal's independent exit and requires third-person partner narration. Day 139 tells partners to tell the ending but never gives the third-person restriction, including in the replay and home practice. The teacher can run the practice as character speeches, losing the planned distinction between practice and exit. | Direct both partners and the home adult to tell the endings **about** the narrator, beginning with “The narrator wants …” or “The narrator thinks …”. Retain the same direction on the replay. Save speaking as the character for Sal. |
| `d137.md:22,57` | SOFT | handoff | `u14-1.md:10` promises an explicit connection to how a story character responds to a hard event. The changed response is modeled, but the later read-aloud direction asks only what the camera missed. | Add a short direction to compare what Lee does before and after changing the thought, then look for a similar change in the next class story. |
| `d139.md:32,64` | SOFT | content | The optional circles are private, but the teacher page refers only to personal circles. `u14-1.md:104` and `frame.md:157` explicitly allow an invented page. | Say “Optional circles may be about yourself or a made-up child. Keep them with the child.” |
| `d139.md:93-95` | SOFT | handoff | Tomorrow names both returned papers and both destination days, but gives no signs distinguishing unrelated facts from an unchanged thought or a switched person. The receiving pages and register still provide repairs. | Identify B, H and C in words and direct the teacher to keep unresolved steps separately on the private record for 147. |

**Counts:** 4 FIRM, 3 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 137 | 1 | 1 |
| 138 | 2 | 0 |
| 139 | 1 | 2 |

The repeated home-material and missing-contrast findings each count once, on day 138, and also affect day 139.

**Data fixes for the lead:**

- `materials.csv:579,606,608-612`, include day 137 as a weekly-only use of the prior record, foldouts and applicable picture retry masters. Preserve the current ordinary-calendar uses.
- `days.csv:138`, synchronize `supplies` and `leans_on` with the weekly preparation additions to `d137.md`, including the prior record, matching foldouts and applicable retry masters.
- Preserve the existing regular handback rows at `handbacks.csv:140-142,151`. Make the weekly exception explicit in the relevant notes, including the previous unit's page return in the first four minutes of 137 and Min's return with Tia at the next combined session.

**For the layer above:** The error C register, E139 scoring language and opening-length discrepancy are reported in the section report. No additional change to the teaching goals is needed.

**Checked / not checked:**

- Checked all six day 137 practice rows, four day 138 practice rows, four day 139 practice rows and all four exit rows against classroom references. All resolve. The home blocks retain `s14-X137`, both `s14-X138` links and `s14-X139`.
- Checked the incoming talk cue at `d136.md:108-112`, Min's five-minute B return and separate three-minute H work on 138, Cam's five-minute A return on 139, and Ren and Sal's one-minute return at `d140.md:37`.
- Checked the further repair destinations at `d147.md:21,38,46-53,59-76`. The ticket group has the feelings, changed-thought and same-person cases, with separate guided minutes for outstanding steps and second misses. The weekly Min follow-up is specified on `record.md:18`.
- The ordinary-calendar supplies and dependencies match the three `days.csv` rows. All named dependency files exist. The optional replay named for removal agrees across the plan and each day.
- Both day-shape reports were clear for days 137-139. The full lesson check stopped on the sandbox's unavailable temporary directory. The frame check and scoped lesson check with printing disabled returned zero failures. The latter reported one informational day 139 note about references to 13.2 and 146. Printed fit was not checked.
- No outside sources or memory-based factual claims were needed. The independent timing and question-solving assignments were left to their respective readers.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:social-and-emotional-learning-grades-k-to-2:137": {"courses/social-and-emotional-learning-grades-k-to-2/u14-1/d137.md": "7aab827ff1b23797"}, "day:social-and-emotional-learning-grades-k-to-2:138": {"courses/social-and-emotional-learning-grades-k-to-2/u14-1/d138.md": "943447b6892b8a92"}, "day:social-and-emotional-learning-grades-k-to-2:139": {"courses/social-and-emotional-learning-grades-k-to-2/u14-1/d139.md": "3e104d5b17d35495"}} -->
