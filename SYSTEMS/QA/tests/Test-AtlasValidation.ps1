[CmdletBinding()]
param(
    [string]$TempRoot = [System.IO.Path]::GetTempPath(),
    [switch]$KeepTempOnFailure
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$scriptPath = (Resolve-Path (Join-Path $PSScriptRoot '..\scripts\Invoke-AtlasValidation.ps1')).Path
$workDir    = Join-Path $TempRoot ("atlas_qa_val_{0}" -f [Guid]::NewGuid().ToString('N').Substring(0, 8))
$results    = New-Object System.Collections.Generic.List[object]

function Add-TestCheck([string]$Name, [bool]$Passed, [string]$Detail) {
    $results.Add([ordered]@{ Name = $Name; Passed = $Passed; Detail = $Detail })
}

function Write-ValidPack([string]$Dir) {
    $scriptsDir = Join-Path $Dir 'scripts'
    New-Item -ItemType Directory -Force -Path $scriptsDir | Out-Null
    @'
{
  "format_version": 2,
  "header": {
    "name": "ATLAS Mock Pack",
    "description": "Isolated test fixture",
    "uuid": "11111111-1111-4111-8111-111111111111",
    "version": [1, 0, 0],
    "min_engine_version": [1, 21, 0]
  },
  "modules": [
    {
      "type": "script",
      "language": "javascript",
      "uuid": "22222222-2222-4222-8222-222222222222",
      "version": [1, 0, 0],
      "entry": "scripts/main.js"
    }
  ],
  "dependencies": [
    {
      "module_name": "@minecraft/server",
      "version": "1.12.0"
    }
  ]
}
'@ | Set-Content -Path (Join-Path $Dir 'manifest.json') -Encoding UTF8

    Set-Content -Path (Join-Path $scriptsDir 'helper.js') -Value "export function ping() { return 'ok'; }" -Encoding UTF8
    Set-Content -Path (Join-Path $scriptsDir 'main.js') -Value "import { world } from '@minecraft/server';`nimport { ping } from './helper.js';`nexport const status = ping();" -Encoding UTF8
}

$failed = $false
try {
    New-Item -ItemType Directory -Force -Path $workDir | Out-Null

    # 1. Valid project with spaces in path + read-only check
    $validDir = Join-Path $workDir 'valid pack with spaces'
    Write-ValidPack $validDir
    $beforeHash = (Get-FileHash -LiteralPath (Join-Path $validDir 'manifest.json') -Algorithm SHA256).Hash
    $r1 = (& $scriptPath -ProjectPath $validDir -TaskID 'ATLAS-P3-T1' -Json | ConvertFrom-Json); $c1 = $LASTEXITCODE
    $afterHash = (Get-FileHash -LiteralPath (Join-Path $validDir 'manifest.json') -Algorithm SHA256).Hash
    $ok1 = ($c1 -eq 0 -and $r1.OverallStatus -eq 'Passed' -and @($r1.FailedChecks).Count -eq 0 -and @($r1.SkippedChecks).Count -eq 0 -and $beforeHash -eq $afterHash)
    Add-TestCheck 'ValidProjectAndSpacesPath' $ok1 "Exit=$c1 Status=$($r1.OverallStatus) ReadOnly=$($beforeHash -eq $afterHash)"

    # 2. Missing project path
    $missingDir = Join-Path $workDir 'does_not_exist'
    $r2 = (& $scriptPath -ProjectPath $missingDir -Json | ConvertFrom-Json); $c2 = $LASTEXITCODE
    Add-TestCheck 'MissingProjectPath' ($c2 -eq 2 -and $r2.OverallStatus -eq 'Failed' -and ($r2.FailedChecks -contains 'STRUCT-001')) "Exit=$c2 Status=$($r2.OverallStatus)"

    # 3. Malformed JSON
    $badJsonDir = Join-Path $workDir 'bad_json'
    Write-ValidPack $badJsonDir
    Set-Content -Path (Join-Path $badJsonDir 'broken.json') -Value '{ "bad": ' -Encoding UTF8
    $r3 = (& $scriptPath -ProjectPath $badJsonDir -Json | ConvertFrom-Json); $c3 = $LASTEXITCODE
    Add-TestCheck 'MalformedJsonDetection' ($c3 -eq 1 -and ($r3.FailedChecks -contains 'JSON-001') -and ($r3.AffectedFiles -contains 'broken.json')) "Exit=$c3 Failed=$($r3.FailedChecks -join ',')"

    # 4. Invalid manifest (missing header.uuid & modules)
    $badManDir = Join-Path $workDir 'bad_manifest'
    New-Item -ItemType Directory -Force -Path $badManDir | Out-Null
    Set-Content -Path (Join-Path $badManDir 'manifest.json') -Value '{ "format_version": 2, "header": { "name": "Bad" } }' -Encoding UTF8
    $r4 = (& $scriptPath -ProjectPath $badManDir -Json | ConvertFrom-Json); $c4 = $LASTEXITCODE
    Add-TestCheck 'InvalidManifestDetection' ($c4 -eq 1 -and ($r4.FailedChecks -contains 'MANIFEST-001')) "Exit=$c4 Errors=$(@($r4.Errors).Count)"

    # 5. Duplicate UUIDs
    $dupDir = Join-Path $workDir 'dup_uuid'
    Write-ValidPack (Join-Path $dupDir 'bp1')
    Write-ValidPack (Join-Path $dupDir 'bp2')
    $r5 = (& $scriptPath -ProjectPath $dupDir -Json | ConvertFrom-Json); $c5 = $LASTEXITCODE
    $hasDupMsg = (@($r5.Errors | Where-Object { $_ -match 'duplicate UUID' }).Count -gt 0)
    Add-TestCheck 'DuplicateUuidDetection' ($c5 -eq 1 -and ($r5.FailedChecks -contains 'MANIFEST-001') -and $hasDupMsg) "Exit=$c5 HasDupMsg=$hasDupMsg"

    # 6. Missing Node.js -> JsSyntaxCheckSkipped + Incomplete status (Exit 3)
    $oldPath = $env:PATH
    try {
        $env:PATH = "$env:SystemRoot\System32;$env:SystemRoot;$env:SystemRoot\System32\WindowsPowerShell\v1.0"
        $rawNoNode = & powershell -NoProfile -ExecutionPolicy Bypass -File $scriptPath -ProjectPath $validDir -Json 2>&1
        $c6 = $LASTEXITCODE
    } finally {
        $env:PATH = $oldPath
    }
    $r6 = (($rawNoNode | ForEach-Object { $_.ToString() }) -join "`n") | ConvertFrom-Json
    $jsCheck6 = @($r6.Checks | Where-Object { $_.CheckID -eq 'JS-SYNTAX-001' })[0]
    $ok6 = ($c6 -eq 3 -and $r6.OverallStatus -eq 'Incomplete' -and $jsCheck6.Status -eq 'Skipped' -and ($jsCheck6.Message -match 'JsSyntaxCheckSkipped') -and ($r6.PassedChecks -contains 'MANIFEST-001'))
    Add-TestCheck 'MissingNodeJsSkippedIncomplete' $ok6 "Exit=$c6 Status=$($r6.OverallStatus) JsStatus=$($jsCheck6.Status)"

    # 7. JavaScript syntax failure when Node.js exists
    $badJsDir = Join-Path $workDir 'bad_js'
    Write-ValidPack $badJsDir
    Set-Content -Path (Join-Path $badJsDir 'scripts\main.js') -Value "function broken( { return ;" -Encoding UTF8
    $r7 = (& $scriptPath -ProjectPath $badJsDir -Json | ConvertFrom-Json); $c7 = $LASTEXITCODE
    Add-TestCheck 'JsSyntaxFailureDetection' ($c7 -eq 1 -and ($r7.FailedChecks -contains 'JS-SYNTAX-001')) "Exit=$c7 Failed=$($r7.FailedChecks -join ',')"

    # 8. Missing local references (broken relative import)
    $badRefDir = Join-Path $workDir 'bad_ref'
    Write-ValidPack $badRefDir
    Set-Content -Path (Join-Path $badRefDir 'scripts\main.js') -Value "import { nope } from './missing_module.js';" -Encoding UTF8
    $r8 = (& $scriptPath -ProjectPath $badRefDir -Json | ConvertFrom-Json); $c8 = $LASTEXITCODE
    Add-TestCheck 'MissingLocalReferenceDetection' ($c8 -eq 1 -and ($r8.FailedChecks -contains 'REF-001')) "Exit=$c8 Failed=$($r8.FailedChecks -join ',')"

    # 9. Static Bedrock API + Coding standards (Node fs + setTimeout)
    $badStdDir = Join-Path $workDir 'bad_std'
    Write-ValidPack $badStdDir
    Set-Content -Path (Join-Path $badStdDir 'scripts\main.js') -Value "import fs from 'node:fs';`nsetTimeout(() => {}, 100);" -Encoding UTF8
    $r9 = (& $scriptPath -ProjectPath $badStdDir -Json | ConvertFrom-Json); $c9 = $LASTEXITCODE
    Add-TestCheck 'StaticBedrockApiAndCodingStandards' ($c9 -eq 1 -and ($r9.FailedChecks -contains 'BEDROCK-API-001') -and ($r9.FailedChecks -contains 'CODING-STD-001')) "Exit=$c9 Failed=$($r9.FailedChecks -join ',')"

    # 10. Skipped checks -> Incomplete status (JSON-only pack without JS)
    $noJsDir = Join-Path $workDir 'no_js_pack'
    New-Item -ItemType Directory -Force -Path $noJsDir | Out-Null
    @'
{
  "format_version": 2,
  "header": { "name": "RP", "uuid": "33333333-3333-4333-8333-333333333333", "version": [1, 0, 0] },
  "modules": [{ "type": "resources", "uuid": "44444444-4444-4444-8444-444444444444", "version": [1, 0, 0] }]
}
'@ | Set-Content -Path (Join-Path $noJsDir 'manifest.json') -Encoding UTF8
    $r10 = (& $scriptPath -ProjectPath $noJsDir -Json | ConvertFrom-Json); $c10 = $LASTEXITCODE
    Add-TestCheck 'SkippedChecksIncompleteStatus' ($c10 -eq 3 -and $r10.OverallStatus -eq 'Incomplete' -and ($r10.SkippedChecks -contains 'JS-SYNTAX-001')) "Exit=$c10 Status=$($r10.OverallStatus) Skipped=$(@($r10.SkippedChecks).Count)"

    $failed = (@($results | Where-Object { -not $_.Passed }).Count -gt 0)
} finally {
    if ((-not $failed) -or (-not $KeepTempOnFailure)) {
        if (Test-Path -LiteralPath $workDir) { Remove-Item -Recurse -Force -LiteralPath $workDir -ErrorAction SilentlyContinue }
    }
}

$summary = [ordered]@{
    SuiteName = 'Test-AtlasValidation'
    Passed    = @($results | Where-Object { $_.Passed }).Count
    Failed    = @($results | Where-Object { -not $_.Passed }).Count
    Tests     = @($results.ToArray())
}
$summary | ConvertTo-Json -Depth 5
exit $(if ($summary.Failed -eq 0) { 0 } else { 1 })
