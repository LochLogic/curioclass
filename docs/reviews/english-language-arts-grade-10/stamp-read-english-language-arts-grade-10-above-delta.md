STATUS: PASS
<!-- read-kind delta -->
RIPPLE: yes
# Delta fix and read: english-language-arts-grade-10 layer-above notes from the unit reads
## Changed
1. Frankenstein copy (s01 note). Real fault: library/frankenstein/text.md now holds Volumes I to III, Letters I to IV and the 1818 chapter numbering.
   - scope-and-sequence.md:191 now reads "The local `library/frankenstein/text.md` now holds the four letters and the 1818 volume and chapter numbering; confirm completeness against transcription 41445 before use." and its last cell ends "Never repair a missing passage by summary." (was "Replace the local copy before use; never repair its missing letters by summary.").
   - scope-and-sequence.md:177 "the incomplete Frankenstein source" now "the out-of-date Frankenstein copy note" (the shared catalogue edit still owed).
   - frame.md:10 now "the scope and sequence records the missing copies and the copies still to check, including the local Frankenstein text."
2. Minute ledger, units 2 and 3 (s02, s03 notes). Real fault: the unit plans made the visible budget revisions the ledger's own rule asks for (tissue essay 20 minutes; Cabuliwallah 25 minutes), and the ledger kept the old caps. scope-and-sequence.md:256 "| 2, 14 days | 140 | 60 | 100 | 120 |"; :257 "| 3, 15 days | 205 | 50 | 100 | 95 |". Rows still total 700 and 750.
3. Reading rates above about 120 words a minute (s03, s04, s06, s07 offers; s05 unit 5 and day 108). Real fault against DEFAULTS ("more goes to a read-aloud or home reading, named"). Named, per DEFAULTS:
   - scope-and-sequence.md:235 (offers intro) adds "The planning rates below run above the course's in-class rate of about 120 words a minute (DEFAULTS), so the part of each offer beyond that rate is named in the student's log as heard from a free public-domain audio recording of the same text while following the print, or read at home by the student's choice; no home minutes are required."
   - scope-and-sequence.md:93 (unit 5) adds "Where a day's chapter portion runs above about 120 words a minute in its minutes, the teacher reads the excess aloud while students follow the text (DEFAULTS); unit planning names those portions, among them chapter 7 on days 101 and 102 and the end of chapter 10 on day 108."
   - days.csv day 108 note: "15 minutes finish chapter 10 as a teacher read-aloud, students following the text, and five minutes close". Copied word for word into s05.md:251 (Day list) and s05.md:83 (W.9-10.9b row).
4. Unit 7 overlap (s07 note). Real fault: 565 project minutes and 225 book minutes were counted apart though 104 book minutes sit inside project days. scope-and-sequence.md:263 now "565 minutes: 104 independent-book minutes (eleven on each day 141 to 149, plus five more on 149, counted in the independent-book column), 341 writing, 60 project source reading/judgment within the rereading column and 60 conference rotations. The writing column's other 104 minutes fall outside the project window." (matches s07.md:77).
## Not changed
- French women flag on day 102 (s05): days.csv day 101 already carries it ("the French-women visit (sexual references, nudity) opens the chapter, glossed plainly"), and s05.md:225 places it on 101. Already fixed.
- s04 days.csv day 81 "conferences" note: the reader judged the intent consistent and listed it for the layers below; no contradiction in the layers above.
- Unit plan wording notes (s04 "figures on 67", empty "Earlier rows" headings, family wording): unit plan faults, not layers above.
## For the owner
- Independent-book offers (all seven units, about 157 to 196 words a minute): the scope now names audio or home reading by choice, as DEFAULTS allows. If the owner wants every book finished inside class at about 120 words a minute, that needs more in-class minutes or shorter complete offers in each unit, a scope choice.
## For the layers below
- ela-texts.csv g10-u1-01 still says "TODO: replace incomplete local copy"; update to "confirm completeness against 41445".
- Section 5.4 and the day 108 plan: chapter 10's end is a teacher read-aloud; unit 5 section plans name the read-aloud portions of chapter 7 on 101 and 102.
- Section 2.2 (days 35, 36) and 3.1/3.3 (days 48, 57) use the new minutes (already in s02 and s03).
- Unit 7 section plans keep the 104 book minutes inside days 141 to 149.
## Checks
- frame.py check: english-language-arts-grade-10 0 failures.
- sequence.py check english-language-arts-grade-10: 0 failures (one existing note, day 69).
- unitplan.py check english-language-arts-grade-10: s01 to s07 PASS.
- gate.py --course english-language-arts-grade-10: 0 failing findings, 0 new note lines, 0 new orphans, not blocking (7 baseline UK spelling lines unchanged). No day files, so no ripple.
## Files changed
docs/courses/english-language-arts-grade-10/frame.md
docs/courses/english-language-arts-grade-10/scope-and-sequence.md
data/plans/english-language-arts-grade-10/days.csv
docs/courses/english-language-arts-grade-10/s05.md

<!-- read-hashes {"frame:english-language-arts-grade-10": {"docs/courses/english-language-arts-grade-10/frame.md": "d840887fc87ff3af"}, "ss:english-language-arts-grade-10": {"docs/courses/english-language-arts-grade-10/scope-and-sequence.md": "8c12cc83c46f95ca", "data/plans/english-language-arts-grade-10/days.csv": "6629b132644d4020"}, "unit:english-language-arts-grade-10:1": {"docs/courses/english-language-arts-grade-10/s01.md": "86f3b59b845fcf0e"}, "unit:english-language-arts-grade-10:2": {"docs/courses/english-language-arts-grade-10/s02.md": "d8b538e0c8ab71c1"}, "unit:english-language-arts-grade-10:3": {"docs/courses/english-language-arts-grade-10/s03.md": "9c85ecd398df4799"}, "unit:english-language-arts-grade-10:4": {"docs/courses/english-language-arts-grade-10/s04.md": "7252409817a84feb"}, "unit:english-language-arts-grade-10:5": {"docs/courses/english-language-arts-grade-10/s05.md": "19ad2b569b64be55"}, "unit:english-language-arts-grade-10:6": {"docs/courses/english-language-arts-grade-10/s06.md": "43c9303e8f578e1e"}, "unit:english-language-arts-grade-10:7": {"docs/courses/english-language-arts-grade-10/s07.md": "bc83e0a29f06a12d"}} -->
