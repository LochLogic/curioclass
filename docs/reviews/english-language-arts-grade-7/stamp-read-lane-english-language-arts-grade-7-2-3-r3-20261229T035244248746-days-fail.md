STATUS: FAIL  
Line: days english-language-arts-grade-7 43

I read day 43 in full, the section plan and all 14 non-day pieces, the unit plan, both assessment texts, the applicable course rules and data rows, and the earlier teaching and receiving-day passages. The five tasks preserve the assessment goals and have identifiable prior teaching. Two FIRM findings prevent a pass. The handback fails the mechanical check, and the shorter classroom schedules require additional supervised assessment time outside the stated course budget.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d043.md:82, d044.md:32 | FIRM | mechanical | `lesson.py` reports that items 1 through 5 are judged after class but day 44 never hands back “day 43's assessment.” The actual return is present, but “day 43 booklets” fails the required wording in `scripts/lesson.py:543-549` and `LESSON-DAY.md:357-360`. | Begin day 44's return with “Privately return day 43's assessment booklets (s02-A1 through s02-A5), day 42 exit tickets and discussion records.” Keep the existing feedback minutes. |
| d043.md:68 | FIRM | timing | The 40-minute route stops after 18 + 8 + 6 = 32 minutes and requires another 10 + 5 + 3 = 18 minutes in supervised study. It leaves eight classroom minutes unused and requires ten more minutes than the period supplies overall. The 45-minute route uses 18 + 8 + 6 + 10 = 42 minutes and requires another 5 + 3 = 8, exceeding its period by five minutes. `frame.md:180-181` allows only the four home reading sessions as additional time. A whole-class extra sitting has no allocated place. | Replace the routine supervised-study extension with an approved short assessment allocation preserving all five tasks, review and collection. Have the lead reconcile the fixed assessment minutes as described below. Retain supervised makeup for actual absences. |
| d043.md:14,36, g7-u2-07.md:17 | SOFT | content | The printed byline associates Nancy McNiff with the Natural Resources Conservation Service. The [original article](https://www.nrcs.usda.gov/our-agency/news/the-first-demonstration-project-coon-creek-watershed) identifies her as working for USDA's Farm Production and Conservation Business Center. The service hosts the article. The excerpt and task remain accurate. | Print “Nancy McNiff, USDA Farm Production and Conservation Business Center, August 18, 2025.” Retain the publishing service in the source credit. |
| items.csv:160 | SOFT | key | The example summary says organized conservation efforts followed storm damage. Callaway's second paragraph explicitly places Bennett's campaign before the Dust Bowl. The detailed trails acknowledge his earlier work, but the short summary blurs that chronology. | Replace the summary in both `answer` and `samples` with “Storms exposed the consequences of erosion and strengthened Bennett's longstanding case for permanent national conservation work.” |

**Counts:** 2 FIRM, 2 SOFT. Day 43: 2 FIRM, 2 SOFT.

**Data fixes for the lead:**

- `data/plans/english-language-arts-grade-7/items.csv`, `s02-A1`, `answer` and meeting example in `samples`: replace only the summary sentence as specified above.
- `data/plans/ela-texts.csv`, `g7-u2-07`, `author`: change to `Nancy McNiff, USDA Farm Production and Conservation Business Center` alongside the printed byline correction.
- Keep the standard `days.csv` day 43 `check_min` unchanged. The shorter allocations need a separate plan decision.

**For the layer above:**

- `s02.md:59-63,104,322` and `u02-3.md:220-227` allocate all 50 minutes. Provide explicit shorter assessment budgets consistent with `scope-and-sequence.md:255` and `frame.md:180-181`. A proposed allocation for testing is 14, 7, 4, 8, 4, 3 minutes at 40 and 16, 7, 5, 9, 5, 3 at 45, in existing task order. Preserve both sources, all scored requirements and the complete review. Test the shorter writing times before adoption. These proposed timings are untested.
- `u02-3.md:106,275,285` should clarify that its individual-page limit excludes the registered cold reading passages governed by reading minutes, as `LESSON-DAY.md:21,439-440` permits. Callaway has 406 registered prose words and 400 under `lesson.words()` before the title, byline and note. The passage cannot simultaneously remain intact on source page 1 and fall below 400 printed words.

**Checked / not checked:**

- **Engine.** `ENGINES.md:107` gives Check days their own sequence. Day 43 settles, administers independent work and collects once. No Warm-up, `Show:`, instructional small group or additional exit is required. The six headings and standard allocations agree with the section plan and `days.csv`.
- **43.1, RI.7.2.** Taught in `d031.md:44`, `d032.md:30-36,44-46,58` and `d033.md:30-32`. Checked the printed prompt, Callaway paragraphs 1 to 3, the title, omission note and spoken directions. Students must construct both trails and the objective summary. No supplied answer.
- **43.2, RI.7.3.** Taught in `d033.md:38-42,52-54` and `d035.md:38-40,52-56`. Checked McNiff's two paragraphs, intervening heading, prompt and oral directions. The source supplies the evidence. The reader must connect the employment purpose, local planning and labor using both paragraphs. No completed three-detail explanation is supplied.
- **43.3, L.7.1a.** Taught in `d034.md:36-40,50`, with the folded alternative in `d035.md:88-90`, and reinforced in `d040.md:37` and `d042.md:38`. Checked both marked spans and all earlier prompts. The general rules, causal function and noun modification remain for the student.
- **43.4, L.7.1b.** Taught in `d040.md:37-43,55,65` and reinforced in `d041.md:31`. Checked the reopened Callaway selection, earlier questions and the withheld practice choices. The four form names are directions. The four constructions and relationship explanations are unsupplied.
- **43.5, L.7.1c.** Taught in `d042.md:38-44,54,60`. Checked both sentences, the intended meanings, earlier demonstrations and the source pages. Specifying the intended actor and dusty object does not supply either grammatical correction.
- **Timing and load.** Standard day totals 18 + 8 + 6 + 10 + 5 + 3 = 50 minutes. At 120 words per minute the registered passages require approximately 3 minutes 23 seconds and 48 seconds respectively. The first-minute distribution, spoken directions and half-minute collection fit the standard path on paper. Students answer concurrently. Marking totals 30 × 6 = 180 minutes, divided into two 90-minute sessions. Teacher prose is 487 words, home prose 121 and student frame plus questions 173. The separately timed reading passages use the ELA text exception.
- **Handbacks and safety.** Checked `handbacks.csv:82-84`, `d042.md:60,89` and `d044.md:24-34,46-54`. Both assessment booklets, the earlier exit and discussion records have receiving work. The loss warning is present. No forced disclosure, reenactment or hazardous materials.
- **Sources.** Verified [Callaway's federal history](https://www.nrcs.usda.gov/our-agency/news/after-setting-roots-90-years-ago-nrcs-continues-to-grow-its-conservation-legacy) and [McNiff's Coon Creek article](https://www.nrcs.usda.gov/our-agency/news/the-first-demonstration-project-coon-creek-watershed) against the supplied selections. No outside factual conclusion rests on memory.
- **Mechanical checks.** Both requested `dayshape.py report` runs completed with no finding for this section or day. `frame.py check` returned zero failures. The repository-wide filtered `lesson.py check` did not finish in the sandbox. The course-filtered equivalent, `lesson_course.py english-language-arts-grade-7 39 44`, returned exactly one FAIL, recorded above. Its NOTEs were treated as information.
- **Not checked.** Rendered pagination, physical copier throughput, live classroom pacing and actual student writing speed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:english-language-arts-grade-7:43": {"courses/english-language-arts-grade-7/u02-3/d043.md": "70852d27e09f0f33"}} -->
