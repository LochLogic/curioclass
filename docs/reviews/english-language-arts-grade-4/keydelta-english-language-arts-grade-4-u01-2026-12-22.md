STATUS: FAIL
RIPPLE: yes. The three RF-purpose samples in items.csv print in u01-1/assessment-key-05.md and in the day 34, 35 and 36 keys. Fix the rows, then rebuild those pages.
Nodes read: day:english-language-arts-grade-4:7, day:english-language-arts-grade-4:9, day:english-language-arts-grade-4:13, day:english-language-arts-grade-4:17, day:english-language-arts-grade-4:23, day:english-language-arts-grade-4:25, day:english-language-arts-grade-4:27, day:english-language-arts-grade-4:29, day:english-language-arts-grade-4:30, day:english-language-arts-grade-4:37, day:english-language-arts-grade-4:38, section:english-language-arts-grade-4:1.3, section:english-language-arts-grade-4:1.6, section:english-language-arts-grade-4:1.7, section:english-language-arts-grade-4:1.8, unit:english-language-arts-grade-4:1
Nodes failed: day:english-language-arts-grade-4:34, day:english-language-arts-grade-4:35, day:english-language-arts-grade-4:36, section:english-language-arts-grade-4:1.1

## Findings

| Place | Grade | What | Exact fix |
|---|---|---|---|
| items.csv s01-A34-RF-purpose, s01-A35-RF-purpose, s01-A36-RF-purpose (samples); copies in u01-1/assessment-key-05.md | FIRM | The assigned Missing Line passage is first-person paragraph 1. The right sample cites paragraph 2 ("He writes it after hearing the shoes"). The wrong answer in the same key is a claim absent from the assigned passage, so the key marks its own sample wrong. | In all three rows, replace the Missing Line part of the first sample with: The Missing Line: “I read to find out why Ben hides his poem. It has no ending yet, and he hopes Mina will keep walking.” |
| Same days, RF-phrasing rows; copies in assessment-key-05.md and assessment-key-06.md | SOFT | The sample line "I cannot find my ending" is in paragraph 2. | The Missing Line: reads “I hoped she would keep walking” in a worried voice. |
| Same days, RF-confirm rows; same two pages | SOFT | The sample word "shuffle" is in paragraph 2. | The Missing Line: says “finished” for “unfinished,” checks letters and sense, rereads. |
| u01-8/exit-cards.md, day 37 | SOFT | It sends the teacher to exit-key.md, which has no s01-X37-1 entry. The answer prints in the day 37 key. | Add an s01-X37-1 entry to exit-key.md. |

## What holds

- The A13a-infer wording agrees in the item row, key, assessment page, day, section plan and unit plan.
- The dictation sentences on days 23 and 25 match skills-key.md. The other days point to that key, which now holds them.
- The day 7, 23 and 29 word boxes and the changed practice items checked against the notebook are true to it.
- Day 37 still fits: 3 minutes of rehearsal, 10 of rereading and 2 of exit make 15.
- Days 7, 9, 17, 27, 30 and 38 have no changed line of their own in the diff file. I read each page's full difference from its last passing read instead. All hold.

No page or plan was edited.

## Not checked

- The section differences from their last passing read are wider than the diff file. I judged the sections on the diff file and read the opening part of each wider difference, not all of it.
- Print layout, page counts and anything in other units or courses.
- No gate or lesson build was run.
