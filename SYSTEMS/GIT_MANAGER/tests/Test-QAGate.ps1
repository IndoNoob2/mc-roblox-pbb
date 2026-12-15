[CmdletBinding()]
param(
    [string]$TempRoot = [System.IO.Path]::GetTempPath(),
    [switch]$KeepTempOnFailure
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$qaScr     = (Resolve-Path (Join-Path $PSScriptRoot '..\scripts\Test-AtlasQAGate.ps1')).Path
$commitScr = (Resolve-Path (Join-Path $PSScriptRoot '..\scripts\New-AtlasCommit.ps1')).Path
$workDir   = Join-Path $TempRoot ("atlas_test_qa_{0}" -f [Guid]::NewGuid().ToString('N').Substring(0, 8))
$repoDir   = Join-Path $workDir 'repo'
$qaDir     = Join-Path $workDir 'reports'
$results   = New-Object System.Collections.Generic.List[object]

function Add-Check([string]$Name, [bool]$Passed, [string]$Detail) {
    $results.Add([ordered]@{ Name = $Name; Passed = $Passed; Detail = $Detail })
}

function Write-QAFixture([string]$File, [string]$Tid, [string]$Verdict, [string]$ReqRow, [string]$Verified, [string]$Unverified, [string]$FindingRow) {
@"
# QA Review: $Tid

- **Task ID:** $Tid
- **Reviewed report / diff:** working tree
- **Reviewer:** Free AI (QA Analyst)
- **QA Verdict:** $Verdict

## Requirement Check

| Requirement / Acceptance Criterion | Status | Evidence Type |
| --- | --- | --- |
$ReqRow

## Evidence Audit
- **Verified results:** $Verified
- **Unverified claims:** $Unverified
- **Scope check:** Yes

## Findings

| ID | Severity | Finding | Required Action |
| --- | --- | --- | --- |
$FindingRow

## Verdict Rationale
- Test fixture.
"@ | Set-Content -Path $File -Encoding UTF8
}

$failed = $false
try {
    New-Item -ItemType Directory -Force -Path $repoDir, $qaDir | Out-Null
    git -C $repoDir init -b atlas-qa-dev | Out-Null
    git -C $repoDir config user.email "test@local"
    git -C $repoDir config user.name "Test"
    Set-Content -Path (Join-Path $repoDir 'init.txt') -Value 'init'
    git -C $repoDir add init.txt | Out-Null
    git -C $repoDir commit -m 'init' | Out-Null
    Set-Content -Path (Join-Path $repoDir 'work.txt') -Value 'done'

    $fOk   = Join-Path $qaDir 'ok.md'
    $fRev  = Join-Path $qaDir 'rev.md'
    $fRej  = Join-Path $qaDir 'rej.md'
    $fCrit = Join-Path $qaDir 'crit.md'
    $fMaj  = Join-Path $qaDir 'maj.md'
    $fEvid = Join-Path $qaDir 'evid.md'
    $fBad  = Join-Path $qaDir 'bad.md'
    $fMis  = Join-Path $qaDir 'mis.md'

    Write-QAFixture $fOk   'ATLAS-QA-10' 'Approved'       '| Req 1 | Met | Test Output |'           'All tests passed' 'None' '| QA-01 | None | None | None |'
    Write-QAFixture $fRev  'ATLAS-QA-10' 'Needs Revision' '| Req 1 | Partial | Manual Inspection |' 'Partial'          'None' '| QA-01 | Minor | Gap | Fix |'
    Write-QAFixture $fRej  'ATLAS-QA-10' 'Rejected'       '| Req 1 | Missing | Test Output |'       'Failed'           'None' '| QA-01 | Critical | Broken | Redo |'
    Write-QAFixture $fCrit 'ATLAS-QA-10' 'Approved'       '| Req 1 | Met | Test Output |'           'Passed'           'None' '| QA-01 | Critical | Unsafe | Fix |'
    Write-QAFixture $fMaj  'ATLAS-QA-10' 'Approved'       '| Req 1 | Met | Test Output |'           'Passed'           'None' '| QA-01 | Major | Missing check | Fix |'
    Write-QAFixture $fEvid 'ATLAS-QA-10' 'Approved'       '| Req 1 | Met | Unverified |'            'None'             'Claim only' '| QA-01 | None | None | None |'
    Set-Content -Path $fBad -Value "# Unfilled`n- **Task ID:** ATLAS-P<phase>-<AREA>-<NNN>"
    Write-QAFixture $fMis  'ATLAS-QA-99' 'Approved'       '| Req 1 | Met | Test Output |'           'Passed'           'None' '| QA-01 | None | None | None |'

    $o1 = (& $qaScr -TaskID 'ATLAS-QA-10' -QAReportPath $fOk -FilesInScope @('work.txt') -Path $repoDir -Json | ConvertFrom-Json); $c1 = $LASTEXITCODE
    Add-Check 'ApprovedReport' ($c1 -eq 0 -and $o1.ApprovalEligibility) "Exit=$c1"

    $o2 = (& $qaScr -TaskID 'ATLAS-QA-10' -QAReportPath $fRev -FilesInScope @('work.txt') -Path $repoDir -Json | ConvertFrom-Json); $c2 = $LASTEXITCODE
    Add-Check 'NeedsRevisionReport' ($c2 -eq 1 -and -not $o2.ApprovalEligibility) "Exit=$c2"

    $o3 = (& $qaScr -TaskID 'ATLAS-QA-10' -QAReportPath $fRej -FilesInScope @('work.txt') -Path $repoDir -Json | ConvertFrom-Json); $c3 = $LASTEXITCODE
    Add-Check 'RejectedReport' ($c3 -eq 2 -and -not $o3.ApprovalEligibility) "Exit=$c3"

    $o4 = (& $qaScr -TaskID 'ATLAS-QA-10' -QAReportPath $fCrit -FilesInScope @('work.txt') -Path $repoDir -Json | ConvertFrom-Json); $c4 = $LASTEXITCODE
    Add-Check 'CriticalFindingBlocks' ($c4 -eq 2 -and -not $o4.ApprovalEligibility) "Exit=$c4"

    $o5 = (& $qaScr -TaskID 'ATLAS-QA-10' -QAReportPath $fMaj -FilesInScope @('work.txt') -Path $repoDir -Json | ConvertFrom-Json); $c5 = $LASTEXITCODE
    Add-Check 'MajorFindingBlocks' ($c5 -eq 1 -and -not $o5.ApprovalEligibility) "Exit=$c5"

    $o6 = (& $qaScr -TaskID 'ATLAS-QA-10' -QAReportPath $fEvid -FilesInScope @('work.txt') -Path $repoDir -Json | ConvertFrom-Json); $c6 = $LASTEXITCODE
    Add-Check 'MissingEvidenceBlocks' ($c6 -eq 7 -and -not $o6.ApprovalEligibility) "Exit=$c6"

    $o7 = (& $qaScr -TaskID 'ATLAS-QA-10' -QAReportPath $fBad -FilesInScope @('work.txt') -Path $repoDir -Json | ConvertFrom-Json); $c7 = $LASTEXITCODE
    Add-Check 'InvalidReportFormat' ($c7 -eq 3 -and $o7.GateStatus -eq 'InvalidQAReport') "Exit=$c7"

    $o8 = (& $qaScr -TaskID 'ATLAS-QA-10' -QAReportPath $fMis -FilesInScope @('work.txt') -Path $repoDir -Json | ConvertFrom-Json); $c8 = $LASTEXITCODE
    Add-Check 'TaskIDMismatch' ($c8 -eq 4 -and $o8.GateStatus -eq 'TaskIDMismatch') "Exit=$c8"

    Set-Content -Path (Join-Path $repoDir 'extra.txt') -Value 'oos'
    $o9 = (& $qaScr -TaskID 'ATLAS-QA-10' -QAReportPath $fOk -FilesInScope @('work.txt') -Path $repoDir -Json | ConvertFrom-Json); $c9 = $LASTEXITCODE
    Remove-Item (Join-Path $repoDir 'extra.txt') -Force
    Add-Check 'OutOfScopeChanges' ($c9 -eq 6 -and $o9.GateStatus -eq 'OutOfScopeChanges') "Exit=$c9"

    $validHash = $o1.ReportHash
    $o10 = (& $qaScr -TaskID 'ATLAS-QA-10' -QAReportPath $fOk -ExpectedReportHash $validHash -FilesInScope @('work.txt') -Path $repoDir -Json | ConvertFrom-Json); $c10 = $LASTEXITCODE
    Add-Check 'ValidReportHash' ($c10 -eq 0 -and $o10.HashVerified) "Exit=$c10"

    Add-Content -Path $fOk -Value "`n<!-- modified -->"
    $o11 = (& $qaScr -TaskID 'ATLAS-QA-10' -QAReportPath $fOk -ExpectedReportHash $validHash -FilesInScope @('work.txt') -Path $repoDir -Json | ConvertFrom-Json); $c11 = $LASTEXITCODE
    Add-Check 'ModifiedAfterApprovalBlocked' ($c11 -eq 3 -and -not $o11.HashVerified) "Exit=$c11"

    Write-QAFixture $fOk 'ATLAS-QA-10' 'Approved' '| Req 1 | Met | Test Output |' 'All tests passed' 'None' '| QA-01 | None | None | None |'
    $oc1 = (& $commitScr -TaskID 'ATLAS-QA-10' -CommitMessage 'Blocked commit' -FilesInScope @('work.txt') -QAReportPath $fRev -Approve -Path $repoDir -Json | ConvertFrom-Json); $cc1 = $LASTEXITCODE
    $oc2 = (& $commitScr -TaskID 'ATLAS-QA-10' -CommitMessage 'Approved commit' -FilesInScope @('work.txt') -QAReportPath $fOk -Approve -Path $repoDir -Json | ConvertFrom-Json); $cc2 = $LASTEXITCODE
    Add-Check 'CommitManagerIntegration' ($cc1 -eq 9 -and $cc2 -eq 0 -and $oc2.QAGateStatus -eq 'Approved') "BlockExit=$cc1 PassExit=$cc2"

    $failed = (@($results | Where-Object { -not $_.Passed }).Count -gt 0)
} finally {
    if ((-not $failed) -or (-not $KeepTempOnFailure)) {
        if (Test-Path $workDir) { Remove-Item -Recurse -Force $workDir -ErrorAction SilentlyContinue }
    }
}

$summary = [ordered]@{
    SuiteName = 'Test-QAGate'
    Passed    = @($results | Where-Object { $_.Passed }).Count
    Failed    = @($results | Where-Object { -not $_.Passed }).Count
    Tests     = @($results.ToArray())
}
$summary | ConvertTo-Json -Depth 5
exit $(if ($summary.Failed -eq 0) { 0 } else { 1 })
