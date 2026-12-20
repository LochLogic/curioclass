STATUS: PASS
Line: section english-language-arts-grade-2 4.4

Read cold: the section plan docs/courses/english-language-arts-grade-2/u04-4.md in full, its seven pieces (opener, oral card, picture cards, two-box sheet, retry cards, strips, exit cards), the unit plan s04, days.csv rows 129 to 131, the items A1 to A8, X131, X131b, XF131, handbacks, materials, the check texts F1, V1/V2, 03, 04, the cycle 22 reader and oral passages, DEFAULTS, ENGINES, the ELA lens. The keys of T1 to T3 and the exit match the unit plan and items word for word. The plan was sound in shape, but five FIRM faults were found and fixed in my own files: a garbled warm-up, a leftover "How do you know?" that no item asks, wrong word counts, an opener that contradicted the unit plan on the retry and left out error E, and a retrieval piece (printed strips of 01 and 02) that did not exist. One FAIL line remains that only a CSV can clear (below).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u04-4.md:75 | FIRM | engine | Day 129 warm-up reads "writes alone and defend from memory": no named word, so no real retrieval | "Everyone writes amaze alone from memory, then checks it against the ticket" (day 128's word, XF128) |
| u04-4.md §3 Exit question | FIRM | content | Says "How do you know?" goes to every child; no item (X131, X131b) asks it, and day 131 does not | Removed the parenthetical |
| u04-4.md §9 Reading load | FIRM | content | "F1 about 55 words, V1 and V2 about 25 each"; the texts are 46 words and 30 words each | "about 45" and "about 30" |
| opener.md (errors, retry, marking) | FIRM | other | Omits error E (plan §1 requires A to E explained); says the retry "is not scored" and "check marks stay as they were", against s04 "T1 to T3 are revised on 131 before scoring"; "Check the action and lesson" | Added E; the retry is a dated second mark beside the first, never over it, scored after revision, unresolved marks wait for 157; "event and the lesson". Same sentence added to plan §2 |
| u04-4.md §6 day 130 Retrieval; d130 | FIRM | other | "the printed strips of 01 and 02" exist nowhere (strips-day-131 is for day 131; u04-1 strips cover only some events) | Pointed to u04-1/side-by-side-print-01-02, added it to d130 print and leans_on (needs a materials.csv row, below) |
| u04-4.md §11 | SOFT (fixed) | other | "Still to make" listed texts and strips that exist; "card wording must be checked against the unit plan" though it is verbatim | Reworded; also names the Lizard dependency |
| u04-4.md §7 | SOFT | other | Planned question for day 131 ("Which event shows the lesson?") is in no Topic part, only At home | None needed; the exit ask X131b covers it |
| u04-4.md §3 Exit key | SOFT | key | "Wrong: uncovered basket (B)": B is an unsupported lesson, a wrong picture is a different slip | Leave; unit plan's own label |

Counts: 5 FIRM, 3 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: data/plans/english-language-arts-grade-2/materials.csv row "side-by-side print of 01 and 02" (code row 213): used_days "121 122 123 128" becomes "121 122 123 128 130". This clears the one remaining FAIL: "materials.csv: day 130 names side-by-side print of 01 and 02 ... no row lists day 130".
For the layer above:
- s04 line 393 ("Hear the reason from six rotating children daily ... Allow five topic minutes") and line 321 ("feedback 5, groups 35, revision 15, exit 5"): the section hears every child on X131 and X131b (30 x 16 seconds = 8 minutes, 12 minutes with reading), as ENGINES I4 and DEFAULTS require, and runs 5 / 23 / 20 / 12. Change: "Hear the reason from every child on 131; allow twelve topic minutes" and "On 131 use feedback 5, groups 23, retry 20, exit 12".
- texts/g2-u4-04.md is still the earlier invented Lizard play; s04 says days 124, 125 and 131 wait for the real text 04. Day 131 names the Lizard dialogue; if 04 is replaced, day 131's two-views repair needs the new script.
- texts/g2-u4-cr22.md header says first reading day 130; days.csv and day 129 read it after teaching the pattern on 129. Change "days: 130 (first reading)" to "129 (first reading), 130, ...".
For the layers below: day faults fixed in d129, d130 (see days report); none open.
Checked / not checked:
- Checked: keys, minutes (18+12=30; 20; 5/23/20/12), item ids, handbacks 128 to 132, reserved words (none used), safety, US spelling, no em dashes.
- Not checked: art (basket pictures), the full unit plan outside the lines for 129 to 131, other sections' pieces.
The read found 5 FIRM. Fixed and re-checked: (1) warm-up text, plan and d129; (2) exit parenthetical removed; (3) word counts; (4) opener E, retry and wording, plan §2; (5) strips replaced by the side-by-side print in plan and d130.
Checks after fixes: 1 FAIL line, a CSV-only one (materials.csv day 130, above). dayshape: no lines naming this section.

<!-- read-hashes {"section:english-language-arts-grade-2:4.4": {"courses/english-language-arts-grade-2/u04-4/cards-exit-131.md": "b0a483780367f19b", "courses/english-language-arts-grade-2/u04-4/opener.md": "db2eed6560117d4c", "courses/english-language-arts-grade-2/u04-4/oral-card-cycle-22.md": "0c745ae8702408df", "courses/english-language-arts-grade-2/u04-4/picture-cards-day-131.md": "345e6676cf53fcf4", "courses/english-language-arts-grade-2/u04-4/response-sheet-two-boxes-day-130.md": "32529f1cd9747575", "courses/english-language-arts-grade-2/u04-4/retry-cards-day-131.md": "5aec9721172233b7", "courses/english-language-arts-grade-2/u04-4/strips-day-131.md": "e6e029c9eef794c7", "docs/courses/english-language-arts-grade-2/u04-4.md": "eeb84cf86af53496"}} -->
