STATUS: PASS
RIPPLE: yes, small, only if the fixes go in. Fix 1 adds a cue, so c3-guide, d160 and the handbacks.csv note change together. Fix 2 changes g6-c3-facts-b and c3b-sources together (word count stays 96). No code, stem, minute or box changes.
Nodes read: day:english-language-arts-grade-6:157, day:english-language-arts-grade-6:158, day:english-language-arts-grade-6:159, day:english-language-arts-grade-6:160

Commit fad8ef4e1b. No hard fault stands. The keys take fair answers in both forms, the instrument facts match their sources, every marked paper has a moment when it goes back, and the sums hold. The three earlier faults are mended everywhere I looked. The best thing still to fix is the new line about copied sentences: the score rule works, but no cue tells a student that copying was the trouble. For day 156, section 6.4 and the scope, only the changed lines were judged. They are true, and they agree with the day pages.

## Findings
Exact words are in u6-C3-r2-fixes.jsonl: 16 replacements, dry run 16 of 16, none applied.

| # | Where | Level | What is wrong | Fix |
|---|---|---|---|---|
| 1 | c3-guide.md, the copied-sentence line and the cue table; d160.md cue table; handbacks.csv 158 note | SOFT | A copied explanation loses score b, so its cue is "Facts?". That cue says a job is missing or a fact is wrong, and its next move is "go back to the paragraph that tells it", which is where the student copied from. The student's own table says "Tell its job, how it works and its limits", which the copier did. Also, "A bigger change means thicker ice" is a whole sentence in form B's source and is on the guide's list of true facts. Form A's match, "a longer trip means a higher cloud", is only part of a sentence. So the rule bites one form harder. The blind form B answer used that sentence word for word. | "A long sentence copied...", and a cue "Own words?" (error M) in the guide, the student table and the hand-back note. The guide was full, so four other lines are trimmed to keep two sides. |
| 2 | g6-c3-facts-b.md and c3b-sources.md, last note | SOFT | After the rewording, "less ice can do it" has nothing to point to. The line before now says that trees "are in danger", and no longer says what the ice does. | "On a windy day, less ice is enough." |
| 3 | d159.md Before class | SOFT | "Your part goes on the board" covers only a first card. During a second card the teacher's line "A new reader needs the name first" still has no stated replacement, and said aloud it coaches score a. | The line now covers both cards. |
| 4 | d160.md Before class | SOFT | A student away on 159 must do "one slip" in the Warm-up, but the table that turns a cue into a slip number is on the day 159 page, which that student never got. A form B explanation also needs its own sources beside it. | The teacher leaves the right slip there. The form B sources go in with the explanation. |

Smaller, with fixes: with two or more of each late card, day 159 moves the tickets to the desks on day 160, but 30 at 15 seconds is 7½ minutes in a 5-minute Warm-up, so keep back ten. The eight day 142 marks need the label "142", because their last one is "joined sources" and the record's last column is "Source". On day 160 a student may send "a copy" of a piece, but the folder leaves that day, so it must be made then.

No fix written:
- The guide doesn't stop three copied sentences in quotation marks from earning a 2 for score b. The stem's "in your own words" covers it for the student.
- "The idea came from a tool that finds ice on airplanes in the air" keeps the order of ideas in "based on technology initially developed to detect icing on aircraft in flight". It is short and plain, and I would leave it.
- For a student away on 160, the day 156 letter goes to the grade 7 teacher without asking, though in class that is the student's choice.
- Two teacher lines on day 158 ("What would Priya need to know first?" and "Where would Priya stop you and ask?") lean on scores a and Reader. Form B sitters don't hear them.

## Own words, exact words, a source: do they fit together?
- **Student:** yes. "In your own words" is first, and "two exact words" asks for two terms with meanings. Naming a source asks for a fact, not a quotation.
- **Teacher:** nearly. The rule is one line and quick to use, and "two of these: 0" makes the bottom score clear. The gaps are finding 1.

## The earlier findings
| Earlier | Mended? |
|---|---|
| 1 FIRM, marked work with no moment of return | Yes. d160 (Before class, One part, reading time), c3-away and both hand-back rows agree: leaves at minute 0, explanations at minute 5. The day 157, 158 and 159 pages say only "day 160", which fits. |
| 2 FIRM, marks that the grade 7 teacher couldn't find | Yes, in d160 and c3-away. The label is the small point above. |
| 3 FIRM, two sentences close to the source | Yes, in both text files and c3b-sources. Word counts in the file and ela-texts.csv are 198. Finding 2 is a side effect. |
| 4 to 7 SOFT, and the smaller ones | In. Finding 5 (the board) is half in: see finding 3 here. "Labeled picture" now reads the same on both sheets and the day page. |
| Copying, left to the lead | In both stems, items.csv and the guide. See finding 1. |

## Cold answers, before any key
**Form A.** 1 rain so thick that you can't see through it, like a curtain. 2 *loud* is harsh, wants attention, embarrasses; *bright* is cheerful. 3 a rib is a part of the umbrella; a downpour is a heavy kind of rain. 4 fast; rushed and worried, no longer free. 5 the wind wakes the umbrella and takes over, so hiding stops; theme, sometimes let go and enjoy it. 6 ashamed, "pulled up my hood"; proud and welcoming, "tipped those loud stripes forward". 7 both begin by hiding and end in the open; people change one, wind changes the other.
**Form B.** 1 smooth, white, no marks. 2 *huge* is too big and clumsy; *roomy* is comfortable. 3 a sole is part of a boot; a blizzard is a kind of storm. 4 quiet and slow; shy, not bold. 5 snow covers the street and grabs a boot, so staying clean is over; theme, stop holding back. 6 ashamed, "my back to the window"; proud, "brought it down hard, twice". 7 both go from shy to bold; neighbors are helped in one, the speaker is alone in the other.
**Explanations.** Planned, not written out: name and job, how it works, limits, a fact with its source, two words explained, an ending.
All of these earn full marks. I found no fair answer that the keys refuse, and no weak one that they pay in full.

## Sources
I opened all six addresses today.
| Text | Result |
|---|---|
| Ceilometer explainer and notes | Every sentence supported: upward laser and timed return, 12,000 feet, a sample every 30 seconds, thirty minutes with the last ten counted twice, no view to the side, rain and fog, near touchdown at most airports, about 950 sites. Own wording. |
| Ice sensor explainer and notes | Every sentence supported: vibration too small to see, more mass and slower, one check a second, heating at 0.08 inch, 0.01 inch an hour, no output while heating, wet snow sorted by a second instrument, a quarter inch, less in wind. |
| The reworded sentences | True, and no longer shaped like the news page. |

## Routes, minute by minute
| Who | Route | Another room | One adult | Goes back |
|---|---|---|---|---|
| Away 157 | 158, 0 to 50, first card; 159, second card | works | 158 is silent; on 159 there is noise and no answer, with One tool silent | 160: leaves at 0, explanation at 5 |
| Away 158 | 159, second card | works | the same | 160: day 156 ticket and leaves at 0, explanation at 5 |
| Away both | 159, first card; no second | works | the slip part is silent, and slip 5 is on the board, behind a turned desk | 160 at 0; "not seen", with the day 142 marks |
| Away 159 | 160: ticket, leaves, one slip in 5 minutes | n/a | n/a | 160; tight, see finding 4 |
| Away 160 | nothing cold | n/a | n/a | papers go home by the school's way |
| Star 157 | 158, 0 to 10, then 6 + 6 + 27 = minute 49 | n/a | works, no sources until the leaf is in | 159 with the class |
| Star 158 | 159, 0 to 11, at the door | n/a | hears the poem read, no answer; the leaves come out at minute 11 | 160 with the class |
| Owes unit 6 form B | first day back, script at minute 29 | works | minute 29 falls in silent work on 157, 158 and 159 | 159, or 160 in the reading time |

Day pages, opener, away card, record, hand-back rows, materials and plan agree on these. Nothing is promised for after day 160 except the envelope and that evening's records.

## Sums, 30 students
| Evening | Work | Minutes |
|---|---|---|
| 157 | 22 × 40 s | 14⅔; 16⅔ with a unit 6 form B |
| 158 | 16 × 75 s | 20; 22 with a first card; 24 with a unit 6 form B too |
| 159 | 9 × 75 s = 11¼, and 30 × 15 s = 7½ | 18¾; 22 with one of each card; 25¼ with two of each, so tickets move |
| 160 | records only | 10 |

In class: 157, 30 × 20 s = 10. 158, 8 × 40 s = 5⅓, and 30 × 10 s = 5. 159, 30 × 10 s = 5, then 2 and 3 explanations. 160, 30 × 10 s = 5. Explanations: 16 + 5 + 9 = 30. The evenings of 158 and 159 pass the aim of 15 with the reason stated, and stay under 25. If a unit 6 script is read at minute 29 of day 159, the two explanations in the mend go to that evening, 2½ minutes more. Each day's parts add to 50.

## Each question: where taught, and where I looked for its answer
Teaching days are from the writer's list. I did not trace them again page by page.
| Question | Taught | Looked in |
|---|---|---|
| 157 q1, 2, 4 | days 113 to 118 | second leaf, texts, day page speech, away card |
| 157 q3 | 93, 102, 105, 106, 122 | the same |
| 157 q5 | 113 to 118 | the same, and first leaf |
| 157 q6 | 119 to 123, 127 | the same, and slip 5 for a late sitter |
| 157 q7 | 131, 133, 134 | the same, and slip 6 |
| 158, all nine | 72 to 82, 100, 142 to 147 | sheet, spoken lines, day 159 One tool for a late sitter |
| 159 exit 1, 2 | 159, slips 1 and 5; One tool | day 159 page, board |
| 160 exit 1, 2 | 160 talk; the student's own year | day 160 page |
None can be copied.

## Counts
FIRM 0. SOFT 4 in the table, 3 smaller with fixes, 4 without.

## Checked and not checked
- As committed: kit21.py 0 failures; print_check.py on the four days and the c3 sheets, 0 failures. With all 16 fixes in a scratch copy: kit21.py, plan.py, lesson_course.py 157 to 160, and print_check.py on the four changed pages, 0 failures.
- I looked at the four student pages as printed: two sides each, room to write, nothing cut off. I did not look at the form B sheets by eye.
- I read the plan rows and the writer's brief before the cold sitting, and opened the writer's notes before I wrote my sums down. The sums were then worked from the pages.
- No minute has been tried in a room.
- The worktree holds changes that aren't mine (item-reads.csv, reads.csv and a new key-read file). I left them alone.

<!-- read-hashes {"day:english-language-arts-grade-6:157": {"courses/english-language-arts-grade-6/u06-4/d157.md": "ed494af507eff57e"}, "day:english-language-arts-grade-6:158": {"courses/english-language-arts-grade-6/u06-4/d158.md": "c9339149b9b7e826"}, "day:english-language-arts-grade-6:159": {"courses/english-language-arts-grade-6/u06-4/d159.md": "4011b7b89852d19a"}, "day:english-language-arts-grade-6:160": {"courses/english-language-arts-grade-6/u06-4/d160.md": "7abb381e10c08cd5"}} -->
