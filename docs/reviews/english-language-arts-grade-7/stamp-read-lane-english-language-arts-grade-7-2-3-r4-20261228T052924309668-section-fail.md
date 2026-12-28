STATUS: FAIL
Line: section english-language-arts-grade-7 2.3

I read the complete section plan, all 14 non-day pieces, the unit plan, the relevant course rules, source texts and ledger rows. The section has a coherent sequence and credible assessment tasks. Three FIRM findings remain, concerning the shortened route, the independent repair requirement and the promised discussion repairs. The section needs a fix round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u02-3.md:152-154 | FIRM | lost | The fold reads N1 and N2 against yesterday's notes without showing the images. Scope-and-sequence.md:64 requires students to hear the film words with images. The day 39 silent viewing does not provide that experience. | Retain the existing seven minutes. Display the investment appeal and the fence and windmill stills while reading N1 and N2 in the first two minutes. The 106 narration words take 53 seconds at 120 words per minute, leaving 67 seconds for changing images, the scale statement and vocabulary. Preserve the three-minute film argument and two-minute graph response. Include the stills in the folded materials and home directions. |
| u02-3.md:254 | FIRM | engine | The 40-minute folded Respond schedule gives seven minutes to independent construction and transfer. ENGINES.md:108 requires 25% independent work on a parallel case. The floor is 40 × 0.25 = 10 minutes. The additional 15 minutes are assigned to choice reading and logging, with no parallel repair task there. | Keep the 15-minute reading block and eight conferences. In its final three minutes require an independent application of the assigned reading or sentence cue to a new line in the choice book, recorded in the log. Specify those three minutes as concurrent independent transfer. This gives 7 + 3 = 10 minutes without extending the day. |
| u02-3.md:92-94,246-249 | FIRM | handoff | Errors.csv:51-53 assigns W, X and Y repairs to day 44. The section promises rehearsal of turn order, a connected probe and reconsideration of a claim. Day 44 interprets and files the discussion cue, then routes exclusively by day 43 evidence. No step actually rehearses W or X. | Within the five-minute return, use two minutes for private discussion-cue action. W students reconstruct their role and rehearse the turn order, X students write a probe tied to the prior claim, and Y students add a partner detail and reconsider their claim. Preserve the separate two-minute priority/retrieval step and one-minute route check. Save the revised record for day 52. Carry this into d044.md. |
| u02-3.md:120-124 | SOFT | ladder | The title model demonstrates selection and omission. The exit requires a visible detail to clarify a located historical idea. The connection is less explicit than the media-analysis model promised in s02.md:15, although earlier visual and textual evidence work supplies a foundation. | During Teach, model one earlier machinery detail beside feature 15 and explain what it makes easier to understand. Keep both ending details and their A3 connection reserved. |
| u02-3.md:36 | SOFT | key | The example ending “Jo told Lee the harvest ended yesterday” is less explicit about the intended date than the revised example in items.csv:159. The ledger already supplies a clearer answer. | Use the ledger's wording, “Jo told Lee that yesterday was the day the harvest ended.” Continue to accept equivalent unambiguous repairs. |
| u02-3.md:40-60,278 | SOFT | other | The plan correctly holds the cold selections for registration. Their source rows exist, but items.csv:160-161,163 still lack text IDs. This is an acknowledged production dependency. | Retain the hold. Register both excerpts and link all three affected items before producing day 43. |

Counts: 3 FIRM, 3 SOFT

Data fixes for the lead:

- `materials.csv:39`, film sequence, append to `note` that folded day 40 displays the investment appeal and fence sequence while N1 and N2 are read.
- `handbacks.csv:83`, individual discussion cue, change `error` to `W X Y` if the column accepts multiple letters. Otherwise retain Y and specify all three routes in `note`. Replace the note with “Return with the check. Rehearse turn order, write a linked probe or reconsider a claim using new evidence. Save the revised record for day 52.”
- `items.csv`, retain the production hold on `s02-A1`, `s02-A2` and `s02-A4`. Populate `text_id` with the registered Callaway ID for A1 and A4 and the registered McNiff ID for A2 once those IDs exist.

For the layer above:

- `courses/english-language-arts-grade-7/texts/g7-u2-04.md:13,40` describes a single central plant band in the lower field. The actual diagram, `two-fields.md:12`, has one upper row at 85% and two lower rows at 30% and 70%. Replace the guide's N3 with the sentence in `u02-3.md:32` and `d041.md:57`, and update the drawing instruction accordingly. The replacement changes the narration count from 131 to 125 words, so update the text header and `data/plans/ela-texts.csv` row `g7-u2-04`. The day itself explicitly supplies the correct line.
- `s02.md:179-180` names the dusty-lawmakers and walking-soil contrasts for day 42, although those are the reserved day 43 corrections. Replace the teaching examples in the unit error register with the poster and crop examples in section field 4. Preserve the actual assessment items. The section and day already protect them.

For the layers below:

- Day 40 needs the folded media feedback step.
- Day 42 needs an explicit sentence-relationship retrieval on the shortened path.
- Carry the three section-level fixes into the affected day pages without counting them again.

Checked / not checked:

- Read `lessons.txt` first, followed by the section, pieces, unit plan, specified course guidance, applicable engine rules and relevant CSV records. No earlier reviews or Git history were used.
- Both `dayshape.py report` commands completed. Neither named section 2.3 or its assigned days. Other section plans and day 26 had unrelated findings. `frame.py check` returned zero failures.
- The filtered `lesson.py check` returned zero failures for all five assigned days. The repository-wide process had not finished when this report was prepared. Direct calls to the same lesson and piece checks returned zero failures for all 19 assigned files. Print rendering was disabled to preserve read-only operation.
- Checked the 3/8 graph values and the diagram geometry against the key. The upper gap is 365.5/430 = 85%, and the longest lower gap is 172/430 = 40%. These match the day-page narration for equal 100-yard fields.
- Checked the historical account against [USDA's conservation history](https://danr.sd.gov/Conservation/docs/HistoryConservationDistricts/111%20USDA%20NRCS.pdf), and film sponsorship and purpose against [Tweton's historical account](https://www.history.nd.gov/publications/pictures.pdf) and the [Library of Congress film essay](https://www.loc.gov/static/programs/national-film-preservation-board/documents/plow_broke.pdf).
- Opened the [archive edition](https://archive.org/details/plow_that_broke_the_plains). Continuous silent playback and the [reserved 21:00 still](https://archive.org/download/plow_that_broke_the_plains/plow_that_broke_the_plains.thumbs/plow_that_broke_the_plains_001260.jpg) remain a browser check. The still was inaccessible through the available web tool. No judgment of drawing quality was made.
- Checked the planned mid-unit questions individually against their teaching and reserved material.

| Check | Teaching and answer exposure |
|---|---|
| 43.1 | `d031.md:44`, `d032.md:36,44-46,58` and `d033.md:30-32` establish developing ideas, located evidence and objective synthesis. The [Callaway selection](https://www.nrcs.usda.gov/our-agency/news/after-setting-roots-90-years-ago-nrcs-continues-to-grow-its-conservation-legacy) supports the two trails. Approximately 427 words take 3.6 minutes at 120 words per minute, within six. No earlier student material supplies the completed trails for this selection. |
| 43.2 | `d033.md:40-42,52-54` and `d035.md:38,52-56` teach interaction, influence and located evidence. The [McNiff selection](https://www.nrcs.usda.gov/our-agency/news/the-first-demonstration-project-coon-creek-watershed) supports the three details. Approximately 96 words take 48 seconds, within two minutes. Its employment case stays reserved. |
| 43.3 | `d034.md:36-40,50`, `d035.md:30` and `d040.md:37-43` teach general structure and specific functions. The earlier survey sentence has a place phrase, while this item requires the noun-modifying phrase. No complete answer is supplied. |
| 43.4 | `d040.md:37-55` and `choices.md:12-24` teach all four structures and relationship choices. The Callaway account supplies factual material. The four completed examples remain private. |
| 43.5 | `d042.md:40-46,56` teaches attachment and logical actors. The actual teaching examples differ from both reserved corrections. |

- The proposed timings are desk calculations, not classroom observations. Error frequencies and presumed student misconceptions remain anticipated from memory, as the plan labels them.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:english-language-arts-grade-7:2.3": {"courses/english-language-arts-grade-7/u02-3/choices.md": "baacb6641addbd62", "courses/english-language-arts-grade-7/u02-3/cover-graph.md": "9790672de9966ad3", "courses/english-language-arts-grade-7/u02-3/note-1.md": "3a8afe3a22513e67", "courses/english-language-arts-grade-7/u02-3/note-2.md": "bc09902c3f72725d", "courses/english-language-arts-grade-7/u02-3/note-3.md": "51abecc5f081243a", "courses/english-language-arts-grade-7/u02-3/note-4.md": "85a7a287cd20e42c", "courses/english-language-arts-grade-7/u02-3/note-5.md": "e37ff0ec100074df", "courses/english-language-arts-grade-7/u02-3/note-6.md": "d38effcd8dd800c3", "courses/english-language-arts-grade-7/u02-3/note-7.md": "282a70803925805d", "courses/english-language-arts-grade-7/u02-3/note-8.md": "266d8f3e3b837808", "courses/english-language-arts-grade-7/u02-3/note-9.md": "97ecb3f198d6fd7e", "courses/english-language-arts-grade-7/u02-3/opener.md": "b677b1dc72fc1672", "courses/english-language-arts-grade-7/u02-3/two-fields.md": "e28089b5447cec12", "courses/english-language-arts-grade-7/u02-3/viewing.md": "7e98712d47a22b74", "docs/courses/english-language-arts-grade-7/u02-3.md": "fe7e74adb1f63fb5"}} -->
