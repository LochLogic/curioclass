STATUS: PASS
Line: days physical-education-grades-k-to-2 35-45

Read: the section plan u04-1.md and pieces (opener, record, kick, tap, arrow, cones, slips, family), days 35 to 45 in full, days.csv rows 35-45, items, handbacks and errors rows for them, DEFAULTS.md, LESSON-DAY student-page rules, and the Codex contributor read. Eleven days add to 30 minutes each, and every part's arithmetic was redone. Five FIRMs were found and fixed in the day pages: day 40 (two faults), days 39 and 40 shorter path, day 45 levels, and the missing student frames. The one mechanical FAIL on day 45 was a days.csv fault; the coordinator fixed that row and it was re-checked clean.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d040.md On your own (item 6 watch) | FIRM | one-adult / engine (I2) | Page watched "two pairs together, two together, then one", 20 s windows. Plan (u04-1.md item 6 and day 40 block) says one pair at a time, 12 s a pair (5 x 12 = 60, plus 40 = 100), six seconds per initiator, next pair starts on the teacher's nod. One adult cannot hear two exchanges at once. | Rewritten: five pairs one at a time, 12 s a pair, six seconds per initiator, next pair starts on the nod. Done. |
| d040.md Warm-up; d039.md On your own | FIRM | handoff | The shorter path (day 38 dropped) did not name the six pairs day 38 would have followed, nor record them as practice, nor return them on day 40 (plan, Short path: 12 x 10 s = 2 of day 40's 3 warm-up minutes). | d039: "open each rotation with the two watched patch sends, one pair a set through both roles. Record those six as practice for day 40." d040 warm-up: "On the shorter path add day 39's six practice pairs: twelve at ten seconds is two of the three minutes." Done. |
| d045.md Partners: trade the lead | FIRM | content | Told children to "shake low on quick claps and swing high on slow ones". Items sC-E43-4/-5 and errors G and I require swing LOW (knees) on slow claps and shake HIGH (shoulders) on quick claps. The repair rehearsed the missed level. | Now "swing low near the knees on slow claps and shake high near the shoulders on quick ones. Widen clap gaps if rushed and shorten them if the quick beat is missed" (covers H and J). Done. |
| d035.md, d038.md, d041.md, d042.md, d045.md Student page | FIRM | other (layer above) | LESSON-DAY.md: a frame under Words and supports is printed on the student page too. Five pages lacked it. | Added "My other foot goes ___." (35), "I wait for ___." (38, 41), "I tried ___." (42, 45). Done. |
| d039.md Exit ticket | FIRM | engine (I2) | Plan E39: lanes declare in a fixed order, each confirmed neutrally before the next, then all five send on the call. Page confirmed no order. | Added "Lanes declare in turn, fixed order ... Confirm each choice neutrally, then all five send on the call." Done. |
| days.csv row day 45, column shows | FIRM | mechanical | FAIL: shows phrase "...cue marked "not yet" in new tasks" is not in the goal (goal says "not yet seen"); the goal piece then names no item. | Fixed by the coordinator in days.csv (shows now reads "not yet seen"); re-checked, 0 FAIL. |
| d037.md Teach | SOFT | engine | Plan Teach counts to five with the class; only On your own had it. | Added "Count five touches aloud together, one number per touch." Done. |
| d038.md, d039.md, d042.md | SOFT | other | "silent" switches reads wrong beside a signed offer, which is silent and correct. | Changed to "switches with no offer". Done. |
| d041.md At home | SOFT | other | "questions 1 and 3" could be confused with the three carried teacher-only entries. | Left: the home page lists them by number and teacher-only entries are marked. |

Counts: 6 FIRM (all fixed, one by the coordinator in days.csv), 3 SOFT.
Per day, FIRM/SOFT: 35: 1/0 (fixed). 36: 0/0. 37: 0/1. 38: 1/1 (fixed). 39: 2/1 (fixed). 40: 2/0 (fixed). 41: 1/1. 42: 1/1 (fixed). 43: 0/0. 44: 0/0. 45: 3/0 (frame, levels and shows row fixed).

Codex findings weighed:
- 1 (day 40 two exchanges at once): upheld, fixed.
- 2 (shorter path loses six observations): upheld, fixed in d039 and d040.
- 3 (day 45 levels): upheld, fixed.
- 4 (days 43, 44 spoken turns unscheduled): rejected. Each 180 s station is full, but the page reserves two 45 s speech turns in the cool-down, and the print line and exit already say to arrange supervised extra time when more than two children need one, per DEFAULTS; no part is overrun.
- 5 (home exchange partner): rejected. Day 40's home exit lists no partner item (E6 is practice only), and its Swap line says "Save partner work for a partner"; day 42 says "Alone, try familiar floor targets only".
- 6 (student frames): upheld, fixed.
- SOFT 1 (day 37 count): done. SOFT 2 (day 39 order): done. SOFT 3 (day 40 "first tap count"): rejected, the page already says the split count is practice and the exit is the continuous ten. SOFT 4 (silent): done. SOFT 5 (day 41 questions): rejected as above. SOFT 6 (extra credit lines): rejected; "Original Curio Class activities" is the ledger's credit and no outside guidance is used on the page.
- Codex "For the layer above" items: IEP-fit text on day 45 and the 14 point print size are generator and script items, listed below. The carried E5 key and materials ledger are noted below.

Items whose printed task or key changed: none
Data fixes for the lead:
- DONE by the coordinator: data/plans/physical-education-grades-k-to-2/days.csv, day 45, column shows, changed `...practice groups by the cue marked "not yet" in new tasks = sC-X45` to `...practice groups by the cue marked "not yet seen" in new tasks = sC-X45` (clears both daycheck FAIL lines).
- materials.csv: add reuse rows for soft balls and boxes on days 43 to 45 and flat paths on day 45 (days.csv rows 44 to 46 name them; Codex found no row).
For the layer above:
- scripts/lesson.py iep_fit (around lines 2243-2255): builds "can use these items as progress data" for sC-X45, but days.csv holds, items.csv sC-X45 and d045 say no evidence is collected. Exclude practice-only exit items (check exit with a "No evidence taken" step) from the evidence statement.
- items.csv s04-E5 answer ends "Judge only the finish." but E5 carries both X40b (travel) and X40d (finish); that restriction belongs to X40d. Suggest: "...Controlled stop at the near edge or on the line. If the approach fails, judge the finish and do not charge the loss twice." Not blocking: the pages carry the plan wording.
- Codex also reported 14 point student print in lesson.py against the 18 point default; I did not verify it.
Checked / not checked:
- Checked: all 11 day pages against plan blocks, days.csv rows, item stems and keys (keys read only where suspicious; none wrong), handbacks, error letters, part-minute sums and per-child arithmetic, 450-word cap, student word cap, safety and dignity lines, no em dashes, US spelling.
- Not checked: images and art; items not in these days; units 1 to 3 pages.
The read found 6 FIRM. Fixed and re-checked: (1) d040 item 6 watch; (2) d039 and d040 shorter-path naming and return; (3) d045 swing and shake levels; (4) five student-page frames; (5) d039 declaration order; (6) days.csv day 45 shows, fixed by the coordinator and verified.
Checks after fixes: clean (daycheck u04-1: 0 FAIL lines; dayshape triage: no lines for these days).

<!-- read-hashes {"day:physical-education-grades-k-to-2:35": {"courses/physical-education-grades-k-to-2/u04-1/d035.md": "0f2cee9e95611b0e"}, "day:physical-education-grades-k-to-2:36": {"courses/physical-education-grades-k-to-2/u04-1/d036.md": "2f0809a364aa52f0"}, "day:physical-education-grades-k-to-2:37": {"courses/physical-education-grades-k-to-2/u04-1/d037.md": "badd19945d478eb5"}, "day:physical-education-grades-k-to-2:38": {"courses/physical-education-grades-k-to-2/u04-1/d038.md": "a80e345c6df16bde"}, "day:physical-education-grades-k-to-2:39": {"courses/physical-education-grades-k-to-2/u04-1/d039.md": "47d61cf50d03454a"}, "day:physical-education-grades-k-to-2:40": {"courses/physical-education-grades-k-to-2/u04-1/d040.md": "52303f2e4befe24d"}, "day:physical-education-grades-k-to-2:41": {"courses/physical-education-grades-k-to-2/u04-1/d041.md": "3b2d028bbcac4f64"}, "day:physical-education-grades-k-to-2:42": {"courses/physical-education-grades-k-to-2/u04-1/d042.md": "429cb4d1a7df7e84"}, "day:physical-education-grades-k-to-2:43": {"courses/physical-education-grades-k-to-2/u04-1/d043.md": "e9ee79ff8197d758"}, "day:physical-education-grades-k-to-2:44": {"courses/physical-education-grades-k-to-2/u04-1/d044.md": "d9b262f562520dac"}, "day:physical-education-grades-k-to-2:45": {"courses/physical-education-grades-k-to-2/u04-1/d045.md": "b1151badec662555"}} -->
