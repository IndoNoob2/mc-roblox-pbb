[CmdletBinding()]
param(
    [string]$TempRoot = [System.IO.Path]::GetTempPath(),
    [switch]$KeepTempOnFailure
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$cpScr      = (Resolve-Path (Join-Path $PSScriptRoot '..\scripts\New-AtlasCheckpoint.ps1')).Path
$restoreScr = (Resolve-Path (Join-Path $PSScriptRoot '..\scripts\Restore-AtlasCheckpoint.ps1')).Path
$workDir    = Join-Path $TempRoot ("atlas_test_rb_{0}" -f [Guid]::NewGuid().ToString('N').Substring(0, 8))
$repoDir    = Join-Path $workDir 'repo'
$results    = New-Object System.Collections.Generic.List[object]

function Add-Check([string]$Name, [bool]$Passed, [string]$Detail) {
    $results.Add([ordered]@{ Name = $Name; Passed = $Passed; Detail = $Detail })
}

$failed = $false
try {
    New-Item -ItemType Directory -Force -Path $repoDir | Out-Null
    git -C $repoDir init -b atlas-rb-dev | Out-Null
    git -C $repoDir config user.email "test@local"
    git -C $repoDir config user.name "Test"
    Set-Content -Path (Join-Path $repoDir '.gitignore') -Value "SYSTEMS/GIT_MANAGER/logs/`n"
    Set-Content -Path (Join-Path $repoDir 'a.txt') -Value "a-v1"
    Set-Content -Path (Join-Path $repoDir 'b.txt') -Value "b-v1"
    git -C $repoDir add .gitignore a.txt b.txt | Out-Null
    git -C $repoDir commit -m "v1" | Out-Null

    & $cpScr -TaskID 'ATLAS-RB-100' -Path $repoDir -Json | Out-Null

    Set-Content -Path (Join-Path $repoDir 'a.txt') -Value "a-v2"
    Set-Content -Path (Join-Path $repoDir 'b.txt') -Value "b-v2"
    git -C $repoDir add a.txt b.txt | Out-Null
    git -C $repoDir commit -m "v2" | Out-Null
    $v2Hash = (git -C $repoDir rev-parse HEAD).Trim()

    # 1. Resolve by TaskID & Preview
    $r1 = (& $restoreScr -TaskID 'ATLAS-RB-100' -Mode Preview -Path $repoDir -Json | ConvertFrom-Json); $c1 = $LASTEXITCODE
    Add-Check 'ResolveByTaskIDAndPreview' ($c1 -eq 0 -and $r1.OperationStatus -eq 'PreviewOnly' -and $r1.CheckpointMetadataFound) "Exit=$c1 Meta=$($r1.CheckpointMetadataFound)"

    # 2. Resolve by Tag
    $r2 = (& $restoreScr -CheckpointTag 'checkpoint/ATLAS-RB-100' -Mode Preview -Path $repoDir -Json | ConvertFrom-Json); $c2 = $LASTEXITCODE
    Add-Check 'ResolveByTag' ($c2 -eq 0 -and $r2.TaskID -eq 'ATLAS-RB-100') "Exit=$c2"

    # 3. Authorization required
    $r3 = (& $restoreScr -TaskID 'ATLAS-RB-100' -Mode ScopedRestore -FilesInScope @('a.txt') -Path $repoDir -Json | ConvertFrom-Json); $c3 = $LASTEXITCODE
    Add-Check 'AuthorizationRequired' ($c3 -eq 7 -and $r3.OperationStatus -eq 'AuthorizationRequired') "Exit=$c3"

    # 4. Dirty tree rejection
    Set-Content -Path (Join-Path $repoDir 'keep.txt') -Value "user-work"
    $r4 = (& $restoreScr -TaskID 'ATLAS-RB-100' -Mode ScopedRestore -FilesInScope @('a.txt') -Authorize -Path $repoDir -Json | ConvertFrom-Json); $c4 = $LASTEXITCODE
    $userSafe = Test-Path (Join-Path $repoDir 'keep.txt')
    Remove-Item (Join-Path $repoDir 'keep.txt') -Force
    Add-Check 'DirtyTreeRejection' ($c4 -eq 1 -and $r4.OperationStatus -eq 'BlockedDirtyTree' -and $userSafe) "Exit=$c4 UserSafe=$userSafe"

    # 5. Scoped restore + unrelated file protection + verification
    $r5 = (& $restoreScr -TaskID 'ATLAS-RB-100' -Mode ScopedRestore -FilesInScope @('a.txt') -Authorize -Path $repoDir -Json | ConvertFrom-Json); $c5 = $LASTEXITCODE
    $aRestored = ((Get-Content (Join-Path $repoDir 'a.txt') -Raw).Trim() -eq 'a-v1')
    $bUntouched = ((Get-Content (Join-Path $repoDir 'b.txt') -Raw).Trim() -eq 'b-v2')
    Add-Check 'ScopedRestoreAndUnrelatedProtection' ($c5 -eq 0 -and $r5.VerificationResult -eq 'Verified' -and $aRestored -and $bUntouched -and $r5.CheckpointTagPreserved) "Exit=$c5 A=$aRestored B=$bUntouched"

    # 6. Full recovery preserving Git history
    git -C $repoDir add a.txt | Out-Null
    git -C $repoDir commit -m "Apply scoped restore" | Out-Null
    $r6 = (& $restoreScr -TaskID 'ATLAS-RB-100' -Mode FullRecovery -Authorize -Path $repoDir -Json | ConvertFrom-Json); $c6 = $LASTEXITCODE
    $bRestored = ((Get-Content (Join-Path $repoDir 'b.txt') -Raw).Trim() -eq 'b-v1')
    $historyIntact = ((git -C $repoDir log --format=%H) -contains $v2Hash)
    Add-Check 'FullRecoveryHistoryPreserved' ($c6 -eq 0 -and $r6.OperationStatus -eq 'FullRecoveryCompleted' -and $bRestored -and $historyIntact) "Exit=$c6 HistoryIntact=$historyIntact"

    # 7. Invalid checkpoint handling & rollback metadata validity
    $r7 = (& $restoreScr -TaskID 'ATLAS-MISSING-999' -Mode Preview -Path $repoDir -Json | ConvertFrom-Json); $c7 = $LASTEXITCODE
    $rbMeta = Get-Content (Join-Path $repoDir 'SYSTEMS\GIT_MANAGER\logs\rollback_history.json') -Raw | ConvertFrom-Json
    Add-Check 'InvalidCheckpointAndMetadataValidity' ($c7 -eq 6 -and @($rbMeta).Count -eq 2 -and $rbMeta[0].VerificationResult -eq 'Verified') "Exit=$c7 MetaCount=$(@($rbMeta).Count)"

    $failed = (@($results | Where-Object { -not $_.Passed }).Count -gt 0)
} finally {
    if ((-not $failed) -or (-not $KeepTempOnFailure)) {
        if (Test-Path $workDir) { Remove-Item -Recurse -Force $workDir -ErrorAction SilentlyContinue }
    }
}

$summary = [ordered]@{
    SuiteName = 'Test-RollbackProtection'
    Passed    = @($results | Where-Object { $_.Passed }).Count
    Failed    = @($results | Where-Object { -not $_.Passed }).Count
    Tests     = @($results.ToArray())
}
$summary | ConvertTo-Json -Depth 5
exit $(if ($summary.Failed -eq 0) { 0 } else { 1 })
