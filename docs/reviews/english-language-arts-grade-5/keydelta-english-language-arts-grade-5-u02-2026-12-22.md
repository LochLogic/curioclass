STATUS: FAIL
RIPPLE: yes. The accuracy fault also stands in items s02-A66G1, s02-A66G2, s02-A67G2 and s02-A80M2 and their wrongs.csv rows. After the fixes, those four items and s02-A80C need a blind reread.
Nodes read: day:english-language-arts-grade-5:45, day:english-language-arts-grade-5:54, day:english-language-arts-grade-5:55, day:english-language-arts-grade-5:60, section:english-language-arts-grade-5:2.1, section:english-language-arts-grade-5:2.2, section:english-language-arts-grade-5:2.3, section:english-language-arts-grade-5:2.4, section:english-language-arts-grade-5:2.5, section:english-language-arts-grade-5:4.1, section:english-language-arts-grade-5:4.2, section:english-language-arts-grade-5:4.4
Nodes failed: day:english-language-arts-grade-5:80, section:english-language-arts-grade-5:2.6, section:english-language-arts-grade-5:2.9, unit:english-language-arts-grade-5:2

I read every changed row cell and page change in the diff for these nodes, and the text around each change where it mattered. For sections 4.1, 4.2 and 4.4 I read what `stamp.py line` printed. I edited no page or CSV. Exact fixes are in fixes-english-language-arts-grade-5-u02-2.jsonl and subs-english-language-arts-grade-5-u02-2.jsonl.

| Place | FIRM or SOFT | What is wrong | Exact fix |
|---|---|---|---|
| day 80, teacher page, "Tomorrow"; section 2.9 plan, day 80 Hand-back | FIRM | The student page now asks for writing on the back of the source note, and s02-A80C scores it. The teacher page still says to keep "new work unscored", and the plan says "Keep all new work unscored." A teacher who follows them never scores the only place this answer is asked for. | Day page: "Keep missing opportunities pending. Score the back of the source note with the saved notes. Leave other new work unscored." Plan: "Keep new work unscored, apart from the back of the source note (80C)." |
| s02.md, day 66 RF.5.4b row; u02-6.md, 66G; items s02-A66G1, A66G2, A67G2, A80M2 | FIRM | The key now allows two slips in a reading. The listed wrong answer is one word misread ("remanded" for "remained", or "hurt" for "hurried"). That is one slip in each reading, so the same child meets the rule and is also marked wrong. | s02.md: 'Below: three or more words stay wrong in a reading, such as "remanded" for remained (AD).' u02-6.md: "Wrong: three or more words left wrong in a reading, such as “remanded” for “remained” (AD)." Items and wrongs.csv: "Leaves three or more words wrong in each reading, such as remanded for remained." and, for the poem, "Leaves three or more words wrong on both tries, such as hurt for hurried." |
| day 80, teacher page, Verification; section 2.9 plan, day 80 Verification | SOFT, fix with the first row | Neither one tells the teacher that children write here. | Day page: "Take seven for dependence and protection. Children write both, with their sources, on the back of the source note." Plan: "On the back of the source note, each writer tells what one living thing in the story needs and one way to protect the forest. The writer names the forest text used for each. Score it with 80C." |
| s02.md, day 62 row | SOFT | Its key for the third question gives one reason with no accept line. The item now accepts any reason that fits the child's groups. | Add after "where the evidence runs out.": "Accept any reason that tells how the child’s own groups help a reader follow the essay." |
| s02.md, day 80 RL.5.4 row | SOFT | Its sample still says "an island-shaped patch", which the item no longer needs. The sample is still a right answer. | "the gray island is a patch of wet pencil dust on the map" |
| s02.md, day 65 row | SOFT | It keeps the older wording of X65b, "Write a conclusion the two exchanges do support." | "Conclude about recording sounds. Use both exchanges." |
| materials.csv, Discussion record | SOFT | It now lists day 77, but day 77 uses the discussion evidence sheet from section 2.8. | Take 77 out of that row, unless day 77 is meant to use it. |

The three s02.md rows marked SOFT and the materials row are not in the fix files.

**Day 80 minutes.** The new writing fits. The part has seven minutes. Three short sentences take about four, at eight to ten words a minute. That leaves about three to match three facts already checked on days 77 and 78. Response gives eight more minutes to the story and note.

**Sections 4.1, 4.2 and 4.4.** The new punctuation answers match the water tables and the accounts. Each new Skills word is in the passage its key names. The days for hearing stations 2 to 6 agree between the roster, the plan and the day pages. 4.1 has one filing mark and a change in its unit plan about later days.

**The other passed nodes.** The card titles lose the word "Private", and the materials lists agree. The new questions and keys in sections 2.1 to 2.5 agree with the items in substance. No changed page gives an answer away, and I met no em dash in the changed lines.

**For the lead.** s02-A80C also has a blocking key fault, found in Job 1. It is in the key report and in the fixes file.

**Not checked.** Other days of these sections, the drawings, the printed layout, and the parts of sections 4.1, 4.2 and 4.4 that did not change. I ran no gate.
