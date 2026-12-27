STATUS: FAIL
Line: section library-and-research-skills-grade-4 1.1

I read the complete section plan, all 18 supporting pieces, the unit plan, the relevant frame and scope lines, the section's planning and assessment records, and the prescribed teaching rules. The progression from narrowing a topic to planning and searching is coherent. The printed sources support the principal tasks. Three hard faults remain in the retrieval arrangements and the response lesson. The section needs a fix round before final reading.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u01-1.md:111 | FIRM | timing | The day 2 replay explicitly gives the three-way search nine minutes instead of the 14 reserved by `s01.md:34`. The unit requires 6 opening and materials + 10 replay + 14 search + 5 exit = 35. The five-minute E1 repair required by `handbacks.csv:2` brings that to 40. Even with preplaced materials, the short route needs 3 + 10 + 14 + 5 + 3 = 35 minutes in a 30-minute session. The section acknowledges the conflict without resolving it. `LESSON-DAY.md:156-158` protects the worked example from repair cuts. | Refer the allocation in unit field 4 to the lead as specified below. Once settled, put the agreed allocation on both replay paths and in `d002.md:89`. Preserve the five-minute E1 repair, actual model, board check and independent search. |
| u01-1.md:111,134 | FIRM | lost | `frame.md:134-137` expressly gives every student in a class without grade 3 library the ten-minute reteach. Both replay branches require more than ten retrieval misses. A class without that prior course can therefore bypass the required reteach on either day. Neither the opener nor the days restore this condition. | Start both branches with “Use this replay for everyone if the class did not take grade 3 library, or if more than ten students miss retrieval.” Carry the same trigger to `d002.md:89` and `d003.md:81`. Resolve the day 2 allocation above before using it. |
| fold.md:17-18, u01-1.md:49-51 | FIRM | content | The corrective demonstration asks how thick the fur is and predicts that it is thick, although `arctic.md:21` already establishes thick winter fur. The plan explicitly identifies treating this given detail as unknown as error D. The next row names only the missing job but adds a second step for location without naming that gap. This models the very confusion the repair should correct, contrary to `lessons.txt:33` and `s01.md:15,51`. | Change the Focus row's question to “How does the fur help?” and its prediction to “I think it keeps the fox warm.” Change Plan's first mark to “I need its job and where it grows.” Retain the passage and drawing steps. Change the corresponding B and C contrasts in field 4 and the error rows below. |
| u01-1.md:154-158 | SOFT | timing | The full day 4 routine gives four minutes to an optional second reading, where `s01.md:99` budgets four for collection. Desk stacks make a faster collection plausible, and the section provides the original collection option. The default allocation still differs from the unit's stated one. | Make the four-minute block explicitly cover collection, allowing the second reading only for the time saved by seated stacking. Keep the first exchange at three minutes. |
| desert.md:21 | SOFT | content | The overview paraphrases the quoted overview at `s01.md:42`. The information is equivalent, but the assessment master and unit plan have different texts. Restoring all 38 words without another adjustment would also exceed the section's 230-word source allocation. | Use the unit's overview verbatim and remove at least six words elsewhere in the source master, or have the lead adopt the shorter equivalent overview in the unit plan. Preserve every search destination and reading. |
| u01-1.md:3,183 | SOFT | other | The header omits the course, day range and count by kind requested at `UNIT-PLAN.md:237-238`. The assessment's shared-shape note contains two empty fields. | Add the course, days 1 to 6 and counts of two Understanding, one Fluency, one Application, one Check and one Respond. Replace the empty note with “Independent end-of-unit assessment. No separate practice or exit ticket.” |
| u01-1.md:226 | SOFT | other | The supports give alternatives for sight and writing but leave the physical folding operation to the student. `UNIT-PLAN.md:276-279` specifically asks how the work changes for a student who cannot fold. | Have the adult pre-fold and turn the appropriate panel on request, or provide separate covered panels with the same release order. Preserve the student's independent choices. |

**Counts: 3 FIRM, 4 SOFT.**

**Data fixes for the lead**

- `errors.csv:3`, letter B, `example` → `Day 1. For the coat, “What does it eat?” versus “How does the fur help?”`
- `errors.csv:4`, letter C, `example` → `Day 1. “How does it help?” versus “I think it keeps the fox warm.”`
- `sources.csv`, source `1coats`, `days` → `2 3 4 6`, covering the day 4 substitute when day 3 is lost.
- `sources.csv`, source `1trail`, `days` → `3 4 6`, covering the day 4 return of the locator slip.
- Retain the five-minute E1 allocation in `handbacks.csv:2`. The timing problem cannot be solved by deleting that repair.

**For the layer above**

- `s01.md:34` needs a revised day 2 replay allocation. The current 14-minute search reservation consumes all available time before the separately required E1 repair. A concrete option for the lead to consider is 6 opening/materials + 10 grade 3 replay + 5 guided search and board check + 5 independent E1 repair + 4 independent retracing + 5 exit = 35. For 30 minutes use 3 + 10 + 5 + 5 + 4 + 3. Explicitly permit the compressed model on this path only after establishing that all three routes and the book demonstration fit. This is a change to the unit's reservation and requires a decision above the section.
- `frame.md:72-74` describes 200 to 400-word source passages and a shorter accessible set, while this section uses short panels and a combined independent-reading ceiling of 350 words. Clarify whether the passage range applies to these miniature search materials. The short panels themselves are suitable for the intended skill.

**For the layers below**

- Day 2 needs the individual retrieval correction described in the days report.
- Day 3 needs a consistent replay instruction for prediction and an executable method for checking search logs.
- Day 5 needs the promised route when the response session is lost.
- Carry the section's replay and demonstration corrections into the affected day pages without counting those faults again.

### Late leans

- `g4-narrow-and-plan → ela:e4-research` — **(d) stands as written.** Library teaches narrowing, prediction and planning in weeks 1 to 6. ELA uses them later, beginning in week 8.
- `g4-narrow-and-plan → social-studies:ss4-canada-mexico-research` — **(d) stands as written.** The printed Arctic inquiry supplies a complete independent case when the neighboring-country project is unavailable.

### Checked / not checked

- Read the named kit lessons first. Checked the section's eleven fields, the six day blocks, checks, error examples, supplies, source records, retrieval, repairs, shortened sessions, and family and home provisions.
- Both `dayshape.py report` commands found zero deviations. The frame fallback returned zero failures.
- The filtered `lesson.py check` stopped because the sandbox had no writable temporary directory. The read-only `lesson_course.py` check with browser printing disabled reported zero failures across all six days and 18 pieces. Print pagination and physical slip fit remain unverified.
- Examined all five distinct embedded pictures for factual agreement with the text and keys. No picture-content fault found. Artistic quality was outside this read.
- Verified the photograph's creator, April 2007 date and public-domain status against the [USGS photograph record](https://www.usgs.gov/media/images/winter-phase-arctic-fox-northern-coast-alaska). Verified the fur and tail claims against [National Park Service Arctic Animal Discovery](https://www.nps.gov/features/bela/arcticAnimalDiscovery/Simple/index.html) and [Follmann and Fay, The Arctic Fox, page 3](https://www.govinfo.gov/content/pkg/GOVPUB-I-4b819db92c03d5f18b79350280b5a3bf/pdf/GOVPUB-I-4b819db92c03d5f18b79350280b5a3bf.pdf#page=3).
- Verified the desert cooling and cloud explanation against [Penn State's Clouds, Water Vapor, and Temperature](https://courses.ems.psu.edu/meteo3/node/1972). The unit's [Joshua Tree desert background page](https://home.nps.gov/jotr/learn/nature/deserts.htm) was inaccessible. The independently opened meteorology source supports the relevant claims. The particular temperature readings and wheel tests are labeled invented.
- Error predictions are from memory as identified in the plans and ledger. Timing judgments are arithmetic and professional estimates, untested in a classroom. No outside factual conclusion relies solely on memory.
- Ran `school_year.py pack` and considered the two applicable links. Did not consult earlier reviews, restricted folders or history.

**Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs).**

<!-- read-hashes {"section:library-and-research-skills-grade-4:1.1": {"courses/library-and-research-skills-grade-4/u01-1/arctic.md": "a5fc6a1afe5ae800", "courses/library-and-research-skills-grade-4/u01-1/card.md": "9dc372e20319baf7", "courses/library-and-research-skills-grade-4/u01-1/coats.md": "3b5a9cc8d48535c8", "courses/library-and-research-skills-grade-4/u01-1/cycle.md": "080f556c8a14c061", "courses/library-and-research-skills-grade-4/u01-1/desert.md": "92595c8e344a73c9", "courses/library-and-research-skills-grade-4/u01-1/family.md": "0f2cdcee7ce9d174", "courses/library-and-research-skills-grade-4/u01-1/focus.md": "22f568d31cce7ddc", "courses/library-and-research-skills-grade-4/u01-1/fold.md": "6e5b2316ae76866b", "courses/library-and-research-skills-grade-4/u01-1/inquiry.md": "ce03f8e4788722ac", "courses/library-and-research-skills-grade-4/u01-1/opener.md": "a01aa3185d46c68a", "courses/library-and-research-skills-grade-4/u01-1/order.md": "724525b437752c35", "courses/library-and-research-skills-grade-4/u01-1/plan.md": "0ecb9f6ce80b5c22", "courses/library-and-research-skills-grade-4/u01-1/pool.md": "89bd4b6f730d8e05", "courses/library-and-research-skills-grade-4/u01-1/record.md": "a2d6d11c9e306c2f", "courses/library-and-research-skills-grade-4/u01-1/replay.md": "fa0cf1d73897b125", "courses/library-and-research-skills-grade-4/u01-1/routes.md": "7580732f5f3956fc", "courses/library-and-research-skills-grade-4/u01-1/scenario.md": "e66457c62ae04817", "courses/library-and-research-skills-grade-4/u01-1/trail.md": "f47e53a5a8b01844", "docs/courses/library-and-research-skills-grade-4/u01-1.md": "f899a6ec15b3d983"}} -->
