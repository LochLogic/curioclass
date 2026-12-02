@echo off
if not exist "S:\CurioClass\_scratch\codex-tmp\lane-math" mkdir "S:\CurioClass\_scratch\codex-tmp\lane-math"
set "TEMP=S:\CurioClass\_scratch\codex-tmp\lane-math"
set "TMP=S:\CurioClass\_scratch\codex-tmp\lane-math"
set "PATH=C:\Users\Cory\AppData\Local\Packages\Claude_pzs8sxrjxfjjc\LocalCache\Roaming\npm;C:\Program Files\nodejs;C:\Program Files\Git\cmd;%PATH%"
cd /d S:\CurioClass-write-math
git fetch -q origin main && git merge -q --ff-only origin/main >> lane.out 2>&1
C:\Users\Cory\AppData\Local\Programs\Python\Python313\python.exe -X utf8 scripts\section_run.py draft math >> lane.out 2>&1
