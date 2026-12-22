# Key read: math grade 2, unit 5 (changed items only), 2026-12-22

Run: math-grade-2-u05-20261222-2. A partial read of the 23 unread items, packed with `--changed` and the directions
file. All 23 were solved before reveal. Reader: Claude Opus 5.6, with no earlier part in this unit.

## Result

All 23 answers agree with the keys. No blocking fault was found. The four pictures were looked at: 30 loose tickets
(X88), 13 strips and 4 squares (C-group), and the two number lines.

Items: s05-X78, X80, X84, X86, X88, M-units, M-b-units, M-c-units, M-d-units, O-b-place, O-c-place, C-group, W, N,
N-name-sum, N-silent-name, N-silent-sum, N-end, N-end-name, N-end-sum, N-sum-numeral, N-sum-name, N-match.

## Exposure

None. No answer was seen before reveal. Project files opened before reveal:

- the two briefs (the job's KEY-READ.md and docs/pipeline/briefs/key-read.md)
- the run's packet.md, its answers.csv and its four pictures
- the help text of scripts/keyread.py

CLAUDE.md was also shown to the reader by the system. It holds no course content.

## Small faults (none affects a score as printed)

1. **s05-X78, exit-78 (page).** The wrong sum 500 + 8 + 2 is printed on a card with nothing to say it is wrong. The
   cue and the New sum box still make the task doable, and the card gives no answer away. Suggested change: label the
   card "This sum does not match."
2. **s05-W, key steps (data).** The page and directions say a zero or the agreed mark *may* go in an empty place. The
   key does not say how to score a cell left blank. Suggested change: add to the steps, "If a cell is blank, ask what
   belongs there before scoring it."
3. **s05-M-units, M-b-units, M-c-units, M-d-units, O-b-place, O-c-place (data).** The wrong sample describes the error
   and does not show a child's work. Suggested change: give work, such as "3 hundreds, 0 tens, 7 ones" for M-units.

## Reader's errors, limits and rules broken

- Own solving errors: none. Unsolved items: none.
- The first command was a joined one that read the briefs with `cat` and listed `_scratch/keyread/` before the rule
  against listing it had been read. It showed only the names of directions files.
- The whole unit was first packed as run math-grade-2-u05-20261222-1. The lead then corrected the job to `--changed`.
  That run's packet was never opened and the run was not closed.
- After reveal, two Grep searches were used on d089.md and d078.md, where the brief asks for the Read tool.
- Not checked: the other 45 check items, the key pages, whole day pages, sources, reuse in the ledger, and the
  full-read checks in step 6 of the brief.
