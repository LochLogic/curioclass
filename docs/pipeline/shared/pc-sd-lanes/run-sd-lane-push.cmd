@echo off
rem The push of 2026-12-25 (docs/pipeline/shared/plan-docs/2026-12-25-codex-push-plan.md): math, ela, science, social-studies.
rem Codex reads its own section and fixes it (one fix round, then a last fix) before Claude's final read. Uncapped (Lemay, 2026-12-25:
rem "Start uncapped"): no lane waits for Claude. All CurioSD lanes use this file.
set "PATH=%LOCALAPPDATA%\Packages\Claude_pzs8sxrjxfjjc\LocalCache\Roaming\npm;C:\Program Files\nodejs;%PATH%"
set "CURIO_WRITE_EFFORT=high"
set "CURIO_CHECK_EFFORT=high"
set "CURIO_SOFT_FLOOR=2"
set "CURIO_LANE_READS=1"
set "CURIO_NARROW_READS=1"
set "CURIO_FIX_ROUNDS=1"
set "CURIO_FIX_PATIENCE=2"
set "CURIO_READ_PLANS=0"
set "CURIO_DAY_REWRITE=1"
set "CURIO_AHEAD=0"
set "CURIO_AHEAD_DAYS=0"
cd /d S:\CurioClass\_work\lanes\sd-%~1 || exit /b 1
if not exist build\lanes mkdir build\lanes
%LOCALAPPDATA%\Programs\Python\Python313\python.exe -X utf8 scripts\codex_lane.py run %~1 >> build\lanes\%~1.out 2>&1
