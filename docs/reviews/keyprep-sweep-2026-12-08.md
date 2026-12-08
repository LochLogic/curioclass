# keyprep sweep of every course with day files (2026-12-08, later.csv L197)

`python -X utf8 scripts/keyprep.py check <course>` run on all 28 courses that have day files. Only social-studies-grade-5 is gate-checked (keyprep.COURSES); the rest are not prepped for key reads yet, so these are the faults each course clears at its section run, before its first key read (COURSE-RUN stage 5). "held" is L197's case: a page a child uses prints a check item's answer.

| Course | Faults |
|---|---|
| english-language-arts-grade-1 | 28 |
| english-language-arts-grade-2 | 2 |
| english-language-arts-grade-3 | 28 |
| english-language-arts-grade-5 | 26 |
| english-language-arts-kindergarten | 5 |
| math-grade-1 | 5 |
| math-grade-2 | 10 |
| math-kindergarten | 12 |
| science-grade-2 | 2 |
| science-grade-3 | 12 |
| science-grade-4 | 13 |
| science-grade-5 | 20 |
| science-kindergarten | 2 |
| social-studies-grade-2 | 1 |
| social-studies-grade-3 | 7 |
| social-studies-grade-4 | 7 |
| social-studies-kindergarten | 2 |
| us-history-i | 1 |

By check: exit 28, held 30, refused 25, teacher 28, title 72.

## Every line

```
== algebra-ii
keyprep algebra-ii: 0 fault(s)
== english-language-arts-grade-1
FAIL held courses/english-language-arts-grade-1/u02-2/cards-exits-39-42.md: prints the answer of s02-X41av2; declare choices or move the answer
FAIL title courses/english-language-arts-grade-1/u02-9/grid-card-day71.md: title "Day 71 grid card and score grid" hides the whole page from readers
FAIL held courses/english-language-arts-grade-1/u03-5/cards-exits-95-99.md: prints the answer of s03-X95av2, s03-X98av2, s03-X99a; declare choices or move the answer
FAIL held courses/english-language-arts-grade-1/u03-6/cards-exits-100-103.md: prints the answer of s03-X100av2, s03-X102a; declare choices or move the answer
FAIL held courses/english-language-arts-grade-1/u03-7/cards-exits-106-107.md: prints the answer of s03-X106a, s03-X107av2; declare choices or move the answer
FAIL held courses/english-language-arts-grade-1/u03-8/cards-exits-108-111.md: prints the answer of s03-X108av2; declare choices or move the answer
FAIL title courses/english-language-arts-grade-1/u03-1/cycle-12-sample-words.md: title "Cycle 12 progress sample, teacher-held" hides the whole page from readers
FAIL title courses/english-language-arts-grade-1/u03-10/reserved-word-lists-day119.md: title "Day 119 reserved word lists, teacher-held" hides the whole page from readers
FAIL title courses/english-language-arts-grade-1/u03-2/card-a-day86.md: title "Day 86 card A, teacher-held" hides the whole page from readers
FAIL title courses/english-language-arts-grade-1/u03-3/cycle-13-sample-words.md: title "Cycle 13 progress sample, teacher-held" hides the whole page from readers
FAIL title courses/english-language-arts-grade-1/u03-4/cycle-14-sample-words.md: title "Cycle 14 progress sample, teacher-held" hides the whole page from readers
FAIL title courses/english-language-arts-grade-1/u03-4/planted-error-draft-day94.md: title "Day 94 draft with one planted error, teacher copy" hides the whole page from readers
FAIL title courses/english-language-arts-grade-1/u03-5/cycle-15-sample-words.md: title "Cycle 15 progress sample, teacher-held" hides the whole page from readers
FAIL title courses/english-language-arts-grade-1/u03-6/cycle-16-sample-words.md: title "Cycle 16 progress sample, teacher-held" hides the whole page from readers
FAIL title courses/english-language-arts-grade-1/u03-8/cycle-17-sample-words.md: title "Cycle 17 progress sample, teacher-held" hides the whole page from readers
FAIL title courses/english-language-arts-grade-1/u03-9/cycle-18-sample-words.md: title "Cycle 18 progress sample, teacher-held" hides the whole page from readers
FAIL held courses/english-language-arts-grade-1/u04-1/cards-exits-120-124.md: prints the answer of s04-X121b; declare choices or move the answer
FAIL held courses/english-language-arts-grade-1/u04-3/cards-exits-131-135.md: prints the answer of s04-X135a; declare choices or move the answer
FAIL held courses/english-language-arts-grade-1/u04-4/cards-exits-136-140.md: prints the answer of s04-X137a, s04-X137b, s04-X140b; declare choices or move the answer
FAIL held courses/english-language-arts-grade-1/u04-7/cards-exits-148-152.md: prints the answer of s04-X149b, s04-X149c; declare choices or move the answer
FAIL title courses/english-language-arts-grade-1/u04-1/cycle-19-sample-words.md: title "Cycle 19 progress sample, teacher-held" hides the whole page from readers
FAIL title courses/english-language-arts-grade-1/u04-2/cycle-20-sample-words.md: title "Cycle 20 progress sample, teacher-held" hides the whole page from readers
FAIL title courses/english-language-arts-grade-1/u04-3/cycle-21-sample-words.md: title "Cycle 21 progress sample, teacher-held" hides the whole page from readers
FAIL title courses/english-language-arts-grade-1/u04-4/cycle-22-sample-words.md: title "Cycle 22 progress sample, teacher-held" hides the whole page from readers
FAIL title courses/english-language-arts-grade-1/u04-5/cycle-23-sample-words.md: title "Cycle 23 progress sample, teacher-held" hides the whole page from readers
FAIL title courses/english-language-arts-grade-1/u04-6/held-cards-day147.md: title "Held cards, day 147, teacher-held" hides the whole page from readers
FAIL title courses/english-language-arts-grade-1/u04-7/cycle-24-sample-words.md: title "Cycle 24 progress sample, teacher-held" hides the whole page from readers
FAIL title courses/english-language-arts-grade-1/u04-8/cycle-25-sample-words.md: title "Cycle 25 progress sample, teacher-held" hides the whole page from readers
keyprep english-language-arts-grade-1: 28 fault(s)
== english-language-arts-grade-11
keyprep english-language-arts-grade-11: 0 fault(s)
== english-language-arts-grade-2
FAIL held courses/english-language-arts-grade-2/u04-1/cards-exits-119-122.md: prints the answer of s04-X119v2, s04-X121bv2; declare choices or move the answer
FAIL held courses/english-language-arts-grade-2/u04-8/cards-exits-147-149.md: prints the answer of s04-X147; declare choices or move the answer
keyprep english-language-arts-grade-2: 2 fault(s)
== english-language-arts-grade-3
FAIL held courses/english-language-arts-grade-3/u01-1/cards-exits-1-4.md: prints the answer of s01-X2; declare choices or move the answer
FAIL held courses/english-language-arts-grade-3/u02-2/item-sheets-day-46.md: prints the answer of s02-A14; declare choices or move the answer
FAIL held courses/english-language-arts-grade-3/u02-3/d051.md: prints the answer of s02-X76b; declare choices or move the answer
FAIL held courses/english-language-arts-grade-3/u02-3/item-sheets-day-51.md: prints the answer of s02-X76b; declare choices or move the answer
FAIL held courses/english-language-arts-grade-3/u02-7/d065.md: prints the answer of s02-A58; declare choices or move the answer
FAIL held courses/english-language-arts-grade-3/u02-7/item-sheet-day-65.md: prints the answer of s02-A58; declare choices or move the answer
FAIL held courses/english-language-arts-grade-3/u02-8/cards-exits-67-72.md: prints the answer of s02-X68d; declare choices or move the answer
FAIL exit courses/english-language-arts-grade-3/u02-5/d055.md: s02-P55-6 is under an exit heading but is not a check item
FAIL exit courses/english-language-arts-grade-3/u02-5/d055.md: s02-P55-9 is under an exit heading but is not a check item
FAIL exit courses/english-language-arts-grade-3/u02-7/d064.md: s02-P64-12 is under an exit heading but is not a check item
FAIL exit courses/english-language-arts-grade-3/u02-7/d066.md: s02-P66-6 is under an exit heading but is not a check item
FAIL exit courses/english-language-arts-grade-3/u02-8/d069.md: s02-P69-10 is under an exit heading but is not a check item
FAIL exit courses/english-language-arts-grade-3/u02-9/d080.md: c1-P80-11 is under an exit heading but is not a check item
FAIL held courses/english-language-arts-grade-3/u03-1/cards-exits-81-86.md: prints the answer of s03-X81v2, s03-X84v2; declare choices or move the answer
FAIL held courses/english-language-arts-grade-3/u03-7/review-audit-card.md: prints the answer of s03-A23; declare choices or move the answer
FAIL held courses/english-language-arts-grade-3/u03-8/cards-exits-108-113.md: prints the answer of s03-X110; declare choices or move the answer
FAIL held courses/english-language-arts-grade-3/u03-8/g112-sheet.md: prints the answer of s03-A43; declare choices or move the answer
FAIL held courses/english-language-arts-grade-3/u03-9/cards-exits-114-119.md: prints the answer of s03-X115; declare choices or move the answer
FAIL exit courses/english-language-arts-grade-3/u03-1/d082.md: s03-P82-1v2 is under an exit heading but is not a check item
FAIL exit courses/english-language-arts-grade-3/u03-1/d084.md: s03-P84-1v2 is under an exit heading but is not a check item
FAIL exit courses/english-language-arts-grade-3/u03-2/d089.md: s03-P89-1v2 is under an exit heading but is not a check item
FAIL exit courses/english-language-arts-grade-3/u03-4/d096.md: s03-P96-19v2 is under an exit heading but is not a check item
FAIL exit courses/english-language-arts-grade-3/u03-4/d097.md: s03-P97-1v2 is under an exit heading but is not a check item
FAIL held courses/english-language-arts-grade-3/u04-7/cards-exits-146-149.md: prints the answer of s04-X146, s04-X147; declare choices or move the answer
FAIL held courses/english-language-arts-grade-3/u04-8/cards-exits-150-152.md: prints the answer of s04-X152; declare choices or move the answer
FAIL held courses/english-language-arts-grade-3/u04-8/d152.md: prints the answer of s04-A33; declare choices or move the answer
FAIL exit courses/english-language-arts-grade-3/u04-5/d139.md: s04-P139-13 is under an exit heading but is not a check item
FAIL exit courses/english-language-arts-grade-3/u04-9/d159.md: c2-P159-16 is under an exit heading but is not a check item
keyprep english-language-arts-grade-3: 28 fault(s)
== english-language-arts-grade-4
keyprep english-language-arts-grade-4: 0 fault(s)
== english-language-arts-grade-5
FAIL title courses/english-language-arts-grade-5/u01-1/fall-screen-roster.md: title "Private fall reading screen" hides the whole page from readers
FAIL title courses/english-language-arts-grade-5/u01-1/fall-word-card.md: title "Private word card" hides the whole page from readers
FAIL title courses/english-language-arts-grade-5/u01-2/discussion-roster.md: title "Observed discussion and private turns" hides the whole page from readers
FAIL title courses/english-language-arts-grade-5/u01-3/word-card-day15.md: title "Private word" hides the whole page from readers
FAIL title courses/english-language-arts-grade-5/u01-3/word-sentence-day15.md: title "Private reading line" hides the whole page from readers
FAIL title courses/english-language-arts-grade-5/u01-6/word-reading-log.md: title "Private word-reading log" hides the whole page from readers
FAIL title courses/english-language-arts-grade-5/u01-7/exit-reading-log.md: title "Private reading turns" hides the whole page from readers
FAIL title courses/english-language-arts-grade-5/u01-8/private-reading-record.md: title "Private reading record" hides the whole page from readers
FAIL title courses/english-language-arts-grade-5/u02-1/sentence-card-45.md: title "Private sentence card 45" hides the whole page from readers
FAIL title courses/english-language-arts-grade-5/u02-1/word-card-45.md: title "Private word card 45" hides the whole page from readers
FAIL title courses/english-language-arts-grade-5/u02-3/discussion-record.md: title "Private discussion record" hides the whole page from readers
FAIL title courses/english-language-arts-grade-5/u02-5/sentence-card-60.md: title "Private sentence card 60" hides the whole page from readers
FAIL title courses/english-language-arts-grade-5/u02-5/word-card-60.md: title "Private word card 60" hides the whole page from readers
FAIL title courses/english-language-arts-grade-5/u02-6/recording-leaves-66.md: title "Day 66 private reading leaves" hides the whole page from readers
FAIL title courses/english-language-arts-grade-5/u02-6/station-log.md: title "Unit 2 private reading station log" hides the whole page from readers
FAIL title courses/english-language-arts-grade-5/u02-8/sentence-card-75.md: title "Day 75 private sentence card" hides the whole page from readers
FAIL title courses/english-language-arts-grade-5/u02-8/word-card-75.md: title "Day 75 private word card" hides the whole page from readers
FAIL title courses/english-language-arts-grade-5/u03-8/word-prompts.md: title "Day 120 private reading prompts" hides the whole page from readers
FAIL held courses/english-language-arts-grade-5/u04-2/punctuation-card.md: prints the answer of s04-A135D; declare choices or move the answer
FAIL title courses/english-language-arts-grade-5/u04-1/device-turn-log.md: title "Private source access log" hides the whole page from readers
FAIL title courses/english-language-arts-grade-5/u04-2/recording-roster.md: title "Private recording roster" hides the whole page from readers
FAIL teacher courses/english-language-arts-grade-5/u04-4/b1-performance.md: opens "Teacher only" but has no audience: teacher line
FAIL teacher courses/english-language-arts-grade-5/u04-4/b2-performance.md: opens "Teacher only" but has no audience: teacher line
FAIL title courses/english-language-arts-grade-5/u04-5/release-and-turn-log.md: title "Release and private turn log" hides the whole page from readers
FAIL title courses/english-language-arts-grade-5/u04-7/pending-turn-log.md: title "Private pending-turn log" hides the whole page from readers
FAIL title courses/english-language-arts-grade-5/u04-7/recording-roster.md: title "Private recording roster" hides the whole page from readers
keyprep english-language-arts-grade-5: 26 fault(s)
== english-language-arts-grade-6
keyprep english-language-arts-grade-6: 0 fault(s)
== english-language-arts-kindergarten
FAIL teacher courses/english-language-arts-kindergarten/u02-10/cards-check-77-78.md: opens "Teacher only" but has no audience: teacher line
FAIL refused courses/english-language-arts-kindergarten/u03-4/feedback-slips.md: d097.md prints it for children, but readers are refused it (its name says it is a key or a teacher page)
FAIL refused courses/english-language-arts-kindergarten/u03-4/feedback-slips.md: d098.md prints it for children, but readers are refused it (its name says it is a key or a teacher page)
FAIL refused courses/english-language-arts-kindergarten/u03-4/feedback-slips.md: d099.md prints it for children, but readers are refused it (its name says it is a key or a teacher page)
FAIL teacher courses/english-language-arts-kindergarten/u04-8/cards-check-158-159.md: opens "Teacher only" but has no audience: teacher line
keyprep english-language-arts-kindergarten: 5 fault(s)
== math-4
keyprep math-4: 0 fault(s)
== math-grade-1
FAIL title courses/math-grade-1/u03-3/m1-private-cards.md: title "M1 private fact cards" hides the whole page from readers
FAIL title courses/math-grade-1/u03-6/m3-private-cards.md: title "M3 private fact cards" hides the whole page from readers
FAIL title courses/math-grade-1/u04-5/packet-mental.md: title "Place-value record: private tags" hides the whole page from readers
FAIL title courses/math-grade-1/u07-4/r4-reading-cards.md: title "R4 private reading cards" hides the whole page from readers
FAIL title courses/math-grade-1/u08-3/riddle-cards.md: title "Private numeral cards" hides the whole page from readers
keyprep math-grade-1: 5 fault(s)
== math-grade-2
FAIL title courses/math-grade-2/u05-3/oral-cue-cards.md: title "Private counting cues" hides the whole page from readers
FAIL title courses/math-grade-2/u06-3/clock-roster.md: title "Private clock roster" hides the whole page from readers
FAIL title courses/math-grade-2/u07-1/return-cards.md: title "Private return cards" hides the whole page from readers
FAIL title courses/math-grade-2/u07-2/return-cards.md: title "Private return cards" hides the whole page from readers
FAIL title courses/math-grade-2/u07-3/return-cards.md: title "Private return cards" hides the whole page from readers
FAIL title courses/math-grade-2/u07-4/return-cards.md: title "Private return cards" hides the whole page from readers
FAIL title courses/math-grade-2/u08-3/marking-slip.md: title "Private follow-up" hides the whole page from readers
FAIL title courses/math-grade-2/u09-1/retry-cards.md: title "Private retries" hides the whole page from readers
FAIL title courses/math-grade-2/u09-2/retry-cards.md: title "Private retries" hides the whole page from readers
FAIL title courses/math-grade-2/u09-3/retry-cards.md: title "Private retries" hides the whole page from readers
keyprep math-grade-2: 10 fault(s)
== math-kindergarten
FAIL teacher courses/math-kindergarten/u02-5/counting-conference.md: opens "Teacher only" but has no audience: teacher line
FAIL teacher courses/math-kindergarten/u04-1/practice-records.md: opens "Teacher only" but has no audience: teacher line
FAIL teacher courses/math-kindergarten/u04-2/practice-records.md: opens "Teacher only" but has no audience: teacher line
FAIL teacher courses/math-kindergarten/u04-3/practice-records.md: opens "Teacher only" but has no audience: teacher line
FAIL teacher courses/math-kindergarten/u04-4/practice-records.md: opens "Teacher only" but has no audience: teacher line
FAIL title courses/math-kindergarten/u04-5/cards-84-86.md: title "Teacher-held original picture masters" hides the whole page from readers
FAIL title courses/math-kindergarten/u04-5/exit-86.md: title "Teacher master, assigned half slips" hides the whole page from readers
FAIL teacher courses/math-kindergarten/u04-5/practice-records.md: opens "Teacher only" but has no audience: teacher line
FAIL title courses/math-kindergarten/u04-5/record-84-86.md: title "Private mid-year component record" hides the whole page from readers
FAIL teacher courses/math-kindergarten/u04-5/transfer-83.md: opens "Teacher only" but has no audience: teacher line
FAIL title courses/math-kindergarten/u04-5/transfer-83.md: title "Day 83 teacher transfer-card master" hides the whole page from readers
FAIL title courses/math-kindergarten/u08-3/fact-record.md: title "Private fact record" hides the whole page from readers
keyprep math-kindergarten: 12 fault(s)
== science-grade-1
keyprep science-grade-1: 0 fault(s)
== science-grade-2
FAIL held courses/science-grade-2/u06-1/cards-exits-60-65.md: prints the answer of s06-X62a; declare choices or move the answer
FAIL held courses/science-grade-2/u07-1/cards-exits-66-69.md: prints the answer of s07-X66; declare choices or move the answer
keyprep science-grade-2: 2 fault(s)
== science-grade-3
FAIL title courses/science-grade-3/u01-3/checklist-16.md: title "Look-for checklist (days 14 and 15, back on day 16)" hides the whole page from readers
FAIL exit courses/science-grade-3/u01-3/d013.md: s01-P13-5 is under an exit heading but is not a check item
FAIL exit courses/science-grade-3/u02-3/d036.md: c1-P36-3 is under an exit heading but is not a check item
FAIL exit courses/science-grade-3/u02-3/d036.md: c1-P36-4 is under an exit heading but is not a check item
FAIL exit courses/science-grade-3/u02-3/d036.md: c1-P36-1 is under an exit heading but is not a check item
FAIL exit courses/science-grade-3/u02-3/d036.md: c1-P36-2 is under an exit heading but is not a check item
FAIL exit courses/science-grade-3/u04-4/d081.md: c2-P81-2 is under an exit heading but is not a check item
FAIL exit courses/science-grade-3/u04-4/d081.md: c2-P81-3 is under an exit heading but is not a check item
FAIL exit courses/science-grade-3/u04-4/d081.md: c2-P81-1 is under an exit heading but is not a check item
FAIL exit courses/science-grade-3/u06-3/d110.md: s06-P110-5 is under an exit heading but is not a check item
FAIL exit courses/science-grade-3/u06-4/d120.md: c3-P120-4 is under an exit heading but is not a check item
FAIL exit courses/science-grade-3/u06-4/d120.md: c3-P120-2 is under an exit heading but is not a check item
keyprep science-grade-3: 12 fault(s)
== science-grade-4
FAIL exit courses/science-grade-4/u02-1/d018.md: s02-P18-sun is under an exit heading but is not a check item
FAIL teacher courses/science-grade-4/u03-1/readiness.md: opens "Teacher only" but has no audience: teacher line
FAIL teacher courses/science-grade-4/u04-1/readiness.md: opens "Teacher only" but has no audience: teacher line
FAIL teacher courses/science-grade-4/u04-1/record.md: opens "Teacher only" but has no audience: teacher line
FAIL teacher courses/science-grade-4/u04-2/record.md: opens "Teacher only" but has no audience: teacher line
FAIL teacher courses/science-grade-4/u04-3/record.md: opens "Teacher only" but has no audience: teacher line
FAIL teacher courses/science-grade-4/u04-4/record.md: opens "Teacher only" but has no audience: teacher line
FAIL teacher courses/science-grade-4/u06-1/record.md: opens "Teacher only" but has no audience: teacher line
FAIL teacher courses/science-grade-4/u06-2/record.md: opens "Teacher only" but has no audience: teacher line
FAIL teacher courses/science-grade-4/u06-3/record.md: opens "Teacher only" but has no audience: teacher line
FAIL teacher courses/science-grade-4/u06-4/record.md: opens "Teacher only" but has no audience: teacher line
FAIL teacher courses/science-grade-4/u06-5/assessment-record.md: opens "Teacher only" but has no audience: teacher line
FAIL teacher courses/science-grade-4/u06-5/record.md: opens "Teacher only" but has no audience: teacher line
keyprep science-grade-4: 13 fault(s)
== science-grade-5
FAIL teacher courses/science-grade-5/u02-6/check1-record.md: opens "Teacher only" but has no audience: teacher line
FAIL title courses/science-grade-5/u02-6/check1-record.md: title "Private course-check record" hides the whole page from readers
FAIL refused courses/science-grade-5/u03-1/exits-45-47.md: d045.md prints it for children, but readers are refused it (it is a teacher or family page)
FAIL refused courses/science-grade-5/u03-1/record.md: d045.md prints it for children, but readers are refused it (it is a teacher or family page)
FAIL refused courses/science-grade-5/u03-1/exits-45-47.md: d046.md prints it for children, but readers are refused it (it is a teacher or family page)
FAIL refused courses/science-grade-5/u03-1/record.md: d046.md prints it for children, but readers are refused it (it is a teacher or family page)
FAIL refused courses/science-grade-5/u03-1/exits-45-47.md: d047.md prints it for children, but readers are refused it (it is a teacher or family page)
FAIL refused courses/science-grade-5/u03-1/record.md: d047.md prints it for children, but readers are refused it (it is a teacher or family page)
FAIL refused courses/science-grade-5/u03-2/exits-48-51.md: d048.md prints it for children, but readers are refused it (it is a teacher or family page)
FAIL refused courses/science-grade-5/u03-2/exits-48-51.md: d049.md prints it for children, but readers are refused it (it is a teacher or family page)
FAIL refused courses/science-grade-5/u03-2/exits-48-51.md: d050.md prints it for children, but readers are refused it (it is a teacher or family page)
FAIL refused courses/science-grade-5/u03-2/exits-48-51.md: d051.md prints it for children, but readers are refused it (it is a teacher or family page)
FAIL refused courses/science-grade-5/u03-3/exits-52-55.md: d052.md prints it for children, but readers are refused it (it is a teacher or family page)
FAIL refused courses/science-grade-5/u03-4/exits-56-58.md: d056.md prints it for children, but readers are refused it (it is a teacher or family page)
FAIL refused courses/science-grade-5/u03-4/exits-56-58.md: d058.md prints it for children, but readers are refused it (it is a teacher or family page)
FAIL refused courses/science-grade-5/u05-1/readiness.md: d086.md prints it for children, but readers are refused it (it is a teacher or family page)
FAIL refused courses/science-grade-5/u06-1/record.md: d100.md prints it for children, but readers are refused it (it is a teacher or family page)
FAIL refused courses/science-grade-5/u06-1/record.md: d101.md prints it for children, but readers are refused it (it is a teacher or family page)
FAIL refused courses/science-grade-5/u06-1/record.md: d102.md prints it for children, but readers are refused it (it is a teacher or family page)
FAIL exit courses/science-grade-5/u06-4/d110.md: s06-P110-retests is under an exit heading but is not a check item
keyprep science-grade-5: 20 fault(s)
== science-grade-7
keyprep science-grade-7: 0 fault(s)
== science-kindergarten
FAIL title courses/science-kindergarten/u01-2/cards-day9-fresh.md: title "Fresh case cards (day 9, not scored)" hides the whole page from readers
FAIL title courses/science-kindergarten/u02-2/cards-exit-19.md: title "Exit cards, day 19 (response, not scored)" hides the whole page from readers
keyprep science-kindergarten: 2 fault(s)
== social-studies-grade-1
keyprep social-studies-grade-1: 0 fault(s)
== social-studies-grade-2
FAIL exit courses/social-studies-grade-2/u07-1/d082.md: s07-P82-2 is under an exit heading but is not a check item
keyprep social-studies-grade-2: 1 fault(s)
== social-studies-grade-3
FAIL title courses/social-studies-grade-3/u01-4/cards-gull-cove.md: title "Gull Cove card (day 14, teacher model)" hides the whole page from readers
FAIL title courses/social-studies-grade-3/u01-5/cards-dry-hollow.md: title "Dry Hollow Card (day 17, teacher's model)" hides the whole page from readers
FAIL title courses/social-studies-grade-3/u03-2/cards-day54-walker.md: title "Maggie L. Walker, before, action, after (teacher reads aloud, about four minutes)" hides the whole page from readers
FAIL title courses/social-studies-grade-3/u03-3/cards-day59.md: title "Day 59 cards (teacher reads aloud)" hides the whole page from readers
FAIL title courses/social-studies-grade-3/u04-1/cards-day72-question-board.md: title "The question board, for the teacher" hides the whole page from readers
FAIL teacher courses/social-studies-grade-3/u05-8/written-moves-day121.md: opens "Teacher only" but has no audience: teacher line
FAIL teacher courses/social-studies-grade-3/u06-4/written-moves-day136.md: opens "Teacher only" but has no audience: teacher line
keyprep social-studies-grade-3: 7 fault(s)
== social-studies-grade-4
FAIL teacher courses/social-studies-grade-4/u02-3/speaking-roster.md: opens "Teacher only" but has no audience: teacher line
FAIL title courses/social-studies-grade-4/u02-3/speaking-roster.md: title "Teacher finding roster" hides the whole page from readers
FAIL teacher courses/social-studies-grade-4/u04-1/source-decisions.md: opens "Teacher only" but has no audience: teacher line
FAIL refused courses/social-studies-grade-4/u05-6/end-check.md: d102.md prints it for children, but readers are refused it (it is a teacher or family page)
FAIL refused courses/social-studies-grade-4/u06-4/key-teacher.md: d119.md prints it for children, but readers are refused it (its name says it is a key or a teacher page)
FAIL refused courses/social-studies-grade-4/u06-4/key-teacher.md: d120.md prints it for children, but readers are refused it (its name says it is a key or a teacher page)
FAIL refused courses/social-studies-grade-4/u06-4/mid-source-book.md: d120.md prints it for children, but readers are refused it (it is a teacher or family page)
keyprep social-studies-grade-4: 7 fault(s)
== social-studies-grade-5
keyprep social-studies-grade-5: 0 fault(s)
== social-studies-kindergarten
FAIL refused courses/social-studies-kindergarten/u03-3/cards-graph-and-keys.md: d025.md prints it for children, but readers are refused it (its name says it is a key or a teacher page)
FAIL held courses/social-studies-kindergarten/u06-3/cards-day61-fresh-tries.md: prints the answer of s06-X61b; declare choices or move the answer
keyprep social-studies-kindergarten: 2 fault(s)
== us-history-i
FAIL exit courses/us-history-i/u05-2/d081.md: s05-P81-1 is under an exit heading but is not a check item
keyprep us-history-i: 1 fault(s)
== world-history-i
keyprep world-history-i: 0 fault(s)
```
