STATUS: PASS
RIPPLE: none
Nodes read: section:english-language-arts-grade-6:6.4, day:english-language-arts-grade-6:153, day:english-language-arts-grade-6:154, day:english-language-arts-grade-6:155, day:english-language-arts-grade-6:156, day:english-language-arts-grade-6:157, day:english-language-arts-grade-6:158, day:english-language-arts-grade-6:159, day:english-language-arts-grade-6:160

Commit 032efa3fc1. I found no hard fault. The section plan matches its opener and its days, all eight days add up to 50 minutes, and both halves join: every marked paper has a stated moment when it goes back, and nothing is promised after day 160 except the record and envelope for the grade 7 teacher. The lines changed since fad8ef4e1b are true and agree with one another. What is left is SOFT. The two worth doing first are the opener, which says little about the check days, and the form B explanation sheet, which prints its second leaf in the wrong place.

## Findings

Four points, 13 replacements, in u6-6.4-r3-fixes.jsonl. ⏎ marks a line break. None applied. If point 3 goes in, change c3-guide and handbacks.csv together.

| # | Where | Level | What is wrong | Exact old words | Exact new words |
|---|---|---|---|---|---|
| 1 | opener.md:44 | SOFT | The opener covers only its first four days. The two check days, their evenings, printing form B, and an absence longer than days 153 to 156 are missing. A letter may leave on day 160, and the paper table says it stays. | Times are estimates. On day 153 the first sheets matter | Times are estimates. Days 157 and 158 are a course check, and days 159 and 160 answer it. Those evenings take 15, 20, 19 and 10 minutes, and each day page has its own plan. Print two sets of the check's form B before day 157, and keep them sealed. On day 153 the first sheets matter |
| 1 | opener.md:66 | SOFT | same point | The course check starts a day later for that student. | The course check starts a day later for that student. After a longer absence, form B is sat on the first day back, up to day 159, and goes back on day 160. |
| 1 | opener.md:55 | SOFT | same point | \| Letter to next year \| It stays with the student. \| | \| Letter to next year \| It stays with the student, who may send it on day 160. \| |
| 2 | c3b-explanation.md:32 | SOFT | As printed, the second Name line and four writing lines fall at the foot of leaf 1, under "Nobody marks this part." Leaf 2 has no name. The away card asks for a name on both leaves. Form A prints correctly. | &nbsp; \|⏎⏎⏎Name | &nbsp; \|⏎⏎<div style="break-before: page"></div>⏎⏎Name |
| 3 | c3-guide.md:24 | SOFT | The copying rule gives no size for "long", so two teachers could score it differently. The cue cites error M, which is a clean copy passed off as a revision. V (evidence or its source is missing) is nearer. The model definition of a pulse is almost the explainer's own sentence. The list of true facts leaves out the 30 minutes of readings. | A long sentence copied without quotation marks is not a fact for score b. | A long sentence, about ten words or more, copied without quotation marks is not a fact for score b. |
| 3 | c3-guide.md:46 | SOFT | same point | sends out a pulse, which is a very short flash of laser light | sends up a pulse, which is a quick burst of laser light |
| 3 | c3-guide.md:35 | SOFT | same point | long sentences are copied (error M) | long sentences are copied (error V) |
| 3 | handbacks.csv note | SOFT | same point | Own words? (M), Facts? or Source? (V) | Own words?, Facts? or Source? (V) |
| 3 | c3-guide.md:26 | SOFT | same point | Rain and fog make it hard to read. All five | Rain and fog make it hard to read. It joins 30 minutes of readings. All five |
| 4 | d158.md:95 | SOFT | Small gaps where the halves join. A student who sat a unit 6 form B on day 156 also missed the ticket and the folder, but only "away" is named. "Every paper you hold goes back today" is not true of the unit 6 sheets, which stay in the teacher folder. The day 158 evening leaves out the two minutes for a unit 6 form B. Tickets kept back on day 159 are not mentioned on day 160. | A first card from today adds two minutes tonight. | A first card from today adds two minutes tonight, and so does a unit 6 form B. |
| 4 | d159.md:35 | SOFT | same point | *A student who was away on day 156* writes that ticket now | *A student who was away on day 156, or sat form B then,* writes that ticket now |
| 4 | d160.md:25 | SOFT | same point | so every paper you hold goes back today. On each desk put the day 159 ticket, | so all the marked work that students are waiting for goes back today. The unit 6 sheets stay in the teacher folder. On each desk put the day 159 ticket (read any you kept back in the Warm-up), |
| 4 | d160.md:76 | SOFT | same point | A student who was away on day 156 sorts the writing folder now. | A student who was away on day 156, or sat form B then, sorts the writing folder now. |

**Counts:** FIRM 0, SOFT 4.

Notes with no fix written:
- Day 159, minute 29, one room: reading a unit 6 script takes three minutes from the mend, when the teacher also scores two explanations. Those 2½ minutes may move to the evening. With two of each late card as well, that evening passes 25.
- Day 158: three late papers on one evening would make 26 minutes. One or two fit.
- c3-record prints its last row alone on a second page.
- "A copy, made now" in the last minute of the day 160 note is tight.

## Papers and evenings

| Evening | Minutes | With late papers |
|---|---:|---|
| 153 | 20 | 25 at most |
| 154 | 15 | 24½ with three arguments moved and a form B |
| 155 | 15 | 24½, the same way |
| 156 | 10 | 12 |
| 157 | 14⅔ | 16⅔ |
| 158 | 20 | 24 with a first card and a unit 6 form B |
| 159 | 18¾ | 22 with one of each card; 22¾ with two of each and ten tickets kept back |
| 160 | 10 | record only |

| Paper | Goes back |
|---|---|
| Unit 6 sheets 1 to 3 | 154; a late form B sat on 154 or 155 goes back on 155 or 156 |
| Unit 6 sheet 4 | 156 |
| Day 156 ticket, check leaves | 159 |
| Unit 6 form B sat on 156 or 157 | 159 |
| Unit 6 form B sat on 158 or 159 | 160 |
| Day 159 ticket, explanations, both cards of check form B | 160 |

I found no late sitter who meets the answers to the other test.

## Scored questions

"Taught" is taken from the opener's table and s06.md, not traced again through the earlier day files.

| Question | Taught | Where I looked for its answer given away | Found |
|---|---|---|---|
| 153, sheet 1 | 138, 139, 143 | day page speech, form A and B leaves, opener | no |
| 153, sheet 2 | 140 to 142 | the same, map and table | no |
| 153, sheet 3 | 141, 142, 144 | the same, script | the script gives the old sheets, not the count |
| 153, sheet 4 | 138, 144, 146 | the same | no |
| 154, 155 and 156 tickets | the same day | student pages, slips, teacher speech | no; new cases |
| 157, questions 1 to 7, both forms | units 4 and 5 | first and second leaf, texts, day 157 speech, away card, days 158 and 159 | no |
| 158 explanation, both forms | unit 3 and day 142 | sources, bullets on the sheet, day 158 speech, day 159 board and One tool | no; the bullets name the jobs, and the content is the student's |
| 159 ticket, 1 and 2 | 159 | slips, One tool, student page | no; new cases |
| 160 ticket, 1 and 2 | 160 | not marked | does not apply |

## The changed lines
- "Own words?" is in the guide, the day 160 table and the hand-back row, and says the same thing in each. It fits the rule that a long copied sentence is not a fact for score b. A short quotation still counts, as items.csv says.
- "On a windy day, less ice is enough" is true. The National Weather Service page says a quarter inch can bring down branches and power lines, and less if it is windy.
- The "142" label is the same on the away card and the record.

## Checked
- Every page and sheet in the folder, the section plan, the diff since fad8ef4e1b, and the rows for days 153 to 160 in days, items, wrongs, handbacks, materials and hard-to-see.
- The count arithmetic in both unit 6 forms, and both course check keys.
- As printed: the a-, b- and c3 sheets, tickets and slips, and the form B check sheets. The student pages of days 157 to 160 were seen as printed at low resolution.
- The fixes: dry run only.

## Not checked
- The student pages of days 153 to 156 as printed; I read them as text.
- frame.md and DEFAULTS.md whole, and voice.txt.
- "Taught" days against the earlier day files, as said above.
- No gate was run. After my own view was settled I opened three earlier reports on this section (u6-6.4, u6-6.4-delta2 and u6-C3-r2d). They changed no finding.

<!-- read-hashes {"section:english-language-arts-grade-6:6.4": {"courses/english-language-arts-grade-6/u06-4/a-sheet-2.md": "6317c6b2e6ab2d1c", "courses/english-language-arts-grade-6/u06-4/a-sheet-3.md": "638efdf50d5c8bff", "courses/english-language-arts-grade-6/u06-4/a-sheet-4.md": "08b94726ced3160e", "courses/english-language-arts-grade-6/u06-4/a-texts.md": "42c629d905c790b9", "courses/english-language-arts-grade-6/u06-4/away-card.md": "fec0cf7e33c96e99", "courses/english-language-arts-grade-6/u06-4/b-script.md": "907d0c564b2a784b", "courses/english-language-arts-grade-6/u06-4/b-sheet-1.md": "180ba477a6d13d1a", "courses/english-language-arts-grade-6/u06-4/b-sheet-2.md": "3c0a79c180636311", "courses/english-language-arts-grade-6/u06-4/b-sheet-3.md": "247b20b0d8272f61", "courses/english-language-arts-grade-6/u06-4/b-sheet-4.md": "fb06bdea5e54703d", "courses/english-language-arts-grade-6/u06-4/b-texts.md": "92f410edf3216101", "courses/english-language-arts-grade-6/u06-4/c3-away.md": "891c32d0d33d5dc3", "courses/english-language-arts-grade-6/u06-4/c3-exit-159.md": "43bd09d8798c5724", "courses/english-language-arts-grade-6/u06-4/c3-exit-160.md": "8bd03a0ed305dcd0", "courses/english-language-arts-grade-6/u06-4/c3-guide.md": "0292a39cfe94085b", "courses/english-language-arts-grade-6/u06-4/c3-key-a.md": "9a94227bd4d5751d", "courses/english-language-arts-grade-6/u06-4/c3-key-b.md": "7310a4da25486f3b", "courses/english-language-arts-grade-6/u06-4/c3-record.md": "c5a4adc76a7818a4", "courses/english-language-arts-grade-6/u06-4/c3-slips.md": "3d1e46109ee7d4b6", "courses/english-language-arts-grade-6/u06-4/c3a-sources.md": "f5feeac2b07af553", "courses/english-language-arts-grade-6/u06-4/c3a-texts.md": "d93bf4c07857a9f6", "courses/english-language-arts-grade-6/u06-4/c3b-explanation.md": "64e25e822ebd4775", "courses/english-language-arts-grade-6/u06-4/c3b-leaf-1.md": "757ecee521f7d935", "courses/english-language-arts-grade-6/u06-4/c3b-leaf-2.md": "bc7164bc414d4cbb", "courses/english-language-arts-grade-6/u06-4/c3b-sources.md": "4dc0aceae435b967", "courses/english-language-arts-grade-6/u06-4/c3b-texts.md": "9b22e37146813e4d", "courses/english-language-arts-grade-6/u06-4/end-record.md": "013c25724d6bee5b", "courses/english-language-arts-grade-6/u06-4/exit-154.md": "3f83359bf0f26e41", "courses/english-language-arts-grade-6/u06-4/exit-155.md": "c856fb4afaee87e2", "courses/english-language-arts-grade-6/u06-4/exit-156.md": "10aa41e37f5f4db7", "courses/english-language-arts-grade-6/u06-4/opener.md": "3b35e9b0528815f7", "courses/english-language-arts-grade-6/u06-4/repair-slips.md": "c3220dc69b5dcd8b", "courses/english-language-arts-grade-6/u06-4/test-guide-a.md": "d70f98367a318980", "courses/english-language-arts-grade-6/u06-4/test-guide-b.md": "c9f0810d7ddbebb1", "docs/courses/english-language-arts-grade-6/u06-4.md": "629cce84c05eaf49"}, "day:english-language-arts-grade-6:153": {"courses/english-language-arts-grade-6/u06-4/d153.md": "f217e16612b68468"}, "day:english-language-arts-grade-6:154": {"courses/english-language-arts-grade-6/u06-4/d154.md": "c9da92180d2b6fa1"}, "day:english-language-arts-grade-6:155": {"courses/english-language-arts-grade-6/u06-4/d155.md": "67b0b37c8bc112de"}, "day:english-language-arts-grade-6:156": {"courses/english-language-arts-grade-6/u06-4/d156.md": "94fd83086e94d70a"}, "day:english-language-arts-grade-6:157": {"courses/english-language-arts-grade-6/u06-4/d157.md": "ed494af507eff57e"}, "day:english-language-arts-grade-6:158": {"courses/english-language-arts-grade-6/u06-4/d158.md": "c9339149b9b7e826"}, "day:english-language-arts-grade-6:159": {"courses/english-language-arts-grade-6/u06-4/d159.md": "b1b9678679de7a81"}, "day:english-language-arts-grade-6:160": {"courses/english-language-arts-grade-6/u06-4/d160.md": "1e636350c4925cb0"}} -->
