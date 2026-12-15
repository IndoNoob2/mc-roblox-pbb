[CmdletBinding()]
param(
    [string]$TempRoot = [System.IO.Path]::GetTempPath(),
    [switch]$KeepTempOnFailure
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$scriptPath = (Resolve-Path (Join-Path $PSScriptRoot '..\scripts\Get-AtlasGitStatus.ps1')).Path
$workDir = Join-Path $TempRoot ("atlas_test_status_{0}" -f [Guid]::NewGuid().ToString('N').Substring(0, 8))
$repoDir = Join-Path $workDir 'repo with spaces'
$nonRepo = Join-Path $workDir 'nonrepo'
$results = New-Object System.Collections.Generic.List[object]

function Add-Check([string]$Name, [bool]$Passed, [string]$Detail) {
    $results.Add([ordered]@{ Name = $Name; Passed = $Passed; Detail = $Detail })
}

$failed = $false
try {
    New-Item -ItemType Directory -Force -Path $repoDir, $nonRepo | Out-Null
    git -C $repoDir init -b atlas-status-branch | Out-Null
    git -C $repoDir config user.email "test@local"
    git -C $repoDir config user.name "Test"
    Set-Content -Path (Join-Path $repoDir 'tracked.txt') -Value "v1"
    git -C $repoDir add tracked.txt | Out-Null
    git -C $repoDir commit -m "init" | Out-Null

    # 1. Clean repo + non-main branch + spaces in path
    $r1 = (& $scriptPath -Path $repoDir -Json | ConvertFrom-Json); $c1 = $LASTEXITCODE
    Add-Check 'CleanRepositoryDetection' ($c1 -eq 0 -and $r1.WorkingTreeStatus -eq 'Clean' -and $r1.Branch -eq 'atlas-status-branch') "Exit=$c1 Status=$($r1.WorkingTreeStatus) Branch=$($r1.Branch)"

    # 2. Modified + untracked + staged + deleted detection
    Set-Content -Path (Join-Path $repoDir 'tracked.txt') -Value "v2"
    Set-Content -Path (Join-Path $repoDir 'new file.txt') -Value "untracked"
    Set-Content -Path (Join-Path $repoDir 'staged.txt') -Value "staged"
    git -C $repoDir add staged.txt | Out-Null
    $r2 = (& $scriptPath -Path $repoDir -FilesInScope @('tracked.txt') -Json | ConvertFrom-Json); $c2 = $LASTEXITCODE
    $ok2 = ($c2 -eq 1 -and $r2.WorkingTreeStatus -eq 'Dirty' -and ($r2.ModifiedFiles -contains 'tracked.txt') -and ($r2.UntrackedFiles -contains 'new file.txt') -and ($r2.StagedFiles -contains 'staged.txt') -and ($r2.OutOfScopeFiles.Count -ge 2))
    Add-Check 'DirtyAndScopeDetection' $ok2 "Exit=$c2 Count=$($r2.UncommittedChangeCount) OOS=$($r2.OutOfScopeFiles.Count)"

    # 3. Merge conflict detection
    $conflictRepo = Join-Path $workDir 'conflict-repo'
    New-Item -ItemType Directory -Force -Path $conflictRepo | Out-Null
    git -C $conflictRepo init -b main-c | Out-Null
    git -C $conflictRepo config user.email "test@local"
    git -C $conflictRepo config user.name "Test"
    Set-Content -Path (Join-Path $conflictRepo 'c.txt') -Value "base"
    git -C $conflictRepo add c.txt | Out-Null
    git -C $conflictRepo commit -m "base" | Out-Null
    git -C $conflictRepo checkout -b side | Out-Null
    Set-Content -Path (Join-Path $conflictRepo 'c.txt') -Value "side"
    git -C $conflictRepo add c.txt | Out-Null
    git -C $conflictRepo commit -m "side" | Out-Null
    git -C $conflictRepo checkout main-c | Out-Null
    Set-Content -Path (Join-Path $conflictRepo 'c.txt') -Value "main-change"
    git -C $conflictRepo add c.txt | Out-Null
    git -C $conflictRepo commit -m "main-change" | Out-Null
    $prevPref = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
    git -C $conflictRepo merge side 2>&1 | Out-Null
    $ErrorActionPreference = $prevPref
    $r3 = (& $scriptPath -Path $conflictRepo -Json | ConvertFrom-Json); $c3 = $LASTEXITCODE
    Add-Check 'MergeConflictDetection' ($c3 -eq 2 -and $r3.HasMergeConflicts -and ($r3.ConflictedFiles -contains 'c.txt')) "Exit=$c3 Conflicts=$($r3.HasMergeConflicts)"

    # 4. Invalid repository handling
    $r4 = (& $scriptPath -Path $nonRepo -Json | ConvertFrom-Json); $c4 = $LASTEXITCODE
    Add-Check 'InvalidRepositoryHandling' ($c4 -eq 3 -and -not $r4.IsGitRepository) "Exit=$c4 IsGit=$($r4.IsGitRepository)"

    $failed = (@($results | Where-Object { -not $_.Passed }).Count -gt 0)
} finally {
    if ((-not $failed) -or (-not $KeepTempOnFailure)) {
        if (Test-Path $workDir) { Remove-Item -Recurse -Force $workDir -ErrorAction SilentlyContinue }
    }
}

$summary = [ordered]@{
    SuiteName = 'Test-GitStatusMonitor'
    Passed    = @($results | Where-Object { $_.Passed }).Count
    Failed    = @($results | Where-Object { -not $_.Passed }).Count
    Tests     = @($results.ToArray())
}
$summary | ConvertTo-Json -Depth 5
exit $(if ($summary.Failed -eq 0) { 0 } else { 1 })
