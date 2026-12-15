<#
.SYNOPSIS
    Master QA Test Runner for Project ATLAS (ATLAS-P3-006).
.DESCRIPTION
    Executes all unit and end-to-end QA test suites under SYSTEMS/QA/tests/
    using isolated temporary directories/repositories without modifying D:\ATLAS.
    Safely normalizes TempRoot paths (handling spaces and trailing backslashes),
    supports readable terminal output and -Json mode, preserves failure logs on
    failure, and returns non-zero exit code if any suite fails.
.PARAMETER TempRoot
    Optional directory for isolated temporary test folders.
.PARAMETER KeepTempOnFailure
    Preserve temporary test directories if a suite fails.
.PARAMETER Json
    Output machine-readable JSON summary instead of terminal output.
.NOTES
    Exit Codes:
      0 = All test suites and assertions passed
      1 = One or more test suites failed
      2 = Tests directory missing
#>
[CmdletBinding()]
param(
    [string]$TempRoot = [System.IO.Path]::GetTempPath(),
    [switch]$KeepTempOnFailure,
    [switch]$Json
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$moduleRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$testsDir   = Join-Path $moduleRoot 'tests'
$logsDir    = Join-Path $moduleRoot 'logs'

# Strip stray quotes/trailing backslash so Windows CommandLineToArgvW does not interpret \" as an escaped quote
$normalizedTempRoot = $TempRoot.Trim().Trim('"').TrimEnd('\', '/')
if ($normalizedTempRoot -match '^[A-Za-z]:$') {
    $normalizedTempRoot = "$normalizedTempRoot/"
}

$suiteOrder = @(
    'Test-AtlasValidation.ps1',
    'Test-AtlasTestLog.ps1',
    'Test-AtlasBugReport.ps1',
    'Test-QAFoundationIntegration.ps1',
    'Test-AtlasQAHandoff.ps1',
    'Test-FreeAIAnalysisProtocol.ps1',
    'Test-NeonEscalationHandoff.ps1',
    'Test-QAWorkflowIntegration.ps1'
)

if (-not (Test-Path -LiteralPath $testsDir -PathType Container)) {
    Write-Error "QA tests directory not found: $testsDir"
    exit 2
}

$suiteResults = New-Object System.Collections.Generic.List[object]
$failureLogs  = New-Object System.Collections.Generic.List[string]
$totalPassed  = 0
$totalFailed  = 0

foreach ($suiteFile in $suiteOrder) {
    $fullPath = Join-Path $testsDir $suiteFile
    if (-not (Test-Path -LiteralPath $fullPath -PathType Leaf)) {
        $totalFailed++
        $suiteResults.Add([ordered]@{
            SuiteName = [System.IO.Path]::GetFileNameWithoutExtension($suiteFile)
            ExitCode  = 2
            Passed    = 0
            Failed    = 1
            Tests     = @([ordered]@{ Name = 'SuiteFileExists'; Passed = $false; Detail = "Missing: $fullPath" })
        })
        $failureLogs.Add("MISSING SUITE: $fullPath")
        continue
    }

    $argsList = @('-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', $fullPath, '-TempRoot', $normalizedTempRoot)
    if ($KeepTempOnFailure) { $argsList += '-KeepTempOnFailure' }

    $prevPref = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    try {
        $rawOut = & powershell @argsList 2>&1
        $suiteExit = $LASTEXITCODE
    } finally {
        $ErrorActionPreference = $prevPref
    }

    $rawText = ($rawOut | ForEach-Object { $_.ToString() }) -join "`n"
    $jsonStart = $rawText.IndexOf('{')
    $parsed = $null
    if ($jsonStart -ge 0) {
        try {
            $parsed = $rawText.Substring($jsonStart) | ConvertFrom-Json
        } catch {
            $parsed = $null
        }
    }

    if ($null -ne $parsed) {
        $pCount = [int]$parsed.Passed
        $fCount = [int]$parsed.Failed
        $totalPassed += $pCount
        $totalFailed += $fCount
        $suiteResults.Add([ordered]@{
            SuiteName = $parsed.SuiteName
            ExitCode  = $suiteExit
            Passed    = $pCount
            Failed    = $fCount
            Tests     = @($parsed.Tests)
        })
        if ($suiteExit -ne 0 -or $fCount -gt 0) {
            $failureLogs.Add("=== FAILED SUITE: $($parsed.SuiteName) (Exit $suiteExit) ===`n$rawText")
        }
    } else {
        $totalFailed++
        $suiteResults.Add([ordered]@{
            SuiteName = [System.IO.Path]::GetFileNameWithoutExtension($suiteFile)
            ExitCode  = if ($suiteExit -ne 0) { $suiteExit } else { 1 }
            Passed    = 0
            Failed    = 1
            Tests     = @([ordered]@{ Name = 'SuiteExecution'; Passed = $false; Detail = "Unparseable output (Exit $suiteExit)" })
        })
        $failureLogs.Add("=== CRASHED SUITE: $suiteFile (Exit $suiteExit) ===`n$rawText")
    }
}

$failureLogPath = $null
if ($failureLogs.Count -gt 0) {
    if (-not (Test-Path -LiteralPath $logsDir)) {
        New-Item -ItemType Directory -Path $logsDir -Force | Out-Null
    }
    $failureLogPath = Join-Path $logsDir ("qa_test_failures_{0}.log" -f (Get-Date).ToString('yyyyMMdd_HHmmss'))
    [System.IO.File]::WriteAllText($failureLogPath, ($failureLogs -join "`n`n"), (New-Object System.Text.UTF8Encoding($false)))
}

$finalExit = if ($totalFailed -eq 0) { 0 } else { 1 }
$report = [ordered]@{
    Timestamp      = (Get-Date).ToString('o')
    SuitesRun      = $suiteResults.Count
    TotalPassed    = $totalPassed
    TotalFailed    = $totalFailed
    OverallStatus  = if ($finalExit -eq 0) { 'PASSED' } else { 'FAILED' }
    FailureLogPath = $failureLogPath
    Suites         = @($suiteResults.ToArray())
    ExitCode       = $finalExit
}

if ($Json) {
    $report | ConvertTo-Json -Depth 6
    exit $finalExit
}

Write-Output "=== ATLAS QA Master Test Runner ==="
foreach ($s in $suiteResults) {
    $tag = if ($s.Failed -eq 0 -and $s.ExitCode -eq 0) { 'PASS' } else { 'FAIL' }
    Write-Output ("[{0}] {1} ({2} passed, {3} failed)" -f $tag, $s.SuiteName, $s.Passed, $s.Failed)
    foreach ($t in @($s.Tests)) {
        $tTag = if ($t.Passed) { 'ok' } else { 'FAIL' }
        Write-Output ("    - [{0}] {1}: {2}" -f $tTag, $t.Name, $t.Detail)
    }
}
Write-Output ("Summary: {0} suites | {1} passed | {2} failed | Status: {3}" -f $report.SuitesRun, $report.TotalPassed, $report.TotalFailed, $report.OverallStatus)
if ($failureLogPath) {
    Write-Output ("Failure Log: {0}" -f $failureLogPath)
}
Write-Output ("Exit Code: {0}" -f $finalExit)
exit $finalExit
