# After PR 1058 merges: restart the six elective unit lanes on main; when sd-math stops, un-mark math 020 and restart math on main.
cd /s/CurioClass
until [ "$(gh pr view 1058 --json state --jq .state)" = "MERGED" ]; do sleep 60; done
echo "$(date +%H:%M:%S) 1058 merged"
powershell -NoProfile -ExecutionPolicy Bypass -File S:/CurioClass/_scratch/unit-lanes/start-unit-lanes.ps1 -Lanes precalc,calc,stats,ess,envsci,psych
until powershell -c "(Get-ScheduledTask CurioSD-math).State" | grep -qv Running; do sleep 20; done
/c/Users/Cory/AppData/Local/Programs/Python/Python313/python.exe C:/Users/Cory/AppData/Local/Temp/claude/s/579959371256/scratchpad/unmark.py math math-kindergarten 999 20
powershell -NoProfile -ExecutionPolicy Bypass -File S:/CurioClass/_scratch/sd-lanes/start-lanes.ps1 -Lanes math
