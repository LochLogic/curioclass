STATUS: PASS
RIPPLE: none
Nodes read: day:english-language-arts-grade-5:22, day:english-language-arts-grade-5:38, day:english-language-arts-grade-5:41, section:english-language-arts-grade-5:1.1, section:english-language-arts-grade-5:1.2, section:english-language-arts-grade-5:1.3, section:english-language-arts-grade-5:1.4, section:english-language-arts-grade-5:1.6, section:english-language-arts-grade-5:1.7, section:english-language-arts-grade-5:1.8, unit:english-language-arts-grade-5:1

I read the whole diff file, the items.csv diff of 30e094e33, and the changes of the setup commit before it (ad90e1a13), since the "Teacher marks these." line on days 22, 38 and 41 and the plan key wording come from there. No FIRM fault as found. The scene line is the same in its three copies (text, scene leaf, unit plan) and no longer hands over the answer to 41C question 17. Day 41's language set still adds to 20 minutes, and its nine teacher-marked notices match the page. The new record sheet line on 41E agrees with the unit plan ("no repeat screen").

| place | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| docs/courses/english-language-arts-grade-5/u01-8.md, 40B teacher key | SOFT, fixed | It still gave the old likeness, "Both rooms host meetings", which the short leaf does not show. The item row was changed and this copy was missed. | Now: "In both places people can be seen through the windows, but from the school windows Maren sees only heads." |
| courses/english-language-arts-grade-5/u01-8/language-passage.md, sentence 3 | SOFT | "After a pause, Mira stopped." now shows a comma after an opening phrase while question 17 checks that comma. It is a different sentence and not the answer, and the old line was printed wrong. | None needed. Leave it. |
| courses/english-language-arts-grade-5/u01-1/record.md, last line | SOFT | "Score it once" does not say which row takes the score. | "41E repeats 40E. Score it once, in the 40E row." |
| docs/courses/english-language-arts-grade-5/u01-5.md, item notes for 28A5 (section 1.5, not my node) | SOFT | The question now asks for a link to the article. The note says only "For 28A5 connect the ending to both responses." | "For 28A5 connect the ending to both responses and the article." |
| s01-A38A1 key | SOFT | It now takes "Mira returns to the front," which mostly repeats the question. It is still an exact quotation, which is what the code asks for. | None needed. |

Counts: 0 FIRM, 5 SOFT.
CSV changes for the lead: none needed from this read. The key read report for this unit lists small wording changes for s01-A28A5.
Fixed and re-checked: 1 (u01-8.md, 40B teacher key).

For the lead: days 9, 28 and 40 and section 1.5 also print or hold items changed in 30e094e33 (s01-A9F, s01-A28A2, s01-A28A5, s01-A40B2). They are not in my list, so I did not pass or fail them.

Not checked: a printed or drawn copy of any page, the other days of the unit, unchanged parts of the section plans, and source rows.
