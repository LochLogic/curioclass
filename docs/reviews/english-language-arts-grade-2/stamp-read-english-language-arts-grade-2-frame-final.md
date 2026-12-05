STATUS: PASS
Line: frame english-language-arts-grade-2 (trusted final read)

Read the whole grade 2 ELA frame against its frames.csv and course-list.csv rows, all 30 grade 2 rows of data/progressions/ela.csv (with the grade 1 and grade 3 rows as context), the ELA lens, RUBRIC-ELA.md, AGENTS.md "Reads and stamps" and DEFAULTS.md. No hard fault: the unit and day counts, minutes, placements, seams and standards all hold. Five SOFT points remain, and three progression gaps go to the layer above.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/english-language-arts-grade-2/frame.md:126 | SOFT | standard wording | Unit 1 owns SL.2.3, but its "What students learn" cell only says "asking for clarification in named protocols (SL.2.1a to c)". The standard's other parts, answering questions about what a speaker says and asking to gather more information or deepen understanding, are not named. Clarification is covered, so this is not a hard gap. | After "(SL.2.1a to c)" add: "; asking and answering questions about what a speaker says to clarify, gather more information or deepen understanding (SL.2.3)". |
| docs/courses/english-language-arts-grade-2/frame.md:127 | SOFT | sequence note | Unit 2 teaches L.2.4b, the meaning of a known prefix (unhappy, retell). Children are first taught to decode un- and re- in cycle 15, which is unit 3, and grade 1 decoded only inflections. The frame does not say how unit 2 meets prefixed words that children cannot yet decode. | Add to unit 2: "Prefixed words for L.2.4b are read with or by the teacher until cycle 15 teaches un- and re- to decode." |
| docs/courses/english-language-arts-grade-2/frame.md:163 | SOFT | cross-subject wording | The frame says the fossil texts "meet" 2-ESS1-1. That standard is about Earth events that happen quickly or slowly and does not name fossils, which NGSS takes up in grades 3 and 4. The fossil sentence itself is accurate at grade level, and science's frame (line 214) calls this a shared slow-change topic. | Replace "meet science's 2-ESS1-1" with "share the slow-change idea of science's 2-ESS1-1 (fossils themselves are not part of that standard)". |
| docs/courses/english-language-arts-grade-2/frame.md:150 | SOFT | cross-subject lean | Social studies' ss2-claim-sources, from about week 7, has each reason name its source. ELA's unit 4 seed packet takes "only the unit's texts as reasons" but does not ask the child to say which text. The e2-opinion row also allows observations as reasons, so the frame is narrower than the row. | In the lean's last cell, add: "each reason names the text it comes from, as in social studies". Optionally say "the unit's texts and class observations" to match the row. |
| docs/courses/english-language-arts-grade-2/frame.md:85 | SOFT | seam (faithful to the rows) | The seam hands e2-sentences on to e3-sentences for L.3.1a, which explains what nouns, verbs, adjectives and adverbs do. That skill grows from e2-grammar's adjectives against adverbs (L.2.1e), but e2-grammar hands on only to e3-word-forms. The frame copies the rows correctly, so the fix belongs to the progression. | None in the frame; see For the layer above. |

Counts: 0 FIRM, 5 SOFT.

For the layer above:
- e2-word-strategies (L.2.4d, the parts of a compound word) leans on compound decoding from grade 1's e1-syllables (RF.1.3e). Its `assumes` lists only e1-word-strategies, and e1-syllables hands on only to e2-two-syllable-words. Owner call: add e1-syllables to e2-word-strategies `assumes` and add e2-word-strategies to e1-syllables `hands_on`, or record that the dependency is left out on purpose. (Unit 4's cycle 24 compound retrieval already covers the teaching.)
- e3-sentences owns L.3.1a, what the parts of speech do, which builds on e2-grammar (L.2.1e), but it assumes only e2-sentences. Owner call: add e2-grammar to e3-sentences `assumes` and add e3-sentences to e2-grammar `hands_on`.
- e2-opinion's cross_subject cites ss2-claim-sources (a reason that names its source), but the row's notes do not ask the grade 2 opinion to name its source. Owner call, optional: add "each reason names the text it comes from" to the row.

Checked:
- frames.csv row 33 (4 units, 160 days, 120 to 120 minutes, 5 a week, 32 weeks) and course-list row 19 (ela-k12, core) match the frame. Grade 3's 90 minutes (frames.csv row 34) matches the frame's comparison.
- Days: 32 + 42 + 41 + 39 = 154 unit days, plus 4 check days and 2 respond days, makes 160. Check 1 falls on days 75 and 76 with response on day 77, and check 2 on days 158 and 159 with response on day 160. Both fit the unit day ranges (unit 2 ends on day 74, unit 3 runs from day 78 to 118, unit 4 from day 119 to 157).
- Weeks: the frame's week numbers in the Cross-subject section match these day ranges.
- Base lessons: the module topic lessons add to 30 + 39 + 38 + 36 = 143, so the topic block has 11 spare days (2, 3, 3 and 3 by unit). The unit 3 claim of "3 spare days" holds.
- Skills Block: 26 cycles of 5 lessons make 130 lessons, split 25, 35, 35 and 35 across the modules, so the foundations block has 24 spare days. Check rounds of 15 children at 5 minutes cover 30 children in 2 days, 75 minutes a day, inside the 120-minute day.
- Placement: all 30 grade 2 rows are placed, each exactly once (8, 11, 5 and 6 by unit), and no row of another grade is claimed. Each unit's Owned standards match the standards of its rows.
- Every Common Core grade 2 code in the standards file is owned by a row. W.2.4, W.2.9 and W.2.10 are placeholders the file leaves out.
- Every grade 2 row assumes only grade 1 rows, so no unit order is forbidden.
- Both seam tables hold: all 31 grade 1 `hands_on` and `assumes` links and every grade 2 to grade 3 link check out both ways, and the frame's descriptions match the grade 3 rows.
- Models table: every model_in and model_out matches the rows, every model comes from grade 1, and every model goes on to grade 3.
- Anchor share: 4 of 7 anchor sets are informational, which is 57.1 percent.
- Facts checked against what I know: Mary Anning; Jacobs 1894; La Fontaine book I fable I, in Wright's translation; Ozaki's "old man who made withered trees to flower"; the hummingbird tale's uncertain origin.
- Codex's four points, read again:
  - 2-ESS1-1: SOFT wording only.
  - The e1-syllables and word-strategies handoff: for the layer above.
  - The grammar and sentences handoff: for the layer above.
  - Opinion source attribution: SOFT lean, and optional for the layer above.
- `python -X utf8 scripts/frame.py check`: "frame english-language-arts-grade-2: 0 failure(s)", with the note "4 units, 160 days (154 in units, 6 for checks and respond days)".
- The social studies and science grade 2 frames were opened only to confirm the lean rows and unit weeks cited here.

Not checked: scope and sequence, days.csv, unit plans, days. Also not checked: the source store's files on S: (lesson counts, the 25 decodable readers, the license excerpt) and the frame's school-day numbers for the other courses' units.

<!-- read-hashes {"frame:english-language-arts-grade-2": {"docs/courses/english-language-arts-grade-2/frame.md": "8690094f0b102ede"}} -->
