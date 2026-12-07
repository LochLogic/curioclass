STATUS: PASS
<!-- read-kind delta -->
RIPPLE: yes
# Delta fix and read: english-language-arts-grade-7 layer-above notes from the unit reads
## Changed
1. Note (s03 reader): the day 83 note scores other students from the day 82 rehearsals, but day 82 is first teaching and its rehearsals may not be scored; s03.md already scores only day 83 performances and recordings. Verdict: real fault. data/plans/english-language-arts-grade-7/days.csv:84 (day 83 note), two phrases changed: "Teacher rotation plus short day 83 shared-device recordings fill individual evidence" (was "rehearsals/short shared-device recordings"), and "Teacher observes one talk per group (18 minutes) and uses day 83 recordings for other students' formal and informal evidence" (was "uses the day 82 rehearsal/shared-device records for other students"). Copied word for word into docs/courses/english-language-arts-grade-7/s03.md:288 (Day list).
2. Note (s04 reader): the day 102 note asks for three typed pages in one sitting inside a 22-minute writing block, which cannot hold three pages of keying at grade 7 speeds (s04.md:301 budgets 22 minutes). Verdict: real fault. days.csv:103 (day 102 note) now reads "Maintain inherited keyboarding: type the existing draft and source notes for the whole 22-minute writing block, as much as fits (the three-page sitting is days 25 and 79); final selected piece may be shorter, no extra composition." Days 25 and 79 keep the three-page sitting (day 79 has a 40-minute typing block). The scope said the same about 102, so scope-and-sequence.md:55 now reads "Three-page typing maintenance on days 25 and 79 uses existing drafts/source notes in one sitting, not three extra compositions; day 102 types the existing draft and notes for its whole 22-minute writing block, as much as fits." The frame's "three pages in one sitting from unit 1, kept all year" still holds through days 25 and 79. Copied into s04.md:236 (Day list).
3. Note (s06 reader): the unit 6 budget gives 800 words for the Tribal pages, but "keep full context in selected Tribal pages" means reading the Karuk branch prose and the Yurok article whole, about 1,200 words. Verdict: real fault. scope-and-sequence.md:68 now reads "7,000: 3,000 federal anchor selections, 600 climate, 1,200 Tribal pages, 1,200 editorials/letters, 400 hearing, up to 600 additional research words" and "Research first rereads existing anchors, then adds at most 600 new words." Arithmetic: 3,000 + 600 + 1,200 + 1,200 + 400 + 600 = 7,000 (it was 3,000 + 600 + 800 + 1,200 + 400 + 1,000 = 7,000). The class/home split 5,800 / 1,200 still sums to 7,000. No unit plan copies these numbers.
## Not changed
- s01, s02 and s05 readers: "For the layer above: none".
- s04 table rows (word lists, owned skills, exits, spelling) and s06 table rows (hearing length, SL.7.3 item and others) were fixed in the unit plans by their readers or are unit-level; none asks for a change above.
## For the owner
none
## For the layers below
- Section 3.6 must follow the day 83 evidence route (day 83 recordings only; no score from day 82 rehearsals).
- Section 4.4 day 102: type what fits in the 22-minute block; no three-page target.
- Unit 6 sections (6.1, 6.3): Tribal pages are read whole within a 1,200-word allowance; new research reading is capped at 600 words.
## Checks
- python -X utf8 scripts/frame.py check: 0 failures for every frame.
- python -X utf8 scripts/sequence.py check english-language-arts-grade-7: 0 failure(s).
- python -X utf8 scripts/unitplan.py check english-language-arts-grade-7: PASS for s01 to s06.
- python -X utf8 scripts/gate.py --course english-language-arts-grade-7: 0 failing finding(s), 0 new note line(s), 0 new orphan(s), not blocking (7 baseline UK-spelling lint lines unchanged).
## Files changed
docs/courses/english-language-arts-grade-7/scope-and-sequence.md
data/plans/english-language-arts-grade-7/days.csv
docs/courses/english-language-arts-grade-7/s03.md
docs/courses/english-language-arts-grade-7/s04.md

<!-- read-hashes {"ss:english-language-arts-grade-7": {"docs/courses/english-language-arts-grade-7/scope-and-sequence.md": "f82c71abc4e29379", "data/plans/english-language-arts-grade-7/days.csv": "ad990ff8dbb2616d"}, "unit:english-language-arts-grade-7:1": {"docs/courses/english-language-arts-grade-7/s01.md": "39800f0d60dfaf57"}, "unit:english-language-arts-grade-7:2": {"docs/courses/english-language-arts-grade-7/s02.md": "88e205e8bb91b9cc"}, "unit:english-language-arts-grade-7:3": {"docs/courses/english-language-arts-grade-7/s03.md": "2f300a78a383e0b7"}, "unit:english-language-arts-grade-7:4": {"docs/courses/english-language-arts-grade-7/s04.md": "c4c16969464742f9"}, "unit:english-language-arts-grade-7:5": {"docs/courses/english-language-arts-grade-7/s05.md": "4dba8f9c11cd7e84"}, "unit:english-language-arts-grade-7:6": {"docs/courses/english-language-arts-grade-7/s06.md": "2e38cb4cc5b1dac9"}} -->
