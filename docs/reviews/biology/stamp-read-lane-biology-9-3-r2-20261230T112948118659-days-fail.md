STATUS: FAIL  
Line: days biology 133-138

I read days 133 through 138 in order, including their teacher pages, student pages, home routes, shorter routes, item stems, relevant keys, error rows, supporting pieces and handbacks. All six regular days have substantive retrieval, an individual response check with a teacher move, independent work and a closing exit. Two additional FIRM findings stand at the day layer. Findings originating in the section plan are counted in the section report only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/biology/u09-3/d136.md:70-79,101-123` | FIRM | content | `DEFAULTS.md:7` and `LESSON-DAY.md:21` cap everything one student reads independently at 450 words. The home route assigns independent search without the classroom read-aloud exemptions. Using `lesson.words()`, the student frame without the skipped heading exchange is 77 words and the assigned question stems including E136 total 165. Add Search trace 49, Crossing notes 40, index instructions at `passage-index.md:21` 22, and just the F2, S2 and R5 selections with their citation lines 107. That is **460 words** before the keyword list, other records or additional lookup. The full index contains 355 words by itself. | In the home directions explicitly have the adult read the retrieval prompts, trace directions, citation headings and Crossing notes aloud within their existing parts. Have students search the indexed terms independently and read only the matching selections and necessary lookup lines. Set and verify a maximum independent passage allowance across all choices. Preserve both searches, all three decisions and the independent exit. Recount the longest classroom and home routes. |
| `data/plans/biology/items.csv:855`, `courses/biology/u09-3/d138.md:63,92` | FIRM | key | The required scoring line for `s09-X138` demands “comparable lifetime costs.” The prompt supplies no service lifetime. `u09-3.md:55` explicitly accepts construction and maintenance compared over the same period, and the item's own model answer uses equal periods. A student who correctly compares both bids over the same ten-year interval and screens required access could be denied credit by the mandatory lifetime wording. | Replace the required scoring line with “Needed for has it: Compare construction and maintenance over the same period. Establish whether fishing access is required and preserved before ranking feasible bids.” Accept an equivalent supported lifetime comparison. Keep the prompt and its assessment demand unchanged. |
| `courses/biology/u09-3/d134.md:49` | SOFT | other | The teacher directs students to mark “the time strip.” No time strip appears in the header, Schedule trials, Ranked comparison or `s09-P134-4`. The existing notebook and schedule notes still make the timing-versus-volume comparison possible. | Replace the reference with “Draw two columns on notebook paper, Delivery time and Daily amount. Mark each from the schedule notes.” Have students draw them during the existing five-minute comparison. |

Counts: **2 FIRM, 1 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 133 | 0 | 0 |
| 134 | 0 | 1 |
| 135 | 0 | 0 |
| 136 | 1 | 0 |
| 137 | 0 | 0 |
| 138 | 1 | 0 |

**Data fixes for the lead:**

- `items.csv:855`, `s09-X138`, replace `steps` with the required scoring line above.
- `wrongs.csv:916`, `s09-X138`, replace `note` with “Compare construction and maintenance over the same period. Establish whether fishing access is required and preserved before ranking feasible bids.”
- Keep all published item IDs. The day 136 reading correction and day 134 notebook direction require no additional CSV row.
- Apply the research and handback changes listed in the section report once.

**For the layer above:** The independent selection and pre-entry repair conflicts are reported against `u09-3.md:173-174,228-230` above. No additional unit-plan or scope change is needed.

**Checked / not checked:**

- **Mechanical checks.** Both `dayshape.py report --course biology --verbose` and its `--plans` variant returned no line naming these days or their section. `frame.py check biology` returned zero failures. The full `lesson.py check` stopped because the sandbox had no usable temporary directory. Its print-disabled rerun reported zero failures for each of the six days. Direct `check_day`, `new_day_gates`, `check_piece` and `new_piece_gates` checks also returned no scoped failures. The full repository rerun had not finished at report time. No printed page or slip dimensions were verified.
- **Engine and timing.** The regular routes below total 50 minutes each. Dropping the specified five-minute Share or Partners block produces 45 minutes without dropping an individual check, the main independent task or an exit. Each home route totals 40 minutes. The combined-calendar exception is reported above.

| Day | Engine and timed parts in order | Individual response and teacher action | Independent work and exit |
|---|---|---|---|
| 133 | Investigation, 7 + 8 + 8 + 15 + 5 + 7 | `d133.md:35-45`. Retrieve outlet and generation timing. Scan 30 target words × 3 seconds = 90 seconds. Separate dissolved material from particles if needed. | `:55-65`. Five minutes for the feedback revision and ten for version 2. Outlet group receives three minutes. E133 closes independently. |
| 134 | Investigation, 7 + 8 + 8 + 15 + 5 + 7 | `d134.md:35-45`. Retrieve causal comparison and divergence. Scan 30 source labels × 3 seconds = 90 seconds. Restore attribution headings on a widespread miss. | `:55-65`. Eight minutes for comparison and seven for the decision. Basin group receives three minutes. E134 closes independently. |
| 135 | Explicit explanation, 7 + 8 + 8 + 15 + 5 + 7 | `d135.md:35-51`. Retrieve richness and rates. Teach from the class table. Together uses 30 × 6 = 180 seconds for paired arrows, 30 seconds for feedback and 90 seconds for comparison, fitting the five-minute trial interval. | `:55-63`. Six minutes drawing and comparing, five explaining and four planning a repeat. Comparison group receives four minutes. E135 closes independently. |
| 136 | Investigation, 7 + 5 + 8 + 18 + 5 + 7 | `d136.md:34-48`. Retrieve displaced harm and relevance. Scan 30 predictions × 3 seconds. Intersect lists if needed. The decision scan uses 30 × 5 = 150 seconds within five minutes of simultaneous writing. Search closes at minute 20. | `:52-62`. The outline, evidence matching and objection provide sustained work while the refuge group receives four minutes. E136 uses withheld notes. Reading-load finding above. |
| 137 | Investigation, 7 + 6 + 5 + 19 + 5 + 8 | `d137.md:35-49`. Retrieve source relevance and an evidence link. Scan 30 labels × 3 seconds. Retell with the source covered if needed. | `:53-61`. Four minutes revising the ranking and fifteen drafting. Crossing group receives three minutes. E137 closes separately. The combined draft scan requires exactly 30 × 15 = 450 seconds, matching 2:00 through 9:30. |
| 138 | Investigation, 7 + 6 + 7 + 14 + 5 + 11 | `d138.md:35-49`. Retrieve causal limitations and survey interval. Scan 30 phrases × 3 seconds and restore attribution if needed. | `:53-63`. Ten minutes editing, three rehearsing and one filing. Paragraph group receives four minutes. Exit timing is 15 + 345 + 15 + 225 + 60 = 660 seconds. The correction follows closure of the original. |

- The regular investigation run schedules 96 independent minutes across 300 minutes. Even excluding the named coaching intervals and whole-class directions inside those parts, the run clears its 60-minute floor. Day 135 supplies the required explicit explanation before assessment.
- **Exit-by-exit teaching and answer exposure.** I checked the student text, teacher modeling, earlier examples, retained records, source displays and the material revealed at each exit.

| Exit | Where the required reasoning was taught | Answer-exposure check |
|---|---|---|
| E133 | `d124.md:55` for runoff and matched comparisons, `d130.md:68` with `s09-X130` for sediment-trapping plants, `d131.md:40-50` for limits and mechanisms, `d133.md:41-57` for revision, comparison and cost. | The calibration and logs use different records. The basin's daily mass changes and land use remain fresh. No complete answer is supplied. |
| E134 | `d125.md:50`, `d126.md:43-59`, `d134.md:41-57` for constraints, source limits, seven categories and ranking. | The schedule comparison and community notice do not contain the two skyline choices or their ranking. The key accepts either supported priority. |
| E135 | `d127.md:53-55`, `d133.md:41-57`, `d135.md:41-55` for withdrawals, matched tests, shifted burdens and uncertainty. | The dry-run table concerns concentration, cost and noise. The refuge diversion and downstream depth problem are withheld. |
| E136 | `d125.md:40-46`, `d136.md:34-54` for breeding access, relevance, matching measured outcomes and local limits. | `crossing.md:11-13` supplies evidence for the student to select. Neither note supplies the requested comparison and local-test justification. Both remain covered until `d136.md:62`. |
| E137 | `d128.md:51-61`, `d136.md:40-54`, `d137.md:41-53` for baseline uncertainty, attribution, source use, objection and qualified recommendation. | `collection.md:27` omits the reserved sentence. `habitat.md:11-19` supplies the cited evidence at exit. The supplied draft lacks the complete cited reasoning and causal qualification. |
| E138 | `d126.md:43-59`, `d131.md:40,66` with `s09-X131`, `d134.md:49-57` and `d138.md:49-55` for complete costs, constraints, access and reasoned defense. | The bridge case is fresh. `s09-P138-7` follows the closed original. The required scoring wording exceeds the taught equal-period comparison, as reported above. |

- **Handbacks.** Checked the day 132 outgoing promise, the day 130 diagram advice and day 131 prediction, the ranking feedback and revision, the report feedback, the six exit routes and the relevant `handbacks.csv` rows. Day 139's lesson file was absent. Its section plan names portfolio collection, clean-model use and bid removal. The actual receiving day remains unverified.
- **Safety and access.** Paper-only work, private alternatives, covered records, individual materials and no community impersonation are present. No fieldwork or compulsory personal disclosure was found. No rendered-art quality judgment or classroom trial was performed.
- No factual finding depends solely on memory. The curriculum's anticipated error patterns remain hypotheses from memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:biology:133": {"courses/biology/u09-3/d133.md": "b77f93a4ba0ad35e"}, "day:biology:134": {"courses/biology/u09-3/d134.md": "2c7dafe6c9949f17"}, "day:biology:135": {"courses/biology/u09-3/d135.md": "32c9dade112cb3f3"}, "day:biology:136": {"courses/biology/u09-3/d136.md": "fa175a48cbc92a5f"}, "day:biology:137": {"courses/biology/u09-3/d137.md": "3c36f64fb14c5d0c"}, "day:biology:138": {"courses/biology/u09-3/d138.md": "7fbf43514b99abe8"}} -->
