STATUS: FAIL
Line: days english-language-arts-grade-7 43

Read day 43 in full against the section and unit plans, all 14 section pieces, the assessment texts, relevant course rules and CSV records, earlier instruction and the receiving day 44. The five tasks cover the intended standards and run independently in the Check engine. Two FIRM findings prevent advancement to the final read. One concerns the mechanical handback check and the other concerns a source attribution students hear and read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u02-3/d043.md:84`, `u02-3/d044.md:32` | FIRM | mechanical | `lesson.py check` fails day 43 because the receiving page says “day 43 booklets.” The return exists in substance, but `scripts/lesson.py:547–549` requires the assessment or items to be named. | Begin day 44 line 32 with “Privately return day 43's assessment (both booklets, s02-A1 through s02-A5), day 42 exit tickets and discussion records.” Retain the existing five-minute allocation. |
| `texts/g7-u2-07.md:17,31`, `u02-3/d043.md:14,36,64` | FIRM | content | The printed byline assigns Nancy McNiff to the Natural Resources Conservation Service. The [published article](https://www.nrcs.usda.gov/our-agency/news/the-first-demonstration-project-coon-creek-watershed) identifies her affiliation as USDA Farm Production and Conservation Business Center. The day explicitly requires reading the incorrect byline aloud in both rooms. This breaks source fidelity under `lessons.txt` rule 13. | Correct the byline to “Nancy McNiff, USDA Farm Production and Conservation Business Center, August 18, 2025.” Correct the source credit and text register accordingly. Retain the NRCS publication link. |
| `items.csv:160` | SOFT | key | The sample summary for 43.1 says that organized efforts followed the storm damage. Callaway paragraph 2 explicitly places Bennett's campaign before the Dust Bowl. The example could encourage an overly simple chronology, although the key accepts other defensible readings. | Replace the summary in both `answer` and `samples` with “Dust storms exposed the public danger of soil loss and strengthened Bennett's earlier campaign for permanent conservation work.” |
| `items.csv:161` | SOFT | key | The 43.2 stem asks for three details across both paragraphs. The section plan at line 46 and the key require located details, with error AA for missing locations. The printed instruction could be clearer about the location requirement. | End the stem with “Cite three details across both paragraphs. Give the paragraph number for each.” |

Counts: 2 FIRM, 2 SOFT. Day 43: 2 FIRM, 2 SOFT.

**Data fixes for the lead:**

- `data/plans/ela-texts.csv:691`, `g7-u2-07`, `author` → `Nancy McNiff, USDA Farm Production and Conservation Business Center`.
- `data/plans/english-language-arts-grade-7/items.csv:160–161` → the two optional wording changes above.
- No change to `handbacks.csv:84`. Its three-minute return allocation is correct.

**For the layer above:**

`u02-3.md:42,106,275` requires all three Callaway paragraphs on source page 1 while keeping individual pages below 400 words. The registered selection contains 406 words. `lesson.words()` counts 400 prose words in the numbered paragraphs alone and 426 including the title, byline and note. The passage fits its reading minutes under `LESSON-DAY.md:21`. Resolve the separate printing conflict by allowing source page 1 to span sides 1a and 1b, breaking after paragraph 2. Keep the paragraph numbers, full selection, omission marks and McNiff's separate page 2. Update the print direction and source-file printing comment together. This conflict originates in the section plan and is not counted again against the day.

**Checked / not checked:**

- **Engine.** `ENGINES.md:107` exempts Check days from retrieval, `Show:` and an exit ticket. The page provides settling, individual assessment, collection and a two-sided handoff. No instructional small group is required.
- **Timing.** Regular and home paths total 18 + 8 + 6 + 10 + 5 + 3 = 50 minutes. Short paths total 14 + 7 + 4 + 8 + 4 + 3 = 40 and 16 + 7 + 5 + 9 + 5 + 3 = 45. Distribution is by row in the opening minute. Collection uses the final 30 seconds. Marking is 30 × 6 = 180 minutes, explicitly split into two 90-minute sessions. No simultaneous individual hearings are required.
- **Reading.** At 120 words per minute, Callaway takes approximately 3 minutes 23 seconds and McNiff 48 seconds. The opening six minutes accommodate distribution, directions, source introduction and Callaway. McNiff fits the 90-second independent reading interval. The student frame and questions total 173 words. The long assessment texts have separately allocated reading minutes.
- **43.1.** `d031.md:44`, `d032.md:30–46,58` and `d033.md:30–32` teach developing ideas, located evidence and objective synthesis. Checked `g7-u2-06.md:15–25`, the student directions, oral directions and preceding feature work. The fresh account requires its own evidence trails.
- **43.2.** `d033.md:38–54` and `d035.md:38–56` teach influence, chronology and located supporting details. Checked `g7-u2-07.md:15–25`, both question sheets and oral directions. Students must connect the local planning and employment evidence themselves.
- **43.3.** `d034.md:36–50`, `d040.md:37–43` and `d042.md:38` teach clause and phrase structure, dependency and noun modification. Checked the invented sentence and both sources. Neither supplies the requested annotations.
- **43.4.** `d040.md:37–55` and `choices.md:12–24` teach the four forms and their relationships. Checked Callaway, the earlier choices, all five stems and the teacher directions. Students must compose and explain their own set. The earlier models are put away.
- **43.5.** `d042.md:38–44,54,60` teaches attachment and logical actors. Checked the earlier examples, both assessment sources and the two invented sentences. The intended meanings identify the constraints without supplying corrected sentences.
- **Handoff and safety.** Checked `d042.md:89`, `d043.md:24,70–84`, `d044.md:24–54` and `handbacks.csv:82–84`. The five-minute return holds two minutes for discussion feedback and three for assessment routing. Supervised makeup precedes feedback. The warning covers deaths and displacement. No personal disclosure or reenactment is required.
- **Outside sources.** Verified the selected prose against [Callaway's conservation history](https://www.nrcs.usda.gov/our-agency/news/after-setting-roots-90-years-ago-nrcs-continues-to-grow-its-conservation-legacy), [McNiff's Coon Creek account](https://www.nrcs.usda.gov/our-agency/news/the-first-demonstration-project-coon-creek-watershed) and the cited [17 U.S.C. § 105](https://www.law.cornell.edu/uscode/text/17/105). No historical finding rests on memory. The error register itself identifies its anticipated errors as memory-based.
- **Mechanical checks.** Both requested `dayshape.py report` runs had no finding for section 2.3 or day 43. `frame.py check` returned zero failures. The filtered full `lesson.py check` reported the handback FAIL above and was still running at the last poll. The separate section check completed with that same single failure across six days and zero failures on the pieces. The proposed handback wording matched the checker's expression in a read-only test.
- **Not checked.** Browser printing and rendered pagination were disabled to preserve the read-only boundary. Classroom performance and actual writing speed remain untested. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:english-language-arts-grade-7:43": {"courses/english-language-arts-grade-7/u02-3/d043.md": "e376306cf3cf13b2"}} -->
