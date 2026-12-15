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
$workDir = Join-Path $TempRoot ("atlas_qa_bug_{0}" -f [Guid]::NewGuid().ToString('N').Substring(0, 8))
$results = New-Object System.Collections.Generic.List[object]

function Add-TestCheck([string]$Name, [bool]$Passed, [string]$Detail) {
    $results.Add([ordered]@{ Name = $Name; Passed = $Passed; Detail = $Detail })
}

$failed = $false
try {
    $bugDir = Join-Path $workDir 'bug_reports'
    $logDir = Join-Path $workDir 'test_results'
    $badPack = Join-Path $workDir 'bad_pack'
    $goodPack = Join-Path $workDir 'good_pack'
    New-Item -ItemType Directory -Force -Path $bugDir, $logDir, (Join-Path $badPack 'scripts'), (Join-Path $goodPack 'scripts') | Out-Null

    # 1. Manual Confirmed bug creation
    $b1 = (& $bugScr -Manual -TaskID 'ATLAS-P3-B1' -Severity 'Major' -Category 'JavaScriptSyntax' -Classification 'Confirmed' `
        -Description 'Syntax error in main.js' -AffectedFiles @('scripts/main.js') -ErrorMessage 'Unexpected token' `
        -Evidence 'node --check exited 1' -OutputDirectory $bugDir -Json | ConvertFrom-Json); $c1 = $LASTEXITCODE
    $md1 = if ($b1.ReportsCreated -eq 1) { Get-Content -LiteralPath $b1.CreatedReports[0].FilePath -Raw } else { '' }
    $ok1 = ($c1 -eq 0 -and $b1.ReportsCreated -eq 1 -and ($md1 -match '\*\*Classification:\*\* Confirmed') -and ($md1 -match '\*\*Source validation report ID:\*\* Manual'))
    Add-TestCheck 'ConfirmedBugCreation' $ok1 "Exit=$c1 Created=$($b1.ReportsCreated)"

    # 2. Manual Suspected bug creation (clearly marks unconfirmed)
    $b2 = (& $bugScr -Manual -TaskID 'ATLAS-P3-B2' -Severity 'Minor' -Category 'Runtime' -Classification 'Suspected' `
        -Description 'Possible tick lag on mob spawn' -OutputDirectory $bugDir -Json | ConvertFrom-Json); $c2 = $LASTEXITCODE
    $md2 = if ($b2.ReportsCreated -eq 1) { Get-Content -LiteralPath $b2.CreatedReports[0].FilePath -Raw } else { '' }
    $ok2 = ($c2 -eq 0 -and $b2.ReportsCreated -eq 1 -and ($md2 -match '\*\*Classification:\*\* Suspected') -and ($md2 -match 'Unconfirmed Notice'))
    Add-TestCheck 'SuspectedBugCreation' $ok2 "Exit=$c2 Created=$($b2.ReportsCreated)"

    # 3. Invalid severity rejected
    $b3 = (& $bugScr -Manual -TaskID 'ATLAS-P3-B3' -Severity 'Catastrophic' -Category 'Logic' -Classification 'Suspected' `
        -Description 'Invalid sev' -OutputDirectory $bugDir -Json | ConvertFrom-Json); $c3 = $LASTEXITCODE
    Add-TestCheck 'InvalidSeverityRejected' ($c3 -eq 1 -and ($b3.Message -match 'Invalid Severity')) "Exit=$c3"

    # 4. Missing evidence for Confirmed rejected
    $b4 = (& $bugScr -Manual -TaskID 'ATLAS-P3-B4' -Severity 'Major' -Category 'Logic' -Classification 'Confirmed' `
        -Description 'Claimed bug without proof' -OutputDirectory $bugDir -Json | ConvertFrom-Json); $c4 = $LASTEXITCODE
    Add-TestCheck 'MissingEvidenceForConfirmedRejected' ($c4 -eq 2 -and ($b4.Message -match 'require actual validation')) "Exit=$c4"

    # 5. Critical severity without Confirmed classification rejected
    $b5 = (& $bugScr -Manual -TaskID 'ATLAS-P3-B5' -Severity 'Critical' -Category 'Runtime' -Classification 'Suspected' `
        -Description 'Unverified critical claim' -OutputDirectory $bugDir -Json | ConvertFrom-Json); $c5 = $LASTEXITCODE
    Add-TestCheck 'UnconfirmedCriticalRejected' ($c5 -eq 2 -and ($b5.Message -match 'Critical severity requires Confirmed')) "Exit=$c5"

    # 6. Multiple findings -> multiple unique bug reports + duplicate protection
    Set-Content -Path (Join-Path $badPack 'manifest.json') -Value '{ "format_version": 2 }' -Encoding UTF8
    Set-Content -Path (Join-Path $badPack 'broken.json') -Value '{ bad' -Encoding UTF8
    Set-Content -Path (Join-Path $badPack 'scripts\main.js') -Value "import fs from 'node:fs';`nsetTimeout(() => {}, 10);" -Encoding UTF8
    $valBad = Join-Path $workDir 'val_bad.json'
    & $valScr -ProjectPath $badPack -TaskID 'ATLAS-P3-MULTI' -OutputPath $valBad -Json | Out-Null
    $expBad = (& $expScr -ValidationJsonPath $valBad -OutputDirectory $logDir -Json | ConvertFrom-Json)

    $b6a = (& $bugScr -ValidationReportPath $expBad.OutputPath -OutputDirectory $bugDir -Json | ConvertFrom-Json); $c6a = $LASTEXITCODE
    $b6b = (& $bugScr -ValidationReportPath $expBad.OutputPath -OutputDirectory $bugDir -Json | ConvertFrom-Json); $c6b = $LASTEXITCODE
    $ok6 = ($c6a -eq 0 -and $b6a.ReportsCreated -ge 3 -and $c6b -eq 0 -and $b6b.ReportsCreated -eq 0 -and $b6b.DuplicatesSkipped -eq $b6a.ReportsCreated)
    Add-TestCheck 'MultipleFindingsAndDuplicateProtection' $ok6 "Created=$($b6a.ReportsCreated) DupSkipped=$($b6b.DuplicatesSkipped)"

    # 7. No bug report for successful checks
    @'
{
  "format_version": 2,
  "header": { "name": "Good", "uuid": "55555555-5555-4555-8555-555555555555", "version": [1,0,0] },
  "modules": [{ "type": "script", "language": "javascript", "uuid": "66666666-6666-4666-8666-666666666666", "version": [1,0,0], "entry": "scripts/main.js" }],
  "dependencies": [{ "module_name": "@minecraft/server", "version": "1.12.0" }]
}
'@ | Set-Content -Path (Join-Path $goodPack 'manifest.json') -Encoding UTF8
    Set-Content -Path (Join-Path $goodPack 'scripts\main.js') -Value "import { world } from '@minecraft/server';`nexport const ok = true;" -Encoding UTF8
    $valGood = Join-Path $workDir 'val_good.json'
    & $valScr -ProjectPath $goodPack -TaskID 'ATLAS-P3-GOOD' -OutputPath $valGood -Json | Out-Null
    $expGood = (& $expScr -ValidationJsonPath $valGood -OutputDirectory $logDir -Json | ConvertFrom-Json)
    $b7 = (& $bugScr -ValidationReportPath $expGood.OutputPath -OutputDirectory $bugDir -Json | ConvertFrom-Json); $c7 = $LASTEXITCODE
    Add-TestCheck 'NoBugReportForSuccessfulChecks' ($c7 -eq 0 -and $b7.ReportsCreated -eq 0 -and $b7.Status -eq 'NoFailures') "Exit=$c7 Status=$($b7.Status)"

    $failed = (@($results | Where-Object { -not $_.Passed }).Count -gt 0)
} finally {
    if ((-not $failed) -or (-not $KeepTempOnFailure)) {
        if (Test-Path -LiteralPath $workDir) { Remove-Item -Recurse -Force -LiteralPath $workDir -ErrorAction SilentlyContinue }
    }
}

$summary = [ordered]@{
    SuiteName = 'Test-AtlasBugReport'
    Passed    = @($results | Where-Object { $_.Passed }).Count
    Failed    = @($results | Where-Object { -not $_.Passed }).Count
    Tests     = @($results.ToArray())
}
$summary | ConvertTo-Json -Depth 5
exit $(if ($summary.Failed -eq 0) { 0 } else { 1 })
