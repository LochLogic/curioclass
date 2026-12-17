# After PR 1058 merges: restart the six elective unit lanes on main; when sd-math stops, restart math on main.
cd /s/CurioClass
until [ "$(gh pr view 1058 --json state --jq .state)" = "MERGED" ]; do sleep 60; done
echo "$(date +%H:%M:%S) 1058 merged"
powershell -NoProfile -ExecutionPolicy Bypass -File S:/CurioClass/_scratch/unit-lanes/start-unit-lanes.ps1 -Lanes precalc,calc,stats,ess,envsci,psych
touch /s/CurioClass/_work/lanes/sd-math/build/lanes/math/STOP; echo "$(date +%H:%M:%S) math STOP placed"
until powershell -c "(Get-ScheduledTask CurioSD-math).State" | grep -qv Running; do sleep 20; done
powershell -NoProfile -ExecutionPolicy Bypass -File S:/CurioClass/_scratch/sd-lanes/start-lanes.ps1 -Lanes math
