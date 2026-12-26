STATUS: PASS
RIPPLE: none
Nodes read: section:english-language-arts-grade-6:6.4, day:english-language-arts-grade-6:158, day:english-language-arts-grade-6:159, day:english-language-arts-grade-6:160

Commit judged: 89b6efb979, against 032efa3fc1. Changed lines only, read with the pages around them. FIRM 0, SOFT 3. None applied.

## Each changed line

| # | Line | Verdict |
|---|---|---|
| 1 | opener.md, "Your marking" paragraph: check days, evenings of 15, 20, 19 and 10 minutes, two sealed sets | True. The minutes match mark_min and "Tonight" on days 157, 158, 159 and 160. Two sealed sets matches day 157's print line and c3-away.md. |
| 2 | opener.md, letter row: "who may send it on day 160" | True. Day 160 puts the letter in the envelope if the student wants it to go. |
| 3 | opener.md, days 153 to 156: the longer absence | True. Matches u06-4.md part 11 (first day back, up to 159) and day 160, which hands back a form B from day 158 or 159. Days 157, 158 and 159 each make room for it. SOFT 1 is about the day 159 evening. |
| 4 | c3-guide.md, "about ten words or more" | Clear and usable. It is the only place that gives a length, so nothing disagrees. The answer key in items.csv still allows a short quotation, which fits. The guide's own clear copy has no copied run that long. |
| 5 | c3-guide.md, form A facts: "It joins 30 minutes of readings" | True. Paragraph 3 of the explainer says so. |
| 6 | c3-guide.md, Own words? is error V | Fits. V in this course's check rows is evidence or its source missing, and M is a clean copy passed off as a revision. Day 160 uses M only for the same part rewritten neatly. |
| 7 | c3-guide.md, clear copy: "sends up a pulse, which is a quick burst of laser light" | True, and no longer the explainer's own wording. |
| 8 | c3b-explanation.md, page break | Works. print_check.py: 0 failures. The PDF has two pages. The task and planning box are on the first, and the second starts with Name and Date, then the writing lines. Matches c3-away.md, "put your name on both leaves." |
| 9 | d158.md, "and so does a unit 6 form B" | True. Matches the opener's two minutes and day 157's evening. |
| 10 | d159.md, "or sat form B then" | True. A form B fills day 156, so that student has no ticket. SOFT 2 is about the materials line. |
| 11 | d160.md, Before class, first paragraph | True and usable. Tickets kept back agrees with day 159's evening. SOFT 3 is about the unit 6 sheets. |
| 12 | d160.md, Before class, second paragraph, trimmed | True. "Nobody starts a check today" is gone, but c3-away.md still says that no card starts on day 160, and "not seen" tells the teacher what to do. The day 142 marks agree with c3-away.md. |
| 13 | d160.md, reading part: "or sat form B then" | True. That student also missed the folder sort. |
| 14 | handbacks.csv, 158 to 160: Own words? now under V | Agrees with c3-guide.md. |

## SOFT, with fixes

**SOFT 1. d159.md, Tomorrow.** The opener now sends a unit 6 form B to day 159 at the latest. That evening's list of extra minutes names only the two check cards.
- Old: `A first card of form B adds two minutes, and a second card a minute and a quarter.`
- New: `A first card of form B adds two minutes, a second card a minute and a quarter, and a unit 6 form B two minutes.`

**SOFT 2. d159.md, materials.** The clean ticket is listed only for a student who was away.
- Old: `For anyone away on day 156: a clean day 156 exit ticket with two papers from the folder.`
- New: `For anyone away on day 156, or who sat form B then: a clean day 156 exit ticket with two papers from the folder.`

**SOFT 3. d160.md, Before class.** "The unit 6 sheets stay in the teacher folder" sits beside a later step that hands a marked unit 6 form B to its owner. The later step is clear, so nobody is sent wrong.
- Old: `The unit 6 sheets stay in the teacher folder.`
- New: `The class's unit 6 sheets stay in the teacher folder.`

<!-- read-kind delta -->
<!-- read-hashes {"section:english-language-arts-grade-6:6.4": {"courses/english-language-arts-grade-6/u06-4/a-sheet-2.md": "6317c6b2e6ab2d1c", "courses/english-language-arts-grade-6/u06-4/a-sheet-3.md": "638efdf50d5c8bff", "courses/english-language-arts-grade-6/u06-4/a-sheet-4.md": "08b94726ced3160e", "courses/english-language-arts-grade-6/u06-4/a-texts.md": "42c629d905c790b9", "courses/english-language-arts-grade-6/u06-4/away-card.md": "fec0cf7e33c96e99", "courses/english-language-arts-grade-6/u06-4/b-script.md": "907d0c564b2a784b", "courses/english-language-arts-grade-6/u06-4/b-sheet-1.md": "180ba477a6d13d1a", "courses/english-language-arts-grade-6/u06-4/b-sheet-2.md": "3c0a79c180636311", "courses/english-language-arts-grade-6/u06-4/b-sheet-3.md": "247b20b0d8272f61", "courses/english-language-arts-grade-6/u06-4/b-sheet-4.md": "fb06bdea5e54703d", "courses/english-language-arts-grade-6/u06-4/b-texts.md": "92f410edf3216101", "courses/english-language-arts-grade-6/u06-4/c3-away.md": "891c32d0d33d5dc3", "courses/english-language-arts-grade-6/u06-4/c3-exit-159.md": "43bd09d8798c5724", "courses/english-language-arts-grade-6/u06-4/c3-exit-160.md": "8bd03a0ed305dcd0", "courses/english-language-arts-grade-6/u06-4/c3-guide.md": "deead41c4c5e9251", "courses/english-language-arts-grade-6/u06-4/c3-key-a.md": "9a94227bd4d5751d", "courses/english-language-arts-grade-6/u06-4/c3-key-b.md": "7310a4da25486f3b", "courses/english-language-arts-grade-6/u06-4/c3-record.md": "c5a4adc76a7818a4", "courses/english-language-arts-grade-6/u06-4/c3-slips.md": "3d1e46109ee7d4b6", "courses/english-language-arts-grade-6/u06-4/c3a-sources.md": "f5feeac2b07af553", "courses/english-language-arts-grade-6/u06-4/c3a-texts.md": "d93bf4c07857a9f6", "courses/english-language-arts-grade-6/u06-4/c3b-explanation.md": "e13bdad73dd4a5ea", "courses/english-language-arts-grade-6/u06-4/c3b-leaf-1.md": "757ecee521f7d935", "courses/english-language-arts-grade-6/u06-4/c3b-leaf-2.md": "bc7164bc414d4cbb", "courses/english-language-arts-grade-6/u06-4/c3b-sources.md": "4dc0aceae435b967", "courses/english-language-arts-grade-6/u06-4/c3b-texts.md": "9b22e37146813e4d", "courses/english-language-arts-grade-6/u06-4/end-record.md": "013c25724d6bee5b", "courses/english-language-arts-grade-6/u06-4/exit-154.md": "3f83359bf0f26e41", "courses/english-language-arts-grade-6/u06-4/exit-155.md": "c856fb4afaee87e2", "courses/english-language-arts-grade-6/u06-4/exit-156.md": "10aa41e37f5f4db7", "courses/english-language-arts-grade-6/u06-4/opener.md": "515fef1ea20cc5fd", "courses/english-language-arts-grade-6/u06-4/repair-slips.md": "c3220dc69b5dcd8b", "courses/english-language-arts-grade-6/u06-4/test-guide-a.md": "d70f98367a318980", "courses/english-language-arts-grade-6/u06-4/test-guide-b.md": "c9f0810d7ddbebb1", "docs/courses/english-language-arts-grade-6/u06-4.md": "629cce84c05eaf49"}, "day:english-language-arts-grade-6:158": {"courses/english-language-arts-grade-6/u06-4/d158.md": "3dfcb169964aa06c"}, "day:english-language-arts-grade-6:159": {"courses/english-language-arts-grade-6/u06-4/d159.md": "a2eb52a697b664a2"}, "day:english-language-arts-grade-6:160": {"courses/english-language-arts-grade-6/u06-4/d160.md": "f2b4013306929ce2"}} -->
