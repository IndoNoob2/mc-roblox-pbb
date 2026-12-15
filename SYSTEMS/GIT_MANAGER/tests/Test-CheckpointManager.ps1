[CmdletBinding()]
param(
    [string]$TempRoot = [System.IO.Path]::GetTempPath(),
    [switch]$KeepTempOnFailure
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$scriptPath = (Resolve-Path (Join-Path $PSScriptRoot '..\scripts\New-AtlasCheckpoint.ps1')).Path
$workDir = Join-Path $TempRoot ("atlas_test_cp_{0}" -f [Guid]::NewGuid().ToString('N').Substring(0, 8))
$repoDir = Join-Path $workDir 'repo'
$nonRepo = Join-Path $workDir 'nonrepo'
$results = New-Object System.Collections.Generic.List[object]

function Add-Check([string]$Name, [bool]$Passed, [string]$Detail) {
    $results.Add([ordered]@{ Name = $Name; Passed = $Passed; Detail = $Detail })
}

$failed = $false
try {
    New-Item -ItemType Directory -Force -Path $repoDir, $nonRepo | Out-Null
    git -C $repoDir init -b atlas-cp-dev | Out-Null
    git -C $repoDir config user.email "test@local"
    git -C $repoDir config user.name "Test"
    Set-Content -Path (Join-Path $repoDir '.gitignore') -Value "SYSTEMS/GIT_MANAGER/logs/checkpoints.json`n"
    Set-Content -Path (Join-Path $repoDir 'file.txt') -Value "v1"
    git -C $repoDir add .gitignore file.txt | Out-Null
    git -C $repoDir commit -m "v1" | Out-Null
    $head1 = (git -C $repoDir rev-parse HEAD).Trim()

    # 1. Clean checkpoint creation + tag verification
    $r1 = (& $scriptPath -TaskID 'ATLAS-T-CP1' -Path $repoDir -Json | ConvertFrom-Json); $c1 = $LASTEXITCODE
    $tagTarget = (git -C $repoDir rev-list -n 1 'checkpoint/ATLAS-T-CP1').Trim()
    Add-Check 'CleanCheckpointAndTagVerify' ($c1 -eq 0 -and $r1.TagVerified -and $tagTarget -eq $head1) "Exit=$c1 Verified=$($r1.TagVerified)"

    # 2. Metadata preservation on second checkpoint
    Set-Content -Path (Join-Path $repoDir 'file.txt') -Value "v2"
    git -C $repoDir add file.txt | Out-Null
    git -C $repoDir commit -m "v2" | Out-Null
    $r2 = (& $scriptPath -TaskID 'ATLAS-T-CP2' -Path $repoDir -Json | ConvertFrom-Json); $c2 = $LASTEXITCODE
    $metaPath = Join-Path $repoDir 'SYSTEMS\GIT_MANAGER\logs\checkpoints.json'
    $meta = Get-Content -LiteralPath $metaPath -Raw | ConvertFrom-Json
    Add-Check 'MetadataPreservation' ($c2 -eq 0 -and @($meta).Count -eq 2 -and $meta[0].TaskID -eq 'ATLAS-T-CP1' -and $meta[1].TaskID -eq 'ATLAS-T-CP2') "Exit=$c2 Records=$(@($meta).Count)"

    # 3. Duplicate Task ID rejection
    $r3 = (& $scriptPath -TaskID 'ATLAS-T-CP1' -Path $repoDir -Json | ConvertFrom-Json); $c3 = $LASTEXITCODE
    Add-Check 'DuplicateTaskIDRejection' ($c3 -eq 6 -and $r3.CheckpointStatus -eq 'DuplicateCheckpoint') "Exit=$c3 Status=$($r3.CheckpointStatus)"

    # 4. Dirty repo rejection (preserves user work)
    Set-Content -Path (Join-Path $repoDir 'file.txt') -Value "v2-dirty"
    $r4 = (& $scriptPath -TaskID 'ATLAS-T-CP3' -Path $repoDir -Json | ConvertFrom-Json); $c4 = $LASTEXITCODE
    $userKept = ((Get-Content (Join-Path $repoDir 'file.txt') -Raw).Trim() -eq 'v2-dirty')
    Add-Check 'DirtyTreeRejectionAndPreservation' ($c4 -eq 1 -and $r4.CheckpointStatus -eq 'BlockedDirtyTree' -and $userKept) "Exit=$c4 UserKept=$userKept"

    # 5. Invalid repo handling
    $r5 = (& $scriptPath -TaskID 'ATLAS-T-CP4' -Path $nonRepo -Json | ConvertFrom-Json); $c5 = $LASTEXITCODE
    Add-Check 'InvalidRepoHandling' ($c5 -eq 3 -and $r5.CheckpointStatus -eq 'InvalidRepository') "Exit=$c5 Status=$($r5.CheckpointStatus)"

    $failed = (@($results | Where-Object { -not $_.Passed }).Count -gt 0)
} finally {
    if ((-not $failed) -or (-not $KeepTempOnFailure)) {
        if (Test-Path $workDir) { Remove-Item -Recurse -Force $workDir -ErrorAction SilentlyContinue }
    }
}

$summary = [ordered]@{
    SuiteName = 'Test-CheckpointManager'
    Passed    = @($results | Where-Object { $_.Passed }).Count
    Failed    = @($results | Where-Object { -not $_.Passed }).Count
    Tests     = @($results.ToArray())
}
$summary | ConvertTo-Json -Depth 5
exit $(if ($summary.Failed -eq 0) { 0 } else { 1 })
