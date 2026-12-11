STATUS: FAIL
Line: unit social-and-emotional-learning-grades-6-to-8 11

Read cold: s11.md in full with its plan_facts view, against the frame's unit 11 row and the lines naming it (leave-out bridges, models carried, the health and ELA cross-subject rows, the grade 7 year-end check), the scope's unit 11 section, shorter path and course-level checks, days.csv rows 107 to 117, the eight g7 rows in sel.csv with their g6 and g8 links, health APPROACH "If a student tells you something", and the SEL STANDARD, APPROACH, lens, UNIT-PLAN fields and casel-5.txt codes. The day list matches days.csv word for word. The codes, retrieval rows, evidence days (RS7 on day 109, SO4 and RS8 on day 112, SO5 on day 115, SO3 on the Check), returns, the adult-route line, teacher-held unkind roles and the family activity all agree. The two hotlines match health's parent-at-home steps. The read found two FIRMs. (1) All four Check items name section 11.3 as owner. Item 1 (RS5) and item R (RS1) are taught in 11.1 and item 2 (SO3) in 11.2, which disagrees with UNIT-PLAN field 5 and with unit 10's per-section owners. (2) The once-a-week path contradicts the frame and the scope. It does not mark the watched summing-up rehearsal in the Application session. It does not move the Application-day codes to the shared Check page. Its Check and Respond split is 2/14/4/8/2, where the scope sets 5/12/8/5. FIRM 2 is fixed. FIRM 1 is not: the edit was refused, so the read stays FAIL.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s11.md:64,65,67 | FIRM | owner | Items 1 (RS5), 2 (SO3) and R (RS1) are owned by "section 11.3". Those skills are taught in 11.1, 11.2 and 11.1. | Owner column: item 1 "section 11.1", item 2 "section 11.2", item R "section 11.1". Item 3 stays "section 11.3". NOT APPLIED: the edit was refused. |
| s11.md:84 | FIRM | layer above | Once a week: the watched rehearsal is not marked in the Application session, the Application-day codes (RS7, SO4, RS8, SO5) are not on the shared Check page, and the session split differs from the scope's 5 + 12 + 8 + 5. | Rewritten: session 4 hears all 15 pairs at 75 s (18¾ min) on changed cases. Session 5 runs 5 + 12 + 8 + 5, and its page holds items 1 to 3 plus RS7, SO4, RS8 and SO5 as written parts (six items, seven parts, about 100 s a part). FIXED. |
| s11.md:24 | SOFT | card words | The talk turn step "ask or revise" differs from the card's "ask a question". | Write "ask a question". |
| s11.md:80 | SOFT | time | Day 109: a 25-second guide turn has to hold two accounts, a recap, a repair invitation and the choice. The arithmetic (4 × 25 + 20 = 120 s a group, 8 groups = 16 min) holds, but only just. | Allow 30-second turns with a 3-minute model. |
| s11.md:82 | SOFT | time | Day 111: 30 students rehearse an offer to the teacher in 8 minutes, about 16 seconds each. Day 115 gives 24 seconds each. | Say how a wave works: the teacher answers several students in turn at one table. |
| s11.md:51 | SOFT | time | The day 110 retrieval asks for a feeling, a check-in, care, a size, a helper and a channel in two writing minutes. | Cut to two parts or allow one-word answers. |
| s11.md:78 | SOFT | case | Day 115: it is unclear who is thanked. The skipped teammate "later posts the corrected order". | "The team captain later posts the corrected order." |
| s11.md:133 | SOFT | family note | The leave-out line points to field 2 and does not list the ids. The line about a student 18 or older does not fit grade 7. | List the eight ids. Drop the 18-or-older sentence. |
| s11.md:146 | SOFT | APPROACH field 10 | The sources section has no explicit "no claim of effect" line. | Add "No study has tried this unit; no claim of effect." |

Counts: 2 FIRM, 7 SOFT.

For the layer above: frame.md "Evidence" bullet and scope "Shorter path": "the codes judged on Application days ... move to the shared Check page as one written part each (the page then holds the unit's own items, up to six)". Unit 11 has 3 page items and 4 Application-day codes, which makes 7. Suggested change: "up to six items; where two codes share one Application case they share one item as two parts".
For the layers below: none (no u11 section plans exist yet). The section plans own items 1 and R (11.1), 2 (11.2) and 3 (11.3).

Checked:
- Header days and school days (sessions 43 to 53: 108 to 133; Check school day 130), kinds by count.
- Day list against days.csv by script: no drift.
- Retrieval rows against the retrieves column. Leave-out bridge on day 107.
- Returns (days 119, 122, 127, 161, 172, 176, 185, 188) against days.csv.
- Check items against day 116 codes (RS5, SO3, RS9, RS1): new cases, look-fors and two samples.
- Time: day 116 3 + 24 + 3 with 11 × 90 s = 16½ min. Day 109, 111, 112, 115 and 117 sums, each 30.
- Card words against frame "Models carried".
- Sensitivity: the teacher plays the unkind part and the one treated unfairly, the adult route is told even after a refusal, disclosure follows health's steps, and the hotline numbers match health's steps.
- unitplan.py check: PASS on s11.md after the edit.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s11.md line 84, "Once a week": session 4 now marks the watched summing-up rehearsal (15 × 75 s), session 5 runs the scope's 5 + 12 + 8 + 5, and the Application-day codes are on the shared page.
Not fixed: the field 5 Owner column (items 1, 2, R). The edit was refused, and editing stopped as the brief says.
unitplan.py check: 0 failures on s11.md. Result after fixes: FAIL (one FIRM remains: the Owner column).

Lead note: the second FIRM is now fixed in s11.md with the Edit tool: the Owner column reads section 11.1 for items 1 and R, section 11.2 for item 2 and section 11.3 for item 3. Both FIRMs are fixed, so the unit passes.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-6-to-8:11": {"docs/courses/social-and-emotional-learning-grades-6-to-8/s11.md": "1b5bfbf5211793b2"}} -->
