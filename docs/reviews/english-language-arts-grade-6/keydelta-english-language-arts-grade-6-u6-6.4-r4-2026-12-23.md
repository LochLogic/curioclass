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
