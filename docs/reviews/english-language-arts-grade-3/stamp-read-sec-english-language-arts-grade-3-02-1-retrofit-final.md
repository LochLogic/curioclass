STATUS: PASS
Line: section english-language-arts-grade-3 2.1

Read in full: docs/courses/english-language-arts-grade-3/u02-1.md and its pieces (opener, cards-exits-40-42, event-cards, family, plan-card, record), against s02.md, the days.csv, items.csv, wrongs.csv and skills-sequence.csv rows for days 40 to 42, ENGINES.md and the course shape. The plan runs the skills engine in every Skills block and text (40, 41) or writing (42, named with its reason and run line) in the Unit block; every `## Day N` block agrees word for word with its day file. One FIRM found: the day 40 Share part did not fit its minutes. Fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/english-language-arts-grade-3/u02-1.md:84 | FIRM | timing | Day 40 Share is 7 minutes but holds 4 minutes of pair talk plus five one-minute turns for the model group (4 + 5 x 1 = 9 minutes), plus a swap of three sentences. | Fixed: "Use two minutes for pairs..." (2 + 5 = 7) and the swap sentence removed; same change in d040.md:67. |
| docs/courses/english-language-arts-grade-3/u02-1.md:76-78, 93-95, 116-118 | SOFT | other | The Skills Together and exit lists differ from skills-sequence.csv in a few words (day 40 darkness for kindness, bendable/neatly for readable/slowly; day 41 caption for action; day 42 reflection for protection). The plan copies items.csv (s02-P40-82/83, P41-82, P42-82), so the two CSVs disagree; the swaps look meant to keep day 45 and 46 check words cold. | Data fix for the lead (below). |
| docs/courses/english-language-arts-grade-3/u02-1.md:99 | SOFT | timing | Day 41 Warm-up: a 3-minute repair plus the unit plan's 3-minute narrative retrieval in 5 minutes (3 + 3 = 6); the day compresses the retrieval to 2. | Optional: say "one-minute sketch" or move the sketch to the Teach opening. |
| docs/courses/english-language-arts-grade-3/u02-1.md:103 | SOFT | timing | Day 41 Partners: "up to six retellings, 45 seconds apiece" is 4.5 of 5 minutes, leaving little for the pair turns. | Cap at four retellings. |
| docs/courses/english-language-arts-grade-3/u02-1.md (Unit Together, days 40 to 42) | SOFT | engine | The Unit Together checks every board and names a reteach, but has no "fewer than most" threshold and does not say who joins today's group; the Unit small group is a 2-minute opening cue from the last exit. | Add "if fewer than most, reteach; a child wrong twice joins today's group" when next touched. |

Counts: 1 FIRM, 4 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: skills-sequence.csv days 40 to 42 against items.csv s02-P40-82, P40-83, P41-82, P42-82: make them agree (either restore the sequence words in items.csv or record the swaps in skills-sequence.csv with a note that they keep the day 45/46 check words cold).
For the layer above: none
For the layers below: day 40 Share timing (fixed in d040.md); see days report.
Checked / not checked:
- Checked: fields 1 to 11, both exits and every part's minutes, Show: lines, run and engine lines, items and keys for days 40 to 42 (P40-1, K40-1/2 against the poem text), the pieces.
- Not checked: Belloc poem transcription against the 1896 edition; the recording device workflow.
The read found 1 FIRM. Fixed and re-checked: (1) u02-1.md Day 40 Share: four minutes of pair talk cut to two and the swap sentence removed (also in d040.md).
Checks after fixes: clean (dayshape report and --plans name no day 40 to 42; lesson.py check: 0 failures for u02-1; two NOTE lines on days 41 and 42 about the number 30, information only).

<!-- read-hashes {"section:english-language-arts-grade-3:2.1": {"courses/english-language-arts-grade-3/u02-1/cards-exits-40-42.md": "817fa464b034e20a", "courses/english-language-arts-grade-3/u02-1/event-cards.md": "ba0d30dd21bee5ac", "courses/english-language-arts-grade-3/u02-1/family.md": "a91153571870406a", "courses/english-language-arts-grade-3/u02-1/opener.md": "1b8805176ca8aded", "courses/english-language-arts-grade-3/u02-1/plan-card.md": "b01bc92649c3e9f7", "courses/english-language-arts-grade-3/u02-1/record.md": "d8eaa8c041e5587f", "docs/courses/english-language-arts-grade-3/u02-1.md": "47de0d50e6bc3189"}} -->
