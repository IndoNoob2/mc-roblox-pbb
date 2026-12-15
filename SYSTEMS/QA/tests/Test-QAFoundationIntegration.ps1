[CmdletBinding()]
param(
    [string]$TempRoot = [System.IO.Path]::GetTempPath(),
    [switch]$KeepTempOnFailure
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$valScr = (Resolve-Path (Join-Path $PSScriptRoot '..\scripts\Invoke-AtlasValidation.ps1')).Path
$expScr = (Resolve-Path (Join-Path $PSScriptRoot '..\scripts\Export-AtlasTestLog.ps1')).Path
$bugScr = (Resolve-Path (Join-Path $PSScriptRoot '..\scripts\New-AtlasBugReport.ps1')).Path
$workDir = Join-Path $TempRoot ("atlas_qa_int_{0}" -f [Guid]::NewGuid().ToString('N').Substring(0, 8))
$results = New-Object System.Collections.Generic.List[object]

function Add-TestCheck([string]$Name, [bool]$Passed, [string]$Detail) {
    $results.Add([ordered]@{ Name = $Name; Passed = $Passed; Detail = $Detail })
}

$failed = $false
try {
    $projDir = Join-Path $workDir 'bedrock project with spaces'
    $logDir  = Join-Path $workDir 'qa_logs'
    $bugDir  = Join-Path $workDir 'qa_bugs'
    New-Item -ItemType Directory -Force -Path (Join-Path $projDir 'scripts'), $logDir, $bugDir | Out-Null

    @'
{
  "format_version": 2,
  "header": { "name": "IntPack", "uuid": "77777777-7777-4777-8777-777777777777", "version": [1,0,0] },
  "modules": [{ "type": "script", "language": "javascript", "uuid": "88888888-8888-4888-8888-888888888888", "version": [1,0,0], "entry": "scripts/main.js" }],
  "dependencies": [{ "module_name": "@minecraft/server", "version": "1.12.0" }]
}
'@ | Set-Content -Path (Join-Path $projDir 'manifest.json') -Encoding UTF8
    # Introduce 2 defects: missing import + forbidden setTimeout
    Set-Content -Path (Join-Path $projDir 'scripts\main.js') -Value "import { nope } from './missing.js';`nsetTimeout(() => {}, 50);" -Encoding UTF8

    # Step 1: Failing workflow P3-002 -> P3-003 -> P3-004
    $raw1 = & $valScr -ProjectPath $projDir -TaskID 'ATLAS-INT-QA1' -Json
    $vCode1 = $LASTEXITCODE
    $exp1 = (($raw1 -join "`n") | & $expScr -OutputDirectory $logDir -Json | ConvertFrom-Json); $eCode1 = $LASTEXITCODE
    $bug1 = (& $bugScr -ValidationReportPath $exp1.OutputPath -OutputDirectory $bugDir -Json | ConvertFrom-Json); $bCode1 = $LASTEXITCODE

    $firstBugMd = if ($bug1.ReportsCreated -gt 0) { Get-Content -LiteralPath $bug1.CreatedReports[0].FilePath -Raw } else { '' }
    $linkedReportId = $firstBugMd.Contains($exp1.ReportID)
    $okFailFlow = ($vCode1 -eq 1 -and $eCode1 -eq 0 -and $bCode1 -eq 0 -and $bug1.ReportsCreated -eq 2 -and $linkedReportId)
    Add-TestCheck 'FailingWorkflow_P3002_To_P3003_To_P3004' $okFailFlow "Val=$vCode1 Exp=$eCode1 Bug=$bCode1 Created=$($bug1.ReportsCreated) Linked=$linkedReportId"

    # Step 2: Fix project and re-run P3-002 -> P3-003 -> P3-004 (0 new bugs)
    Set-Content -Path (Join-Path $projDir 'scripts\main.js') -Value "import { world } from '@minecraft/server';`nexport const ready = true;" -Encoding UTF8
    $raw2 = & $valScr -ProjectPath $projDir -TaskID 'ATLAS-INT-QA1' -Json
    $vCode2 = $LASTEXITCODE
    $exp2 = (($raw2 -join "`n") | & $expScr -OutputDirectory $logDir -Json | ConvertFrom-Json); $eCode2 = $LASTEXITCODE
    $bug2 = (& $bugScr -ValidationReportPath $exp2.OutputPath -OutputDirectory $bugDir -Json | ConvertFrom-Json); $bCode2 = $LASTEXITCODE

    $okPassFlow = ($vCode2 -eq 0 -and $eCode2 -eq 0 -and $bCode2 -eq 0 -and $bug2.ReportsCreated -eq 0 -and $exp2.ReportID -ne $exp1.ReportID -and (Test-Path -LiteralPath $exp1.OutputPath) -and (Test-Path -LiteralPath $exp2.OutputPath))
    Add-TestCheck 'PassingRevalidationWorkflow_ZeroBugs' $okPassFlow "Val=$vCode2 Exp=$eCode2 Bug=$bCode2 Created=$($bug2.ReportsCreated) UniqueLogs=$($exp2.ReportID -ne $exp1.ReportID)"

    $failed = (@($results | Where-Object { -not $_.Passed }).Count -gt 0)
} finally {
    if ((-not $failed) -or (-not $KeepTempOnFailure)) {
        if (Test-Path -LiteralPath $workDir) { Remove-Item -Recurse -Force -LiteralPath $workDir -ErrorAction SilentlyContinue }
    }
}

$summary = [ordered]@{
    SuiteName = 'Test-QAFoundationIntegration'
    Passed    = @($results | Where-Object { $_.Passed }).Count
    Failed    = @($results | Where-Object { -not $_.Passed }).Count
    Tests     = @($results.ToArray())
}
$summary | ConvertTo-Json -Depth 5
exit $(if ($summary.Failed -eq 0) { 0 } else { 1 })
