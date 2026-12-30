STATUS: FAIL  
Line: days english-language-arts-grade-7 64-69

I read days 64 through 69 in order, including teacher, student, home, shorter-calendar, materials and Tomorrow directions. I checked all 24 practice rows and six exits against their keys, source passages, teaching and handoffs. The five text days and the seminar day have the required structural parts. Two additional hard faults remain, involving the promised repair of connotation and the receiving page's premature disclosure of the day 69 makeup answer. The combined-calendar collision is counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d064.md:31,51 | FIRM | handoff | `u03-2.md:67` requires students to replace the charged word **and name the loss**. `u03-1.md:48` likewise requires identifying the lost attitude. The day only directs students to replace “stubborn” with “firm.” Its later groups repeat that same repair. A reader can complete the assigned substitution without addressing the missed connotation. | Add “Name the criticism that disappears when you make the change.” Require that explanation in the opening, the corresponding small group and its written equivalent. Use the existing five-minute slot. |
| d069.md:92 → u03-3/d070.md:14-17,31,63 | FIRM | handoff | Day 69 and `handbacks.csv:120` explicitly withhold transmission review and feedback until the six-minute makeup ends. Day 70 starts by giving back tickets and reviewing transmission as spread between hosts. The returning reader then receives the first-inference task during independent work. The answer has already been supplied. The receiving page also omits the sealed entries and staged release from its supplies and directions. | Change day 70. Whenever E69 is owed, withhold the matching feedback and transmission review. Use silent repairs. Supply the stored slip, diagram note, Rowan sentence, pen and separately sealed entries. Give two minutes for the inked guess and four for consultation and collection, including on the shorter route. Release feedback and review the meaning afterward. List the retained materials and dependencies. |
| d065.md:35 | SOFT | timing | The two-minute retrieval assigns 15 seconds to the prompts, 45 seconds to marking and 30 × 2 = 60 seconds to scanning. That uses all 120 seconds before the separate review of the three meanings. | State that the teacher supplies missing glosses during the scan or uses the opening seconds of Teach for the collective review. Preserve the two minutes of retrieval. |
| d066.md:35; texts/g7-u3-05.md:17-19 | SOFT | content | The opening expects a large writer's name, but the visible title and address identify the place and recipient. Montagu's name is in the source metadata. The lesson depends on that name reaching the printed heading. | Specify that the copied heading includes the author byline. Accept “the writer visiting Adrianople” with the place clue if the printed heading lacks it. |
| d067.md:39 | SOFT | engine | The teacher is told to pause after the question immediately before asking readers to mark where the question becomes the reply. If the pause is demonstrated at that boundary, the check gives away the placement of the slash. The independent exit still tests a different judgment. | Let readers mark the boundary silently before the teacher identifies the pause. Use the verbs of asking and answering only after scanning their marks. |
| d069.md:56-58; items.csv:415; wrongs.csv:545 | SOFT | key | The wrong example treats exceeding expectations as inherently mistaken for a recurring outbreak. The [CDC glossary](https://www.cdc.gov/nerd-academy/about/glossary.html) also defines an outbreak by occurrence above expectations. The example fails to compare the passages, but its medical premise can be defended. | Replace the wrong example with “B1 gives the expected number of Boston cases.” Explain that B1 gives neither that baseline nor the Boston example. Retain credit for an accurate comparison that recognizes overlap between the terms. |

Counts: 2 FIRM, 4 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 64 | 1 | 0 |
| 65 | 0 | 1 |
| 66 | 0 | 1 |
| 67 | 0 | 1 |
| 68 | 0 | 0 |
| 69 | 1 | 1 |

The day 69 count is for its broken outgoing handoff. The correction belongs on day 70.

Data fixes for the lead:

- `materials.csv:78`, `contact entries`, change `used_days` from `69` to `69 70`. Retain its separate-release directions.
- `items.csv:415`, `s03-P69-4`, replace the unsuccessful sample after the separator with “B1 gives the expected number of Boston cases.”
- `wrongs.csv:545`, `s03-P69-4`, make the same replacement in `shown`, change `error` to `C` and set `note` to “The claim attributes a Boston baseline to B1 that the passage does not supply.”

For the layer above: none beyond the vocabulary timing conflict recorded in the section report.

Checked / not checked:

- **Mechanical checks.** Both verbose `dayshape.py` reports completed and named no day or plan in scope. `lesson.py check` exited 1 overall with no matching output under `courses/english-language-arts-grade-7/u03-2/`. `frame.py check` returned zero failures.
- **Engines and minutes.** The full schedules total 50 minutes and the shorter schedules total 40. The text days provide 18, 16, 25, 25 and 18 scheduled independent minutes respectively. Day 68 uses the justified seminar override, with 16 scheduled minutes across its two individual parts. Its 105-second supported reading and 15-second redirection leave 14 minutes for individual work, above the 13-minute floor. The ten trios work concurrently. Nine one-minute turns plus two recording minutes fit the short discussion.
- **One adult.** Checked the whole-class scans, concurrent paired turns, eight and seven one-minute conferences inside their respective 15-minute reading blocks, separate repair groups, makeup attempts and collection allowances. Thirty slips at twenty seconds each equal ten marking minutes. These are planning calculations, without a classroom trial.
- **Reading load.** Used `lesson.py`'s `words()` on source selections, prompts and pieces. The stated longest-path allowances are 394 words on day 64, 396 on its fold, 395 on day 65, 397 on days 66 and 67, 394 on day 68 and 398 on day 69. They fit the 400-word ceiling when the specified oral readings and restricted rereads are followed.
- **Safety.** Checked the notices about death, exposure, enslavement and racist language, the silent alternatives, the prohibition on reenactment and the absence of required family health disclosures. No factual image contradiction was found. Rendered pages and physical folds were not inspected.

**Exit-by-exit teaching and answer check**

| Exit | Teaching located | Answer search and result |
|---|---|---|
| E64 | d061:37-47, d062:41-49, d064:33-49 teach located evidence, chronology, protection and regional versus worldwide scope. | Checked A3, B1, B2, B3, C1, Rowan 5 and 9, the timeline and earlier article work. B2 and the matching B3 opening remain withheld. The 1796 and 1967 comparison requires new evidence. The [federal history](https://www.cdc.gov/smallpox/about/history.html) supports the key. |
| E65 | d063:39,47 and d064:39,49 establish partial clues, verification and the vaccine-material change. d065:35-53 teaches word function, context, epi and pan. | Checked Arden 5, the glossary, A4, B1 and the proposed descriptions. The descriptions supply context for inference. Neither gives the complete explanation of the two word parts and their fit to the historical changes. |
| E66 | d062:41-49,57-59 and d066:39-49 teach selection, omission, confidence and locating matching details. | Checked Montagu 1 to 4, glosses, Arden 6 to 8 and Rowan 5. The final advocacy passage and Arden's selection first enter close analysis at the exit. The [Montagu letter](https://www.gutenberg.org/ebooks/17520.html.images) supports the intention and anticipated opposition. |
| E67 | d061:45-49, d063:43-47 and d067:33-43 teach reporting, evaluative language, the speaker change and the distinction between experience and record. | Checked the warning, letter, abbreviation notes, Arden 3 and 4, Rowan 5 and proposed label. The warning supplies necessary context. The independent judgment or purpose cue remains for the reader. [The James Lind Library's historical account](https://www.jameslindlibrary.org/articles/the-origins-of-inoculation/) corroborates the reported exchange and scar. |
| E68 | d064:37-49 and d068:33-51 teach limiting claims, preparing evidence, reconsidering a view and linking it to an article. | Checked the dedication, glosses, discussion record, Rowan 7, Arden 9 and caption. The five-word restriction is withheld until the ticket. The article supplies evidence, while applying the qualification remains new. The [1798 dedication](https://www.gutenberg.org/ebooks/29414.html.images) supports the distinction. |
| E69 | d063:47-53, d065:51-53 and d069:34-58 teach preliminary senses, grammatical function, pronunciation, different references and verification. | Checked Rowan 9, the diagram note, both delayed entries, the practice glossary and day 70. The original sitting preserves the first guess and requires a new application to contacts. The makeup route discloses the target meaning early, as reported above. |

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:english-language-arts-grade-7:64": {"courses/english-language-arts-grade-7/u03-2/d064.md": "f2c28745344ef18d"}, "day:english-language-arts-grade-7:65": {"courses/english-language-arts-grade-7/u03-2/d065.md": "b9b8722d736e9b2f"}, "day:english-language-arts-grade-7:66": {"courses/english-language-arts-grade-7/u03-2/d066.md": "60dbee714a90f4ce"}, "day:english-language-arts-grade-7:67": {"courses/english-language-arts-grade-7/u03-2/d067.md": "47d984524f05a522"}, "day:english-language-arts-grade-7:68": {"courses/english-language-arts-grade-7/u03-2/d068.md": "9acf51fe612cb05e"}, "day:english-language-arts-grade-7:69": {"courses/english-language-arts-grade-7/u03-2/d069.md": "e0bb404368107daf"}} -->
