@echo off
rem One Codex unit-plan lane (unit_lanes.py), run by the scheduled task CurioUnits-<lane>. Usage: run-unit-lane.cmd <lane> [courses]
rem Each lane runs in its own worktree, S:\CurioClass\_work\lanes\<lane>; STOP in S:\CurioClass\_scratch\unit-lanes stops every lane.
set "PATH=C:\Users\Cory\AppData\Local\Packages\Claude_pzs8sxrjxfjjc\LocalCache\Roaming\npm;C:\Program Files\nodejs;%PATH%"
set "COURSES=%~2"
if "%COURSES%"=="" set "COURSES=1"
cd /d S:\CurioClass\_work\lanes\%~1 || exit /b 1
if not exist _scratch\unit-lanes\%~1 mkdir _scratch\unit-lanes\%~1
C:\Users\Cory\AppData\Local\Programs\Python\Python313\python.exe -X utf8 scripts\codex-night\unit_lanes.py run %~1 --courses %COURSES% --stop-dir S:\CurioClass\_scratch\unit-lanes >> _scratch\unit-lanes\%~1\lane.out 2>&1
