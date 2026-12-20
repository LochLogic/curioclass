STATUS: PASS
Line: section english-language-arts-grade-3 4.6

**Re-check after the data pass (2026-12-20).** Changes touching 4.6: datafix items 16 and 17. g3-u4-m136 now lists days 136, 142, and ela-texts says "teaching model on 136 and 142", which matches d142 (materials and leans_on already list m136) and the plan. days.csv day 142 shows now reads "Draft a conclusion tied to the opinion = s04-X142; edit irregular plurals = s04-A21". The pass could not name s04-X142b there (an Exit box item stored as practice fails plan.py), so A21, an end item that also carries L.3.1b, stands for the plural edit. That is consistent with the plan: plurals are edited into the 142 draft and audited on 145 (A21), and d142 and d145 agree. The earlier request to remove A17 from 142 is done. No new FIRM. daycheck u04-6: 0 FAIL; unitplan check: all PASS.

Finding status after the re-check:
- d144/d145 word-strip giveaway FIRMs and A21/A22 audit wording: resolved (fixed earlier, still in place).
- m136 days front matter and ela-texts: resolved.
- days.csv 142 shows A17 and A21: resolved, changed differently (A17 removed, A21 kept; X142b cannot be named).
- Run floor note 138 to 143: still open, SOFT.
- d143 P143-4 "at your conference" wording: still open, SOFT, not mine to bend.

I read the section plan docs/courses/english-language-arts-grade-3/u04-6.md in full. I also read the opener, the plural strip, the look-for card of four, the peer look-for strip and the exit cards for days 142 to 145. I checked them against s04.md, the days.csv rows for 142 to 145, and the items, wrongs, handbacks, materials and skills-sequence rows. I read the #1779 hunks: nothing in them touches this section's files, but the m136 text now reads "plant a rain garden first" and s04-P142-10 and the day 142 teach already agree with it. Texts p131 and p135 changed lightly and do not affect the plan. The plan agrees with the unit plan and data (days, kinds, minutes, items owned, errors, hand-backs, exits). Three faults were fixed in the plan blocks: two FIRM, one SOFT. The plan now passes the unit-plan check, with the word cap held.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u04-6.md day 144 Long words | FIRM | key | The dictation said "lists covered", but the 144A page prints the eight-word strip below item 2 on the same side. The fold came after the writing, so the page gave the spelling away. | Fold first so the strip is hidden, dictate, then unfold and mark the hardest. Applied in the plan and on d144. |
| u04-6.md day 145 Long words, Plural audit, Abstract noun audit | FIRM | other | The same giveaway on 145A, which had no fold line. The audit blocks also called the sheep and bench line and the honesty line "practice", but they are the judged items s04-A21 and s04-A22. The plan contradicted its own items. | Added a fold step on 145. Rewrote both audits: answer the item, then check the returned G142 draft. Applied in the plan and on d145. |
| u04-6.md day 144 Carried | SOFT | handoff | "Hand-backs in: none" disagreed with handbacks.csv, which returns the ticked 143 tasks at Source selection. | Changed to "the ticked day 143 tasks". |
| u04-6.md day 143 Unit recall | SOFT | handoff | handbacks.csv returns the 142 draft with its written move at the Unit recall; the plan block did not say so. | Added the draft to the return. |
| u04-6.md day 142 Exit ticket | SOFT | engine | The plural strip was on the desk during the exit, although the strip piece says to put it away. The exit box on side 2 was visible all day. | Put the strip and card away before the exit. Fold the exit box under until then. |
| u04-6.md section 2 and day 143 | SOFT | other | Day 143 recall repairs O and R in 5 minutes, which is within the 5-minute cap. The writing run (138 to 143) shows 211 of 540 on-your-own minutes against 216 (40%). The triage marks it ok, not FAIL. | No change. Sections 4.5 and 4.6 together are the run. Left as a NOTE. |

Counts: 2 FIRM, 4 SOFT. All 2 FIRM fixed.
Items whose printed task or key changed: none
Data fixes for the lead: none to CSVs. For the texts folder: g3-u4-m136.md front matter says "days: 136"; day 142 uses it (teach and s04-P142-10). Add 142, and check data/plans/ela-texts.csv for the same.
For the layer above: days.csv row 142 `shows` lists s04-A17 and s04-A21, which are day 144 and 145 items. 142's own items are s04-X142 and s04-X142b. The row should read "Draft a conclusion tied to the opinion = s04-X142; edit irregular plurals = s04-X142b". Evidence: items.csv gives A17 day 144 and A21 day 145.
For the layers below: see the days report.
Checked / not checked:
- Checked: the plan against s04.md, days.csv, items, wrongs, errors, handbacks, materials and the ledger rows for 144 and 145. Also the pieces: the plural strip words, the look-for card, the peer strip, the exit cards against the item rows, and the opener's claims (because/therefore, errors L to T).
- Checked: the 144 prompt against the scope table, and the plan's required teacher-page statements (conference counts, no reteaching on 144 and 145, feedback written between).
- Not checked: art; keys other than where they looked wrong (none did).
The read found 2 FIRM. Fixed and re-checked:
1. 144 word-strip giveaway: fold before dictation. Fixed in the plan and d144.
2. 145 fold line, and the A21 and A22 audit wording. Fixed in the plan and d145.
Re-checked after the data pass: all earlier fixes confirmed in place; no new fix needed.
Checks after fixes: clean (daycheck 0 FAIL; unitplan PASS; dayshape triage ok; the only line naming these days is the d138 to d143 run NOTE).; re-check 2026-12-20: daycheck u04-6 0 FAIL, unitplan check PASS (all sections), no new FIRM.

<!-- read-hashes {"section:english-language-arts-grade-3:4.6": {"courses/english-language-arts-grade-3/u04-6/cards-exits-142-145.md": "a0d94b457a0ee224", "courses/english-language-arts-grade-3/u04-6/look-for-card-of-four.md": "a9511163f5a65592", "courses/english-language-arts-grade-3/u04-6/opener.md": "1909f532cb13a1b4", "courses/english-language-arts-grade-3/u04-6/peer-look-for-strip.md": "18cb2fca581410bb", "courses/english-language-arts-grade-3/u04-6/plural-strip.md": "8d855d27fe8e55f9", "docs/courses/english-language-arts-grade-3/u04-6.md": "32a8adb511110ac1"}} -->
