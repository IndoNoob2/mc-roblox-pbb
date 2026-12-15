[CmdletBinding()]
param(
    [string]$TempRoot = [System.IO.Path]::GetTempPath(),
    [switch]$KeepTempOnFailure
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$histScr = (Resolve-Path (Join-Path $PSScriptRoot '..\scripts\Get-AtlasGitHistory.ps1')).Path
$cpScr   = (Resolve-Path (Join-Path $PSScriptRoot '..\scripts\New-AtlasCheckpoint.ps1')).Path
$workDir = Join-Path $TempRoot ("atlas_test_hist_{0}" -f [Guid]::NewGuid().ToString('N').Substring(0, 8))
$repoDir = Join-Path $workDir 'repo'
$results = New-Object System.Collections.Generic.List[object]

function Add-Check([string]$Name, [bool]$Passed, [string]$Detail) {
    $results.Add([ordered]@{ Name = $Name; Passed = $Passed; Detail = $Detail })
}

$failed = $false
try {
    New-Item -ItemType Directory -Force -Path $repoDir | Out-Null
    git -C $repoDir init -b atlas-hist-dev | Out-Null
    git -C $repoDir config user.email "test@local"
    git -C $repoDir config user.name "Test"
    Set-Content -Path (Join-Path $repoDir '.gitignore') -Value "SYSTEMS/GIT_MANAGER/logs/checkpoints.json`n"
    Set-Content -Path (Join-Path $repoDir 'a.txt') -Value "a1"
    git -C $repoDir add .gitignore a.txt | Out-Null
    git -C $repoDir commit -m "[ATLAS-H-001] First task" | Out-Null
    $h1 = (git -C $repoDir rev-parse HEAD).Trim()

    & $cpScr -TaskID 'ATLAS-H-001' -Path $repoDir -Json | Out-Null

    Set-Content -Path (Join-Path $repoDir 'b.txt') -Value "b1"
    git -C $repoDir add b.txt | Out-Null
    git -C $repoDir commit -m "[ATLAS-H-002] Second task" | Out-Null
    $h2 = (git -C $repoDir rev-parse HEAD).Trim()

    # 1. Recent commit history
    $r1 = (& $histScr -Path $repoDir -Limit 5 -Json | ConvertFrom-Json); $c1 = $LASTEXITCODE
    Add-Check 'RecentCommitHistory' ($c1 -eq 0 -and @($r1.Commits).Count -eq 2) "Exit=$c1 Count=$(@($r1.Commits).Count)"

    # 2. Task ID filtering
    $r2 = (& $histScr -Path $repoDir -TaskID 'ATLAS-H-001' -Json | ConvertFrom-Json); $c2 = $LASTEXITCODE
    Add-Check 'TaskIDFiltering' ($c2 -eq 0 -and @($r2.Commits).Count -eq 1 -and $r2.Commits[0].CommitHash -eq $h1) "Exit=$c2 Count=$(@($r2.Commits).Count)"

    # 3. Changed files in selected commit
    $r3 = (& $histScr -Path $repoDir -CommitHash $h2 -Json | ConvertFrom-Json); $c3 = $LASTEXITCODE
    $hasB = (@($r3.SelectedCommit.ChangedFiles | Where-Object { $_.Path -eq 'b.txt' }).Count -eq 1)
    Add-Check 'CommitFileListing' ($c3 -eq 0 -and $hasB) "Exit=$c3 HasB=$hasB"

    # 4. Checkpoint listing & resolution
    $r4 = (& $histScr -Path $repoDir -ListCheckpoints -ResolveCheckpoint 'ATLAS-H-001' -Json | ConvertFrom-Json); $c4 = $LASTEXITCODE
    Add-Check 'CheckpointLookupAndResolve' ($c4 -eq 0 -and @($r4.Checkpoints).Count -eq 1 -and $r4.ResolvedCheckpoint.CommitHash -eq $h1) "Exit=$c4 Match=$($r4.ResolvedCheckpoint.CommitHash -eq $h1)"

    $failed = (@($results | Where-Object { -not $_.Passed }).Count -gt 0)
} finally {
    if ((-not $failed) -or (-not $KeepTempOnFailure)) {
        if (Test-Path $workDir) { Remove-Item -Recurse -Force $workDir -ErrorAction SilentlyContinue }
    }
}

$summary = [ordered]@{
    SuiteName = 'Test-HistoryHelper'
    Passed    = @($results | Where-Object { $_.Passed }).Count
    Failed    = @($results | Where-Object { -not $_.Passed }).Count
    Tests     = @($results.ToArray())
}
$summary | ConvertTo-Json -Depth 5
exit $(if ($summary.Failed -eq 0) { 0 } else { 1 })
