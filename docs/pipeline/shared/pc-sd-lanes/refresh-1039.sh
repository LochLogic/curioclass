# Wait for sd-math to stop, un-mark math-kindergarten:020 (with a .bak copy), then restart math, science, social-studies, ela on main.
until powershell -c "(Get-ScheduledTask CurioSD-math).State" | grep -qv Running; do sleep 20; done
/c/Users/Cory/AppData/Local/Programs/Python/Python313/python.exe C:/Users/Cory/AppData/Local/Temp/claude/s/579959371256/scratchpad/unmark.py math math-kindergarten 999 20
powershell -NoProfile -ExecutionPolicy Bypass -File S:/CurioClass/_scratch/sd-lanes/start-lanes.ps1 -Lanes math,science,social-studies,ela
