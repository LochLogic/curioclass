STATUS: PASS
<!-- read-kind delta -->
RIPPLE: yes
# Delta fix and read: english-language-arts-grade-8 layer-above notes from the unit reads
## Changed
1. Note (s04 reader): the day 123 note asks for a "fresh scene from script/two course recordings" of g8-u4-04, but students watch both complete Pomegranate Season recordings on days 102 to 106, so no scene is fresh; s04.md uses the separate assessment-only miniature play The Pruning Lesson (s04.md:115) with two reserved productions. Verdict: real fault. data/plans/english-language-arts-grade-8/days.csv:124 (day 123 note) now opens "Assessment-only miniature play (The Pruning Lesson, ours; script first read on 121) and its two reserved course productions, unseen before 123, not a scene of g8-u4-04." The reader's "unseen before 123" was narrowed to the productions, because A121.5 already compares the Pruning Lesson script on day 121. Copied into docs/courses/english-language-arts-grade-8/s04.md:245 (Day list).
2. Note (s04 reader): the day 97 note still says the edition is unconfirmed and the Borrow 1884 fallback "must be checked before use", but s04.md:206 and the ledger record it as checked (1924 Norwich reprint, archive text 16244, both tales). Verdict: real fault. days.csv:98 (day 97 note) now opens "g8-u4-07, supported tales, Borrow 1884 (1924 Norwich text), archive text 16244, two tales checked." The scope said the same, so scope-and-sequence.md:261 now reads "the Nasreddin edition is checked (Borrow 1884, 1924 Norwich text, archive text 16244, two tales)." Copied into s04.md:219 (Day list). No product name was added: "archive text 16244" follows the plan's own wording.
3. Note (s05 reader): the day 153 codes leave out the carried research, discussion, explanation and revision records the plan scores that day. Verdict: partly real. Adding those codes would break the frame (frame.md:160: check rows list only codes their new tasks sample; recent records are carried, never rescored) and scope-and-sequence.md:119 (carried records are omitted from new-task code lists). So the codes stay as they are, and the day 153 note now names the carried records instead, using the reader's fallback. days.csv:154 (day 153 note) adds: "Carried research, discussion, explanation and revision records (source days 139, 142, 150, 152) are scored once here, each labeled with its source day, and not listed as codes." Copied into s05.md:311 (Day list).
## Not changed
- s01, s02 and s03 readers: "For the layer above: none".
- s05 reader, Jewett edition (ledger row g8-u5-07 "to confirm"): this is a ledger/ela-texts.csv fact, not frame, scope or days.csv. Listed below.
- The repeated "section 4.1/5.1" Owner cells (s04, s05 readers) are unit-plan and generator matters. Listed below.
## For the owner
none
## For the layers below
- Ledger and data/plans/ela-texts.csv: add a g8-u4-09 row for The Pruning Lesson (ours) and its two reserved course productions (s04 reader).
- data/plans/ela-texts.csv:586 and the ledger: g8-u5-07 (Jewett) still says "to confirm"; the s05 reader reports the edition is confirmed (Best Stories of Sarah Orne Jewett, vol. II, Mayflower Edition, 1925). Confirm and update.
- Owner cells in the unit plans read "section 4.1"/"section 5.1" for items taught in later sections; check the generator (s04 and s05 readers).
- Sections 4.8 and 5.6, once written, follow the new day 123 and day 153 notes.
## Checks
- python -X utf8 scripts/frame.py check: 0 failures for every frame.
- python -X utf8 scripts/sequence.py check english-language-arts-grade-8: 0 failure(s).
- python -X utf8 scripts/unitplan.py check english-language-arts-grade-8: PASS for all unit plans.
- python -X utf8 scripts/gate.py --course english-language-arts-grade-8: 0 failing finding(s), 0 new note line(s), 0 new orphan(s), not blocking (6 baseline UK-spelling lint lines unchanged).
## Files changed
docs/courses/english-language-arts-grade-8/scope-and-sequence.md
data/plans/english-language-arts-grade-8/days.csv
docs/courses/english-language-arts-grade-8/s04.md
docs/courses/english-language-arts-grade-8/s05.md

<!-- read-hashes {"ss:english-language-arts-grade-8": {"docs/courses/english-language-arts-grade-8/scope-and-sequence.md": "154b7727012d2f69", "data/plans/english-language-arts-grade-8/days.csv": "92e498b85337d06d"}, "unit:english-language-arts-grade-8:1": {"docs/courses/english-language-arts-grade-8/s01.md": "34b1388484caff42"}, "unit:english-language-arts-grade-8:2": {"docs/courses/english-language-arts-grade-8/s02.md": "a12e05dd5b5de179"}, "unit:english-language-arts-grade-8:4": {"docs/courses/english-language-arts-grade-8/s04.md": "962bab140cc1379e"}, "unit:english-language-arts-grade-8:5": {"docs/courses/english-language-arts-grade-8/s05.md": "2c1f02c027286c58"}} -->
