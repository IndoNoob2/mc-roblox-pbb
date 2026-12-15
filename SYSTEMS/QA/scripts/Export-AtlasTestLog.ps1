<#
.SYNOPSIS
    Compact Test Log Collector for Project ATLAS (ATLAS-P3-003).
.DESCRIPTION
    Consumes structured JSON output from Invoke-AtlasValidation.ps1, validates
    required fields without fabricating missing data, assigns a unique ReportID,
    and writes a normalized, compact JSON log to QA/test_results/ (or a
    configurable -OutputDirectory) without overwriting existing files.
.PARAMETER ValidationJsonPath
    Path to a JSON file produced by Invoke-AtlasValidation.ps1.
.PARAMETER ValidationJson
    Raw JSON string produced by Invoke-AtlasValidation.ps1 (supports pipeline).
.PARAMETER TaskID
    Optional Task ID override if not present in validation input.
.PARAMETER OutputDirectory
    Target directory for exported logs. Defaults to <repo>/QA/test_results.
.PARAMETER ReportPrefix
    Optional filename prefix (default: QA-LOG).
.PARAMETER Json
    Output machine-readable JSON summary of the export result.
.NOTES
    Exit Codes:
      0 = Log exported successfully
      1 = Malformed JSON or invalid/incomplete validation schema
      2 = File collision or write failure
      3 = Input file not found
#>
[CmdletBinding()]
param(
    [string]$ValidationJsonPath = '',

    [Parameter(ValueFromPipeline = $true)]
    [string]$ValidationJson = '',

    [string]$TaskID = '',

    [string]$OutputDirectory = '',

    [string]$ReportPrefix = 'QA-LOG',

    [switch]$Json
)

begin {
    Set-StrictMode -Version Latest
    $ErrorActionPreference = 'Stop'
    $pipeBuffer = New-Object System.Collections.Generic.List[string]
}

process {
    if (-not [string]::IsNullOrEmpty($ValidationJson)) {
        $pipeBuffer.Add($ValidationJson)
    }
}

end {
    function Write-ExportResultAndExit {
        param([System.Collections.IDictionary]$Obj, [int]$Code, [switch]$AsJson)
        $Obj.ExitCode = $Code
        if ($AsJson) {
            $Obj | ConvertTo-Json -Depth 6
            exit $Code
        }
        Write-Output "=== ATLAS Test Log Exporter ==="
        Write-Output ("Status      : {0}" -f $Obj.Status)
        if ($Obj.ReportID)   { Write-Output ("Report ID   : {0}" -f $Obj.ReportID) }
        if ($Obj.OutputPath) { Write-Output ("Output Path : {0}" -f $Obj.OutputPath) }
        if ($Obj.Message)    { Write-Output ("Message     : {0}" -f $Obj.Message) }
        Write-Output ("Exit Code   : {0}" -f $Code)
        exit $Code
    }

    $result = [ordered]@{
        Status        = 'Failed'
        ReportID      = $null
        TaskID        = $null
        OverallStatus = $null
        OutputPath    = $null
        Message       = ''
        ExitCode      = 1
    }

    # Resolve raw JSON input
    $rawJson = ''
    if (-not [string]::IsNullOrWhiteSpace($ValidationJsonPath)) {
        if (-not (Test-Path -LiteralPath $ValidationJsonPath -PathType Leaf)) {
            $result.Message = "Validation input file not found: '$ValidationJsonPath'."
            Write-ExportResultAndExit -Obj $result -Code 3 -AsJson:$Json
        }
        $rawJson = Get-Content -LiteralPath $ValidationJsonPath -Raw -Encoding UTF8
    } elseif ($pipeBuffer.Count -gt 0) {
        $rawJson = ($pipeBuffer -join "`n").Trim()
    } else {
        $result.Message = 'No validation input provided. Supply -ValidationJsonPath or -ValidationJson.'
        Write-ExportResultAndExit -Obj $result -Code 1 -AsJson:$Json
    }

    # Parse JSON safely
    $parsed = $null
    try {
        $parsed = $rawJson | ConvertFrom-Json
    } catch {
        $result.Message = "Malformed validation JSON: $($_.Exception.Message)"
        Write-ExportResultAndExit -Obj $result -Code 1 -AsJson:$Json
    }

    if ($null -eq $parsed -or -not ($parsed -is [PSCustomObject])) {
        $result.Message = 'Validation JSON root must be an object.'
        Write-ExportResultAndExit -Obj $result -Code 1 -AsJson:$Json
    }

    # Validate required schema fields (never fabricate missing checks)
    $props = @($parsed.PSObject.Properties.Name)
    $required = @('ProjectPath', 'Timestamp', 'OverallStatus', 'Checks', 'ToolVersions')
    $missing = @($required | Where-Object { $props -notcontains $_ })
    if ($missing.Count -gt 0) {
        $result.Message = "Validation JSON missing required field(s): $($missing -join ', ')."
        Write-ExportResultAndExit -Obj $result -Code 1 -AsJson:$Json
    }

    $validOverall = @('Passed', 'Failed', 'Incomplete')
    if ($validOverall -notcontains "$($parsed.OverallStatus)") {
        $result.Message = "Invalid OverallStatus '$($parsed.OverallStatus)'. Expected: Passed, Failed, or Incomplete."
        Write-ExportResultAndExit -Obj $result -Code 1 -AsJson:$Json
    }

    $checksArr = @($parsed.Checks)
    if ($checksArr.Count -eq 0) {
        $result.Message = 'Validation JSON contains an empty Checks array; refusing to export fabricated report.'
        Write-ExportResultAndExit -Obj $result -Code 1 -AsJson:$Json
    }

    $validCheckStatuses = @('Passed', 'Failed', 'Warning', 'Skipped')
    foreach ($chk in $checksArr) {
        $cProps = @($chk.PSObject.Properties.Name)
        foreach ($cf in @('CheckID', 'Category', 'Status', 'Message')) {
            if ($cProps -notcontains $cf -or [string]::IsNullOrWhiteSpace("$($chk.$cf)")) {
                $result.Message = "Check entry missing required field '$cf'."
                Write-ExportResultAndExit -Obj $result -Code 1 -AsJson:$Json
            }
        }
        if ($validCheckStatuses -notcontains "$($chk.Status)") {
            $result.Message = "Check '$($chk.CheckID)' has invalid Status '$($chk.Status)'."
            Write-ExportResultAndExit -Obj $result -Code 1 -AsJson:$Json
        }
    }

    # Normalize arrays & preserve exact status without promoting skipped/missing items
    $effectiveTaskID = if (-not [string]::IsNullOrWhiteSpace($TaskID)) {
        $TaskID.Trim()
    } elseif (($props -contains 'TaskID') -and -not [string]::IsNullOrWhiteSpace("$($parsed.TaskID)")) {
        "$($parsed.TaskID)".Trim()
    } else {
        $null
    }

    $passedChecks  = @($checksArr | Where-Object { $_.Status -eq 'Passed' }  | ForEach-Object { $_.CheckID })
    $failedChecks  = @($checksArr | Where-Object { $_.Status -eq 'Failed' }  | ForEach-Object { $_.CheckID })
    $skippedChecks = @($checksArr | Where-Object { $_.Status -eq 'Skipped' } | ForEach-Object { $_.CheckID })
    $warningChecks = @($checksArr | Where-Object { $_.Status -eq 'Warning' } | ForEach-Object { $_.CheckID })

    $errorsArr     = @(if ($props -contains 'Errors' -and $null -ne $parsed.Errors) { @($parsed.Errors) })
    $warningsArr   = @(if ($props -contains 'Warnings' -and $null -ne $parsed.Warnings) { @($parsed.Warnings) })
    $affectedArr   = @(if ($props -contains 'AffectedFiles' -and $null -ne $parsed.AffectedFiles) { @($parsed.AffectedFiles) })
    $limitsArr     = @(if ($props -contains 'Limitations' -and $null -ne $parsed.Limitations) { @($parsed.Limitations) })

    # Resolve target output directory (default: <repo>/QA/test_results)
    if ([string]::IsNullOrWhiteSpace($OutputDirectory)) {
        $repoRoot = (Resolve-Path (Join-Path $PSScriptRoot '..\..\..')).Path
        $OutputDirectory = Join-Path $repoRoot 'QA\test_results'
    }
    if (-not (Test-Path -LiteralPath $OutputDirectory)) {
        New-Item -ItemType Directory -Path $OutputDirectory -Force | Out-Null
    }

    # Generate unique ReportID and collision-safe file path
    $stamp = (Get-Date).ToString('yyyyMMdd-HHmmss')
    $rand  = [Guid]::NewGuid().ToString('N').Substring(0, 6).ToUpperInvariant()
    $safePrefix = ($ReportPrefix -replace '[^A-Za-z0-9_-]', '')
    if ([string]::IsNullOrWhiteSpace($safePrefix)) { $safePrefix = 'QA-LOG' }
    $reportID = if ($effectiveTaskID) {
        $safeTid = ($effectiveTaskID -replace '[^A-Za-z0-9_-]', '')
        "${safePrefix}-${safeTid}-${stamp}-${rand}"
    } else {
        "${safePrefix}-${stamp}-${rand}"
    }

    $outPath = Join-Path $OutputDirectory ("${reportID}.json")
    if (Test-Path -LiteralPath $outPath) {
        $result.Message = "Refusing to overwrite existing test log: '$outPath'."
        Write-ExportResultAndExit -Obj $result -Code 2 -AsJson:$Json
    }

    $compactChecks = @($checksArr | ForEach-Object {
        $cProps = @($_.PSObject.Properties.Name)
        [ordered]@{
            CheckID       = $_.CheckID
            Category      = $_.Category
            Status        = $_.Status
            Message       = $_.Message
            Evidence      = if ($cProps -contains 'Evidence') { $_.Evidence } else { '' }
            AffectedFiles = if ($cProps -contains 'AffectedFiles' -and $null -ne $_.AffectedFiles) { @($_.AffectedFiles) } else { @() }
        }
    })

    $exportedLog = [ordered]@{
        SchemaVersion  = '1.0'
        ReportID       = $reportID
        TaskID         = $effectiveTaskID
        ExportedAt     = (Get-Date).ToString('o')
        ValidationTime = $parsed.Timestamp
        ProjectPath    = $parsed.ProjectPath
        OverallStatus  = $parsed.OverallStatus
        ToolVersions   = $parsed.ToolVersions
        Summary        = [ordered]@{
            ChecksRun     = $compactChecks.Count
            ChecksPassed  = $passedChecks.Count
            ChecksFailed  = $failedChecks.Count
            ChecksSkipped = $skippedChecks.Count
            ChecksWarning = $warningChecks.Count
            ErrorCount    = $errorsArr.Count
            WarningCount  = $warningsArr.Count
        }
        PassedChecks   = $passedChecks
        FailedChecks   = $failedChecks
        SkippedChecks  = $skippedChecks
        Checks         = $compactChecks
        Errors         = $errorsArr
        Warnings       = $warningsArr
        AffectedFiles  = $affectedArr
        Limitations    = $limitsArr
    }

    try {
        # Write via FileMode.CreateNew so OS guarantees zero silent overwrite
        $jsonOut = $exportedLog | ConvertTo-Json -Depth 7
        $bytes   = (New-Object System.Text.UTF8Encoding($false)).GetBytes($jsonOut)
        $fs      = [System.IO.File]::Open($outPath, [System.IO.FileMode]::CreateNew, [System.IO.FileAccess]::Write)
        try {
            $fs.Write($bytes, 0, $bytes.Length)
        } finally {
            $fs.Dispose()
        }
    } catch {
        $result.Message = "Failed to write test log '$outPath': $($_.Exception.Message)"
        Write-ExportResultAndExit -Obj $result -Code 2 -AsJson:$Json
    }

    $result.Status        = 'Exported'
    $result.ReportID      = $reportID
    $result.TaskID        = $effectiveTaskID
    $result.OverallStatus = $parsed.OverallStatus
    $result.OutputPath    = $outPath
    $result.Message       = "Exported compact validation log ($($compactChecks.Count) checks)."
    Write-ExportResultAndExit -Obj $result -Code 0 -AsJson:$Json
}
