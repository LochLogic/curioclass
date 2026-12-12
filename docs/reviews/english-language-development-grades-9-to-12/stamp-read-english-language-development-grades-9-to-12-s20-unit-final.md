STATUS: FAIL
Line: unit english-language-development-grades-9-to-12 20

I read s20.md in full, along with its rendered facts (plan_facts.py). I checked it against the frame row for unit 20 and the lines that name it (frame lines 61, 87, 225, 238, 261, 291, 433 to 438), the scope and sequence unit 20 section and the grade 11 course-level checks, days.csv days 337 to 354 and the rows that come back later (362, 373, 401 to 403, 421, 518, 562), and the progression rows g11-la-inform and g11-si-inform with one hop each way. The day list matches days.csv word for word (script comparison). Kinds are 5/3/7/2/1, as scope gives them. Frames come off on the days the scope sets: levels 5 and 6 after 343, levels 3 and 4 on 351, and levels 1 and 2 lose the cloze on 351 and keep the bank. The retrievals on 338 and 344 are covered. The end test covers all three ids, every teacher-judged item has look-fors and a meeting and a missing sample at each entry point, and every part fits its minutes. The one FIRM was field 10 saying the unused-text check on the end-test passage was still needed, after the passage was already written in. The frame and days.csv day 352 require that check before the passage is written in. I ran the check (no other use in docs/ or data/) and recorded it. Verdict after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s20.md:160 | FIRM | contradicts layer above | Field 10 said "Still needed: full unused-text check across docs and data", but passage A, B, C and the call cards are already written in. days.csv 352 and the frame row require the check before writing in. | Done: the line now reads "Unused check done 2026-12-12: passage A, B, C and the call cards appear nowhere else in docs/ or data/. Still needed: printable materials and teacher pages." |
| s20.md:13 | SOFT | departure from days.csv | Day 342 finds *could* in the invented office call. days.csv 342 says the modals are "found in the host text", but the Emerson and Thoreau passages hold no polite request modals. | Add "(the host essays hold no request modals, so the model call stands in)". See For the layer above. |
| s20.md:27 | SOFT | leads to / comes back | The list cites unit 22 day 373, which is SI argue and not an inform return. It leaves out unit 21 day 362, which retrieves g11-la-inform. | Replace "Unit 22 day 373 adds objections." with "Unit 21 day 362 retrieves the synthesis form for three minutes." |
| s20.md:168 | SOFT | exit | The 337 exit asks two things (name the use, and brief the partner). The miss ("I argue...") is filed under A, which describes missing links, not the wrong use. | Keep one ask ("Brief an absent partner, saying which language use you are using") and drop the letter from the miss. |
| s20.md:102-116 | SOFT | goal map | Several goal verbs are participles or fragments ("tried", "writing", "joined", "used"). | Use the day goal's verb in the present tense (try, write, join, use). |
| s20.md:140 | SOFT | wording | "youngest grade sets the year" is unclear in a grade 11 unit. | Say what a mixed-grade group uses, or cut the phrase. |
| s20.md:73 | SOFT | item | Item 2's ask (tell the clerk what the reader is interested in) puts LA Inform talk inside an office call, which may blur it with item 3a. | Keep it, but put a note on the teacher sheet that item 2 is judged only on the link to the contrast (this is already partly said: "item 2 can supply the reason"). |

Counts: 1 FIRM, 6 SOFT.

For the layer above: days.csv day 342 goal: change "found in the host text and tried aloud" to "found in the model office call and tried aloud". The host passages of "Self-Reliance" and "Civil Disobedience" hold no polite request modals.
For the layers below: none. No section plan u20-*.md exists. The future day page for 342 should use the model call as the text for the modals.

Late leans:
- g11-la-inform on ela:e11-info-structure (ELA unit 3, week 8): (d) stands as written. Frame line 438 names it as taught just after, and the unit teaches mapping with ELD's own text map (s20.md:25).
- g11-si-inform on ela:e11-presentation (ELA unit 4, week 12): (d) stands as written. Frame line 434 says ELD teaches its own formal request first, and the unit does (s20.md:25).
- g11-la-inform on ela:e11-informative (overlap, week 5): (d) stands. It is the host alongside, and the paragraph is modeled beside it.

Checked:
- Header, day span, section, kinds and host against the frame, scope and days.csv.
- Ids and own words against wida-2020-words.txt (lines 12, 41, 42).
- Progression rows: forms, words, entry points and frame withdrawal days. *Fuente* is kept on the card as not a cognate.
- Retrieval tasks on 338 (g10 rows and e11-syntax-effect, 6 + 4 = 10 minutes) and 344 (g11-la-narrate).
- End test: one item per id part, new invented content, look-fors and two samples per level, the key, and how a student moves to the next entry point. Timing: 352 is 5+8+30+2 = 45; 353 is 2+30+12+1 = 45; three rotations of 2 minutes per trio.
- Marking 10 + 60 minutes; respond day 3 + 32 + 10 = 45; teaching days 3+10+12+15+5 = 45.
- Error register and U4 repairs.
- Facts: the Emerson and Thoreau excerpt boundaries, Stevenson's opening sentence of "Walking Tours", the Gutenberg links.
- Sensitivity (invented roles, no documents or family questions, home language never marked wrong), U9 notes, family note in English and Spanish, logic model line, unitplan.py.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s20.md:160: recorded the unused-text check (run in this read) in place of "still needed".
unitplan.py check: 0 failures on s20.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:english-language-development-grades-9-to-12:20": {"docs/courses/english-language-development-grades-9-to-12/s20.md": "6039c2bd5402177b"}} -->
