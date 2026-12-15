[CmdletBinding()]
param(
    [string]$TempRoot = [System.IO.Path]::GetTempPath(),
    [switch]$KeepTempOnFailure
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$repoRoot   = (Resolve-Path (Join-Path $PSScriptRoot '..\..\..')).Path
$valScr     = Join-Path $repoRoot 'SYSTEMS\QA\scripts\Invoke-AtlasValidation.ps1'
$expScr     = Join-Path $repoRoot 'SYSTEMS\QA\scripts\Export-AtlasTestLog.ps1'
$bugScr     = Join-Path $repoRoot 'SYSTEMS\QA\scripts\New-AtlasBugReport.ps1'
$handoffScr = Join-Path $repoRoot 'SYSTEMS\QA\scripts\New-AtlasQAHandoff.ps1'
$qaGateScr  = Join-Path $repoRoot 'SYSTEMS\GIT_MANAGER\scripts\Test-AtlasQAGate.ps1'
$commitScr  = Join-Path $repoRoot 'SYSTEMS\GIT_MANAGER\scripts\New-AtlasCommit.ps1'

$workDir = Join-Path $TempRoot ("atlas_qa_wf_{0}" -f [Guid]::NewGuid().ToString('N').Substring(0, 8))
$results = New-Object System.Collections.Generic.List[object]

function Add-TestCheck([string]$Name, [bool]$Passed, [string]$Detail) {
    $results.Add([ordered]@{ Name = $Name; Passed = $Passed; Detail = $Detail })
}

function Write-MockPack([string]$Dir, [string]$JsBody) {
    New-Item -ItemType Directory -Force -Path (Join-Path $Dir 'scripts') | Out-Null
    @'
{
  "format_version": 2,
  "header": { "name": "WFPack", "uuid": "12345678-1234-4234-8234-1234567890ab", "version": [1,0,0] },
  "modules": [{ "type": "script", "language": "javascript", "uuid": "abcdef12-1234-4234-8234-1234567890ab", "version": [1,0,0], "entry": "scripts/main.js" }],
  "dependencies": [{ "module_name": "@minecraft/server", "version": "1.12.0" }]
}
'@ | Set-Content -Path (Join-Path $Dir 'manifest.json') -Encoding UTF8
    Set-Content -Path (Join-Path $Dir 'scripts\main.js') -Value $JsBody -Encoding UTF8
}

$failed = $false
try {
    $logDir = Join-Path $workDir 'logs'
    $bugDir = Join-Path $workDir 'bugs'
    $hoDir  = Join-Path $workDir 'handoffs'
    New-Item -ItemType Directory -Force -Path $logDir, $bugDir, $hoDir | Out-Null

    # SCENARIO A — Successful validation
    $packA = Join-Path $workDir 'scenario A pack'
    Write-MockPack $packA "import { world } from '@minecraft/server';`nexport const ok = true;"
    $rA = & $valScr -ProjectPath $packA -TaskID 'ATLAS-WF-A' -Json; $cVa = $LASTEXITCODE
    $eA = (($rA -join "`n") | & $expScr -OutputDirectory $logDir -Json | ConvertFrom-Json); $cEa = $LASTEXITCODE
    $bA = (& $bugScr -ValidationReportPath $eA.OutputPath -OutputDirectory $bugDir -Json | ConvertFrom-Json); $cBa = $LASTEXITCODE
    $hA = (& $handoffScr -TaskID 'ATLAS-WF-A' -ValidationReportPath $eA.OutputPath -OutputDirectory $hoDir -Json | ConvertFrom-Json); $cHa = $LASTEXITCODE
    $pA = Get-Content -LiteralPath $hA.OutputPath -Raw | ConvertFrom-Json
    $okA = ($cVa -eq 0 -and $cEa -eq 0 -and $cBa -eq 0 -and $bA.ReportsCreated -eq 0 -and $cHa -eq 0 -and $pA.ValidationSummary.OverallStatus -eq 'Passed' -and -not $pA.EscalationEligibility.Eligible)
    Add-TestCheck 'ScenarioA_SuccessfulValidation' $okA "Val=$cVa Exp=$cEa Bugs=$($bA.ReportsCreated) HO=$cHa Escalate=$($pA.EscalationEligibility.Eligible)"

    # SCENARIO B — Confirmed bug
    $packB = Join-Path $workDir 'scenario_b'
    Write-MockPack $packB "import fs from 'node:fs';`nexport const bad = true;"
    $rB = & $valScr -ProjectPath $packB -TaskID 'ATLAS-WF-B' -Json; $cVb = $LASTEXITCODE
    $eB = (($rB -join "`n") | & $expScr -OutputDirectory $logDir -Json | ConvertFrom-Json); $cEb = $LASTEXITCODE
    $bB = (& $bugScr -ValidationReportPath $eB.OutputPath -OutputDirectory $bugDir -Json | ConvertFrom-Json); $cBb = $LASTEXITCODE
    $hB = (& $handoffScr -TaskID 'ATLAS-WF-B' -ValidationReportPath $eB.OutputPath -BugReportPath @($bB.CreatedReports[0].FilePath) -OutputDirectory $hoDir -IncludeEvidence -Json | ConvertFrom-Json); $cHb = $LASTEXITCODE
    $pB = Get-Content -LiteralPath $hB.OutputPath -Raw | ConvertFrom-Json
    $okB = ($cVb -eq 1 -and $cEb -eq 0 -and $cBb -eq 0 -and $bB.ReportsCreated -eq 1 -and $cHb -eq 0 -and ($pB.SourceReportIDs -contains $eB.ReportID) -and $pB.EscalationEligibility.Eligible)
    Add-TestCheck 'ScenarioB_ConfirmedBug' $okB "Val=$cVb Bugs=$($bB.ReportsCreated) Escalate=$($pB.EscalationEligibility.Eligible)"

    # SCENARIO C — Suspected issue
    $bC = (& $bugScr -Manual -TaskID 'ATLAS-WF-A' -Severity 'Minor' -Category 'Runtime' -Classification 'Suspected' -Description 'Possible spawn delay' -OutputDirectory $bugDir -Json | ConvertFrom-Json); $cBc = $LASTEXITCODE
    $hC = (& $handoffScr -TaskID 'ATLAS-WF-A' -ValidationReportPath $eA.OutputPath -BugReportPath @($bC.CreatedReports[0].FilePath) -OutputDirectory $hoDir -Json | ConvertFrom-Json); $cHc = $LASTEXITCODE
    $pC = Get-Content -LiteralPath $hC.OutputPath -Raw | ConvertFrom-Json
    $okC = ($cBc -eq 0 -and $cHc -eq 0 -and @($pC.ConfirmedBugs).Count -eq 0 -and @($pC.SuspectedIssues).Count -eq 1 -and -not $pC.EscalationEligibility.Eligible)
    Add-TestCheck 'ScenarioC_SuspectedIssue' $okC "Confirmed=$(@($pC.ConfirmedBugs).Count) Suspected=$(@($pC.SuspectedIssues).Count) Escalate=$($pC.EscalationEligibility.Eligible)"

    # SCENARIO D — Missing evidence
    $bD = (& $bugScr -Manual -TaskID 'ATLAS-WF-D' -Severity 'Major' -Category 'Logic' -Classification 'Confirmed' -Description 'No proof' -OutputDirectory $bugDir -Json | ConvertFrom-Json); $cBd = $LASTEXITCODE
    $emptyPack = Join-Path $workDir 'empty_pack'
    New-Item -ItemType Directory -Force -Path $emptyPack | Out-Null
    $rD = & $valScr -ProjectPath $emptyPack -TaskID 'ATLAS-WF-D' -Json; $cVd = $LASTEXITCODE
    $eD = (($rD -join "`n") | & $expScr -OutputDirectory $logDir -Json | ConvertFrom-Json)
    $hD = (& $handoffScr -TaskID 'ATLAS-WF-D' -ValidationReportPath $eD.OutputPath -OutputDirectory $hoDir -Json | ConvertFrom-Json)
    $pD = Get-Content -LiteralPath $hD.OutputPath -Raw | ConvertFrom-Json
    $okD = ($cBd -eq 2 -and $cVd -eq 3 -and $pD.ValidationSummary.OverallStatus -eq 'Incomplete' -and @($pD.SkippedChecks).Count -gt 0 -and -not $pD.EscalationEligibility.Eligible)
    Add-TestCheck 'ScenarioD_MissingEvidence' $okD "RejectNoEvid=$cBd ValIncomplete=$cVd Skipped=$(@($pD.SkippedChecks).Count)"

    # SCENARIO E — Revalidation after fix
    $packE = Join-Path $workDir 'scenario_e'
    Write-MockPack $packE "setTimeout(() => {}, 10);"
    $rE1 = & $valScr -ProjectPath $packE -TaskID 'ATLAS-WF-E' -Json; $cVe1 = $LASTEXITCODE
    $eE1 = (($rE1 -join "`n") | & $expScr -OutputDirectory $logDir -Json | ConvertFrom-Json)
    $bE1 = (& $bugScr -ValidationReportPath $eE1.OutputPath -OutputDirectory $bugDir -Json | ConvertFrom-Json)
    $oldLogHash = (Get-FileHash -LiteralPath $eE1.OutputPath -Algorithm SHA256).Hash
    $oldBugContentBefore = Get-Content -LiteralPath $bE1.CreatedReports[0].FilePath -Raw
    # Apply verified fix in isolated temp pack
    Set-Content -Path (Join-Path $packE 'scripts\main.js') -Value "import { world } from '@minecraft/server';`nexport const fixed = true;" -Encoding UTF8
    $rE2 = & $valScr -ProjectPath $packE -TaskID 'ATLAS-WF-E' -Json; $cVe2 = $LASTEXITCODE
    $eE2 = (($rE2 -join "`n") | & $expScr -OutputDirectory $logDir -Json | ConvertFrom-Json)
    $oldLogUnchanged = ((Get-FileHash -LiteralPath $eE1.OutputPath -Algorithm SHA256).Hash -eq $oldLogHash)
    $oldBugStillOpen = ($oldBugContentBefore -match '\*\*Status:\*\* Open') -and ((Get-Content -LiteralPath $bE1.CreatedReports[0].FilePath -Raw) -eq $oldBugContentBefore)
    $okE = ($cVe1 -eq 1 -and $cVe2 -eq 0 -and $eE2.ReportID -ne $eE1.ReportID -and $oldLogUnchanged -and $oldBugStillOpen)
    Add-TestCheck 'ScenarioE_RevalidationAfterFix' $okE "Before=$cVe1 After=$cVe2 OldLogIntact=$oldLogUnchanged OldBugNotSilentlyClosed=$oldBugStillOpen"

    # SCENARIO F — Git Manager QA Gate integration (isolated temp Git repo)
    $repoF = Join-Path $workDir 'git_repo_f'
    New-Item -ItemType Directory -Force -Path $repoF | Out-Null
    git -C $repoF init -b atlas-wf-f | Out-Null
    git -C $repoF config user.email "test@local"
    git -C $repoF config user.name "Test"
    Set-Content -Path (Join-Path $repoF 'base.txt') -Value 'base'
    git -C $repoF add base.txt | Out-Null
    git -C $repoF commit -m 'init' | Out-Null
    Set-Content -Path (Join-Path $repoF 'feature.txt') -Value 'done'

    $qaApproved = Join-Path $workDir 'qa_f_approved.md'
    $qaNeedsRev = Join-Path $workDir 'qa_f_needsrev.md'
    $qaRejected = Join-Path $workDir 'qa_f_rejected.md'
    $aiOnlyRep  = Join-Path $workDir 'ai_only_f.md'

    @"
# QA Review: ATLAS-WF-F
- **Task ID:** ATLAS-WF-F
- **Reviewed report / diff:** working tree
- **Reviewer:** Free AI (QA Analyst)
- **QA Verdict:** Approved

## Requirement Check
| Requirement / Acceptance Criterion | Status | Evidence Type |
| --- | --- | --- |
| Offline validation passed | Met | Test Output |

## Evidence Audit
- **Verified results:** Invoke-AtlasValidation.ps1 exited 0
- **Unverified claims:** None
- **Scope check:** Yes

## Findings
| ID | Severity | Finding | Required Action |
| --- | --- | --- | --- |
| QA-01 | None | None | None |

## Verdict Rationale
- Verified via offline test output.
"@ | Set-Content -Path $qaApproved -Encoding UTF8

    ($qaApproved | ForEach-Object { (Get-Content -LiteralPath $_ -Raw) -replace '\*\*QA Verdict:\*\* Approved', '**QA Verdict:** Needs Revision' }) | Set-Content -Path $qaNeedsRev -Encoding UTF8
    ($qaApproved | ForEach-Object { (Get-Content -LiteralPath $_ -Raw) -replace '\*\*QA Verdict:\*\* Approved', '**QA Verdict:** Rejected' }) | Set-Content -Path $qaRejected -Encoding UTF8
    Set-Content -Path $aiOnlyRep -Value "# Free AI QA Analysis Review: ATLAS-WF-F`n- **OverallAssessment:** NoActionRequired" -Encoding UTF8

    $gOk  = (& $qaGateScr -TaskID 'ATLAS-WF-F' -QAReportPath $qaApproved -FilesInScope @('feature.txt') -Path $repoF -Json | ConvertFrom-Json); $cGok = $LASTEXITCODE
    $gRev = (& $qaGateScr -TaskID 'ATLAS-WF-F' -QAReportPath $qaNeedsRev -FilesInScope @('feature.txt') -Path $repoF -Json | ConvertFrom-Json); $cGrev = $LASTEXITCODE
    $gRej = (& $qaGateScr -TaskID 'ATLAS-WF-F' -QAReportPath $qaRejected -FilesInScope @('feature.txt') -Path $repoF -Json | ConvertFrom-Json); $cGrej = $LASTEXITCODE
    $gAi  = (& $qaGateScr -TaskID 'ATLAS-WF-F' -QAReportPath $aiOnlyRep  -FilesInScope @('feature.txt') -Path $repoF -Json | ConvertFrom-Json); $cGai = $LASTEXITCODE

    # Commit blocked on Needs Revision, blocked without -Approve, succeeds with Approved + -Approve
    $cmBlkRev   = (& $commitScr -TaskID 'ATLAS-WF-F' -CommitMessage 'Rev block' -FilesInScope @('feature.txt') -QAReportPath $qaNeedsRev -Approve -Path $repoF -Json | ConvertFrom-Json); $cCmRev = $LASTEXITCODE
    $cmBlkNoApp = (& $commitScr -TaskID 'ATLAS-WF-F' -CommitMessage 'No approve' -FilesInScope @('feature.txt') -QAReportPath $qaApproved -Path $repoF -Json | ConvertFrom-Json); $cCmNoApp = $LASTEXITCODE
    $cmPass     = (& $commitScr -TaskID 'ATLAS-WF-F' -CommitMessage 'Approved commit' -FilesInScope @('feature.txt') -QAReportPath $qaApproved -Approve -Path $repoF -Json | ConvertFrom-Json); $cCmPass = $LASTEXITCODE

    $okF = ($cGok -eq 0 -and $gOk.ApprovalEligibility -and $cGrev -eq 1 -and $cGrej -eq 2 -and $cGai -eq 3 -and $cCmRev -eq 9 -and $cCmNoApp -eq 7 -and $cCmPass -eq 0)
    Add-TestCheck 'ScenarioF_GitManagerQAGateIntegration' $okF "GateOk=$cGok Rev=$cGrev Rej=$cGrej AIOnly=$cGai CmRev=$cCmRev CmNoApp=$cCmNoApp CmPass=$cCmPass"

    $failed = (@($results | Where-Object { -not $_.Passed }).Count -gt 0)
} finally {
    if ((-not $failed) -or (-not $KeepTempOnFailure)) {
        if (Test-Path -LiteralPath $workDir) { Remove-Item -Recurse -Force -LiteralPath $workDir -ErrorAction SilentlyContinue }
    }
}

$summary = [ordered]@{
    SuiteName = 'Test-QAWorkflowIntegration'
    Passed    = @($results | Where-Object { $_.Passed }).Count
    Failed    = @($results | Where-Object { -not $_.Passed }).Count
    Tests     = @($results.ToArray())
}
$summary | ConvertTo-Json -Depth 5
exit $(if ($summary.Failed -eq 0) { 0 } else { 1 })
