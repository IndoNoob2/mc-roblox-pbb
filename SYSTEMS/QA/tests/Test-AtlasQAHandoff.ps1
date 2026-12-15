[CmdletBinding()]
param(
    [string]$TempRoot = [System.IO.Path]::GetTempPath(),
    [switch]$KeepTempOnFailure
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$valScr     = (Resolve-Path (Join-Path $PSScriptRoot '..\scripts\Invoke-AtlasValidation.ps1')).Path
$expScr     = (Resolve-Path (Join-Path $PSScriptRoot '..\scripts\Export-AtlasTestLog.ps1')).Path
$bugScr     = (Resolve-Path (Join-Path $PSScriptRoot '..\scripts\New-AtlasBugReport.ps1')).Path
$handoffScr = (Resolve-Path (Join-Path $PSScriptRoot '..\scripts\New-AtlasQAHandoff.ps1')).Path

$workDir = Join-Path $TempRoot ("atlas_qa_handoff_{0}" -f [Guid]::NewGuid().ToString('N').Substring(0, 8))
$results = New-Object System.Collections.Generic.List[object]

function Add-TestCheck([string]$Name, [bool]$Passed, [string]$Detail) {
    $results.Add([ordered]@{ Name = $Name; Passed = $Passed; Detail = $Detail })
}

$failed = $false
try {
    $packDir = Join-Path $workDir 'pack with spaces'
    $logDir  = Join-Path $workDir 'logs'
    $bugDir  = Join-Path $workDir 'bugs'
    $outDir  = Join-Path $workDir 'handoffs'
    New-Item -ItemType Directory -Force -Path (Join-Path $packDir 'scripts'), $logDir, $bugDir, $outDir | Out-Null

    # Build a failing pack to produce real validation + multiple bug reports
    Set-Content -Path (Join-Path $packDir 'manifest.json') -Value '{ "format_version": 2 }' -Encoding UTF8
    Set-Content -Path (Join-Path $packDir 'broken.json') -Value '{ bad' -Encoding UTF8
    Set-Content -Path (Join-Path $packDir 'scripts\main.js') -Value "import fs from 'node:fs';`nsetTimeout(() => {}, 10);" -Encoding UTF8

    $rawVal = & $valScr -ProjectPath $packDir -TaskID 'ATLAS-HO-001' -Json
    $expRes = (($rawVal -join "`n") | & $expScr -OutputDirectory $logDir -Json | ConvertFrom-Json)
    $bugRes = (& $bugScr -ValidationReportPath $expRes.OutputPath -OutputDirectory $bugDir -Json | ConvertFrom-Json)
    $suspRes = (& $bugScr -Manual -TaskID 'ATLAS-HO-001' -Severity 'Minor' -Category 'Runtime' -Classification 'Suspected' `
        -Description 'Suspected runtime hiccup' -OutputDirectory $bugDir -Json | ConvertFrom-Json)

    $allBugPaths = @($bugRes.CreatedReports | ForEach-Object { $_.FilePath }) + @($suspRes.CreatedReports[0].FilePath)

    # 1. Valid validation + multiple bug reports + Confirmed vs Suspected + source linkage + all 13 fields
    $h1 = (& $handoffScr -TaskID 'ATLAS-HO-001' -ValidationReportPath $expRes.OutputPath -BugReportPath $allBugPaths `
        -OutputDirectory $outDir -IncludeEvidence -Json | ConvertFrom-Json); $c1 = $LASTEXITCODE
    $pkg1 = if ($h1.OutputPath -and (Test-Path -LiteralPath $h1.OutputPath)) { Get-Content -LiteralPath $h1.OutputPath -Raw | ConvertFrom-Json } else { $null }
    $reqFields = @('HandoffID','TaskID','CreatedAt','SourceReportIDs','ValidationSummary','ConfirmedBugs','SuspectedIssues','Warnings','SkippedChecks','RelevantEvidence','ProjectLimitations','RequestedAnalysis','EscalationEligibility')
    $hasAll13 = ($null -ne $pkg1) -and (@($reqFields | Where-Object { $pkg1.PSObject.Properties.Name -notcontains $_ }).Count -eq 0)
    $ok1 = ($c1 -eq 0 -and $hasAll13 -and @($pkg1.ConfirmedBugs).Count -ge 2 -and @($pkg1.SuspectedIssues).Count -eq 1 -and ($pkg1.SourceReportIDs -contains $expRes.ReportID) -and $pkg1.EscalationEligibility.Eligible)
    Add-TestCheck 'ValidHandoffMultipleBugsAndClassification' $ok1 "Exit=$c1 All13=$hasAll13 Confirmed=$(if($pkg1){@($pkg1.ConfirmedBugs).Count}else{0}) Suspected=$(if($pkg1){@($pkg1.SuspectedIssues).Count}else{0})"

    # 2. Unique HandoffID & no overwrite of existing explicit OutputPath
    $h2 = (& $handoffScr -TaskID 'ATLAS-HO-001' -ValidationReportPath $expRes.OutputPath -OutputDirectory $outDir -Json | ConvertFrom-Json); $c2 = $LASTEXITCODE
    $hOverwrite = (& $handoffScr -TaskID 'ATLAS-HO-001' -ValidationReportPath $expRes.OutputPath -OutputPath $h1.OutputPath -Json | ConvertFrom-Json); $cOv = $LASTEXITCODE
    Add-TestCheck 'UniqueHandoffIDAndNoOverwrite' ($c2 -eq 0 -and $h2.HandoffID -ne $h1.HandoffID -and $cOv -eq 2) "Exit2=$c2 OverwriteExit=$cOv"

    # 3. Missing required input file
    $h3 = (& $handoffScr -TaskID 'ATLAS-HO-001' -ValidationReportPath (Join-Path $workDir 'missing.json') -OutputDirectory $outDir -Json | ConvertFrom-Json); $c3 = $LASTEXITCODE
    Add-TestCheck 'MissingInputFileRejected' ($c3 -eq 3 -and $h3.Status -eq 'Failed') "Exit=$c3"

    # 4. Invalid JSON rejected
    $badJson = Join-Path $workDir 'bad.json'
    Set-Content -Path $badJson -Value '{ broken' -Encoding UTF8
    $h4 = (& $handoffScr -TaskID 'ATLAS-HO-001' -ValidationReportPath $badJson -OutputDirectory $outDir -Json | ConvertFrom-Json); $c4 = $LASTEXITCODE
    Add-TestCheck 'InvalidJsonRejected' ($c4 -eq 1 -and ($h4.Message -match 'Malformed')) "Exit=$c4"

    # 5. Invalid report schema rejected
    $badSchema = Join-Path $workDir 'bad_schema.json'
    Set-Content -Path $badSchema -Value '{"ProjectPath":"C:/x","OverallStatus":"Passed"}' -Encoding UTF8
    $h5 = (& $handoffScr -TaskID 'ATLAS-HO-001' -ValidationReportPath $badSchema -OutputDirectory $outDir -Json | ConvertFrom-Json); $c5 = $LASTEXITCODE
    Add-TestCheck 'InvalidSchemaRejected' ($c5 -eq 1 -and ($h5.Message -match 'missing required field')) "Exit=$c5"

    # 6. Task ID mismatch rejected (validation report and bug report)
    $h6 = (& $handoffScr -TaskID 'ATLAS-WRONG-999' -ValidationReportPath $expRes.OutputPath -OutputDirectory $outDir -Json | ConvertFrom-Json); $c6 = $LASTEXITCODE
    Add-TestCheck 'TaskIDMismatchRejected' ($c6 -eq 4 -and ($h6.Message -match 'TaskID mismatch')) "Exit=$c6"

    # 7. Evidence size limits enforced & no fabricated evidence when -IncludeEvidence omitted
    $h7a = (& $handoffScr -TaskID 'ATLAS-HO-001' -ValidationReportPath $expRes.OutputPath -OutputDirectory $outDir -IncludeEvidence -MaxEvidenceChars 100 -Json | ConvertFrom-Json)
    $pkg7a = Get-Content -LiteralPath $h7a.OutputPath -Raw | ConvertFrom-Json
    $pkgNoEv = Get-Content -LiteralPath $h2.OutputPath -Raw | ConvertFrom-Json
    $ok7 = ($pkg7a.RelevantEvidence.Truncated -and -not $pkgNoEv.RelevantEvidence.Included -and @($pkgNoEv.RelevantEvidence.Items).Count -eq 0)
    Add-TestCheck 'EvidenceSizeLimitAndNoFabrication' $ok7 "Truncated=$($pkg7a.RelevantEvidence.Truncated) OmittedItems=$(@($pkgNoEv.RelevantEvidence.Items).Count)"

    # 8. Skipped-check handling preserved accurately (Incomplete status -> not eligible for escalation)
    $noJsPack = Join-Path $workDir 'no_js'
    New-Item -ItemType Directory -Force -Path $noJsPack | Out-Null
    @'
{
  "format_version": 2,
  "header": { "name": "RP", "uuid": "99999999-9999-4999-8999-999999999999", "version": [1,0,0] },
  "modules": [{ "type": "resources", "uuid": "aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa", "version": [1,0,0] }]
}
'@ | Set-Content -Path (Join-Path $noJsPack 'manifest.json') -Encoding UTF8
    $rawSk = & $valScr -ProjectPath $noJsPack -TaskID 'ATLAS-HO-SKIP' -Json
    $expSk = (($rawSk -join "`n") | & $expScr -OutputDirectory $logDir -Json | ConvertFrom-Json)
    $h8 = (& $handoffScr -TaskID 'ATLAS-HO-SKIP' -ValidationReportPath $expSk.OutputPath -OutputDirectory $outDir -Json | ConvertFrom-Json); $c8 = $LASTEXITCODE
    $pkg8 = Get-Content -LiteralPath $h8.OutputPath -Raw | ConvertFrom-Json
    $ok8 = ($c8 -eq 0 -and $pkg8.ValidationSummary.OverallStatus -eq 'Incomplete' -and @($pkg8.SkippedChecks).Count -ge 1 -and -not $pkg8.EscalationEligibility.Eligible)
    Add-TestCheck 'SkippedChecksHandling' $ok8 "Exit=$c8 Status=$($pkg8.ValidationSummary.OverallStatus) Skipped=$(@($pkg8.SkippedChecks).Count)"

    $failed = (@($results | Where-Object { -not $_.Passed }).Count -gt 0)
} finally {
    if ((-not $failed) -or (-not $KeepTempOnFailure)) {
        if (Test-Path -LiteralPath $workDir) { Remove-Item -Recurse -Force -LiteralPath $workDir -ErrorAction SilentlyContinue }
    }
}

$summary = [ordered]@{
    SuiteName = 'Test-AtlasQAHandoff'
    Passed    = @($results | Where-Object { $_.Passed }).Count
    Failed    = @($results | Where-Object { -not $_.Passed }).Count
    Tests     = @($results.ToArray())
}
$summary | ConvertTo-Json -Depth 5
exit $(if ($summary.Failed -eq 0) { 0 } else { 1 })
