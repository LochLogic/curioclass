# Creates the eleven CurioSD-<lane> scheduled tasks (scripts\codex_lane.py, the waterfall run) and starts them one minute apart.
# Modeled on _scratch\unit-lanes\make-lane-tasks.ps1. Run as Lemay (no admin):  powershell -ExecutionPolicy Bypass -File S:\CurioClass\_scratch\sd-lanes\make-sd-tasks.ps1
$user  = "$env:USERDOMAIN\$env:USERNAME"
$lanes = 'math','science','social-studies','ela','library','computer-science','health','physical-education','sel','eld','cte'
foreach ($l in $lanes) {
    $a = New-ScheduledTaskAction -Execute 'cmd.exe' -Argument "/c S:\CurioClass\_scratch\sd-lanes\run-sd-lane.cmd $l" -WorkingDirectory "S:\CurioClass\_work\lanes\sd-$l"
    $t = New-ScheduledTaskTrigger -AtLogOn -User $user
    $s = New-ScheduledTaskSettingsSet -ExecutionTimeLimit ([TimeSpan]::Zero) -MultipleInstances IgnoreNew -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries
    $p = New-ScheduledTaskPrincipal -UserId $user -LogonType Interactive -RunLevel Limited
    Register-ScheduledTask -TaskName "CurioSD-$l" -Action $a -Trigger $t -Settings $s -Principal $p -Force | Out-Null
    "made CurioSD-$l"
}
foreach ($l in $lanes) {
    Start-ScheduledTask -TaskName "CurioSD-$l"
    "started CurioSD-$l at $(Get-Date -Format T)"
    if ($l -ne $lanes[-1]) { Start-Sleep -Seconds 60 }
}
