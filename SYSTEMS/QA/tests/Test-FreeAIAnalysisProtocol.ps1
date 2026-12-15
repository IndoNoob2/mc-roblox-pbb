[CmdletBinding()]
param(
    [string]$TempRoot = [System.IO.Path]::GetTempPath(),
    [switch]$KeepTempOnFailure
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$repoRoot    = (Resolve-Path (Join-Path $PSScriptRoot '..\..\..')).Path
$protocolDoc = Join-Path $repoRoot 'KNOWLEDGE\free_ai_qa_analysis_protocol.md'
$aiTemplate  = Join-Path $repoRoot 'QA\ai_qa_review_template.md'
$qaGateScr   = Join-Path $repoRoot 'SYSTEMS\GIT_MANAGER\scripts\Test-AtlasQAGate.ps1'

$workDir = Join-Path $TempRoot ("atlas_qa_proto_{0}" -f [Guid]::NewGuid().ToString('N').Substring(0, 8))
$results = New-Object System.Collections.Generic.List[object]

function Add-TestCheck([string]$Name, [bool]$Passed, [string]$Detail) {
    $results.Add([ordered]@{ Name = $Name; Passed = $Passed; Detail = $Detail })
}

$failed = $false
try {
    New-Item -ItemType Directory -Force -Path $workDir | Out-Null

    # 1. Protocol doc and AI review template exist and contain all required sections & assessment values
    $pText = Get-Content -LiteralPath $protocolDoc -Raw -Encoding UTF8
    $tText = Get-Content -LiteralPath $aiTemplate -Raw -Encoding UTF8
    $reqFields = @('HandoffID','TaskID','AnalysisTimestamp','OverallAssessment','ConfirmedFindings','SuspectedFindings','RootCauseHypotheses','EvidenceAssessment','MissingEvidence','RecommendedInvestigations','SuggestedFixes','Confidence','PremiumEscalation','EscalationReason','Limitations')
    $missingFields = @($reqFields | Where-Object { -not $tText.Contains($_) })
    $reqAssess = @('NoActionRequired','InvestigationRequired','FixRecommended','PremiumEscalationRecommended')
    $missingAssess = @($reqAssess | Where-Object { -not $tText.Contains($_) })
    Add-TestCheck 'RequiredReviewSectionsAndAssessments' ($missingFields.Count -eq 0 -and $missingAssess.Count -eq 0) "MissingFields=$($missingFields.Count) MissingAssess=$($missingAssess.Count)"

    # 2. Confirmed and suspected findings remain structurally distinct
    $distinctSections = ($tText -match '(?m)^## ConfirmedFindings') -and ($tText -match '(?m)^## SuspectedFindings') -and ($pText -match 'Distinguish confirmed defects from suspected issues')
    Add-TestCheck 'ConfirmedAndSuspectedDistinct' $distinctSections "Distinct=$distinctSections"

    # 3. Missing evidence explicitly represented & advisory-only notice present
    $hasMissingSec = ($tText -match '(?m)^## MissingEvidence') -and ($tText -match 'advisory only') -and ($pText -match 'without fresh post-fix validation evidence')
    Add-TestCheck 'MissingEvidenceAndAdvisoryNotice' $hasMissingSec "Present=$hasMissingSec"

    # 4. AI analysis review CANNOT independently pass Git Manager QA Gate
    $repoDir = Join-Path $workDir 'repo'
    New-Item -ItemType Directory -Force -Path $repoDir | Out-Null
    git -C $repoDir init -b main-proto | Out-Null
    git -C $repoDir config user.email "test@local"
    git -C $repoDir config user.name "Test"
    Set-Content -Path (Join-Path $repoDir 'a.txt') -Value 'v1'
    git -C $repoDir add a.txt | Out-Null
    git -C $repoDir commit -m 'init' | Out-Null

    $filledAiReview = Join-Path $workDir 'ai_review.md'
    @"
# Free AI QA Analysis Review: ATLAS-PROTO-1

- **HandoffID:** QA-HANDOFF-ATLAS-PROTO-1-20261215-ABCDEF
- **TaskID:** ATLAS-PROTO-1
- **AnalysisTimestamp:** 2026-12-15T15:00:00Z
- **OverallAssessment:** NoActionRequired
- **Confidence:** High
- **PremiumEscalation:** No
- **EscalationReason:** Not required

## ConfirmedFindings
- None

## SuspectedFindings
- None

## MissingEvidence
- Minecraft Bedrock runtime not tested offline.
"@ | Set-Content -Path $filledAiReview -Encoding UTF8

    $gateOut = (& $qaGateScr -TaskID 'ATLAS-PROTO-1' -QAReportPath $filledAiReview -Path $repoDir -Json | ConvertFrom-Json); $gateCode = $LASTEXITCODE
    Add-TestCheck 'AIReviewCannotApproveQAGate' ($gateCode -eq 3 -and -not $gateOut.ApprovalEligibility) "GateExit=$gateCode Eligible=$($gateOut.ApprovalEligibility)"

    # 5. Unsupported runtime claims explicitly prohibited in protocol & template limitations
    $noRuntimeClaim = ($pText -match 'Claim Minecraft Bedrock runtime compatibility without actual runtime evidence') -and ($tText -match 'Minecraft Bedrock runtime behavior not verified')
    Add-TestCheck 'UnsupportedRuntimeClaimsProhibited' $noRuntimeClaim "Prohibited=$noRuntimeClaim"

    $failed = (@($results | Where-Object { -not $_.Passed }).Count -gt 0)
} finally {
    if ((-not $failed) -or (-not $KeepTempOnFailure)) {
        if (Test-Path -LiteralPath $workDir) { Remove-Item -Recurse -Force -LiteralPath $workDir -ErrorAction SilentlyContinue }
    }
}

$summary = [ordered]@{
    SuiteName = 'Test-FreeAIAnalysisProtocol'
    Passed    = @($results | Where-Object { $_.Passed }).Count
    Failed    = @($results | Where-Object { -not $_.Passed }).Count
    Tests     = @($results.ToArray())
}
$summary | ConvertTo-Json -Depth 5
exit $(if ($summary.Failed -eq 0) { 0 } else { 1 })
