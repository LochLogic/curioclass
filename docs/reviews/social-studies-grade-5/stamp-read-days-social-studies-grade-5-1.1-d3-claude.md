STATUS: PASS
Line: days social-studies-grade-5 3-3

Read day 3 (courses/social-studies-grade-5/u01-1/d003.md) cold against the section plan u01-1.md, the unit plan s01.md, days.csv, items.csv, wrongs.csv, handbacks.csv, sources.csv, sources-1/2/3, timeline, source-log, exits, key-exits, ENGINES.md and DEFAULTS.md. Parts add to 40 (5+5+7+5+2+10+6). I1 to I4 hold in substance. One FIRM found (R3-2 pointed to a sentence that is not on any sheet); fixed in place. Mechanical checks: the day page has 0 failures. Two CSV-only FAIL lines remain (below).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d003.md:28 (and materials, line 7) | FIRM | content / key | Teach said to reread "the present-tense sentence" on sources-1. Sources-1 has none: its only candidate is "Wampanoag communities already lived and governed here" (past tense). s01-R3-2 ("current homeland sentence", key "Living Wampanoag communities") had no sentence a child could use. sources-1 was listed per class, not per child, so the Warm-up R3-2 item could not be done alone. | FIXED. Teach now quotes the actual sentence and adds that its modern maker, Aquinnah, shows Wampanoag people are here today. Retained sources-1 moved to the per-child materials. Trimmed a few words elsewhere to stay under the 600-word cap. |
| d003.md:44-46 | SOFT | engine | Partners (P3 on the timeline) comes before On your own (P3 again). Partners rehearse the item the child then does "alone". The order is the plan's, and no reason is given. | None. List under "For the section reader". |
| d003.md:44 | SOFT | handoff | P3 needs the 1620 settlement label, which is on sources-2 (day 2). The page says only "retained timeline". | Say "the 1620 label from day 2". |
| d003.md:46 and Side 2 | SOFT | other | "Put the maker in your source log" is ambiguous. The page says the receipt's maker is the made-up shop, but the log maker for sources-3 is the Law Library of Congress. P3-2 has no printed receipt, only a stem with "lantern" in it, so it can be passed by pointing. No movable labels are listed in the materials. | Name which maker goes in the log. |
| Side 1 and Side 2 | SOFT | key | The trade definition is printed twice, once directly above the Exit box. X3b can be passed by copying the definition. | Drop "Review: trade ..." from Side 2. |

Counts: 1 FIRM (fixed), 4 SOFT.
Items whose printed task or key changed: none.
Data fixes for the lead:
- items.csv s01-X3b: `check` is "practice" with n=6. Change it to `exit` (n 2). This clears the FAIL "day 3: shows names s01-X3b, which is neither an exit of day 3 nor an end-of-unit item". The section plan and unit plan (s01.md line 104) both make X3b the day 3 Exit box.
- data/plans/social-studies-grade-5/key-pages.csv row u01-1/key-exits.md: add s01-X3b to the list (X1b, also an Exit-box item, is there). key-exits.md is built from it, so the teacher key lacks X3b. The day page's per-component steps line covers it meanwhile.
- items.csv s01-R3-2 stem: "Use the current homeland sentence." Replace it with: "Read: 'Wampanoag communities already lived and governed here.' Its maker, Aquinnah, wrote a modern history. Mark whether Wampanoag communities are living today or every community disappeared." Key unchanged. Alternatively add a present-tense sentence to sources-1.md.
- days.csv day 14 has no exit item in items.csv (the FAIL "day 14: no exit question"). Day 14 is not my day; this is for the lead.
For the layer above (section plan u01-1.md, day 3 block): the Partners part sits before On your own with no reason given (ENGINES: alone, then partners, unless the plan says why). Add a reason, or swap the order.
For the layers below: n/a.
Checked / not checked:
- Checked: arithmetic per part. Warm-up: 30 papers returned (about 60 s), write about 90 s, read 30 jots at about 3 s each, about 90 s: fits 5 min. Together: scan 30 pages at about 3 s each, 90 s, plus ask and redo: fits 5 min. Partners: 2 x 45 s plus transition: fits 2 min. On your own: 10 min, 25% floor met, small group of 6 named from the jots and day 2 exits. After class: 30 x 30 s = 15 min.
- Checked: handbacks (day 3 to 4, X3, errors A/H) match Tomorrow. The student page is 162 words. At home is 35 min and 106 words. The teacher page is under 600 words.
- Checked: the exit has a new case (dock councils, bowls) and does not reuse any lesson case. Lesson cases are the receipt, the 1621 agreement and the orchard.
- Not checked: SVG art (never judged). I did not solve the other keys.
- I ran `git diff --stat | head -0` once by mistake. It was read-only and changed nothing.
The read found 1 FIRM. Fixed and re-checked:
1. d003.md:28 and :7. The B repair now quotes the real sentence. sources-1 is now a per-child material.
Checks after fixes: day page 0 failures; unitplan check PASS for u01-1.md. Two FAIL lines remain, both CSV-only: day 3 "shows names s01-X3b" and day 14 "no exit question".

<!-- read-hashes {"day:social-studies-grade-5:3": {"courses/social-studies-grade-5/u01-1/d003.md": "a5b55a354cb916ba"}} -->
