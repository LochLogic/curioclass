STATUS: FAIL
Line: unit library-and-research-skills-grades-6-to-8 2

I read “Leave the page” in full, including its rendered facts, against the frame, scope and sequence, day ledger, library progression and unit-plan guidance. All five teaching days match the ledger word for word. The cold read found seven hard faults. Six were fixed in the unit plan. One remains in the facts a reader sees: the rendered standards block assigns a later owner to a skill the progression already assigns to grade 5.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:6, rendered field 2 | FIRM | Standards ownership | The generated gloss on ~AASL.IV.B.3 says its full expectation is owned and assessed later. Grade 5 owns and checks it in g5-first-lateral-check. The authored limits at line 16 and the frame at line 231 correctly call it review. | In scripts/unit_skeleton.py at line 1772, use a neutral “carried” label for a library tilde, leaving the ownership direction to the unit's limits, or derive the direction from the owning progression row. For this unit IV.B.3 is review from grade 5 and II.B.2 begins here for grade 7. Regenerate the read view and verify both. |
| s02.md:52 | FIRM | Article judgment | The look-for required following a reference. The stem summarized the references, supplied neither record, and accepted a promise to check one later. | Give the student the shared entry, its edit history and two reference slips. Credit a judgment supported by a detail from a slip and the edit history. |
| s02.md:89 and s02.md:81 | FIRM | Error groups | The key routed a student who missed the bridge closure to a letter defined only for a cut quotation. The day 9 miss compared three accounts but was assigned to the letter for staying on one page. | Define B as accepting a detail after a condition was left out. For A, use a response that takes the page's own assurance as verification. |
| s02.md:28 and s02.md:40 | FIRM | Omitted unit | Day 7 required a marked unit 1 sitting even if the school omitted it. The check instructions also included both units' items unconditionally. The scope's shorter path drops the omitted unit's samples. | Start day 7 with retrieval if unit 1 was omitted. On days 11 and 17 omit only the items belonging to an omitted unit. |
| s02.md:58 | FIRM | Search evidence | The unit 1 sample handed out a map, a tally and a calendar. Students could select a document by kind, but the search plan's result choice needs evidence from a named source and its snippet. | Print three result records with makers and snippets. Give two the same title, and key the choice to dated plot outlines rather than tree counts. |
| s02.md:34 | FIRM | Retrieval key | A sixth grader was asked to weigh a schedule's reading level without seeing an entry. The example claimed the student could read its timetable. | Print the fair year and two short entries, then judge relevance, date and readability from the actual schedule. |
| s02.md:40 and s02.md:53 | FIRM | Check format | Every item was teacher-judged, although the frame's evidence rule pairs that rubric with a few one-answer items and the plan tells students to check those on the page. | Add two brief record lookups, keyed to 19 minutes and Editor L. Reserve two of the sitting's 35 minutes for them. |
| s02.md:82 | SOFT | Reflection prompt | The self-check asks only about next time. Its look-for also expects the student to rate their present use of a step. Day 10 already teaches both. | Ask “How would you rate one checking step you used?” and supply a sentence frame ending “Next time I will…” on the same private slip. |

Counts: 7 FIRM, 1 SOFT.

For the layer above: none. The frame, scope, ledger and progression already give the intended ownership. The shared rendering fix in the first finding belongs to the lead.

For the layers below: none.

Late leans

- (d) g6-lateral-reading → ela:e6-short-research stands as written. Library models the move on its own printed case in week 11. ELA starts in week 13, the library inquiry uses the host in week 16, and the stand-alone case supports either schedule.

Checked:

- Compared each of the five six-cell day-list rows directly with days.csv before and after editing. Checked section 2.1, its three understanding and two application days, skills, standard phrases, supplies, grade 5 retrievals on days 7 and 8, and the check and response on days 11 and 12. There is no pre-unit readiness sitting. Also checked the day 17 sample and the named grade 7 handoffs. No course DEFAULTS.md was present.
- Followed the ELA and stand-alone host paths through question, search, maker and original-source checks, citations in the log, paired sharing and reflection. The card comes away on day 9, its final strip before day 10. The paper path, device stop rule, adult response, privacy, disclosure procedure, represented voices and bilingual home note were present.
- Preserved the day 11 ledger goals “one group-written article judged for a question from its references and history” and “a search plan with a choice among results, one paraphrase card.” The frame's check row at line 244 asks for those same performances. Solved the revised sources: six waits exceed ten minutes, but the bridge closure limits their use. The permit authorizes work. The register establishes visitors by July 7 and leaves the first opening date unsettled.
- Checked one ask, evidence, key, response and samples for the judgment items and daily prompts. The 45-minute meetings allow 39 working minutes after folders and collection. Day 7 with reteaching uses 5 + 10 + 8 + 11 + 5 = 39. The simultaneous sitting takes 10 + 5 + 6 + 2 + 7 + 5 = 35, leaving four working minutes. Marking is budgeted separately at 30 × 3 = 90 minutes.
- The narrow weather-source check found support in indexed primary-study summaries for the difference between measured weather and reported cold or damp conditions. Neither study used knee pain to predict next-day rain. The publisher pages did not open for a full-text check, so field 10's browser-check status remains. [Ferreira and colleagues](https://www.oarsijournal.com/article/S1063-4584%2816%2930205-9/fulltext), [Thomas and colleagues](https://pubmed.ncbi.nlm.nih.gov/33933585/).
- Both unitplan.py runs printed `PASS docs/courses/library-and-research-skills-grades-6-to-8/s02.md`. Neither printed a unit 2 section-file finding.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 now supplies separate reference slips and scores what the student actually found.
2. Fields 5 and 6 now route the context and self-confirmation misses to matching error groups.
3. Fields 4 and 5 apply the course's unit-omission rule to retrieval and assessment.
4. Field 5 gives actual result records for the search-plan sample.
5. Field 4 gives the student a timetable entry to judge.
6. Field 5 includes two keyed lookups within the original sitting time.

unitplan.py check: 0 failures on s02.md. Result after fixes: FAIL. The rendered field 2 ownership error remains.
<!-- read-hashes {"unit:library-and-research-skills-grades-6-to-8:2": {"docs/courses/library-and-research-skills-grades-6-to-8/s02.md": "516f13762ff636c3"}} -->
