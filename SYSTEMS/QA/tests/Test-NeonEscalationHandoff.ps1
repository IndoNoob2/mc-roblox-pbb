[CmdletBinding()]
param(
    [string]$TempRoot = [System.IO.Path]::GetTempPath(),
    [switch]$KeepTempOnFailure
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$repoRoot    = (Resolve-Path (Join-Path $PSScriptRoot '..\..\..')).Path
$neonTpl     = Join-Path $repoRoot 'QA\neon_handoff_template.md'
$valScr      = (Resolve-Path (Join-Path $PSScriptRoot '..\scripts\Invoke-AtlasValidation.ps1')).Path
$expScr      = (Resolve-Path (Join-Path $PSScriptRoot '..\scripts\Export-AtlasTestLog.ps1')).Path
$bugScr      = (Resolve-Path (Join-Path $PSScriptRoot '..\scripts\New-AtlasBugReport.ps1')).Path
$handoffScr  = (Resolve-Path (Join-Path $PSScriptRoot '..\scripts\New-AtlasQAHandoff.ps1')).Path

$workDir = Join-Path $TempRoot ("atlas_qa_neon_{0}" -f [Guid]::NewGuid().ToString('N').Substring(0, 8))
$results = New-Object System.Collections.Generic.List[object]

function Add-TestCheck([string]$Name, [bool]$Passed, [string]$Detail) {
    $results.Add([ordered]@{ Name = $Name; Passed = $Passed; Detail = $Detail })
}

$failed = $false
try {
    New-Item -ItemType Directory -Force -Path $workDir | Out-Null

    # 1. Exactly the 8 required primary fields present in QA/neon_handoff_template.md
    $tplText = Get-Content -LiteralPath $neonTpl -Raw -Encoding UTF8
    $req8 = @('TaskID','Problem','Evidence','RelevantFiles','RootCauseAnalysis','ProposedFix','Constraints','AcceptanceCriteria')
    $missing8 = @($req8 | Where-Object { $tplText -notmatch "\*\*$_\:\*\*" })
    $numberedItems = @([regex]::Matches($tplText, '(?m)^\d+\.\s+\*\*[A-Za-z]+:\*\*')).Count
    Add-TestCheck 'EightRequiredFieldsPresent' ($missing8.Count -eq 0 -and $numberedItems -eq 8) "Missing=$($missing8.Count) Count=$numberedItems"

    # 2. Confirmed defect triggers EscalationEligibility = true with RelevantFiles linked and bounded evidence
    $badPack = Join-Path $workDir 'bad_pack'
    $logDir  = Join-Path $workDir 'logs'
    $bugDir  = Join-Path $workDir 'bugs'
    $hoDir   = Join-Path $workDir 'handoffs'
    New-Item -ItemType Directory -Force -Path (Join-Path $badPack 'scripts'), $logDir, $bugDir, $hoDir | Out-Null
    @'
{
  "format_version": 2,
  "header": { "name": "Bad", "uuid": "11111111-1111-4111-8111-111111111111", "version": [1,0,0] },
  "modules": [{ "type": "script", "language": "javascript", "uuid": "22222222-2222-4222-8222-222222222222", "version": [1,0,0], "entry": "scripts/main.js" }],
  "dependencies": [{ "module_name": "@minecraft/server", "version": "1.12.0" }]
}
'@ | Set-Content -Path (Join-Path $badPack 'manifest.json') -Encoding UTF8
    Set-Content -Path (Join-Path $badPack 'scripts\main.js') -Value "setTimeout(() => {}, 10);" -Encoding UTF8

    $rawBad = & $valScr -ProjectPath $badPack -TaskID 'ATLAS-NEON-1' -Json
    $expBad = (($rawBad -join "`n") | & $expScr -OutputDirectory $logDir -Json | ConvertFrom-Json)
    $bugBad = (& $bugScr -ValidationReportPath $expBad.OutputPath -OutputDirectory $bugDir -Json | ConvertFrom-Json)
    $hoBad  = (& $handoffScr -TaskID 'ATLAS-NEON-1' -ValidationReportPath $expBad.OutputPath -BugReportPath @($bugBad.CreatedReports[0].FilePath) -OutputDirectory $hoDir -IncludeEvidence -MaxEvidenceChars 500 -Json | ConvertFrom-Json)
    $pkgBad = Get-Content -LiteralPath $hoBad.OutputPath -Raw | ConvertFrom-Json
    $ok2 = ($pkgBad.EscalationEligibility.Eligible -and ($pkgBad.ValidationSummary.AffectedFiles -contains 'scripts/main.js') -and $pkgBad.RelevantEvidence.MaxEvidenceChars -eq 500)
    Add-TestCheck 'ConfirmedDefectEligibleWithLinkedFiles' $ok2 "Eligible=$($pkgBad.EscalationEligibility.Eligible) Files=$($pkgBad.ValidationSummary.AffectedFiles -join ',')"

    # 3. Warnings alone (while(true) warning, zero failures) do NOT trigger premium escalation
    $warnPack = Join-Path $workDir 'warn_pack'
    New-Item -ItemType Directory -Force -Path (Join-Path $warnPack 'scripts') | Out-Null
    Copy-Item -LiteralPath (Join-Path $badPack 'manifest.json') -Destination (Join-Path $warnPack 'manifest.json')
    Set-Content -Path (Join-Path $warnPack 'scripts\main.js') -Value "export function loop(){ while (true) { break; } }" -Encoding UTF8
    $rawWarn = & $valScr -ProjectPath $warnPack -TaskID 'ATLAS-NEON-2' -Json
    $expWarn = (($rawWarn -join "`n") | & $expScr -OutputDirectory $logDir -Json | ConvertFrom-Json)
    $hoWarn  = (& $handoffScr -TaskID 'ATLAS-NEON-2' -ValidationReportPath $expWarn.OutputPath -OutputDirectory $hoDir -Json | ConvertFrom-Json)
    $pkgWarn = Get-Content -LiteralPath $hoWarn.OutputPath -Raw | ConvertFrom-Json
    Add-TestCheck 'WarningsAloneDoNotEscalate' (@($pkgWarn.Warnings).Count -ge 1 -and -not $pkgWarn.EscalationEligibility.Eligible) "Warnings=$(@($pkgWarn.Warnings).Count) Eligible=$($pkgWarn.EscalationEligibility.Eligible)"

    # 4. Suspected issue alone does NOT trigger premium escalation
    $cleanPack = Join-Path $workDir 'clean_pack'
    New-Item -ItemType Directory -Force -Path (Join-Path $cleanPack 'scripts') | Out-Null
    Copy-Item -LiteralPath (Join-Path $badPack 'manifest.json') -Destination (Join-Path $cleanPack 'manifest.json')
    Set-Content -Path (Join-Path $cleanPack 'scripts\main.js') -Value "export const x = 1;" -Encoding UTF8
    $rawClean = & $valScr -ProjectPath $cleanPack -TaskID 'ATLAS-NEON-3' -Json
    $expClean = (($rawClean -join "`n") | & $expScr -OutputDirectory $logDir -Json | ConvertFrom-Json)
    $suspBug  = (& $bugScr -Manual -TaskID 'ATLAS-NEON-3' -Severity 'Minor' -Category 'Runtime' -Classification 'Suspected' -Description 'Unverified lag' -OutputDirectory $bugDir -Json | ConvertFrom-Json)
    $hoSusp   = (& $handoffScr -TaskID 'ATLAS-NEON-3' -ValidationReportPath $expClean.OutputPath -BugReportPath @($suspBug.CreatedReports[0].FilePath) -OutputDirectory $hoDir -Json | ConvertFrom-Json)
    $pkgSusp  = Get-Content -LiteralPath $hoSusp.OutputPath -Raw | ConvertFrom-Json
    Add-TestCheck 'SuspectedIssueDoesNotAutoEscalate' (@($pkgSusp.SuspectedIssues).Count -eq 1 -and -not $pkgSusp.EscalationEligibility.Eligible) "Suspected=$(@($pkgSusp.SuspectedIssues).Count) Eligible=$($pkgSusp.EscalationEligibility.Eligible)"

    # 5. Invalid / incomplete input rejected before escalation handoff
    $badIn = Join-Path $workDir 'incomplete.json'
    Set-Content -Path $badIn -Value '{"OverallStatus":"Failed"}' -Encoding UTF8
    $hoInv = (& $handoffScr -TaskID 'ATLAS-NEON-4' -ValidationReportPath $badIn -OutputDirectory $hoDir -Json | ConvertFrom-Json); $cInv = $LASTEXITCODE
    Add-TestCheck 'IncompleteAnalysisInputRejected' ($cInv -eq 1 -and $hoInv.Status -eq 'Failed') "Exit=$cInv"

    $failed = (@($results | Where-Object { -not $_.Passed }).Count -gt 0)
} finally {
    if ((-not $failed) -or (-not $KeepTempOnFailure)) {
        if (Test-Path -LiteralPath $workDir) { Remove-Item -Recurse -Force -LiteralPath $workDir -ErrorAction SilentlyContinue }
    }
}

$summary = [ordered]@{
    SuiteName = 'Test-NeonEscalationHandoff'
    Passed    = @($results | Where-Object { $_.Passed }).Count
    Failed    = @($results | Where-Object { -not $_.Passed }).Count
    Tests     = @($results.ToArray())
}
$summary | ConvertTo-Json -Depth 5
exit $(if ($summary.Failed -eq 0) { 0 } else { 1 })
