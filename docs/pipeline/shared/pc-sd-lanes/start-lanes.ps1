# Start stopped CurioSD lanes one by one, a minute apart: wait until the task is not Running,
# merge origin/main into the lane's worktree (only when it has no tracked changes), remove STOP, start.
# Usage: start-lanes.ps1 -Lanes science,social-studies
param([string[]]$Lanes)
$Lanes = $Lanes | ForEach-Object { $_ -split ',' } | Where-Object { $_ }
function Write-Log($m) { "$(Get-Date -Format HH:mm:ss) $m" }
$first = $true
foreach ($l in $Lanes) {
    $task = "CurioSD-$l"; $w = "S:\CurioClass\_work\lanes\sd-$l"; $stop = "$w\build\lanes\$l\STOP"
    while ((Get-ScheduledTask -TaskName $task).State -eq 'Running') { Start-Sleep -Seconds 20 }
    if (-not $first) { Start-Sleep -Seconds 60 }
    $first = $false
    if (git -C $w status --porcelain --untracked-files=no) { Write-Log "${task}: tracked changes, not merged or started"; continue }
    git -C $w fetch -q origin main
    git -C $w merge --no-edit -q FETCH_HEAD
    if ($LASTEXITCODE) { git -C $w merge --abort; Write-Log "${task}: merge conflict, aborted, not started"; continue }
    Write-Log "${task}: main merged ($(git -C $w log --oneline -1))"
    Remove-Item $stop -ErrorAction SilentlyContinue
    Start-ScheduledTask -TaskName $task
    Write-Log "${task}: started"
}
