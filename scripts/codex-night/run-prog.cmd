@echo off
set "PATH=C:\Users\Cory\AppData\Local\Packages\Claude_pzs8sxrjxfjjc\LocalCache\Roaming\npm;C:\Program Files\nodejs;%PATH%"
cd /d S:\CurioClass
C:\Users\Cory\AppData\Local\Programs\Python\Python313\python.exe -X utf8 _scratch\codex-night\pc_sync.py >> _scratch\codex-night\sync.out 2>&1 || exit /b 1
C:\Users\Cory\AppData\Local\Programs\Python\Python313\python.exe -X utf8 _scratch\codex-night\night_reads.py --workers 2 --only progression --no-sync --loop 12 >> _scratch\codex-night\prog.out 2>&1
