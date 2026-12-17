<!-- claude-projects-attribution: {"github_login":"LochLogic"} -->
_Requested by **Lemay** · [project thread](https://claude.ai/code/project/chan_013YavbowNTiiy77YnsPD5po?thread=cmsg_013YavbowNTiiy77YnsPD5poBiU6x6VRmngH2UeSVwjtM4)_

No issue (lead work).

## What changed

Math grade 1 green climb, paused partway for the day template redraft (Lemay, 2026-12-14).

- Section plans rewritten for units 3 to 8 (units 1 and 2 from the Codex lane's sec jobs, cherry-picked from lane/math).
- Unit data aligned to the plans for all 8 units; `scored` column added to materials.csv.
- Days 1 to 107 written (including course check days 93 to 95). Days 108 to 160 not written.
- Claude final reads filed: units 1, 2 and 4 sections and days pass; unit 3 passes except days 45 to 49 (re-read pending after a data fix) and section 4.1 needs a delta read after a key page fix.
- Key reads: units 1 and 2 pass (46/46, 55/55).
- scripts/lesson.py: a first part named Retrieval counts as the warm-up, and the opening is found by the part days.csv `opens` names (a return or strip before it no longer breaks the minutes check).

Do not merge yet: the day template may change, which could mean rewriting the days.

## Checks run
- [x] `python -X utf8 scripts/gate.py --course math-grade-1` (run by every job)
- [ ] `python scripts/check_safety.py`

## Files changed are all in the issue's scope
- [x] yes (math-grade-1 only, plus scripts/lesson.py)

## AI tools used
Claude (cloud subagents for writing, final reads and key reads).

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01QUhvMEXYwRjBkx6djDnS77
