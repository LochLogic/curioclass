STATUS: PASS
Line: section english-language-arts-grade-3 4.4

**Re-check after the data pass (2026-12-20).** Changes touching 4.4: datafix items 16 and 18 (and the geese note in 16). I checked each against the text as written. s04-P136-14 now accepts topic (answer and steps), which matches m136 ending "my first topic", and d136 and plan u04-4 already say so. s04-P133-13 keeps text_ref "What this account shows" and its key now follows that section of g3-u4-02 (a map tells only part of the story; the line's length and a full container's cost), so the earlier mismatch is gone. g3-u4-m136 now has days: 136, 142, and the ela-texts row says "(geese)", agreeing with exit 136 (goose, geese) in the plan, d136 and the cards piece. The m136 demands "neighbors" spelling matches the text. The datafix note that the m136 body counts 30 words is wrong: the body counts 32, as the front matter says. Pages printing [[s04-P133-13]] and [[s04-P136-14]] (d133, d136) print no key and agree. No new FIRM. daycheck u04-4: 0 FAIL; unitplan check: all PASS.

Finding status after the re-check:
- u04-4.md §4 AU, §6 133/134/136 FIRMs: resolved (fixed earlier, still in place).
- P136-14 data fix (topic): resolved in data.
- P133-13 text_ref/key: resolved in data.
- ela-texts m136 "(women)": resolved, now "(geese)".
- m136 "dry soil drinks slowly" not in the EPA source: still open, SOFT, opinion wording.
- d133 narrator line in the cards: still open, SOFT.
- s04.md rows 134 to 136 vs items: still open, layer above, SOFT.

I read the section plan docs/courses/english-language-arts-grade-3/u04-4.md in full. I read its pieces: opener, view-label-sheet and cards-exits-133-136. I checked them against s04.md, the days.csv rows for 133-136, the items, wrongs, handbacks and materials rows, and the texts g3-u4-05, -02, -03, -p135 and -m136. I also read the PR #1779 hunks for these files. The plan and pieces agree with the data and with the texts as now written. The one fault the PR left in the plan was that error AU said Mutheu "asks" the page 6 line, and the story now has her say it. I fixed that, and fixed four further plan faults (see below). The mechanical checks are clean.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u04-4.md §4 AU | FIRM | content | Right line said "Mutheu asks it, on page 6". After #1779 the page 6 line is "...Mutheu said". | Changed to "Mutheu says it, on page 6." (fixed) |
| u04-4.md §6 day 133 exit | FIRM | content | The prompt "Who asks on page 6..." did not fit a spoken statement. | Changed to "Who speaks on page 6, and what does she say?" (fixed) |
| u04-4.md §6 day 134 Teach | FIRM | handoff | The section plan §1 and days.csv code RI.3.6 on 134. The unit plan says "Students distinguish these from author judgment." No part of 134 named the writer's view in the town text. | Added "Read What I think last and name whose view it is: the writer's, not a step." (fixed) |
| u04-4.md §6 day 136, 25 min block | FIRM | engine (I3) | The small group was "the day 135 group" for plurals, but the 135 exit is error K. No group named from the last exit could be about plurals. | Replaced with "Meet at one table anyone who adds s to an irregular plural (error R, as in childs) while the rest keep writing." (fixed) |
| u04-4.md §6 day 136, 15 min block | FIRM | key | The model now closes "So the rain garden is my first topic." A child can reasonably underline "topic" as the abstract noun, and the key says only Care. | Added "(care; accept topic, which also names an idea)". (fixed; data note below) |
| u04-4.md §1 limits | SOFT | other | The plan limited plurals to child, woman, mouse, man, but exit 136 (data) asks goose, geese. | Added "The exit card meets one more irregular plural, goose." (fixed) |
| u04-4.md §6 day 136 | SOFT | one-adult | The P135 sheet is one two-sided sheet, but it was returned twice (word work, then the page). | Return the sheets side 2 down in Skills. Children turn side 2 over in Feedback. (fixed) |
| u04-4.md §11 | SOFT | other | Said P135 and the rain garden model were still to make. Both are written. | Reworded to "Written, still to print". (fixed) |
| u04-4.md §6 day 136 opinion model | SOFT | engine | The block had only "Watch for a singular noun circled" as a teacher move. | Added a scan of every page, with a reteach if fewer than most circle both plurals. (fixed) |
| s04-P133-13 (data) | SOFT | key | The text_ref says "What this account shows", but the key's content (waiting, broken equipment, cost) is in "More than distance". | Lead's choice: point text_ref to "More than distance", or change the key to the safe-water line. |

Counts: 5 FIRM (all fixed), 4 SOFT fixed, 1 SOFT data note left.
Items whose printed task or key changed: none
Data fixes for the lead:
- s04-P136-14 answer: "Care" → "Care (topic also names an idea; accept it)". Reason: m136 now ends "my first topic".
- s04-P133-13: text_ref or key, as in the table above.
- ela-texts.csv row g3-u4-m136: the note says "the 136 exit (women) is separate", but X136 is goose and geese. Change it to "(geese)".
- ela-texts.csv m136, SOFT: "dry soil drinks slowly" is not in the listed EPA source. Consider "because rain soaks in there", or add a source. I did not count it FIRM, because it is opinion-model wording and not clearly false.
For the layer above: s04.md U3 table, rows 134, 135 and 136, names exit passages and questions that differ from items.csv s04-X134, X135 and X136. The rows name the town text steps, the "What I think" paragraph, and Water on Earth s8. The items are a pond card, "keep an eye on", and goose. The section follows items.csv. Align the unit plan rows to the data.
For the layers below: day 133 SOFT: "Show: cards" covers only a character line and the writer line; add a narrator line (for example the page 9 sentence) to the cards.
Checked / not checked:
- Checked: plan vs data copies; exits and keys against the texts as now written; days 133-136 minutes (each sums to 90); the P135 and m136 changes.
- Not checked: art; every key (I read only the suspect ones).
The read found 5 FIRM. Fixed and re-checked: 1. AU "says" in the plan §4. 2. The exit 133 prompt in the plan and the day. 3. RI.3.6 on 134 added to Teach, in the plan and the day. 4. The R group named in the plan and the day 136 25-minute block. 5. "topic" accepted for P136-14, in the plan and the day.
Re-checked after the data pass: all earlier fixes confirmed in place; no new fix needed.
Checks after fixes: clean (daycheck 0 FAIL, unitplan PASS, dayshape no lines for 4.4).; re-check 2026-12-20: daycheck u04-4 0 FAIL, unitplan check PASS (all sections), no new FIRM.

<!-- read-hashes {"section:english-language-arts-grade-3:4.4": {"courses/english-language-arts-grade-3/u04-4/cards-exits-133-136.md": "7dddcd32c77c9ff1", "courses/english-language-arts-grade-3/u04-4/opener.md": "d90ff5907211215e", "courses/english-language-arts-grade-3/u04-4/view-label-sheet.md": "70e9f2fc1274ff6f", "docs/courses/english-language-arts-grade-3/u04-4.md": "32f3f5be1dec0341"}} -->
