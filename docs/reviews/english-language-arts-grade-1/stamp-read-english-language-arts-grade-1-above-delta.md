STATUS: PASS
<!-- read-kind delta -->
RIPPLE: yes
# Delta fix and read: english-language-arts-grade-1 layer-above notes from the unit reads
## Changed
1. s01 note: days 27 to 31 score RF.1.3f in the foundations rotation (s01.md day 27 row, item s01-A24, "use this row for each different cohort on 28 to 31"; s01-A24 is in day 31 shows), but `codes` omitted it. Real fault: frame unit 1 owns RF.1.3f and days 21 to 25 already carry it. data/plans/english-language-arts-grade-1/days.csv:28 to 32 `codes`: "RF.1.3a; RF.1.3b; RF.1.3g" now reads "RF.1.3a; RF.1.3b; RF.1.3f; RF.1.3g". Copied to docs/courses/english-language-arts-grade-1/s01.md:379 to 383.
2. s01, s02, s03 and s04 notes: the scope's course text record lists every g1-u1 to g1-u4 text as unwritten or pending; ela-texts.csv and the manuscripts show all written, rights checked 2026-11-19. Real fault (untrue statement). scope-and-sequence.md:57 to 73, last cell of each row, now states the written state from ela-texts.csv, for example g1-u1-01: "Written Curio Class original (courses/english-language-arts-grade-1/texts/g1-u1-01.md), 433 words. Rights: ours, checked 2026-11-19. Open: art; text read; sensitivity read." g1-u4-06 now reads "Written true account (courses/english-language-arts-grade-1/texts/g1-u4-06.md): Volunteers Build Bluebird Boxes, about 280 words, retold from one published report on the Deer Creek Defenders youth club at the Green Bank Observatory, West Virginia. Rights: ours, checked 2026-11-19. Open: art; text read; sensitivity read." g1-u2-03 ends "Open: art; a read; confirm the tradition-specific sensitivity read (the text file records it done 2026-11-22, the ela-texts.csv note still says pending)." The g1-u4-05 cell drops "Catalogue correction belongs to structure pass." (the catalogue title is now Birds as Human Helpers). Same stale claim elsewhere in the scope:
   - :108 (s02 note) "Choose the paired sky poems as Curio Class originals, still to be written and read." now "The paired sky poems are written Curio Class originals, awaiting their text read."
   - :189 "its unfinished manuscripts and final-text measurements, rights entries and matched final supports remain explicit preparation gaps." now "its manuscripts are written and measured; the open art, reads and matched final supports remain explicit preparation gaps."
   - :216 "Text production still owes manuscripts, lengths, measures, final supports, rights records and required reads;" now "Text production still owes art, final supports and required reads;"
   No unit plan copies the old cells.
3. s03 note: day 86 check_min "Setup and read card A 5" names card A, which the plan retired (s03.md reads Duck at the Pond page 2, Feathers, and pages 1 to 3). Real fault. days.csv:87 `check_min` part now "Setup and read Duck at the Pond 5". No unit plan copies it.
4. s04 note: day 152 note cites "all-52-letter dated samples from unit 1", while day 129 (shows s04-A9, goal "record ... the printing sets") and s04.md score a new unit 4 printing record. Real fault (days.csv contradicts itself). days.csv:153 note "Cite all-52-letter dated samples from unit 1 and complete missing forms only;" now "Cite the dated unit 4 printing record scored on 129 (s04-A9);". Copied to s04.md:328. Scope L.1.1a line, scope-and-sequence.md:183, "All 52 forms in dated 26 to 31 samples." now "All 52 forms in dated 26 to 31 samples, then the dated unit 4 printing record (sets printed 120 to 124, scored on 129)."
5. s04 note: day 129 codes hold only RL.1.9 while shows hold s04-A3 (RF.1.3e), s04-A4 (L.1.2d) and s04-A9 (L.1.1a). Real fault, partly fixed: days.csv:130 `codes` now "RL.1.9; L.1.1a" (s04.md section 5 scores L.1.1a on 129). Copied to s04.md:305. Adding RF.1.3e and L.1.2d made unitplan.py fail ("assessment day 129: no item for RF.1.3e / L.1.2d", a new gate failure): s04.md has no 129 rows for the cycle 20 sample. Reverted those two; see layers below.
6. s04 note: day 147 note says "then use 20 for feedback from earlier work" while check_min says "Familiar reading 20" (s04.md, u04-6.md and d147.md all run familiar reading, "No teaching, no feedback"). Real fault. days.csv:148 note now "then use 20 for familiar reading." Copied to s04.md:323.
## Not changed
- s01 note: days.csv notes say "adapted cycle N reader" while ela-texts.csv calls g1-u1-cr1 to cr4 Curio Class originals. frame.md:13 and :172 say the Skills Block readers are adapted where their pictures are cleared and the gaps written new, so the days.csv wording follows the frame; settling the catalogue wording is a layer-below matter (79 rows would change for a SOFT note).
- s02 note: ela-texts.csv g1-u2-03 "sensitivity read still pending" against the text file's "done 2026-11-22": a catalogue fault, below. The scope cell now flags it to confirm.
- Found while checking, not a reader note: day 147's note still says "(catalogue g1-u4-05 says 'Birds are Human Helpers')", but the catalogue title is now "Birds as Human Helpers". Left for a later scope pass.
## For the owner
none
## For the layers below
- s04.md section 5 (unit plan): add day 129 rows for the cycle 20 progress sample (s04-A3 RF.1.3e, s04-A4 L.1.2d), as day 139 has for s04-A7/A8; then days.csv day 129 `codes` can add "RF.1.3e; L.1.2d".
- courses/english-language-arts-grade-1/u03-2/d086.md: the part heading "Setup and read card A", the materials and print lines and the text still name card A; rename to the Duck at the Pond Feathers page to match the day 86 row (the gate does not fail on it).
- data/plans/ela-texts.csv: g1-u2-03 note (sensitivity read pending against the text file's done 2026-11-22); g1-u1-cr1 to cr4 and the other cycle readers' "Curio Class original" against the frame's "adapted" readers; g1-u4-06 todo still says the plan names Salt Lick Campground (s04 is fixed).
- Section plans and day files for days 27 to 31, 129, 147 and 152: check they name the added codes and the new 152 note's printing record. No day of this course has a signed-off mark (no day-marks.csv; versions read "draft 1"), so no ripple restamp was needed and no ripple log was written.
- The items notes in the unit reports (s01-A40v2 to A50v2, s02-X34v2, X39v2, X40, s03-A38 to A42, s04-A13, A63, A64v2 to A66v2) stand as the readers wrote them.
## Checks
- python -X utf8 scripts/frame.py check: english-language-arts-grade-1 0 failure(s); exit 0.
- python -X utf8 scripts/sequence.py check english-language-arts-grade-1: 0 failure(s).
- python -X utf8 scripts/unitplan.py check english-language-arts-grade-1: all PASS, exit 0 (after the day 129 revert).
- python -X utf8 scripts/gate.py --course english-language-arts-grade-1: 0 failing finding(s), 4 new note lines (prose word counts), 0 new orphans, not blocking.
## Files changed
data/plans/english-language-arts-grade-1/days.csv
docs/courses/english-language-arts-grade-1/scope-and-sequence.md
docs/courses/english-language-arts-grade-1/s01.md
docs/courses/english-language-arts-grade-1/s04.md

<!-- read-hashes {"ss:english-language-arts-grade-1": {"docs/courses/english-language-arts-grade-1/scope-and-sequence.md": "a3403632420f5832", "data/plans/english-language-arts-grade-1/days.csv": "b13e1ae9ea6dd0e5"}, "unit:english-language-arts-grade-1:1": {"docs/courses/english-language-arts-grade-1/s01.md": "6687885bf3f57d78"}, "unit:english-language-arts-grade-1:2": {"docs/courses/english-language-arts-grade-1/s02.md": "d8dbc8ab8720f95d"}, "unit:english-language-arts-grade-1:3": {"docs/courses/english-language-arts-grade-1/s03.md": "ed0ae6d0a519c777"}, "unit:english-language-arts-grade-1:4": {"docs/courses/english-language-arts-grade-1/s04.md": "86096173604c47d4"}} -->
