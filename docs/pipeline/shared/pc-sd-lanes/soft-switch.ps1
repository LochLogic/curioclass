# Soft switch of every Codex lane to new env (effort high): STOP each lane in its own folder, and when its task has
# ended, remove STOP, merge origin/main into its worktree if clean, and start it again; at most one start a minute.
$sd    = 'math','science','social-studies','ela','library','computer-science','health','physical-education','sel','eld','cte'
$units = 'cs','health','pe','sel','eld'
$lanes = @()
foreach ($l in $sd)    { $lanes += [pscustomobject]@{ Task="CurioSD-$l";    Dir="S:\CurioClass\_work\lanes\sd-$l"; Stop="S:\CurioClass\_work\lanes\sd-$l\build\lanes\$l\STOP"; Done=$false } }
foreach ($l in $units) { $lanes += [pscustomobject]@{ Task="CurioUnits-$l"; Dir="S:\CurioClass\_work\lanes\$l";    Stop="S:\CurioClass\_work\lanes\$l\_scratch\unit-lanes\$l\STOP"; Done=$false } }
function Write-Log($m) { "$(Get-Date -Format 'HH:mm:ss') $m" }
foreach ($x in $lanes) { New-Item -ItemType File -Force $x.Stop | Out-Null }
Write-Log "STOP placed in $($lanes.Count) lanes"
$lastStart = [datetime]::MinValue
while ($lanes | Where-Object { -not $_.Done }) {
    foreach ($x in $lanes | Where-Object { -not $_.Done }) {
        if ((Get-ScheduledTask -TaskName $x.Task).State -eq 'Running') { continue }
        $wait = 60 - ((Get-Date) - $lastStart).TotalSeconds
        if ($wait -gt 0) { Start-Sleep -Seconds ([int]$wait + 1) }
        Remove-Item $x.Stop -ErrorAction SilentlyContinue
        git -C $x.Dir fetch origin main --quiet 2>$null
        $dirty = git -C $x.Dir status --porcelain --untracked-files=no
        if (-not $dirty) {
            $out = git -C $x.Dir merge --no-edit origin/main 2>&1
            if ($LASTEXITCODE -ne 0) { git -C $x.Dir merge --abort 2>$null; Write-Log "$($x.Task): merge of main failed, aborted, left as it was" }
            else { Write-Log "$($x.Task): main merged" }
        } else { Write-Log "$($x.Task): tracked changes present, main not merged: $($dirty -join '; ')" }
        Start-ScheduledTask -TaskName $x.Task
        $lastStart = Get-Date
        $x.Done = $true
        Write-Log "$($x.Task): restarted"
    }
    Start-Sleep -Seconds 20
}
Write-Log "all lanes restarted"
