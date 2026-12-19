STATUS: PASS
Line: delta ss:music-grades-3-to-5
RIPPLE: none

Day 29's note and the scope's year 3 mid-year text now keep each of the two excerpts to about 30 seconds, matching the frame. In days.csv day 81, the sensitivity read now uses a library or museum record. Day 159 now hears only Scene 4, "Clans", with the candidate answered, and the unit 11 scope text matches. The day 159 note credited the stomp dance to the composer's page, which lists the scene titles but never calls a scene a stomp dance. I fixed the attribution in days.csv, the note column only (a scope column). Day numbers, codes, kinds and minutes are unchanged.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| days.csv day 159 note | FIRM | "the composer's page shows a stomp dance in scenes 2 and 8": the composer's page does not say stomp dance; the album review does | now "the composer's scene list and a review of the album show a stomp dance"; the cell was edited by an exact replace, nothing else changed, LF line endings kept |
| days.csv days 93 and 157 | SOFT | the year 4 and 5 mid-year notes say "two excerpts" without the 30-second length that day 29 now carries; the frame covers it | none |

Counts: 1 FIRM (fixed), 1 SOFT.
For the layer above: none (the same attribution is fixed in frame.md, also my node)
For the lower layers: s11's day list quotes day 159 and is updated (my node).
Checked:
- Day 29 card: two 30-second excerpts, each played twice, take 2 minutes inside the 6-minute slot.
- Scenes 2 and 8 "Double Header", scene 7 "Hymn", scene 4 "Clans", from jerodtate.com/?p=2257; stomp dance from the icareifyoulisten.com review.
- Scope unit 11 text ("scenes 2 and 8 are a stomp dance and scene 7 a hymn") is correct and needs no source.
Fixed and re-checked:
1. days.csv day 159 note, as above. sequence.py, unitplan.py and plan.py check: PASS.

<!-- read-hashes {"ss:music-grades-3-to-5": {"data/plans/music-grades-3-to-5/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "301a3579911705f1", "docs/courses/music-grades-3-to-5/scope-and-sequence.md": "2c51dbfd3679bacc"}} -->
<!-- read-kind delta -->
