STATUS: PASS
Line: section social-studies-grade-1 7.1 (trusted final read)

Read cold: docs/courses/social-studies-grade-1/u07-1.md in full and every piece of the node (opener, record, family note, library cards and mats, notice-and-guess cards, music-room note, repair cards, exit cards 69 to 71, baseline sheet, helper web), against s07.md, days.csv rows 69 to 71, items.csv and wrongs.csv rows s07-X69, X69b, X70, X71 and s07-E1, UNIT-PLAN.md and AGENTS.md. As found, the section failed. The plan's E69 and E70 contradicted the item rows the day prints. The plan's day 71 teaching note did not match the music-room note piece. Both the plan and the opener told children "adults vote in elections", which is false for adults who are not citizens and goes against unit 4's limit. The record sheet said the day 76 judgment sheet is never scored, but the unit plan and days.csv count the revised sheet for item 2. The citizenship content, the safety limits on status, Plyler, the family note (English and Spanish) and the timing are sound. All FIRMs are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-1/u07-1.md:24 | FIRM | contradicts data | E69 had two marks (why Omar became a citizen; can Sol help in the garden) and a single spoken ask. Item s07-X69 and exit card 69 have one mark, "circle who became a citizen later" (Mia, Omar, Sol), and X69b has two alternative spoken asks | E69 rewritten to the item: one mark (Omar), wrong Mia; the two spoken asks with answers and errors N, A and F from wrongs.csv. The day 69 exit line now reads "the mark (1 minute)" |
| docs/courses/social-studies-grade-1/u07-1.md:25 | FIRM | contradicts data | E70 named coats on the floor and a different spoken ask; s07-X70 and the card use wet boots lined up across the mat and "What is one thing we could find out about the problem you circled?" | Coats changed to boots (the case and the alternate rule) and the spoken ask matched to the item; day 70's list of banned cases now says "a boots doorway" |
| docs/courses/social-studies-grade-1/u07-1.md:78 | FIRM | plan and piece disagree | Day 71 teaching quoted "I check the drum skins every Friday and mend any that split"; the piece's note is "Two drum skins split last week. I mended both on Tuesday. The shelf drums are next." | Plan quote and "shows" line matched to the piece |
| docs/courses/social-studies-grade-1/u07-1.md:11; courses/social-studies-grade-1/u07-1/opener.md:27 | FIRM | wrong fact | "adults vote in elections" implies every adult votes. Adults who are not citizens cannot vote in government elections, and s04 says voting eligibility has rules | Both now say "adult citizens vote in government elections" |
| courses/social-studies-grade-1/u07-1/record.md:15,19 | FIRM | contradicts unit plan and days.csv | "The day 76 judgment sheet ... practice and not scored" and "Day 69 to 78 work is practice". The s07 field 5, days.csv day 76/78/79 and u07-4 count the revised day 76 sheet for item 2 | Both sentences now say that the revised day 76 sheet counts for item 2 and that everything else stays practice |
| courses/social-studies-grade-1/u07-1/cards-music-note-and-statements-day-71.md:16 | FIRM | plan and piece disagree | The routine (kind, maker, date, use) was labeled "review of unit 3"; the plan says unit 6, and unit 3 used "old or new", not a date | "unit 3" changed to "unit 6" |
| docs/courses/social-studies-grade-1/u07-1.md:22 | SOFT | unclear | "the day 71 row above is also owned here, with its spoken stem split into one ask (rule 7)": there is no row above, and rule 7 is about "many" | Reword to "E71 is owned here" |
| docs/courses/social-studies-grade-1/u07-1.md:68 | SOFT | tight time | Day 70 baseline: 30 children going to the chosen place and drawing in 4 minutes is tight | Draw from the place in view, or from the picture card, and walk there on day 74 |
| courses/social-studies-grade-1/u07-1/cards-exits-69-71.md:14-16 | SOFT | exit passable by recall | X69's mark is nearly given away by its own read-aloud: only Omar's sentence says "became a citizen", and the gate flags copied-exit | See "For the layer above" |
| courses/social-studies-grade-1/u07-1/cards-library-and-three-mats-day-69.md:41 | SOFT | name collision | The sort card "Uma" uses a name from day 92's reserved source 92A (gate lesson line on d069) | Rename the sort card's person, for example "Ivo", in the piece and in d069 |
| courses/social-studies-grade-1/u07-1/opener.md:20,22 | SOFT | undefined labels | "source 69A/69B/69C" are not defined in the opener | Name each source in a line |
| docs/courses/social-studies-grade-1/u07-1.md (days 69-71) | SOFT | checker | plan.py shape-note FAIL on days 69, 70 and 71. This is course-wide (83 lines, in the baseline) | Add a "Shared shape" note from the s07 goal map when the course does it |

Counts: 6 FIRM, 6 SOFT.

Items whose printed task or key changed: none (only the plan's copy was aligned to items.csv).
For the layer above: items.csv s07-X69. Make the mark a new case that is not given away by its own sentence, for example "Mia was born here and is a citizen. Omar was born in another country and is a citizen now", then "circle who became a citizen later". The gate also flags X69 and X69b as copied-exit.
For the layers below: d069 uses the name "Uma" from reserved source 92A. d070, d071 and d069 should be checked against the plan's corrected E69 and E70 wording (they print the item rows, so they likely already agree). d071 should be checked for the "unit 3" label.

Checked:
- Plan fields 1 to 11 against s07 fields 2 to 9 and days.csv 69 to 71: goals, codes, the retrieval task, the status limits and Plyler.
- Every piece against the plan; the exits and repairs against items.csv and wrongs.csv.
- Day minutes: 69, 70 and 71 each sum to 30, and every part's arithmetic fits.
- The family note in English and Spanish, and the Fourteenth Amendment wording.
- printday.py and keypages.py checks.
Not checked: day files.

The read found 6 FIRM. Fixed and re-checked:
1. u07-1.md E69 and the day 69 exit minutes aligned to s07-X69 and X69b.
2. u07-1.md E70 and the day 70 banned-case list aligned to s07-X70.
3. u07-1.md day 71 music-room note matched to the piece.
4. "adult citizens vote in government elections" in u07-1.md:11 and opener.md:27.
5. record.md: the revised day 76 sheet counts for item 2.
6. The music-room card now says "review of unit 6".
Checks: unitplan.py PASS for u07-1.md. plan.py: only the course-wide shape-note lines (baseline). printday.py and keypages.py: no FAIL. gate.py: 0 failing findings against the baseline, no NEW "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-1:7.1": {"courses/social-studies-grade-1/u07-1/cards-exits-69-71.md": "d4f26233173e7990", "courses/social-studies-grade-1/u07-1/cards-library-and-three-mats-day-69.md": "4673a5e068a57d63", "courses/social-studies-grade-1/u07-1/cards-music-note-and-statements-day-71.md": "eff88387be9ee113", "courses/social-studies-grade-1/u07-1/cards-notice-and-guess-day-70.md": "fefc106c27ede309", "courses/social-studies-grade-1/u07-1/cards-repairs-section-7-1.md": "67d6534be7af6fb8", "courses/social-studies-grade-1/u07-1/family.md": "13c8961072d2ba73", "courses/social-studies-grade-1/u07-1/opener.md": "0838cd736a4abdc8", "courses/social-studies-grade-1/u07-1/record.md": "6020f6758485cb79", "courses/social-studies-grade-1/u07-1/sheet-baseline-record-day-70.md": "8520b72cc2ff1797", "courses/social-studies-grade-1/u07-1/sheet-helper-web-day-71.md": "ad6cc38fbcbe05f8", "docs/courses/social-studies-grade-1/u07-1.md": "032a128326a72700"}} -->
