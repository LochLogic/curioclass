STATUS: FAIL  
Line: days english-language-arts-grade-7 61-63

I read days 61, 62 and 63 in full and in order, including the home and shortened routes, all thirteen assigned practice and exit rows, their wrong answers, the referenced pieces, both articles and the adjoining hand-offs. Days 61 and 62 pass. Day 63 needs two corrections before the set is ready for Claude's final read. The mechanical engine checks are clean for these days, and none of the three scored exits gives away its complete answer.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d063.md:33–35 | FIRM | engine | The opening repair for error U tells readers to underline the shared practice in Rowan 5 and Arden 3. That practice is smallpox inoculation. Immediately afterward, `s03-P63-1` asks readers to mark what *variolation* names in Rowan 5. The required answer is precisely the phrase the U group has just marked. This breaks the fresh technical-word retrieval in `s03.md:51`, `u03-1.md:116` and I1 for those readers. Both the guided and written U routes can trigger it. | Use Rowan 6 and Arden 9 for the U repair. Underline the common use of cowpox for protection, then identify a difference in emphasis. Leave Rowan 5 unmarked until everyone attempts `s03-P63-1`. Keep the existing five-minute repair and three-minute retrieval. |
| d063.md:43–47,83 | FIRM | lost | `s03.md:210,218` requires the teacher to contrast a copied definition with an explanation of what it clarifies on day 63. `u03-1.md:51` specifies the contrast using *particular*. The lesson models a useful exposure note but never shows the inadequate definition beside a connected explanation. The shortened route also omits that contrast. Error W is scored on this day's exit. | In the existing note-model minutes, contrast “Particular means specific” with “A particular disease means protection against one disease, not every disease.” Use a separate practice sentence so Rowan 4's reserved question stays closed. Then demonstrate the exposure note briefly. Keep both sides of the contrast in the one-minute short model. |
| d061.md:37–45 | SOFT | content | The section plan at lines 75–76 calls for modeling what comes first. The day explains emphasis and points to chart headings, but its fifteen-second model does not actually specify an example entry. “Again” presumes a model that the preceding directions leave implicit. | Replace the general chart direction with a spoken example such as “Rowan, paragraph 1, opening position, an event that never happened.” Point to the corresponding fields and leave Arden's entry for students. |
| d061.md:33,69–70 | SOFT | other | The unit question is required as an introduction, but the home direction expects an additional answer without an item row. LESSON-DAY.md:54–56 requires questions students answer to have rows. The existing opening-detail item already supplies the day's initial evidence. | Present the unit question as the question readers will investigate. Use the response to `s03-P61-1` as their initial idea and remove the separate expectation of another answer. |
| d062.md:47 | SOFT | timing | Students have one minute to answer, followed by a 90-second teacher scan while they underline a single supporting phrase. Thirty looks at three seconds each fit the scan, but a reader who finds the phrase quickly has little to do during the remainder. Kit lesson 63 calls for sustained work during scans longer than a minute. | During the scan, have readers underline the possibility in Rowan 2 and mark the phrase in Rowan 3 that rules it out. Keep the subsequent July-test model. |
| d063.md:35 | SOFT | handoff | The context cue is explicitly reserved for day 60 misses. A reader who succeeded on day 60 but gives an everyday meaning today is not expressly included. The model is available within the existing slot. | Say to show the “also called” clue for anyone who misses today's medical sense, including readers flagged on day 60. |

Counts: 2 FIRM, 4 SOFT

| Day | FIRM | SOFT | Verdict |
|---|---:|---:|---|
| 61 | 0 | 2 | PASS |
| 62 | 0 | 1 | PASS |
| 63 | 2 | 1 | FAIL |

**Data fixes for the lead:** none for the day items, keys, wrong answers, materials or handback rows. The section report identifies the word-list and ledger corrections.

**For the layer above:** The E63 stimulus exception identified in the section report needs clarification. No additional change to a day goal, assessment demand or time allocation is needed.

**Checked / not checked:**

- The complete `dayshape.py shape` output establishes the `text` engine, the ten-minute independent-work floor and the required Together check. Both verbose reports returned no finding for these days.
- The full filtered lesson check stopped with a traceback. The fallback frame check passed. Direct `check_day` and `new_day_gates` checks returned zero failures for all three days. Their only notes concern the number 21 in the kit metadata. Printed fit was not verified.
- All three teacher pages count exactly 750 words. The home blocks count 142, 66 and 158 words, respectively. The student pages with their practice prompts count 63, 68 and 63 words. The separate exits add 16, 24 and 34 words. Even including the chart, applicable note and glossary sheets, editorial stimulus, delayed entry and a prior makeup prompt, the supplementary reading stays below 400 words. The separately timed long anchor texts fall under LESSON-DAY.md:21.
- The day files use their item references in order. The practice and exit rows have corresponding wrong-answer records. No scored key examined excludes an equivalent supported answer.

**Engine and timing audit**

| Day | Retrieval and check | Independent work and hand-off | Minutes checked |
|---|---|---|---|
| 61 | Lines 31–33 retrieve central idea and comparison. Line 45 gives a page mark, 30 individual looks and a response for widespread or isolated misses. | Line 49 gives the day 60 group five minutes and leaves ten for reading. Other readers have books and logs. Lines 57 and 90 close with E61 and send the evidence to day 62. | Standard 4 + 3 + 19 + 15 + 5 + 4 = 50. Short 3 + 2 + 2 + 15 + 12 + 3 + 3 = 40. Home 4 + 3 + 16 + 13 + 4 = 40. |
| 62 | Lines 31–35 retrieve comparison and explicit versus inferred information. Line 47 gives a jot, a scan and both response branches. | Line 53 provides the deferred group, individual reading and makeup. Lines 63 and 92 return E62 to the two day 63 repair slots. | Standard 6 + 4 + 8 + 15 + 13 + 4 = 50. Short 6 + 3 + 6 + 15 + 6 + 4 = 40. Home 5 + 11 + 12 + 4 + 4 = 36. |
| 63 | Lines 31–35 attempt technical-word retrieval, compromised for the U group as reported above. Line 45 checks every jot and includes a teacher response. | Lines 53–55 give the deferred group five minutes and leave twelve independent minutes, ten on the short route. Lines 63 and 93 send E63 to day 64. | Standard 8 + 3 + 10 + 17 + 6 + 6 = 50. Short 8 + 3 + 8 + 15 + 6 = 40. Home 5 + 9 + 16 + 6 = 36. |

- **Day 61.** The leads total 85 words in one minute. The opening scan takes 30 × 2 seconds = 60 seconds during two minutes of writing. Whole reading takes 1,200 ÷ 120 = 10 minutes, followed by seven minutes of supported pauses. The Together check takes 15 + 30 + 60 + 15 = 120 seconds. Individual work allocates 5 + 8 × 1 + 2 = 15 minutes. Fifteen pairs work concurrently for two one-minute turns. E61 has 210 seconds for reading and writing and 30 for collection. The short route's returning readers retain ten minutes for the whole reading after five minutes of makeup or guidance.
- **Day 62.** The opening provides 3 + 2 + 0.5 + 0.5 = 6 minutes. The Together reading covers 157 words, about 79 seconds at the planning rate. The one-minute jot and 90-second scan leave about 251 seconds for marking, feedback and modeling in the full part. Reading allocates 5 + 7 × 1 + 3 = 15 minutes. Concurrent pair work takes 5 + 2 + 2 + 4 = 13 minutes. The exit's two paragraphs total 126 words, about 63 seconds, leaving approximately 147 seconds for short notes before collection.
- **Day 63.** The opening allocates 5 + 1 + 1 + 0.5 + 0.5 = 8 minutes. The four-minute substitution task includes one minute to write and 30 × 2 seconds = 60 seconds to scan. The final read-aloud covers 227 words, approximately 114 seconds of the available 120. The two independent orders take six minutes after eleven minutes of vocabulary work. The makeup route takes 4 + 10 + 3 = 17 minutes, or 4 + 8 + 3 = 15 when shortened. The partner round takes 2 + 2 + 2 = 6 minutes concurrently. E63 takes 120 seconds for guesses, 120 for annotations including the concurrent 60-second scan, 90 for clarification and 30 for collection.
- Preparation allocations are 8 + 2, 6 + 2 and 6 + 2 minutes. Numbered folders, advance placement, stack cutting and seated simultaneous work support the single-adult plan. Marking is 30 × 20 seconds = 600 seconds, or ten minutes each day. Actual copying, movement, handwriting and marking speeds remain untested.

**Exit-by-exit teaching and answer search**

| Item | Where taught | Where the answer was sought and result |
|---|---|---|
| `s03-X61` | `d061.md:31–45,49–53` teaches selection, emphasis, contribution and comparison through the leads and chart. | Checked both whole articles, particularly paragraph 11 of each, the opener, chart, teacher language, practice prompts and home directions. The endings supply the evidence students must interpret. No earlier model supplies the requested supported contrast. |
| `s03-X62` | `d062.md:31–49,57–59` distinguishes statement and inference, models citations and connects selected details to interpretation. | Checked both seventh paragraphs, the lead work, the summer model, the chart and partner prompts. Arden explicitly discusses organization, but students still have to construct the comparison and support an inference across both articles. No complete answer is supplied. |
| `s03-X63` | `d063.md:35–47,53–59` teaches contextual technical meaning, figurative interpretation, connotation, substitution and checked vocabulary notes. The missing W contrast is reported above. | Checked Arden 10, Rowan 9, the proposed edit, both glossary resources, the note sheet, teacher examples, student prompts and home directions. The definition appears only after the initial response is ruled off. The new imagery, praise and practical consequence remain for students to interpret. |

- **Hand-offs.** Day 60 lines 84–86 promise both papers and the later retrieval flags. Day 61 receives them. Day 62 returns E61 and provides a five-minute repair. Day 63 returns E62 with separate opening and independent-work routes. Day 64 lines 31 and 51 receive E63, provide the A, B and W repairs and preserve six minutes for makeup. The corresponding handback rows agree on the available slots.
- **Sources and safety.** The historical and medical source checks are listed in the section report. The teacher explicitly addresses deliberate risk, deaths and enslavement, permits private participation and avoids demonstrations and family health questions. The lessons contain no scored visual requiring a separate factual correction.
- No classroom observation or print rendering was performed. No historical or medical conclusion in this verdict rests solely on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:english-language-arts-grade-7:61": {"courses/english-language-arts-grade-7/u03-1/d061.md": "5cf0fbe10f157a5f"}, "day:english-language-arts-grade-7:62": {"courses/english-language-arts-grade-7/u03-1/d062.md": "58bb360f116b7f2e"}, "day:english-language-arts-grade-7:63": {"courses/english-language-arts-grade-7/u03-1/d063.md": "6a129692b6535022"}} -->
