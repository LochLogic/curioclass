STATUS: PASS
READER: gemini
Line: unit theater-grades-3-to-5 5

# Contributor Read: theater-grades-3-to-5 Unit 5 (Who, where, when)

## Findings

| # | Severity | Field | Finding |
|---|---|---|---|
| None | none | all | No FIRM or SOFT findings; all checks passed on cold read. |

## Counts
- FIRM: 0
- SOFT: 0

## Summary
Cold contributor read of `docs/courses/theater-grades-3-to-5/s05.md` (Days 65 to 80 (16 days)) against `docs/courses/theater-grades-3-to-5/frame.md`, `docs/courses/theater-grades-3-to-5/scope-and-sequence.md`, `data/plans/theater-grades-3-to-5/days.csv`, `docs/courses/arts/APPROACH.md`, and `AGENTS.md`.
- `python -X utf8 scripts/unitplan.py check theater-grades-3-to-5 --complete`: PASS (`s05.md`).
- `python -X utf8 scripts/plan_facts.py theater-grades-3-to-5 s05.md`: exit 0.

## For the layer above
- Proposed section breaks for >15-day unit: 5.1 (days 65 to 72, Given circumstances, hot seat, wayang jobs) and 5.2 (days 73 to 80, Run-review-rerun, critique card, checks, respond); days.csv left unchanged.

## For the layers below
- Author Curio Class unseen day 79 scene, given-circumstances/hot-seat/jobs/critique-protocol/rehearsal-log cards, and record sheet; sensitivity read on UNESCO/Indonesian wayang kulit sources first; verify 1924 My Life in Art scan and cpsc.gov in browser check.

## Checked
- Stanislavski 1924 public domain described, Indonesian wayang kulit UNESCO 2008 looking-only (no figure making or dalang imitation), hot seat invented characters only with pass option, director never touches actors, Field 5/6 A-F, Goal map, 18+ EN/ES family note, <=1600 words.

## Not checked
- 1924 My Life in Art full-text scan and cpsc.gov (browser check); safe-use rules and error register marked from memory.

<!-- read-hashes {"unit:theater-grades-3-to-5:5": {"docs/courses/theater-grades-3-to-5/s05.md": "84ce800dfc877c2e"}} -->
