@echo off
rem One Codex retrofit lane (scripts\codex_lane.py run retro-<subj>), run by the scheduled task CurioSD-retro-<subj>. Usage: run-retro-lane.cmd <subj>
rem Worktree S:\CurioClass\_work\lanes\retro-<subj>, branch lane/retro-<subj>. State: build\lanes\retro-<subj>\ there.
set "PATH=C:\Users\Cory\AppData\Local\Packages\Claude_pzs8sxrjxfjjc\LocalCache\Roaming\npm;C:\Program Files\nodejs;%PATH%"
set "CURIO_WRITE_EFFORT=high"
set "CURIO_CHECK_EFFORT=high"
set "CURIO_DATA_EFFORT=low"
cd /d S:\CurioClass\_work\lanes\retro-%~1 || exit /b 1
if not exist build\lanes mkdir build\lanes
C:\Users\Cory\AppData\Local\Programs\Python\Python313\python.exe -X utf8 scripts\codex_lane.py run retro-%~1 >> build\lanes\retro-%~1.out 2>&1
