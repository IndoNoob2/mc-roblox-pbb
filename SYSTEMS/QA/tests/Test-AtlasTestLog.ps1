[CmdletBinding()]
param(
    [string]$TempRoot = [System.IO.Path]::GetTempPath(),
    [switch]$KeepTempOnFailure
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$valScr = (Resolve-Path (Join-Path $PSScriptRoot '..\scripts\Invoke-AtlasValidation.ps1')).Path
$expScr = (Resolve-Path (Join-Path $PSScriptRoot '..\scripts\Export-AtlasTestLog.ps1')).Path
$workDir = Join-Path $TempRoot ("atlas_qa_log_{0}" -f [Guid]::NewGuid().ToString('N').Substring(0, 8))
$results = New-Object System.Collections.Generic.List[object]

function Add-TestCheck([string]$Name, [bool]$Passed, [string]$Detail) {
    $results.Add([ordered]@{ Name = $Name; Passed = $Passed; Detail = $Detail })
}

$failed = $false
try {
    $packDir = Join-Path $workDir 'pack'
    $outDir  = Join-Path $workDir 'test_results'
    New-Item -ItemType Directory -Force -Path $packDir, $outDir | Out-Null
    Set-Content -Path (Join-Path $packDir 'broken.json') -Value '{ bad' -Encoding UTF8

    # Generate real validation output file
    $rawValFile = Join-Path $workDir 'raw_val.json'
    & $valScr -ProjectPath $packDir -TaskID 'ATLAS-P3-LOG1' -OutputPath $rawValFile -Json | Out-Null

    # 1. Valid JSON export from file preserving errors/warnings/skipped/tool versions
    $e1 = (& $expScr -ValidationJsonPath $rawValFile -OutputDirectory $outDir -Json | ConvertFrom-Json); $c1 = $LASTEXITCODE
    $saved1 = if ($e1.OutputPath -and (Test-Path -LiteralPath $e1.OutputPath)) { Get-Content -LiteralPath $e1.OutputPath -Raw | ConvertFrom-Json } else { $null }
    $ok1 = ($c1 -eq 0 -and $null -ne $saved1 -and $saved1.ReportID -eq $e1.ReportID -and $saved1.TaskID -eq 'ATLAS-P3-LOG1' -and @($saved1.Errors).Count -gt 0 -and @($saved1.SkippedChecks).Count -gt 0 -and $null -ne $saved1.ToolVersions.PowerShell)
    Add-TestCheck 'ValidJsonExportAndFieldPreservation' $ok1 "Exit=$c1 ReportID=$($e1.ReportID) Errors=$(if($saved1){@($saved1.Errors).Count}else{0})"

    # 2. Unique report IDs + existing output protection on second export
    $e2 = (& $expScr -ValidationJsonPath $rawValFile -OutputDirectory $outDir -Json | ConvertFrom-Json); $c2 = $LASTEXITCODE
    $ok2 = ($c2 -eq 0 -and $e2.ReportID -ne $e1.ReportID -and (Test-Path -LiteralPath $e1.OutputPath) -and (Test-Path -LiteralPath $e2.OutputPath) -and $e1.OutputPath -ne $e2.OutputPath)
    Add-TestCheck 'UniqueReportIDsAndNoOverwrite' $ok2 "Exit=$c2 ID1=$($e1.ReportID) ID2=$($e2.ReportID)"

    # 3. Malformed JSON rejection
    $badFile = Join-Path $workDir 'malformed.json'
    Set-Content -Path $badFile -Value '{ broken json' -Encoding UTF8
    $e3 = (& $expScr -ValidationJsonPath $badFile -OutputDirectory $outDir -Json | ConvertFrom-Json); $c3 = $LASTEXITCODE
    Add-TestCheck 'MalformedInputRejection' ($c3 -eq 1 -and $e3.Status -eq 'Failed') "Exit=$c3 Msg=$($e3.Message)"

    # 4. Incomplete schema rejection (missing required fields never fabricated)
    $partialFile = Join-Path $workDir 'partial.json'
    Set-Content -Path $partialFile -Value '{"ProjectPath":"C:/x","OverallStatus":"Passed"}' -Encoding UTF8
    $e4 = (& $expScr -ValidationJsonPath $partialFile -OutputDirectory $outDir -Json | ConvertFrom-Json); $c4 = $LASTEXITCODE
    Add-TestCheck 'MissingSchemaFieldsRejection' ($c4 -eq 1 -and ($e4.Message -match 'missing required field')) "Exit=$c4"

    # 5. Missing input file rejection
    $e5 = (& $expScr -ValidationJsonPath (Join-Path $workDir 'nope.json') -OutputDirectory $outDir -Json | ConvertFrom-Json); $c5 = $LASTEXITCODE
    Add-TestCheck 'MissingInputFileRejection' ($c5 -eq 3 -and $e5.Status -eq 'Failed') "Exit=$c5"

    # 6. Pipeline input support
    $rawText = Get-Content -LiteralPath $rawValFile -Raw
    $e6 = ($rawText | & $expScr -OutputDirectory $outDir -Json | ConvertFrom-Json); $c6 = $LASTEXITCODE
    Add-TestCheck 'PipelineInputExport' ($c6 -eq 0 -and (Test-Path -LiteralPath $e6.OutputPath)) "Exit=$c6 ReportID=$($e6.ReportID)"

    $failed = (@($results | Where-Object { -not $_.Passed }).Count -gt 0)
} finally {
    if ((-not $failed) -or (-not $KeepTempOnFailure)) {
        if (Test-Path -LiteralPath $workDir) { Remove-Item -Recurse -Force -LiteralPath $workDir -ErrorAction SilentlyContinue }
    }
}

$summary = [ordered]@{
    SuiteName = 'Test-AtlasTestLog'
    Passed    = @($results | Where-Object { $_.Passed }).Count
    Failed    = @($results | Where-Object { -not $_.Passed }).Count
    Tests     = @($results.ToArray())
}
$summary | ConvertTo-Json -Depth 5
exit $(if ($summary.Failed -eq 0) { 0 } else { 1 })
