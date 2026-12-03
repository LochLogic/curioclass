@echo off
set "PATH=C:\Users\Cory\AppData\Local\Packages\Claude_pzs8sxrjxfjjc\LocalCache\Roaming\npm;C:\Program Files\nodejs;%PATH%"
cd /d S:\CurioClass
C:\Users\Cory\AppData\Local\Programs\Python\Python313\python.exe -X utf8 _scratch\codex-night\fix_pool.py --workers 6 >> _scratch\codex-night\fix.out 2>&1
