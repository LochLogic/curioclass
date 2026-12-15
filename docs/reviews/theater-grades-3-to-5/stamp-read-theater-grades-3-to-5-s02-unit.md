STATUS: PASS
READER: gemini
Line: unit theater-grades-3-to-5 2

# Contributor Read: theater-grades-3-to-5 Unit 2 (The actor's tools)

## Findings

| # | Severity | Field | Finding |
|---|---|---|---|
| None | none | all | No FIRM or SOFT findings; all checks passed on cold read. |

## Counts
- FIRM: 0
- SOFT: 0

## Summary
Cold contributor read of `docs/courses/theater-grades-3-to-5/s02.md` (Days 17 to 32 (16 days)) against `docs/courses/theater-grades-3-to-5/frame.md`, `docs/courses/theater-grades-3-to-5/scope-and-sequence.md`, `data/plans/theater-grades-3-to-5/days.csv`, `docs/courses/arts/APPROACH.md`, and `AGENTS.md`.
- `python -X utf8 scripts/unitplan.py check theater-grades-3-to-5 --complete`: PASS (`s02.md`).
- `python -X utf8 scripts/plan_facts.py theater-grades-3-to-5 s02.md`: exit 0.

## For the layer above
- Proposed section breaks for >15-day unit: 2.1 (days 17 to 24, Kyogen, exercise sets, Irwin, character map, response frame) and 2.2 (days 25 to 32, Two versions, critique, revision, checks, respond); days.csv left unchanged.

## For the layers below
- Author Curio Class two-line scripts, unseen day 31 scene, exercise-set/character-map/audience cards, and record sheet; sensitivity read on UNESCO/Japanese kyogen sources first (Hagi Daimyo free of drinking/harm); verify cpsc.gov in browser check.

## Checked
- Kyogen UNESCO 2008 / Hagi Daimyo pictures-only (no costume/mask/Japanese voice), Bill Irwin living as of December 2026 (Wikipedia), W.3.1 bridge frame on day 24, no paid-show assumption, no spinning past 3 turns, Field 5/6 A-F, Goal map, 18+ EN/ES family note, <=1600 words.

## Not checked
- cpsc.gov returned 403 (browser check); safe-use rules and error register marked from memory.

<!-- read-hashes {"unit:theater-grades-3-to-5:2": {"docs/courses/theater-grades-3-to-5/s02.md": "34b53d4b035a41db"}} -->
