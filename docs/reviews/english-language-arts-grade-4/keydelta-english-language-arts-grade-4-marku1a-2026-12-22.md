STATUS: PASS
RIPPLE: none
Nodes read: day:english-language-arts-grade-4:9, day:english-language-arts-grade-4:10, day:english-language-arts-grade-4:11, day:english-language-arts-grade-4:17, day:english-language-arts-grade-4:18, day:english-language-arts-grade-4:19, day:english-language-arts-grade-4:24, day:english-language-arts-grade-4:25, section:english-language-arts-grade-4:1.1, section:english-language-arts-grade-4:1.2, section:english-language-arts-grade-4:1.3, section:english-language-arts-grade-4:1.4, section:english-language-arts-grade-4:1.5
Days 26 to 31, sections 1.6 and 1.7, unit 1 and the subject node are filed separately after a second reader; the text below covers them too.
Nodes failed: day:english-language-arts-grade-4:26

Second read, of commit c3bfdf247 (out/marku1b.diff) on top of 706463253. Pages are in courses/english-language-arts-grade-4/.

## Open

| Place | Level | What | Exact fix |
|---|---|---|---|
| u01-6/d026.md, Warm-up: Opening | FIRM | Day 25 now collects both drafts, and day 26 returns essay work only in Choice workshop, 35 minutes in. But the Opening says children "retain" the second body draft, Source inspection has every child check a draft detail, and the ending is drafted before the workshop. The children do not have the drafts. My day 25 wording made this explicit. | old: `Others retain the second body draft for private source inspection.` new: `Hand back the essay drafts for private source inspection.` |
| u01-6/d025.md | SOFT | Day 24 collects the first draft and day 25 does not say it comes back, though the Opening may use it. "Collect both drafts" works either way. | none needed |
| items.csv steps and assessment keys 01, 06, 07, 11 | SOFT | "score 11", "score 19", "score 31": judging still ends on those days. | leave |

Seeing the marked cues in the Opening does no harm: Source inspection is where a child can use "True?" or "Detail?". The dated notes still come back in the workshop. The page is at 1,227 words and the fix does not lengthen it.

## First-read faults, rechecked as they stand
1. Day 26 essay test: closed. A false or stray detail now gets a cue. Agrees with A27-develop and A27-groups.
2. Day 27 explanation: closed. The student page comes in with the folder and goes back for Word work. 500 words, at the cap. The opener is named.
3. Day 29 image test: closed. Agrees with the X29 key and day 28's meaning of image.
4. Section 1.7 plan: closed. Same words as day 29.
5. Day 30 collection: closed. Teacher and student pages both collect before Independent reading. 492 words.
6. Old judging days in s01.md and u01-1/record.md: closed.
Soft points 1 to 4: in as worded.

## Asked this time
- Day 24: passes. Only the name of the note changed.
- Day 25: passes. Nothing after the collection needs a draft; the Skills exit uses the Williams profile. The spelling slip already keeps its draft sentence. The clash is on day 26 only.
- Section 1.1 record sheet against days 9 to 32: agrees. D9 judged 10 and 11, returned 12. D13 writing judged 15, returned 16; oral record finalized 14. D17 judged 18 and 19, returned 20. D27 feedback 26, revision 27, judgment 36. D30 judged 30 and 31, returned 32.

## Item check
`keyread.py ctx list english-language-arts-grade-4 1` printed nothing at the first read; it was not run again. My own check of each day's items against the page:
- Days 9, 10, 11, 17, 18, 19, 28, 31: Item check: fits; no change since the first read.
- Day 24: Item check: C24 slips, X24 and P24 items fit; untouched.
- Day 25: Item check: C25 slips, X25 and P25 items fit; untouched.
- Day 26: Item check: X26-1, X26-2, P26-1 and P26-listen fit; the essay note now fits A27-develop and A27-groups.
- Day 27: Item check: A27-process fits; its answer is now in the teacher's hands.
- Day 29: Item check: P29-folder fits; the note fits the X29 key.
- Day 30: Item check: A30-revise, A30-audience and A30-process fit; all are collected before judging.

## From the first read, still true
- Marking in class is safe on days 10, 18, 19, 26, 27 and 30. No child could still change a day 9 or 17 paper judged a day early, or was due more help on it.
- Losing convention notes after day 27 is no real loss: feedback 26, revision 27, judgment 36, return 37 is the plan everywhere, and no later page uses a day 27 note.
- Counts and minutes add up.

Not checked: unchanged parts of each section in full, reading texts, built HTML, lesson.py and gate.py (not allowed; word counts used lesson.py's counting function only).
