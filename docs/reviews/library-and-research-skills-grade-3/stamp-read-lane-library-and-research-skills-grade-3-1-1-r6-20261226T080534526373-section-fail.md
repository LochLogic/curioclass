STATUS: FAIL
Line: section library-and-research-skills-grade-3 1.1

Read the complete section plan, all 13 supporting pieces, the unit plan, the applicable course rules and ledger rows, and the five lessons against the plan. The inquiry sequence, separation of assessment materials, source credits and differentiated response cases are sound. Two hard faults remain in the section itself. The retrieval decision misses a class of incorrect responses, and several questions children actually answer have no item record. The shorter assessment schedule also needs resolution above this section.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u01-1.md:70,134-135` | FIRM | handoff | `s01.md:32` requires the whole-class reteach when more than a third miss the question-word task. `items.csv:27` requires a question beginning with a question word. The section counts only statements. Eleven children writing “Did a dog make these tracks?” and nineteen meeting the criterion produce eleven misses but zero statements. The specified class reteach does not start. | Count every response that fails to ask an on-topic question beginning with who, what, where, when, why or how. Lead everyone when that count exceeds ten or the class missed grade 2 library. Otherwise coach all children who missed the criterion. Keep A for statements. Give the yes-or-no question a question-word rewrite without misdiagnosing it as a statement. |
| `u01-1.md:108-110,172,254-256`, `starters.md:11-15` | FIRM | lost | `LESSON-DAY.md:54-57,291-294` and `lessons.txt`, point 20, require rows for questions students answer, including practice. The fourth park question is tested independently and explained, the three supplied spider questions can become children's actual inquiries, and the three planned discussion questions have no corresponding rows. The existing `s01-P1-1` through `s01-P1-3` cover the three-way sort, and `s01-P3-1` and `s01-P3-2` cover different warm-up questions. | Add the seven practice rows specified below. Reference their IDs in the lesson or piece where the child encounters the question. Keep the spider answers in the teacher key and the folded sources hidden until selection. |
| `u01-1.md:169,174` | SOFT | engine | The 15-minute On your own heading includes two 45-second prediction turns and three minutes of shared source opening. `ENGINES.md:35` and `lessons.txt`, point 19, exclude partner listening from solo work. The six writing minutes and four search minutes still provide ten genuine independent minutes, above the seven-minute course floor. | Identify the ten independent minutes explicitly. Describe the remaining time as prediction exchange and shared source access within the project work period. |
| `u01-1.md:265`, `background.md:13-15`, `sources.md:11` | SOFT | content | The plan promises shorter readings with two plausible sources. The supplied material has a 24-word introduction and six captions totaling 77 words. No reduced selection is identified for a teacher who needs the promised support. The read-aloud route remains usable. | Specify two-source combinations for the three starter questions, retaining a plausible alternative and the answering detail. Keep all six sources available for students' own questions. |
| `u01-1.md:101,125,160,211` | SOFT | timing | Each optional cut removes four minutes from 35, leaving 31. The shorter-session rule in `scope-and-sequence.md:188-190` provides further trimming for teaching days, but the section does not identify the final minute to remove while protecting the retrieval repairs and day 3 say-back. | Give an explicit 30-minute route. After the four-minute cuts, use four-minute exits on days 1 and 2, a three-minute Teach on day 3, and a five-minute exit including transitions on day 5. Preserve the independent floors, both robot sorts, the notebook correction and the assigned retry. |

Counts: 2 FIRM, 3 SOFT

**Data fixes for the lead**

- `errors.csv`, stretch 1, letter A, `if_many`. Replace “or more than ten wrote statements” with “or more than ten missed the on-topic question-word task.” Retain the stated time allocations. Keep the error description specific to statements.
- Add the following `items.csv` rows. All are stretch `1`, unit `1.1`, `check=practice`, `judged=teacher`, `skill=g3-research-questions`, version `1`. Use the answer as the look-for and the two indicated responses as meets and misses samples. Use spoken delivery for the discussion questions and paper delivery for the starter card.

| New ID | Day and practice | Code and part | Stem | Answer and sample contrast |
|---|---|---|---|---|
| `s01-P1-4` | 1, Together and On your own | `AASL.I.A.1`, fit | Where is the gate? | The park map places it by the pond. “By the pond” / “Green.” |
| `s01-P1-5` | 1, Partners | `AASL.I.A.1`, labels | What would we still need if we lost the pond log? | The pond's shade time. “When the pond is shady” / “The awning color.” |
| `s01-P2-9` | 2, Partners | `~AASL.IV.A.1`, sort | What changed when we moved the run to tomorrow? | The exact chance result is unsettled. “No report can give tomorrow's finish yet” / “Read today's report.” |
| `s01-P3-3` | 3, On your own | `AASL.I.A.1`, fit | Which threads support the web? | The strong spoke-like threads in *Threads Like Spokes*. “The threads like wheel spokes” / “The dew drops.” |
| `s01-P3-4` | 3, On your own | `AASL.I.A.1`, fit | What helps hold an insect in place? | A supported sticky-thread or glue explanation. “Sticky silk helps hold it” / “Dew holds it.” |
| `s01-P3-5` | 3, On your own | `AASL.I.A.1`, fit | What does a spider do with a safety line? | The jumping spider anchors itself when jumping. “It uses silk to hold itself” / “It uses the line to see.” |
| `s01-P3-6` | 3, say-back | `AASL.I.A.1`, fit | Which part of the page answered your question? | Identify the matching detail in the chosen source. “The large eyes explain how it spots food” / “The title looks interesting.” |

Add corresponding `wrongs.csv` examples for the misses, using existing errors I for an unsupported finding, K for an irrelevant source detail and C for looking up an unsettled future result as applicable. No change to the assessment targets or existing exit IDs.

**For the layer above**

- `scope-and-sequence.md:188-192`, `s01.md:37`, `days.csv:5`. The 30-minute assessment route says day 4 fits as written after skipping openers. Day 4 has no optional retrieval opener. Its required allocation is 3 + 4 + 14 + 5 + 6 + 3 = 35 minutes. Even reducing setup and cleanup to two minutes each gives 2 + 4 + 14 + 5 + 6 + 2 = 33. Add an explicit short-session allocation to the scope and unit plan, for example 2 setup + 2 passage and directions + 14 questions + 4 access and collection + 6 sort + 2 cleanup = 30. Preserve supervised additional access and the prohibition on releasing the sort before all question edits are secured. Retain the existing 35-minute ledger allocation for the regular sitting.
- `frame.md:69-71`, `s01.md:39,101`. Reconcile the 150-to-300-word source-passage expectation with the deliberately short unit 1 background, caption set and prescribed 43-word assessment passage. Specify that these short introductions and caption sources are permitted in unit 1 if that is the intended exception. Lengthening the assessment passage from below would change the prescribed check and its reading load.

**For the layers below**

Carry the corrected retrieval trigger into day 2 and connect the missing practice rows to the relevant pages. Day 3 also needs to retrieve the wonder expressly saved on day 1. See the days report for the independently originating fault.

### Late leans

- `g3-research-questions` → `ela:e3-short-research` — **(d) stands as written.** The library unit teaches the question-writing move before ELA needs it. The model, guided practice and inquiry supply the instruction locally. `frame.md:202` and `scope-and-sequence.md:58-60` explicitly anticipate this order.

**Checked / not checked**

- Read `lessons.txt` first, the complete section and unit plans, all 13 pieces, applicable frame and scope rules, defaults, engine and lesson rules, and the relevant ledger records.
- Both requested `dayshape.py report` runs found no fault in section 1.1. Their sole flagged plan was day 8 in section 2.1. `frame.py check` returned zero failures.
- The full rendering check stopped because the sandbox had no usable temporary directory. The scoped non-rendering lesson check returned zero failures across all five days and 13 pieces. Printed pagination and slip fit remain unverified.
- Verified the embedded photo and its attribution against [Megan Casteel's Spider web with dew drops](https://www.fws.gov/media/spider-web-dew-drops). The two embedded copies are identical and show dew on silk without a feeding scene.
- Verified the web structure, glue and capture descriptions against [Eberhard's orb-web study](https://repository.si.edu/server/api/core/bitstreams/9409383e-e46f-4cd4-a57d-38c5b14ff466/content#page=2), the hunting and anchor-silk descriptions against [Jumping Spider](https://www.nps.gov/articles/000/jumping-spider.htm), and the assessment facts against [Camel](https://animals.sandiegozoo.org/animals/camel).
- The error predictions are identified as from memory in the plans and register. Their frequency has not been established in a classroom. No outside factual finding in this report rests on memory.
- The optional town sources are locally supplied and were unavailable for inspection. The stand-alone route was checked.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:library-and-research-skills-grade-3:1.1": {"courses/library-and-research-skills-grade-3/u01-1/background.md": "c2b9aba56cd16f1b", "courses/library-and-research-skills-grade-3/u01-1/camel.md": "643c1d142731602d", "courses/library-and-research-skills-grade-3/u01-1/cycle.md": "6a306b2624990885", "courses/library-and-research-skills-grade-3/u01-1/family.md": "992d48aca31553da", "courses/library-and-research-skills-grade-3/u01-1/opener.md": "b02c027c719d6e6d", "courses/library-and-research-skills-grade-3/u01-1/park.md": "fd11f061b7d3024d", "courses/library-and-research-skills-grade-3/u01-1/question.md": "23a18d76d08b1a5b", "courses/library-and-research-skills-grade-3/u01-1/record.md": "6a84fca8a58778e0", "courses/library-and-research-skills-grade-3/u01-1/reflection.md": "dc9014c7972844f6", "courses/library-and-research-skills-grade-3/u01-1/robots.md": "18b4c810342d913f", "courses/library-and-research-skills-grade-3/u01-1/sources.md": "db0ea7a5d08a21d9", "courses/library-and-research-skills-grade-3/u01-1/starters.md": "49ade02830ff19a6", "courses/library-and-research-skills-grade-3/u01-1/tracks.md": "eee5db3e1b7919aa", "docs/courses/library-and-research-skills-grade-3/u01-1.md": "e1adc725a494bfb4"}} -->
