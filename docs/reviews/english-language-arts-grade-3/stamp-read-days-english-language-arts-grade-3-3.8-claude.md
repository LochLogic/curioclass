STATUS: PASS
Line: days english-language-arts-grade-3 108-113

Re-check after the data pass (2026-12-20): Days 108 to 113 print the X109 and X109b strips through [[id]] tokens, so they pick up the double quotes from items.csv; no day page held single quotes (searched d108 to d113). I re-ran daycheck on the days: 0 failures. The three earlier FIRM fixes (d110 Tomorrow, d111 Before class and Tomorrow, d113 scoring line) are unchanged and still agree with the plan. Optional data fix X109/X109b: resolved. The SOFT notes (d108 five-minute report, d110 G110 timing) stay open.

Read days 108-113 in full against the plan block, days.csv row and items. Part minutes add up (Skills 30 + Unit 60 on 108-112; 113: 10+20+40+12+8 = 90). Each unit block has a Warm-up of retrieval, a Show: boards line with a teacher check, a solo block above the floor with the flagged group named, and an exit every child answers alone with the hand-off in Tomorrow. Texts checked: all named quotations exist in g3-u3-01/02/03/04; PR #1779 changes nothing here. Three FIRM-class faults found, all fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d110 Tomorrow | FIRM | handoff | Sent the draft and G110 to the teacher on 110, yet 111 revises them and says the note is not yet back | Rewritten: they stay in the folder for 111; collected end of 111; note that evening; back 112. Fixed |
| d111 Before class / Tomorrow | FIRM | handoff | "Collect the G110 sheets" before the exchange needs them | "Have ... kept in each child's folder"; Tomorrow says collect at end of day, note that evening. Fixed |
| d113 teacher page | FIRM | rule4 | Said to mark shown/shown with help/not yet seen; plan scores 2/1/0 once | Now: score each row once later on the 2, 1, 0 scale; record the support. Fixed (page 500 words cap kept) |
| d110 Before class | SOFT | content | Passage "about 200 words" is 170 | Changed to about 170. Fixed |
| d108 Partners: report | SOFT | timing | 5 min: 2+2+1 for the pair report leaves no time for "name a difference" (P108-8) | none |
| d110 On your own | SOFT | timing | G110 in 5 minutes not finishable | none; the page says it finishes on 112 |

Counts: 3 FIRM (all fixed), 3 SOFT. Per day: 108 0 FIRM 1 SOFT; 109 0/0; 110 0 FIRM 2 SOFT (1 fixed); 111 1 FIRM; 112 0/0; 113 1 FIRM.
Items whose printed task or key changed: none
Data fixes for the lead: none required (optional: X109/X109b single quotes, see section report)
For the layer above: none
Checked / not checked:
- Arithmetic of every part; observation load (five Pond Voices readers plus 4-minute group fit the 25-33 solo minutes); keys looked at only where odd.
- Not checked: Skills slip words, other sections.
The read found 3 FIRM.
Fixed and re-checked: 1. d110 Tomorrow. 2. d111 Before class and Tomorrow. 3. d113 scoring line, trimmed to the 500-word cap. All three confirmed after the data pass.
Checks after fixes: clean (daycheck 0 FAIL; unitplan check 39 PASS, 0 FAIL, 2026-12-20, after the data pass)

Gate fixes (2026-12-20): d109 failed copied-exit (exit s03-X109 repeated the Exit box strip of s03-X109b), and both stems failed stray_quote. X109 now has its own invented strip (Pia on the porch step, "Um, is it my turn?"), and X109b introduces Orin's line with "He asked," before the quote. The d109 Exit ticket text now says where Pia is and uses the prompts "Where is Pia when it begins?" and "What does Orin say or do that shows he is unsure?"; the u03-8.md day 109 line matches. d110 showed the same copied-exit (X110 repeated X110b's Rafe strip), so X110 now prints its own strip (Mina and a jam jar lid); the d110 exit text is generic and still fits. The day pages print the stems through [[id]] tokens and cards-exits-108-113.md carries the new text. Checked: lesson.py check_day, new_day_gates and slip fit on d108 to d113 (0 FAIL, no copied-exit, each slip one side), daycheck u03-8 0 FAIL, plan.py check with no line for these ids.

<!-- read-hashes {"day:english-language-arts-grade-3:108": {"courses/english-language-arts-grade-3/u03-8/d108.md": "32281fb9f32c893b"}, "day:english-language-arts-grade-3:109": {"courses/english-language-arts-grade-3/u03-8/d109.md": "f7e484d95a7a2f18"}, "day:english-language-arts-grade-3:110": {"courses/english-language-arts-grade-3/u03-8/d110.md": "c599636230a06427"}, "day:english-language-arts-grade-3:111": {"courses/english-language-arts-grade-3/u03-8/d111.md": "6fded82e771e9007"}, "day:english-language-arts-grade-3:112": {"courses/english-language-arts-grade-3/u03-8/d112.md": "d543802259d1a978"}, "day:english-language-arts-grade-3:113": {"courses/english-language-arts-grade-3/u03-8/d113.md": "4bc4d4b6bf6e106f"}} -->
