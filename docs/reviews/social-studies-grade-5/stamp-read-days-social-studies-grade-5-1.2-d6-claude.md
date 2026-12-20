STATUS: PASS
Line: days social-studies-grade-5 6-6

Read day 6 (courses/social-studies-grade-5/u01-2/d006.md) cold against the section plan u01-2.md, the unit plan s01.md, days.csv rows 5 to 7, items.csv, wrongs.csv, sources.csv, handbacks.csv, sources-5/6, exits, key-exits, ENGINES.md and DEFAULTS.md. Parts add to 40 (5+5+6+5+3+10+6). All four invariants hold in substance: the Warm-up is a fresh retry every child answers, each Show has a teacher move, On your own is 10 minutes of solo work with the small group named from the warm-up jots and day 5 exits, and the exit is answered alone. The facts match the sources (Pequot War 1636 to 1638, King Philip's War 1675, the four government records, the Aquinnah purpose-not-result limit). The exit cases (Narragansett ponds, Aquinnah programs, Mashantucket court, Mashpee roster) are not in the lesson records. No FIRM found in the page; no edit made. Two FAIL lines from daycheck remain. Both can only be cleared by a CSV change (below).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d006.md Warm-up (line 24) | SOFT | engine | The Warm-up has fresh items for error M (R6-1) and error H (R6-2) only. The Teach part also names error C, but no fresh retry item exists for C (the plan sends C/H/M to day 6). | Data: add an s01-R6 item for error C (name the nation a record belongs to). |
| d006.md On your own (line 36) | SOFT | engine | The solo work is one item, P6, which is one label of maker and function. That is thin for 10 minutes. The floor in minutes is met and the work is real. | Section plan: add a second solo task, such as writing the information limit for the Narragansett record, which P6's key already accepts. |
| s01-R6-2 and Partners/On your own order | SOFT | other | R6-2's stem states the answer ("a meeting to prevent war", key "To prevent war"). Partners (P6-2) also sits before On your own with no reason given. | Data: reword R6-2 so the purpose is not in the stem. Plan: give the swap a reason or reorder. |
| Student page Side 1 / Side 2 | SOFT | other | The records are "dated" in the plan and sources-6.md ("read November 24, 2026"), but the date appears on the page only above the covered Exit box. On the child's Side 1 the teacher's board is the only dating. | Add "Records read November 24, 2026." to Side 1. |

Counts: 0 FIRM, 4 SOFT.
Items whose printed task or key changed: none.
Data fixes for the lead:
- items.csv s01-X6b: `check` is "practice" with n=6. Change it to `exit`. This clears the FAIL "day 6: shows names s01-X6b, which is neither an exit of day 6 nor an end-of-unit item" (printed twice). The unit plan (s01.md line 108) makes X6b the Exit box.
- key-pages.csv row u01-2/key-exits.md: add s01-X6b (now "s01-X4 s01-X5 s01-X6"). The teacher key lacks X6b. The day page's steps line covers it meanwhile.
- items.csv: add an R6 item for error C (see the SOFT above). Reword s01-R6-2 so the purpose is not in the stem. Its wrong "Every nation had identical allies." is an error C answer but is tagged H in wrongs.csv.
- The other two FAIL lines, "day 43" and "day 59: no exit question in items.csv", are not day 6.
For the layer above: u01-2.md day 6: Partners (3 min) before On your own, with no reason given; a thin solo task (P6 only). Both are in the SOFT rows above.
For the layers below: n/a.
Checked / not checked:
- Checked: arithmetic per part. Warm-up: 30 papers returned (about 60 s), write about 90 s, read 30 jots at about 3 s each (about 90 s): fits 5 min. Teach boards: check 30 boards at about 2 s each (60 s) plus 90 s teaching plus a 60 s write: fits 5 min. Together: scan 30 pages at about 3 s each (90 s): fits 5 min. Partners: 2 x 45 s plus transition: fits 3 min. Exit: gloss about 45 s plus two short written explanations: about 5.5 min of 6 (tight, not a fault). After class: 30 x 30 s = 15 min plus 10.
- Checked: At home is 35 min and 103 words. The student page is 144 words. The teacher page is under 600 words per the check. Handback 6 to 7 matches Tomorrow (errors B and C). Day 5 hands C/H/M to day 6, and the Teach part covers them. No Native speaker is invented, there is no sacred material, and no child discloses anything.
- Not checked: art (none). I did not solve other keys. dayshape triage printed no line for these days.
The read found 0 FIRM. Fixed and re-checked: none.
Checks after fixes: no edit made. Page 0 failures. unitplan u01-2.md PASS. Remaining FAIL lines are CSV-only: day 6 "shows names s01-X6b" (printed twice), and days 43 and 59 "no exit question", which belong to other days.

<!-- read-hashes {"day:social-studies-grade-5:6": {"courses/social-studies-grade-5/u01-2/d006.md": "8ce0cbabcdeec149"}} -->
