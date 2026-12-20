STATUS: PASS
Line: section english-language-arts-grade-3 4.4

Read cold: the section plan docs/courses/english-language-arts-grade-3/u04-4.md in full, the three pieces in courses/english-language-arts-grade-3/u04-4/ (opener, view-label-sheet, cards-exits-133-136), and the texts the days use (g3-u4-05, g3-u4-02, g3-u4-03, g3-u4-p135, g3-u4-m136). I judged them against s04.md, the days.csv rows for 133-136, the items, errors, handbacks and materials rows, DEFAULTS, ENGINES and UNIT-PLAN. The plan agrees with the data on days, kinds, goals, codes, minutes, exits (word for word with items.csv), error letters J/K/AM/AU and handbacks. Two plan faults were found and fixed: the items-owned line contradicted the unit plan's owner column, and the plan's own requirement that the teacher page explain character versus narrator and reader versus writer was not met. Pieces are safe for grade 3 and print no key. All mechanical checks pass after the fixes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/english-language-arts-grade-3/u04-4.md:26 | FIRM | other | "Items owned here" claimed RI.3.1 and RI.3.4 on 135 (s04.md lines 156 and 158 give owner "section 4.2") and omitted the 154 RI.3.2 item that s04.md line 219 gives to 4.4. | Rewritten: owns RI.3.6 and L.3.5a on 135, the 154 RI.3.2 item and the RI.3.3, RI.3.8 and RL.3.6 records; RI.3.1 and RI.3.4 are asked on 135 but owned by 4.2. Applied. |
| docs/courses/english-language-arts-grade-3/u04-4.md:15 (requirement) with u04-4/d133.md Before class | FIRM | other | The plan says the teacher page must explain that the reader's view is not the author's view and why a character can disagree with a narrator. No page said so. | Added two sentences to d133 Before class and kept it under the 80-word cap (see days report). Applied. |
| docs/courses/english-language-arts-grade-3/u04-4.md:41-44 | SOFT | other | Section 4 lists J, K, AM, AU. The days' exits also name R (136) and A, M, O (134). | Add one line each, or accept as seen only on exits. |
| u04-4/d136.md materials | SOFT | other | The view label sheet is listed for 136 (materials.csv used_days 133 134 136) but no 136 step uses it. | Add to the group J repair: keep the writer and Me rows beside the item. Not applied, because plan and day bullets must match. |

Counts: 2 FIRM, 2 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead:
- items.csv s04-P133-9 stem: change "Use page 2, 5 or 9." to "Use page 5 or 9." Evidence: g3-u4-05 page 2 has only plot narration; the narrator's views are on page 5 ("To me, the plan was fair.") and page 9. Same for the answer text of s04-P133-12 and text_ref of s04-X133v2 ("pages 2, 5 and 9").
- items.csv s04-P133-10 answer: both example answers ("Local work can change a water path." and "How far people walk matters, but so do waiting, broken equipment, and cost.") are not sentences in What this account shows of g3-u4-02. Use "I believe a map of the walk tells only part of the story." or "People need water they can reach and use safely." The stem says "copy".
For the layer above:
- courses/english-language-arts-grade-3/texts/g3-u4-m136.md does not match the model printed on the day 136 page and the key s04-P136-12 ("dry soil drinks slowly"). The text file reads "because they catch runoff... That is why I would start with rain gardens." The day page reads "plant a rain garden first because dry soil drinks slowly... So the rain garden is my first topic." Items P136-12/13/14 and items.csv P142-10 follow the day page. Change the text file to the day page wording.
- courses/english-language-arts-grade-3/texts/g3-u4-p135.md has "later. It could not keep" where s04.md line 66 (P135) has "later, but it could not keep". The day page now follows s04.md.
- s04.md lines 426-428 (exit table for 134-136) describe other exits (steps 2 and 3; "look after"; the plural of streams/children/care). items.csv X134/X135/X136 are the invented net-and-rake, "keep an eye on" and goose cards. Field 2 also says "the 136 exit (women)", but X136 is geese. Align the s04 table and field 2 to items.csv.
For the layers below: none beyond the days report.
Checked / not checked:
- Checked: plan against s04.md and days.csv/items/errors/handbacks/materials; exits word for word; pieces; texts for facts and quotations; plan word cap; unit-plan check.
- Not checked: art; every check-item key (only those that looked wrong); other sections' files.
The read found 2 FIRM. Fixed and re-checked:
1. u04-4.md items-owned line corrected to the s04.md owner column.
2. d133 Before class now explains the character-versus-narrator and reader-versus-writer points (74 words, under the cap).
Checks after fixes: clean (daycheck 0 FAIL; unitplan check PASS for u04-4; dayshape triage ok 100, no line naming these days).

<!-- read-hashes {"section:english-language-arts-grade-3:4.4": {"courses/english-language-arts-grade-3/u04-4/cards-exits-133-136.md": "bd02ab15042741b6", "courses/english-language-arts-grade-3/u04-4/opener.md": "d90ff5907211215e", "courses/english-language-arts-grade-3/u04-4/view-label-sheet.md": "70e9f2fc1274ff6f", "docs/courses/english-language-arts-grade-3/u04-4.md": "f42ea65a80db64ec"}} -->
