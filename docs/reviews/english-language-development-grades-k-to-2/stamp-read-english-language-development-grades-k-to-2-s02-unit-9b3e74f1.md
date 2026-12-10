STATUS: FAIL
Line: unit english-language-development-grades-k-to-2 2

I read the full Weather stories plan with its rendered facts against the kindergarten frame, scope and sequence, day ledger, Narrate progression and grade 1 handoffs. The host-story bridge, section ownership and 31-row day list agree. As found, the plan removed supports during practice, reused cases and compromised several assessment results. Seven hard faults are fixed in the written plan. The rendered assessment still assigns day 47 response time to day 46, so the unit needs another read after that fact is corrected.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:46, rendered field 5; days.csv:47 | FIRM | Assessment minutes | The first rendered Time block tells the teacher to fit the mid-unit item into ten minutes. Fifteen children at about one minute each need 15 minutes. The ten minutes are explicitly for response on the following day. | Exclude the next-day response clause from the current-day item budget in the renderer. The written schedule at s02.md:86 now identifies both allocations. The generated instruction remains. |
| s02.md:66, 88 | FIRM | Individual evidence | I3 required a private question from all 30 children on day 59, in addition to each child's scheduled oral turn. Four minutes gave eight seconds per child for the question, hearing it, noting it and changing speakers. The frame specifies one teacher-heard turn per child across the two days. | Teach the question-strip routine on day 34 and collect each child's own word question at desks on day 59, with dictation or communication supports. Hear T and S together once per child. |
| s02.md:67 | FIRM | Answer supplied | I4 named strong wind immediately before children chose the only wind picture. The answer could come from repeating the teacher's definition. | Let the story show that the gust stops quickly. Ask what a gust would do to a ribbon, with a brief push, steady wind and rain as choices. Answer children's word questions afterward. |
| s02.md:68 | FIRM | Retell scored from its prompt | T credited the child for introducing the character after the teacher had said “Retell Mina's story.” | Ask for the pinwheel story for someone who missed it. Keep Mina and the garden in the teacher's look-fors. |
| s02.md:21, 25-29, 56, 94-113 | FIRM | Support withdrawal | Directions covered class-event pictures on days 31 and 41 and removed the filled map before day 52, although field 2 kept them. M supplied the levels 1 and 2 SI cloze at a check. Day 58 allowed a blank map despite its picture-bank-only goal. | Keep pictures, maps and entry-point supports on the intervening exits. Set aside the cloze for M and use the picture bank alone for day 58 rehearsal. Add the feeling extension once taught on day 44. |
| s02.md:48, 52 | FIRM | Mid-unit case | Day 47 asked the second roster what it had “just watched” using the previous day's pictures, after the class had already rehearsed and responded to that event. The ledger calls for a new class event. | Lift a scarf and lay it on a chair on day 47. Use that day's pictures and key, with the same two-step criterion as day 46. |
| s02.md:94, 96, 100, 104-105, 109-110, 113 | FIRM | Reused exit cases | Changing listeners or hiding drawings let children reproduce the very walk, visit or story they had just rehearsed. Field 5 calls for a fresh example and UNIT-PLAN rule 4 requires one. | Keep the named host story or class-event routine for practice. Use another pair of witnessed actions or a short new story with its own pictures for the exit. |
| s02.md:101, 115 | FIRM | Sentence construction | Day 38's exit allowed any past-tense line. Day 53's exit asked for a two-event line without strips. Neither elicited the assigned sentence construction, and the latter substituted the two-step form for the three-part LA form. | Have children rebuild a new past-tense sentence from shuffled strips on day 38 and build and say a fresh three-part story from cards on day 53. |
| s02.md:35 | SOFT | Later evidence | The handoff names day 66 and grade 1, but a teacher following this paragraph must look elsewhere for the two kindergarten checks. | Add LA Narrate at the mid-year check on days 86 and 87 and SI Narrate at the year-end check on days 136 and 137. |
| s02.md:97 | SOFT | Day 34 exit | Listening practice includes the opening and ending. The exit samples the friend and final action only. | Ask for the friend's first and last actions in one short telling. |
| s02.md:108 | SOFT | Day 45 exit | Saying a feeling sentence for a puppet pose gives little evidence of the child's own enactment, although both feelings are enacted during practice. | Have the child act out one fresh feeling card while saying its sentence. |

Counts: 8 FIRM, 3 SOFT.

For the layer above: In scripts/unit_skeleton.py:2020, treat “Response time: the first ten minutes of the next day” as a next-day allocation before extracting the current assessment's minutes. Regenerate the field 5 read view. The day 46 item takes about 15 minutes per roster, and the first ten minutes of day 47 belong to regrouping. The frame and days.csv already specify these times.

For the layers below: none.

Checked:

- Compared all 31 printed rows word for word with the six corresponding day-list columns. Checked all scope columns, section 2.1 throughout, 27 teaching-day goal rows, the day 46 mid-unit check, days 59 and 60 end tasks and day 61 response. No readiness or retrieval row opens Unit 2.
- Checked the three named standards, both kindergarten progression rows and their grade 1 successors. Confirmed the toy-story bridge, the weather story from day 49, the day 66 return, both kindergarten course checks and the grade 1 retrieval on band day 186. Confirmed the cited host words and opening sentence in the two named manuscripts.
- For day 38, days.csv says “Take apart a story sentence with the past tense (went, saw, ran, said) and rebuild it; its job is to tell what already happened.” Field 2 said “rebuild the opening sentence from strips.” For day 53, days.csv says “Build "First ___. Next ___. At the end ___." sentences from cards about the shared story and say them.” Field 2 assigns three-part telling with time cues, practiced in the shared story from day 52. Both exits now retain those demands on fresh material.
- Checked all ten ELD fields, the named partner routine, interpretive and expressive work, entry-point samples and withdrawal, error explanations and remedies, teacher marking, written feedback, revision and progression between entry points. Checked home-language rehearsal, bilingual labels, optional personal stories, invented places, disability accommodations, quiet weather-story access, the bilingual family note and the planned sensitivity and Spanish reads. No host text in this unit requires a migration, war or loss prompt.
- Verified 30-minute totals on days 46, 47, 59, 60 and 61. The end assessment hears seven pairs on day 59 and eight on day 60. At two minutes per pair that uses 14 of 15 and 16 of 18 minutes. Peers tell and draft or revise W during those turns. The written mid-unit schedule also fits 30 minutes each day.

**Late leans**

- k-la-narrate to ek-narrate, ELA week 13: stands as written. Children tell and draw after co-building a shared story on day 52. Independent narrative writing stays in ELA.
- k-la-narrate to ek-retell, ELA week 11: stands as written. The teacher models the map with the already-heard toy story before returning to the weather story on day 49.
- k-si-narrate to ek-describe-aloud, ELA week 8: stands as written. The teacher models the two steps with the class's own event and pictures in week 7.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Lines 11, 66, 74 and 88 give every child a day 59 word question and one rostered oral turn across the two days.
2. Lines 60, 67 and 131 check the meaning of “gust” on a ribbon and distinguish a brief push from sustained wind.
3. Line 68 leaves introduction of the character to the child.
4. Lines 25-29, 56 and the goal map align the check and rehearsal supports with their withdrawal days.
5. Lines 48, 52 and 86 give the day 47 roster a fresh event and its matching pictures.
6. The goal map at lines 94-113 separates practiced cases from the new telling or retell.
7. Lines 101 and 115 restore the assigned sentence-building work on days 38 and 53.

Line 86 clarifies the remaining timing fault in prose. Rendering field 5 again confirmed that the generated ten-minute instruction persists.

unitplan.py check: 0 failures on s02.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:2":{"docs/courses/english-language-development-grades-k-to-2/s02.md":"9b3e74f1669ce047"}} -->
