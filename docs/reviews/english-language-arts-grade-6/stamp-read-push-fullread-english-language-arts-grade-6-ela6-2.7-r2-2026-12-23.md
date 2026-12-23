STATUS: PASS
RIPPLE: none if the SOFT fixes are left out. Fix 1 changes the key of s02-R9, so taking it means a fresh blind key read of that item. Fixes 1 to 4 also touch pages or the plan.
Nodes read: day:english-language-arts-grade-6:54, day:english-language-arts-grade-6:55, day:english-language-arts-grade-6:56, day:english-language-arts-grade-6:57, day:english-language-arts-grade-6:58, section:english-language-arts-grade-6:2.7

No FIRM fault is left. I read the plan, opener, five days, exits, both forms, guides, records, slips, away card and rows whole, before the first report. The six FIRM fixes and six SOFT ones from that report are all in, on the pages and in the rows, and I found no harm from them.

| Where | Severity | What is wrong | Fix |
|---|---|---|---|
| test-guide-a-1, b-1, New word; s02-R9 | SOFT | The Greek root of *graph* means draw as well as write, and both sentences describe a line on paper. A child may write "draw," and the guide does not say whether to accept it. It also does not name the likeliest near miss, "a chart." The general "accept another answer" line lets a teacher give the point now, so no score is forced wrong. | 1 |
| d057, Third leaf | SOFT | Dictionaries are open for the two words above, and nothing closes them for the new word, which should be worked out from its part. | 2 |
| d056, A guide to your argument | SOFT | The class does row 4 in minutes 4 to 9. The page has the teacher start row 4 with the cue group at minute 9. The plan has the teacher there during the evidence rows. Ticks still fit: 4 minutes before and 6 after make the 10 needed. | 3 |
| u02-7.md, part 1 | SOFT | The list of day 57 standards leaves out L.6.4b, which part 3 of the same plan now tests. | 4 |

Counts: 0 FIRM, 4 SOFT.

## Exact fixes
Each Old occurs once in its file. The whole s02-R9 cell is in g6-2.7-r2-fixes.jsonl. None of the New text was built, so check that the guides still print on two sides.

**1.** `courses/english-language-arts-grade-6/u02-7/test-guide-a-1.md`
- Old: `Accept *anemo*, wind, as the part.`
- New: `Accept *anemo*, wind, as the part. Accept “draw” for *graph* too. “A chart” alone is not what the part means.`

**1.** `courses/english-language-arts-grade-6/u02-7/test-guide-b-1.md`
- Old: `Accept *pluvio*, rain, as the part.`
- New: `Accept *pluvio*, rain, as the part. Accept “draw” for *graph* too. “A chart” alone is not what the part means.`

**2.** `courses/english-language-arts-grade-6/u02-7/d057.md`
- Old: `Students guess both words, turn over the slip or open a dictionary, and answer for both.`
- New: `Students guess both words, turn over the slip or open a dictionary, and answer for both. They work out the new word at the foot with dictionaries closed.`

**3.** `courses/english-language-arts-grade-6/u02-7/d056.md`
- Old: `For the first nine minutes go from desk to desk`
- New: `For the first four minutes go from desk to desk`

**3.** `courses/english-language-arts-grade-6/u02-7/d056.md`
- Old: `From minute 9 sit for five minutes`
- New: `From minute 4 sit for five minutes`

**4.** `docs/courses/english-language-arts-grade-6/u02-7.md`
- Old: `On 57 RI.6.8 “Trace and evaluate” a written argument`
- New: `On 57 L.6.4b “Use” a Greek or Latin word part as a clue to a new word, RI.6.8 “Trace and evaluate” a written argument`

## The third leaf and L.6.4b
- **Taught?** Yes. Day 35 retrieves *graph*, write or record, on the student page (s02-Q35a). The part is review from grade 5; *phon* was the new one that day. A test on a known part in a new word is what the standard asks.
- **Roots true?** From my own knowledge, not looked up: *anemo-*, wind, and *graph*, write, are Greek; *pluvio-*, rain, is from Latin. Both are real instrument names.
- **A and B alike?** Yes: same task, same known part, same kind of sentence. *Anemo* may be a little more familiar, from *anemometer*. It is a small difference.
- **Asks for all it scores?** Yes. Three boxes match three look-fors.
- **Given away?** The sentence helps with the word's meaning, as context should. It does not give the part or what the part means. Neither word stands anywhere else in the course files or plans.
- **My view:** R9 is honest evidence, and better than the old R8, which pointed to an exit a child could pass with no word part. Keep R9.
- **Time.** By my estimate a careful 11-year-old writes about 55 words here: guesses half a minute, meanings and clues 2 to 2½, two sentences 2, the new word a little over 1, plus reading. That is 6 to 6½ of 7 minutes. A slow writer needs the star. No child has tried it.
- **Fit.** The latest built PDFs of both leaves are one page each, from the same text as the course files. `hold/l3-0.png` and `l3-1.png` show an older version that spilled; ignore them.

## Minutes, numbers and marking sums
They agree in the day page, plan, unit plan, days row, item rows, opener, away card, records and guides.
- Day 57: 3 + 5 + 9 + 5 + 7 + 11 + 10 = 50. The away card runs 0, 3, 8, 17, 22, 29, 40, 50, and its minute 40 falls in day 58 reading time.
- In class: 13 x 40 s + 30 x 20 s = 19 of 23 minutes. That night: 17 x 40 s + 30 x 15 s = 19. Later: 12 answers a paper, 30 x 3 minutes = 90, about 23 on each of four evenings. Portfolios: 30 x 3½ = 105, 15 on each of seven evenings.
- Questions 1 to 17 match the guides and the record. The new word has no number, and the record gives it its own "New" column. No R8 is left on a page or in the plans. Only its old line in item-reads.csv remains.
- Texts: 254 words in each form; statements 86 and 87; all six match the texts on file. The other days each add to 50.

The home list gives 6 minutes for the first reading and class gives 5. That is not a clash: home has no separate set-up.

## For the lead
- s02.md, above the exit table, says E58 has a "four-minute closure." The day, the plan and the unit's own day table say 5.
- From the first report, still open: test marking on days 61 to 64 comes on top of those days' own marking. Whoever writes days 61 to 72 must keep it light and carry the hand-backs.

Checked: `lesson_course.py` 54 to 58, 0 failures; the allowed diff; the side count of the saved PDFs. Not checked: gate, kit21, _scratch/keyread, today's report numbered -12.

<!-- read-hashes {"day:english-language-arts-grade-6:54": {"courses/english-language-arts-grade-6/u02-7/d054.md": "69718ff6a6eae108"}, "day:english-language-arts-grade-6:55": {"courses/english-language-arts-grade-6/u02-7/d055.md": "72dc5243a8cb827c"}, "day:english-language-arts-grade-6:56": {"courses/english-language-arts-grade-6/u02-7/d056.md": "227b978d9a662116"}, "day:english-language-arts-grade-6:57": {"courses/english-language-arts-grade-6/u02-7/d057.md": "836e6b07bcefd171"}, "day:english-language-arts-grade-6:58": {"courses/english-language-arts-grade-6/u02-7/d058.md": "a965370498c14744"}} -->
