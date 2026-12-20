STATUS: PASS
Line: delta unit:english-language-arts-grade-4:2
RIPPLE: none

The node leans on these days.csv rows for days 44 to 77:
- Reads now lists texts the pages already use (g4-u2-v, g4-u2-ref, g4-u2-p44, p48, p56, p62a and p62b, plus g4-u2-03 on 45 to 50, 57, 60, 63, 71 and g4-u2-01 on 57, 62, 67, 72). Every one has a file in courses/english-language-arts-grade-4/texts.
- The day 47 note says "inspect an omitted connection" and the day 51 note says "group completes the article in stages through day 55".
- The day 63 to 75 notes add "Collect the two numbered spellings before the two analysis boxes". Day 71 puts R71-purpose in a covered Exit box. Day 73 puts s02-X73-detail in a detached Exit box. Day 74 collects the separate adjective phrase for day 75. The day 75 end component now uses essay evidence for modals and the revised day 74 phrase for adjective order.
- Day 75 gained the codes SL.4.1a to d, L.4.2a, L.4.2b and RF.4.3a. Retrieves changed on 63 to 69, 72 to 75 and 77.

What I checked in s02:
- Day 75 already has a row for every new code: D75j to D75q at s02:268 to 275.
- The adjective plan agrees with s02:87 and s02:264.
- X71 and X73-detail are separate collections at s02:378 and s02:380.
- The day 51 to 55 article reading agrees with s02:24 and s02:462, and with g4-u2-03's own release note.
- No s02 text contradicts the numbered-spelling order.
- The new e3 retrieves on 66 to 74 follow the same pattern as day 73's e3-sentences, which passed without a field 4 row.

The node's own text also changed, so I checked those changes:
- The D74k "flow" lookup matches P74 paragraph 2 at s02:137 and u02-7.md:115.
- D56b's 8 plus 2 minutes fills its 10.
- D44l stays within its 3 minutes.
- Field 10 now places the companion cards A to E in g4-u2-03, which matches that text file.

scripts/unitplan.py check passes.

Out of scope and not counted: the Day list lags days.csv. s02:90 and s02:92 still describe the old fifteen-minute rereading split.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/english-language-arts-grade-4/s02.md:24 | SOFT | completeness | Says each group reads its expert article on 51 to 55, but days.csv now has days 45, 47, 49 and 50 read assigned passages from g4-u2-03 | Add: "Release only assigned g4-u2-03 passages on 45, 47, 49 and 50." |
| docs/courses/english-language-arts-grade-4/s02.md:21 | SOFT | drift | "synthesis on 47" is now an inspection of an omitted connection in the day 47 note | "inspect an omitted connection on 47" |

Counts: 0 FIRM, 2 SOFT.
Fixed and re-checked: none
For the layer above: none

<!-- read-kind delta -->
<!-- read-hashes {"unit:english-language-arts-grade-4:2": {"docs/courses/english-language-arts-grade-4/s02.md": "5a1ff1e3f4c7781e"}} -->
