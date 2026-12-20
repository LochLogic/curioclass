STATUS: PASS
Line: section english-language-arts-grade-3 3.8

Re-check after the data pass (2026-12-20): The data pass did one thing here: log item 12 changed the single quotes to double quotes around "Er, could you hold this?" in the stems of s03-X109 and s03-X109b (items.csv), in u03-8/cards-exits-108-113.md lines 14 and 15 and in u03-8.md lines 40 and 41. I compared all four places with the items and with g3-u3-01 (Orin stood by the shed door, he asked, he looked at his shoes, then he grinned): they match word for word and now follow the L.3.2c double-quote rule, so the optional data fix is resolved. Answers, steps, samples and the wrongs rows (S, W) were untouched and still fit. No other log entry touches days 108 to 113, their items, texts, materials or pieces. Both earlier FIRM fixes (day 110 hand-off, opener paragraph) are still in place. The two SOFT timing notes stay open as noted.

Read the section plan u03-8.md in full, all pieces (opener, cards-exits, plan card, peer card, audit card, G110 and G112 sheets), the days.csv rows 108-113, items, wrongs, handbacks and materials rows, and the texts g3-u3-03 and g3-u3-01 where the days use them. PR #1779 touches no file, row or text of this section (its diff has no s03-X, u03-8 or g3-u3 hunk), so the items still quote the texts as written. Plan, data and pieces agree on days, codes, exits, wrongs, hand-backs and minutes (113: 10+20+40+12+8 = 90). One FIRM found (hand-off of the 110 draft), fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-8.md Day 110 Carried/Out | FIRM | handoff | Draft and G110 "go to the teacher that evening", but 111 needs every child's draft for the exchange and the note is "not yet back" on 111; handbacks.csv says 110 to 112 | Carried: draft and G110 stay in the folder for 111; teacher's notes follow on 111 evening. Out: E110 only. Fixed |
| opener.md | FIRM | rule4 | Plan 1 says the teacher page must explain the plan card, scene 1 vs "original second scene", that the audit scores own earlier drafts, 2/1/0, G110/G112 separate; the opener lacked most | Added one paragraph to opener.md. Fixed |
| u03-8.md:22 | SOFT | other | Day 110 G110 (sentence, five-row table, two sentences) in 5 minutes will not finish for most; the plan lets the child say so | none |
| items X109 | SOFT | content | The strip prints dialogue in single quotes while L.3.2c teaches double quotes | Data: use double quotes in s03-X109 and s03-X109b stems and the cards piece. RESOLVED by the data pass |

Counts: 2 FIRM (both fixed), 2 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none now (optional item resolved by the data pass); was: s03-X109 and s03-X109b stem: change 'Er, could you hold this?' to "Er, could you hold this?" (CSV quoting doubled), same in cards-exits-108-113.md after the lead's change.
For the layer above: none
For the layers below: d110 and d111 hand-off wording fixed (see days report).
Checked / not checked:
- Checked plan against days.csv, items, wrongs, handbacks, materials; text quotations and passage word counts.
- Not checked: Skills-block rows (skills-sequence.csv) beyond what the days name; art.
The read found 2 FIRM.
Fixed and re-checked: 1. plan day 110 Carried/Out rewritten (still right). 2. opener paragraph added (still right). 3. The X109 and X109b quote marks now match across data, piece and plan (data pass, confirmed).
Checks after fixes: clean (daycheck 0 FAIL; unitplan check 39 PASS, 0 FAIL, 2026-12-20, after the data pass)

<!-- read-hashes {"section:english-language-arts-grade-3:3.8": {"courses/english-language-arts-grade-3/u03-8/cards-exits-108-113.md": "fab6cefa180773e5", "courses/english-language-arts-grade-3/u03-8/g110-sheet.md": "bcfd4ee1de98a0c4", "courses/english-language-arts-grade-3/u03-8/g112-sheet.md": "80f8b8a6f3e4a132", "courses/english-language-arts-grade-3/u03-8/opener.md": "60e232d6a1de877a", "courses/english-language-arts-grade-3/u03-8/peer-question-card.md": "a831d75673f747cc", "courses/english-language-arts-grade-3/u03-8/scene-audit-card.md": "4e14674621e5b533", "courses/english-language-arts-grade-3/u03-8/scene-plan-card.md": "198a81d5757c0c1c", "docs/courses/english-language-arts-grade-3/u03-8.md": "0012ab36dafb1467"}} -->
