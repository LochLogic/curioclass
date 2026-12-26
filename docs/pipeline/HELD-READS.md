# Held key reads (2026-11-30)

> **Record, not current (2026-12-21):** the held reads resumed 2026-12-01 and the keys-after-days loop (COURSE-RUN.md stage 5) replaced this; the number-reuse recheck left is later.csv L177. Kept for its history and inbound links; for the current state read docs/HANDOFF.md.

**For the lead only. Never give this file to a reader.** It lists what to read when Cory says to start again (L177).
The full rules are in docs/pipeline/briefs/key-read.md. Run `keyread.unread(course, unit)` before each read, because
these lists may be out of date. Use a new reader for each one, never someone who has worked on that unit. None of these
six units has passed: kindergarten math u2, and u1 of math grades 1 and 2, science 4, ELA 4 and social studies 4.

## Answered 2026-11-30, not done yet
- **The two denied reader commands are allowed.** Cory saw both on the Desk card and said not to refuse a step just to
  keep permissions low, and to use the best way for efficiency and quality. This covers those two commands. **It
  doesn't change auto mode or any permission setting, and nobody changes one because of it.** The lead chose these steps:
  - **Science grade 4 unit 1** (superseded 2026-12-01: passed by the Gemini review; leave the old run alone) (run science-grade-4-u01-20261130-11; the reader had saved 0 of 5 answers): do this first,
    before key-read.md changes. Check that its five items and pages haven't changed since the run opened. If they haven't
    and the same reader (ab9cc9194b9abedf9) can be resumed, it runs its own `fill.py`, checks every saved answer against
    its own work, then finishes the read. Only that reader opens or runs the file, because it holds draft answers. If
    anything changed or the reader can't be resumed, leave the run alone and use a new reader after the trial, who never
    sees that file. Report its tokens separately.
  - **Math grade 2 unit 1** (run math-grade-2-u01-20261130-5; 0 of 6 solved): leave this run alone, because the X17
    change comes first. After that change and the trial, a new reader starts over. They may link pages with
    `view --for` and list their own helper folder.
  - **If auto mode denies anything again, that read stops.** Nobody rewords it or tries another way. Tell Cory the exact
    command and the reason.
- **X17 (math grade 2): done 2026-12-01.** Day 17 carries ~2.NBT.A.2 as early work (days.csv, s01.md day list and
  field 5, u01-4.md, scope-and-sequence.md); X17 is recoded to 2.NBT.A.2, part `count`, version 2. Unit 5 owns the
  code, so unit 1 has no end item for it. Gate: 0 new failures. `unread` now lists X17 with X11b, G3 and G4: add X17 to
  unit 1's read.

## Directions and open points
- Directions files are in `_scratch/keyread/`, named `directions-<course>-uNN.md`. Check each one before use.
- Update each old open point to match Cory's 2026-11-30 answers. Rule 4 now has a small-set rule, and older counts
  haven't been checked against it. The Hualapai map question is answered. Never put an answer, or a nation's name, in
  an open point.

## Unit 1 and 2 rechecks
Reports go in docs/reviews/<course>/.

- **Math grade 2 u1, recheck 4:** X11a, X11b, G2, G3, G4, G5, and X17 (recoded 2026-12-01). Solve X11a and X11b as one set, and G2 to G5 as another.
- **Science grade 4 u1, recheck 11 — passed 2026-12-01 (Gemini review, `keyread.py accept`; DESK-ANSWERS 2026-12-01).**
- **Social studies grade 4 u1, recheck 9 — passed 2026-12-01 (Gemini review, `keyread.py accept`; DESK-ANSWERS 2026-12-01).**
- **Math grade 1 u1, recheck 7 — passed 2026-12-01 (Gemini review, `keyread.py accept`; DESK-ANSWERS 2026-12-01).**
- **Math grade 2 u2, recheck 1:** X35 and S10 (both changed 2026-12-01 after the Gemini review, docs/reviews/math-grade-2/key-review-gemini-u02-2026-12-01.md). The other 38 items passed.
- **Kindergarten math u2, recheck 4 (all `s02-`):** M1a to M1d for days 34 to 39 (24 items); M2a-34 to M2a-39; M2p-1,
  -3, -5 and -7; M3-1 to M3-11; P35; F1a, F1b, F1c, P41a, P41b; F2um, F2uleft, F2uright, F2umore, F2ufewer, F2em, F2eleft,
  F2eright, F2esame; F2reason-40, -41 and -42; F4a, F4-square, F4-triangle, F4-circle, F4order; Gm23, Ge23, O20, O31, O37;
  A44-M1, -M2, -M3, -F1, -F2 and -F4. Check `unread` again for A44-F3 and F3-1 to F3-3 too. Link heard-20 and heard-31
  to A44-M1, heard-37 to A44-F1, and numeral-record-2 to M2p-7 and M3-7. Solve the heard stems as part of the A44 items.
- **ELA grade 4 u1:** 130 items are unread. Solve the 119 items under "Solve again: full list" in
  docs/reviews/english-language-arts-grade-4/fix-english-language-arts-grade-4-u01-2-2026-11-30.md, plus these:
  - all `s01-`: A09-RF-confirm, A09-RF-phrasing; A17-RF-confirm, -RF-purpose, -audience, -close, -develop, -evidence,
    -groups, -links and -topic; A38a-clear, -pace, -report and -visual; X20, X23, X24, X25, X28, X29, X31, X32, X33
  - X22-1
  - Check these by hand: P6-5, P11-7, P11-8, P12-3, P14-1, P15-5, P16-3, K20-1, K21-1, F37-meaning.
  - **Plan the runs first.** Items whose answers show in text 01 or in texts 08 and 09 need separate runs with different
    readers. They include X02, X03, X04, P4-X1, X06 and X08. Also check the fact X18-2 uses.

## Later full reads (count the items first)
- Social studies grade 4 u2 to u7. For u6 and u7, name their stimulus and record sheets in the job, and have the reader
  open them before reveal.
- Kindergarten math u1 and u3 to u8. Check u1, u5 and u6 against the small-set rule first.
- Science grade 4 u2. Settle the plan for u3 to u6 first.
- ELA grade 4 u2 to u4. These have no printed check pages, so each report must say that only stems and texts were used.
- Math grade 1 u2 and u8, and math grade 2 u2. Math grade 1 u6 needs the small-set check.
- C items with no read: settle the plan for all four main courses first.

Reread the other older units one course at a time, when that course's work reopens (Cory, 2026-11-30).
