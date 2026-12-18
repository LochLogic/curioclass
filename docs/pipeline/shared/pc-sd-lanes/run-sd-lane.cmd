@echo off
rem One Codex sections-and-days lane (scripts\codex_lane.py), run by the scheduled task CurioSD-<lane>. Usage: run-sd-lane.cmd <lane>
rem Each lane runs in its own worktree, S:\CurioClass\_work\lanes\sd-<lane>, branch lane/<lane>. State: build\lanes\<lane>\ there.
set "PATH=C:\Users\Cory\AppData\Local\Packages\Claude_pzs8sxrjxfjjc\LocalCache\Roaming\npm;C:\Program Files\nodejs;%PATH%"
set "CURIO_WRITE_EFFORT=high"
set "CURIO_CHECK_EFFORT=high"
cd /d S:\CurioClass\_work\lanes\sd-%~1 || exit /b 1
if not exist build\lanes mkdir build\lanes
C:\Users\Cory\AppData\Local\Programs\Python\Python313\python.exe -X utf8 scripts\codex_lane.py run %~1 >> build\lanes\%~1.out 2>&1
