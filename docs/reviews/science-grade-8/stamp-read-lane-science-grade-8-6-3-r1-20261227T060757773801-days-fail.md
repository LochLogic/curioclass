STATUS: FAIL
Line: days science-grade-8 140-144

I read days 140 through 144 in order, expanded their item references against the CSV rows, checked the evidence and keys, and traced feedback from day 139 through days 145 and 146. The four teaching days contain retrieval, an inspected individual prediction, substantial independent work and an independent ticket. Day 143 preserves the assessment exception. One additional FIRM remains in day 144's preparation materials. Findings originating in the section plan are counted there only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d144.md:15-16,27,31 | FIRM | lost | The teacher must stack-cut and round 120 tokens and 30 folded beaks, then test a fold over each of six trays. Neither the materials nor print line supplies the scrap paper, teacher cutting tool or trays. The opener names the kit, but the day's required preparation cannot be completed with the listed supplies. Unit field 8, s06.md:176, requires advance cutting and rounding. | Add to the per-class materials line six shallow trays or lids, sufficient scrap paper for 120 large tokens and 30 folded beaks, and teacher-only scissors. Name the Paper beak kit and retain the ten-minute preparation and edge inspection. Align the day 144 supplies row. |
| d140.md:34; items.csv:994 | SOFT | engine | The inheritance retrieval asks students to choose an “inherited stripe” as the feature passed by inheritance. The wording supplies the classification. The subsequent marked fossil comparison still provides observable retrieval, and this is an unscored practice row. | Describe the stripe as present in a parent and its offspring before the scrape occurred. Ask which feature could have been passed on and why. |
| d141.md:72-76 | SOFT | handoff | The home directions supply two dated prints but omit the initial proposed path that the classroom draws at line 24. The child is asked to sketch a second history without a specified first one. | Add “Join the two prints with one possible line of descent before your child draws another history.” |
| d142.md:54-56 | SOFT | timing | The independent block names thirteen minutes alone but also directs the teacher to align records and review diversity and preservation without saying whether those are individual prompts or a whole-class interruption. A five-minute group leaves eight minutes for independent monitoring. The floor remains achievable. | Move the shared preservation reminder into the last minute of Groups. Describe the remaining checks as individual conferences while students continue their models. |
| d144.md:37,43-47; items.csv:1009-1010 | SOFT | one-adult | The prints and class model are on the board, while the prompts ask everyone to circle or mark them. The intended simultaneous notebook response is implicit. Thirty separate board turns would consume the opening. | Have each student sketch eleven dots in the notebook, mark six and circle the whole group. For the Launch, have everyone jot the selected claim or copy and mark its line in their own model. Scan the simultaneous responses. |

**Counts:** 1 FIRM, 4 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 140 | 0 | 1 |
| 141 | 0 | 1 |
| 142 | 0 | 1 |
| 143 | 0 | 0 |
| 144 | 1 | 1 |

**Data fixes for the lead:**

- `days.csv`, day 144, append “Paper beak kit for six groups, scrap paper for 120 large tokens and 30 folded beaks, six shallow trays or lids, teacher-only scissors” to `supplies`. The existing `materials.csv` Paper beak kit row already records the intended quantities per group.
- For the optional retrieval improvement, replace `s06-P140-1`'s stem with “Invented for practice. A parent and its young have the same stripe from birth. The parent later gets a scrape that heals. Which feature could the young have inherited? Explain.” Update the answer, look-for and passing sample to credit the stripe with the distinction between a feature present from birth and an acquired injury. Retain the existing wrong example and raise the version.

**For the layer above:** The section report covers the M2 scoring criterion, day 144's fixed survey-opening minute and the marking allocation. No additional higher-layer change.

**Checked / not checked:**

- **Day 140.** I1 at lines 34-36, I2 at 40-44, I3 at 50-54 and I4 at 60-62,95-97. Minutes total 7 + 8 + 13 + 13 + 5 + 4 = 50. Dropping Share leaves 45. The day 139 B and A repairs have separate Warm-up and independent-work slots.
- **Day 141.** I1 at line 34, I2 at 38-42, I3 at 48-50 and I4 at 56-58,91-93. Minutes total 5 + 9 + 14 + 13 + 5 + 4 = 50, or 45 without Share. The fixed-date fork repair receives the previous ticket.
- **Day 142.** I1 at 34-38, I2 at 42-46, I3 at 52-56 and I4 at 62-64,97-99. Minutes total 7 + 8 + 12 + 13 + 5 + 5 = 50, or 45 without Share. The last five minutes retain one synthesis minute and four independent exit minutes.
- **Day 143.** Lines 32-42 give 20 + 20 + 10 = 50 minutes. Separate collection, silent reflection and the supervised makeup sitting preserve the check engine. Lines 46-48 and 74 route feedback without revealing answers during the assessment.
- **Day 144.** I1 at 37-39, I2 at 43-47, I3 at 53-55 and I4 at 65-67,100-102. Full minutes total 5 + 7 + 5 + 13 + 16 + 4 = 50. The short-path conflict is counted in the section report. Six groups of four plus one of six cover all 30 students. The receiving pages at `d145.md:36-38,58` and `d146.md:35` explicitly return the papers and take up the starting variants.
- **Independent work and one adult.** The investigation spanning days 137-142 provides 10 + 15 + 11 + 13 + 13 + 13 = 75 scheduled independent minutes out of 300. Days 144-147 provide 13 + 10 + 16 + 16 = 55 out of 200. Both exceed the 20% run floor. The named five-minute groups have parallel work for the other students. Three one-minute reports use three of five Share minutes. Partner turns occur concurrently.
- **Reading load.** Using `lesson.words()` with expanded stems, assigned evidence from retained sheets and the stated oral exclusions, I counted approximately 247, 119, 258, 139 and 264 words respectively. These counts exclude old directions that students are not assigned to reread. The four teaching-day home sequences each total 38 minutes. The assessment home sequence totals 50.
- **Mechanical checks.** Both day-shape reports were clear for these days. The filtered lesson check stopped at the sandbox temporary-directory error. The frame check passed, and direct `check_day`, `new_day_gates`, `check_piece` and `new_piece_gates` checks produced only informational notes. Printed page and ticket fit were not verified.

**Scored questions, teaching and answer exposure**

| Item | Where the required thinking was taught | Where I looked for the answer and what I found |
|---|---|---|
| X140 | `d140.md:44,48,52-54` teaches shared arrangements, changed proportions and a provisional relationship. `d133.md:41` teaches why age cannot prove direct descent. | Checked the student page, teacher talk, Penguin grid, range and search sheets, supports and ticket. The distinctive ear-cover comparison is withheld. No same-question answer found. |
| X141 | `d141.md:42,46,50` distinguishes predictions, intact conflicting contacts and damage. | Checked both rows of Back plates, the matching-print exercise, model and ticket. Students must supply their own incompatible chest connection. No same-question answer found. |
| X142 | `d138.md:44-46,52-58` teaches chronological counts and sampling. `d139.md:39,47` teaches local gaps and uncertainty. `d140.md:44-48` and `d142.md:38,46,50,54-56` teach structural grouping and directional change. | Checked the retained evidence, edge chart, steering comparison, model and synthesis language. The three-layer sequence and movement grouping are new. No same-question answer found. |
| M1 | `d138.md:44-46,52-58` teaches order, distinct counts, last observations and consistent preservation. `d139.md:39,47` teaches repeated sampling. `d142.md:46,50,56` teaches structural changes without a universal ladder. | Checked `shell.md:11-21`, the expanded M1 stem, captions and `d143.md:24,28,34`. The record supplies the observations needed for analysis. The diversity trend, extinction judgment and preservation reasoning are withheld. |
| M2 | `d140.md:44,48,52-54` teaches differing function and inherited arrangement. `d141.md:34,46,50` teaches alternative histories and conflicting structures. `d142.md:54-56` applies these to a relationship explanation. | Checked `limbs.md:11-15`, the expanded stem and `d143.md:38`. The drawings and movement labels supply evidence without identifying the supported pair. The limit criterion needs the section-level fix above. |
| X144 | `d144.md:37,47,61-63` teaches identifying the whole, writing the share and comparing surveys. | Checked the crest sheet, printed definitions, eleven-print example and island tallies. The fixed numerator and falling denominator are new. Independently verified 29/87 = 1/3 and 29/58 = 1/2. No same-question answer found. |

- The historical evidence check used [Clarke and colleagues](https://static.squarespace.com/static/5440102fe4b06dfc38466967/t/54594d99e4b07304c9c7b87f/1415138713518/fossil-evidence-for-evolution-of-the-shape-and-color-of-penguin-feathers.pdf). The hypothetical records were checked against the unit and item data. Error forecasts remain from memory as labeled. No live teaching, physical supply trial or rendered-image quality review was performed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:science-grade-8:140": {"courses/science-grade-8/u06-3/d140.md": "3e916266e27e78eb"}, "day:science-grade-8:141": {"courses/science-grade-8/u06-3/d141.md": "64c6d211e1c065ac"}, "day:science-grade-8:142": {"courses/science-grade-8/u06-3/d142.md": "f4a65a208fb61645"}, "day:science-grade-8:143": {"courses/science-grade-8/u06-3/d143.md": "ff3de5b43317d52f"}, "day:science-grade-8:144": {"courses/science-grade-8/u06-3/d144.md": "3b2e7a849d407c5c"}} -->
