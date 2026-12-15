[CmdletBinding()]
param(
    [string]$TempRoot = [System.IO.Path]::GetTempPath(),
    [switch]$KeepTempOnFailure
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$scriptsDir = (Resolve-Path (Join-Path $PSScriptRoot '..\scripts')).Path
$statusScr  = Join-Path $scriptsDir 'Get-AtlasGitStatus.ps1'
$cpScr      = Join-Path $scriptsDir 'New-AtlasCheckpoint.ps1'
$commitScr  = Join-Path $scriptsDir 'New-AtlasCommit.ps1'
$histScr    = Join-Path $scriptsDir 'Get-AtlasGitHistory.ps1'
$restoreScr = Join-Path $scriptsDir 'Restore-AtlasCheckpoint.ps1'
$qaScr      = Join-Path $scriptsDir 'Test-AtlasQAGate.ps1'

$workDir = Join-Path $TempRoot ("atlas_test_int_{0}" -f [Guid]::NewGuid().ToString('N').Substring(0, 8))
$results = New-Object System.Collections.Generic.List[object]

function Add-Check([string]$Name, [bool]$Passed, [string]$Detail) {
    $results.Add([ordered]@{ Name = $Name; Passed = $Passed; Detail = $Detail })
}

function New-TempRepo([string]$Name) {
    $dir = Join-Path $workDir $Name
    New-Item -ItemType Directory -Force -Path $dir | Out-Null
    git -C $dir init -b atlas-int | Out-Null
    git -C $dir config user.email "test@local"
    git -C $dir config user.name "Test"
    Set-Content -Path (Join-Path $dir '.gitignore') -Value "SYSTEMS/GIT_MANAGER/logs/`n"
    Set-Content -Path (Join-Path $dir 'core.txt') -Value "v1"
    Set-Content -Path (Join-Path $dir 'other.txt') -Value "other-v1"
    git -C $dir add .gitignore core.txt other.txt | Out-Null
    git -C $dir commit -m "Initial" | Out-Null
    return $dir
}

function Write-QAReport([string]$Path, [string]$Tid, [string]$Verdict, [string]$ReqStatus) {
@"
# QA Review: $Tid

- **Task ID:** $Tid
- **Reviewed report / diff:** working tree
- **Reviewer:** Free AI (QA Analyst)
- **QA Verdict:** $Verdict

## Requirement Check

| Requirement / Acceptance Criterion | Status | Evidence Type |
| --- | --- | --- |
| Task deliverable verified | $ReqStatus | Test Output |

## Evidence Audit
- **Verified results:** Verified via isolated test
- **Unverified claims:** None
- **Scope check:** Yes

## Findings

| ID | Severity | Finding | Required Action |
| --- | --- | --- | --- |
| QA-01 | None | None | None |

## Verdict Rationale
- Integration test report.
"@ | Set-Content -Path $Path -Encoding UTF8
}

$failed = $false
try {
    New-Item -ItemType Directory -Force -Path $workDir | Out-Null
    $qaDir = Join-Path $workDir 'qa_reports'
    New-Item -ItemType Directory -Force -Path $qaDir | Out-Null

    # SCENARIO A — Successful Task
    $repoA = New-TempRepo 'scenario_a'
    $sA = (& $statusScr -Path $repoA -Json | ConvertFrom-Json); $cSa = $LASTEXITCODE
    $cpA = (& $cpScr -TaskID 'ATLAS-INT-A' -Path $repoA -Json | ConvertFrom-Json); $cCpa = $LASTEXITCODE
    Set-Content -Path (Join-Path $repoA 'core.txt') -Value "v2-approved"
    $qaAFile = Join-Path $qaDir 'qa_a.md'
    Write-QAReport $qaAFile 'ATLAS-INT-A' 'Approved' 'Met'
    $qaA = (& $qaScr -TaskID 'ATLAS-INT-A' -QAReportPath $qaAFile -FilesInScope @('core.txt') -Path $repoA -Json | ConvertFrom-Json); $cQaa = $LASTEXITCODE
    $cmA = (& $commitScr -TaskID 'ATLAS-INT-A' -CommitMessage 'Update core' -FilesInScope @('core.txt') -QAReportPath $qaAFile -Approve -Path $repoA -Json | ConvertFrom-Json); $cCma = $LASTEXITCODE
    $hA = (& $histScr -TaskID 'ATLAS-INT-A' -ResolveCheckpoint 'ATLAS-INT-A' -Path $repoA -Json | ConvertFrom-Json); $cHa = $LASTEXITCODE
    $okA = ($cSa -eq 0 -and $cCpa -eq 0 -and $cQaa -eq 0 -and $cCma -eq 0 -and $cHa -eq 0 -and @($hA.Commits).Count -eq 1 -and $hA.ResolvedCheckpoint.CommitHash -eq $cpA.CommitHash)
    Add-Check 'ScenarioA_SuccessfulTask' $okA "Status=$cSa CP=$cCpa QA=$cQaa Commit=$cCma Hist=$cHa"

    # SCENARIO B — Failed QA
    $repoB = New-TempRepo 'scenario_b'
    & $cpScr -TaskID 'ATLAS-INT-B' -Path $repoB -Json | Out-Null
    Set-Content -Path (Join-Path $repoB 'core.txt') -Value "v2-needs-work"
    $qaBFile = Join-Path $qaDir 'qa_b.md'
    Write-QAReport $qaBFile 'ATLAS-INT-B' 'Needs Revision' 'Partial'
    $qaB = (& $qaScr -TaskID 'ATLAS-INT-B' -QAReportPath $qaBFile -FilesInScope @('core.txt') -Path $repoB -Json | ConvertFrom-Json); $cQab = $LASTEXITCODE
    $cmB = (& $commitScr -TaskID 'ATLAS-INT-B' -CommitMessage 'Should block' -FilesInScope @('core.txt') -QAReportPath $qaBFile -Approve -Path $repoB -Json | ConvertFrom-Json); $cCmb = $LASTEXITCODE
    Add-Check 'ScenarioB_FailedQABlocksCommit' ($cQab -eq 1 -and $cCmb -eq 9 -and $cmB.CommitStatus -eq 'BlockedByQAGate') "QA=$cQab Commit=$cCmb"

    # SCENARIO C — Out-of-Scope Changes
    $repoC = New-TempRepo 'scenario_c'
    & $cpScr -TaskID 'ATLAS-INT-C' -Path $repoC -Json | Out-Null
    Set-Content -Path (Join-Path $repoC 'core.txt') -Value "approved-edit"
    Set-Content -Path (Join-Path $repoC 'other.txt') -Value "unrelated-edit"
    $cmC = (& $commitScr -TaskID 'ATLAS-INT-C' -CommitMessage 'Scoped only' -FilesInScope @('core.txt') -Approve -Path $repoC -Json | ConvertFrom-Json); $cCmc = $LASTEXITCODE
    $otherStillDirty = ((Get-Content (Join-Path $repoC 'other.txt') -Raw).Trim() -eq 'unrelated-edit') -and ($cmC.RemainingChanges -contains 'other.txt')
    Add-Check 'ScenarioC_OutOfScopeUntouched' ($cCmc -eq 0 -and ($cmC.CommittedFiles -contains 'core.txt') -and (-not ($cmC.CommittedFiles -contains 'other.txt')) -and $otherStillDirty) "Commit=$cCmc Remaining=$($cmC.RemainingChanges -join ',')"

    # SCENARIO D — Protected Rollback
    $repoD = New-TempRepo 'scenario_d'
    & $cpScr -TaskID 'ATLAS-INT-D' -Path $repoD -Json | Out-Null
    Set-Content -Path (Join-Path $repoD 'core.txt') -Value "v2-later"
    & $commitScr -TaskID 'ATLAS-INT-D' -CommitMessage 'Later commit' -FilesInScope @('core.txt') -Approve -Path $repoD -Json | Out-Null
    $laterHash = (git -C $repoD rev-parse HEAD).Trim()
    $prevD = (& $restoreScr -TaskID 'ATLAS-INT-D' -Mode Preview -FilesInScope @('core.txt') -Path $repoD -Json | ConvertFrom-Json); $cPrevD = $LASTEXITCODE
    $restD = (& $restoreScr -TaskID 'ATLAS-INT-D' -Mode ScopedRestore -FilesInScope @('core.txt') -Authorize -Path $repoD -Json | ConvertFrom-Json); $cRestD = $LASTEXITCODE
    $coreRestored = ((Get-Content (Join-Path $repoD 'core.txt') -Raw).Trim() -eq 'v1')
    $histPreserved = ((git -C $repoD log --format=%H) -contains $laterHash)
    Add-Check 'ScenarioD_ProtectedRollback' ($cPrevD -eq 0 -and $cRestD -eq 0 -and $coreRestored -and $histPreserved) "Preview=$cPrevD Restore=$cRestD Restored=$coreRestored Hist=$histPreserved"

    # SCENARIO E — Unsafe Repository
    $repoE = New-TempRepo 'scenario_e'
    & $cpScr -TaskID 'ATLAS-INT-E' -Path $repoE -Json | Out-Null
    Set-Content -Path (Join-Path $repoE 'core.txt') -Value "unsaved-user-work"
    $cpBlock = (& $cpScr -TaskID 'ATLAS-INT-E2' -Path $repoE -Json | ConvertFrom-Json); $cCpBlk = $LASTEXITCODE
    $rbBlock = (& $restoreScr -TaskID 'ATLAS-INT-E' -Mode FullRecovery -Authorize -Path $repoE -Json | ConvertFrom-Json); $cRbBlk = $LASTEXITCODE
    $workSafe = ((Get-Content (Join-Path $repoE 'core.txt') -Raw).Trim() -eq 'unsaved-user-work')
    Add-Check 'ScenarioE_UnsafeRepoBlocked' ($cCpBlk -eq 1 -and $cRbBlk -eq 1 -and $workSafe) "CPBlock=$cCpBlk RBBlock=$cRbBlk WorkSafe=$workSafe"

    # SCENARIO F — Failure Recovery (6 sub-checks)
    $repoF = New-TempRepo 'scenario_f'
    # F1: Invalid checkpoint
    $f1 = (& $restoreScr -TaskID 'ATLAS-BAD-CP' -Mode Preview -Path $repoF -Json | ConvertFrom-Json); $cf1 = $LASTEXITCODE
    # F2: Invalid QA report
    $badQa = Join-Path $qaDir 'bad_f.md'
    Set-Content -Path $badQa -Value "not a valid qa report"
    $f2 = (& $qaScr -TaskID 'ATLAS-INT-F' -QAReportPath $badQa -Path $repoF -Json | ConvertFrom-Json); $cf2 = $LASTEXITCODE
    # F3: Interrupted / corrupt metadata file blocks checkpoint safely before creating tag
    $corruptMeta = Join-Path $workDir 'corrupt_checkpoints.json'
    Set-Content -Path $corruptMeta -Value "{ broken json"
    $f3 = (& $cpScr -TaskID 'ATLAS-INT-F3' -Path $repoF -MetadataPath $corruptMeta -Json | ConvertFrom-Json); $cf3 = $LASTEXITCODE
    $noOrphanTag = [string]::IsNullOrEmpty(((git -C $repoF tag -l 'checkpoint/ATLAS-INT-F3') -join ''))
    # F4: Failed commit (no scoped changes)
    $f4 = (& $commitScr -TaskID 'ATLAS-INT-F4' -CommitMessage 'No changes' -FilesInScope @('core.txt') -Approve -Path $repoF -Json | ConvertFrom-Json); $cf4 = $LASTEXITCODE
    # F5: Failed restoration verification (file not present in checkpoint)
    & $cpScr -TaskID 'ATLAS-INT-F5' -Path $repoF -Json | Out-Null
    $f5 = (& $restoreScr -TaskID 'ATLAS-INT-F5' -Mode ScopedRestore -FilesInScope @('never_existed.txt') -Authorize -Path $repoF -Json | ConvertFrom-Json); $cf5 = $LASTEXITCODE
    # F6: Missing dependency (isolated copy of New-AtlasCheckpoint.ps1 without Get-AtlasGitStatus.ps1)
    $isoDir = Join-Path $workDir 'isolated_missing_dep'
    New-Item -ItemType Directory -Force -Path $isoDir | Out-Null
    Copy-Item -LiteralPath $cpScr -Destination (Join-Path $isoDir 'New-AtlasCheckpoint.ps1')
    $f6 = (& (Join-Path $isoDir 'New-AtlasCheckpoint.ps1') -TaskID 'ATLAS-INT-F6' -Path $repoF -Json | ConvertFrom-Json); $cf6 = $LASTEXITCODE

    $okF = ($cf1 -eq 6 -and $cf2 -eq 3 -and $cf3 -eq 7 -and $noOrphanTag -and $cf4 -eq 1 -and $cf5 -eq 8 -and $cf6 -eq 5 -and $f6.CheckpointStatus -eq 'DependencyMissing')
    Add-Check 'ScenarioF_FailureRecovery' $okF "InvCP=$cf1 InvQA=$cf2 CorruptMeta=$cf3 NoTag=$noOrphanTag FailCommit=$cf4 FailRestore=$cf5 MissDep=$cf6"

    $failed = (@($results | Where-Object { -not $_.Passed }).Count -gt 0)
} finally {
    if ((-not $failed) -or (-not $KeepTempOnFailure)) {
        if (Test-Path $workDir) { Remove-Item -Recurse -Force $workDir -ErrorAction SilentlyContinue }
    }
}

$summary = [ordered]@{
    SuiteName = 'Test-GitManagerIntegration'
    Passed    = @($results | Where-Object { $_.Passed }).Count
    Failed    = @($results | Where-Object { -not $_.Passed }).Count
    Tests     = @($results.ToArray())
}
$summary | ConvertTo-Json -Depth 5
exit $(if ($summary.Failed -eq 0) { 0 } else { 1 })
