@echo off
set "PATH=C:\Users\Cory\AppData\Local\Packages\Claude_pzs8sxrjxfjjc\LocalCache\Roaming\npm;C:\Program Files\nodejs;%PATH%"
cd /d S:\CurioClass
C:\Users\Cory\AppData\Local\Programs\Python\Python313\python.exe -X utf8 _scratch\codex-night\night_reads.py --workers 6 --only progression --no-sync >> _scratch\codex-night\prog.out 2>&1
