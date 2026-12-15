<#
.SYNOPSIS
    QA Analysis Handoff Package Generator for Project ATLAS (ATLAS-P3-005).
.DESCRIPTION
    Builds a compact, self-contained JSON analysis package from actual QA evidence
    (Invoke-AtlasValidation.ps1 / Export-AtlasTestLog.ps1 output, optional bug reports,
    and optional work report) for read-only Free AI QA review.
    Validates all input files, schemas, and TaskID consistency. Never fabricates
    missing evidence, never overwrites existing packages, and enforces bounded
    evidence size limits.
.NOTES
    Exit Codes:
      0 = Handoff package created successfully
      1 = Invalid parameters, malformed JSON, or invalid report schema
      2 = Output file already exists or write failure
      3 = Required or specified input file not found
      4 = Task ID mismatch between -TaskID and input report(s)
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$TaskID,

    [Parameter(Mandatory = $true)]
    [string]$ValidationReportPath,

    [string[]]$BugReportPath = @(),

    [string]$WorkReportPath = '',

    [string]$OutputPath = '',

    [string]$OutputDirectory = '',

    [switch]$IncludeEvidence,

    [ValidateRange(100, 16000)]
    [int]$MaxEvidenceChars = 2000,

    [switch]$Json
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Write-HandoffResultAndExit {
    param([System.Collections.IDictionary]$Obj, [int]$Code, [switch]$AsJson)
    $Obj.ExitCode = $Code
    if ($AsJson) {
        $Obj | ConvertTo-Json -Depth 7
        exit $Code
    }
    Write-Output "=== ATLAS QA Handoff Generator ==="
    Write-Output ("Status          : {0}" -f $Obj.Status)
    if ($Obj.HandoffID)  { Write-Output ("Handoff ID      : {0}" -f $Obj.HandoffID) }
    if ($Obj.OutputPath) { Write-Output ("Output Path     : {0}" -f $Obj.OutputPath) }
    if ($Obj.Message)    { Write-Output ("Message         : {0}" -f $Obj.Message) }
    Write-Output ("Exit Code       : {0}" -f $Code)
    exit $Code
}

$result = [ordered]@{
    Status                = 'Failed'
    HandoffID             = $null
    TaskID                = $TaskID.Trim()
    OutputPath            = $null
    EscalationEligibility = $null
    Message               = ''
    ExitCode              = 1
}

if ([string]::IsNullOrWhiteSpace($TaskID)) {
    $result.Message = 'TaskID cannot be empty.'
    Write-HandoffResultAndExit -Obj $result -Code 1 -AsJson:$Json
}
$cleanTaskID = $TaskID.Trim()

# 1. Validate ValidationReportPath
if ([string]::IsNullOrWhiteSpace($ValidationReportPath) -or -not (Test-Path -LiteralPath $ValidationReportPath -PathType Leaf)) {
    $result.Message = "Validation report not found: '$ValidationReportPath'."
    Write-HandoffResultAndExit -Obj $result -Code 3 -AsJson:$Json
}

$valObj = $null
try {
    $valObj = Get-Content -LiteralPath $ValidationReportPath -Raw -Encoding UTF8 | ConvertFrom-Json
} catch {
    $result.Message = "Malformed validation report JSON: $($_.Exception.Message)"
    Write-HandoffResultAndExit -Obj $result -Code 1 -AsJson:$Json
}

if ($null -eq $valObj -or -not ($valObj -is [PSCustomObject])) {
    $result.Message = 'Validation report JSON root must be an object.'
    Write-HandoffResultAndExit -Obj $result -Code 1 -AsJson:$Json
}

$valProps = @($valObj.PSObject.Properties.Name)
foreach ($req in @('ProjectPath', 'OverallStatus', 'Checks')) {
    if ($valProps -notcontains $req -or $null -eq $valObj.$req) {
        $result.Message = "Validation report missing required field '$req'."
        Write-HandoffResultAndExit -Obj $result -Code 1 -AsJson:$Json
    }
}

$validOverall = @('Passed', 'Failed', 'Incomplete')
if ($validOverall -notcontains "$($valObj.OverallStatus)") {
    $result.Message = "Invalid OverallStatus '$($valObj.OverallStatus)' in validation report."
    Write-HandoffResultAndExit -Obj $result -Code 1 -AsJson:$Json
}

$checksArr = @($valObj.Checks)
if ($checksArr.Count -eq 0) {
    $result.Message = 'Validation report contains an empty Checks array.'
    Write-HandoffResultAndExit -Obj $result -Code 1 -AsJson:$Json
}

# Task ID mismatch check on validation report
if (($valProps -contains 'TaskID') -and -not [string]::IsNullOrWhiteSpace("$($valObj.TaskID)")) {
    $valTid = "$($valObj.TaskID)".Trim()
    if ($valTid -ne 'Unassigned' -and $valTid -cne $cleanTaskID) {
        $result.Message = "TaskID mismatch: requested '$cleanTaskID', validation report has '$valTid'."
        Write-HandoffResultAndExit -Obj $result -Code 4 -AsJson:$Json
    }
}

$sourceReportIDs = New-Object System.Collections.Generic.List[string]
$valReportID = if (($valProps -contains 'ReportID') -and -not [string]::IsNullOrWhiteSpace("$($valObj.ReportID)")) {
    "$($valObj.ReportID)".Trim()
} else {
    [System.IO.Path]::GetFileNameWithoutExtension($ValidationReportPath)
}
$sourceReportIDs.Add($valReportID)

# 2. Parse optional BugReportPath(s)
$confirmedBugs   = New-Object System.Collections.Generic.List[object]
$suspectedIssues = New-Object System.Collections.Generic.List[object]

foreach ($bp in @($BugReportPath | Where-Object { -not [string]::IsNullOrWhiteSpace($_) })) {
    if (-not (Test-Path -LiteralPath $bp -PathType Leaf)) {
        $result.Message = "Bug report not found: '$bp'."
        Write-HandoffResultAndExit -Obj $result -Code 3 -AsJson:$Json
    }
    $rawBug = Get-Content -LiteralPath $bp -Raw -Encoding UTF8
    $bugId     = if ($rawBug -match '(?m)^-\s*\*\*Bug ID:\*\*\s*(.+)$') { $Matches[1].Trim() } else { '' }
    $bugTaskId = if ($rawBug -match '(?m)^-\s*\*\*Task ID:\*\*\s*(.+)$') { $Matches[1].Trim() } else { '' }
    $bugSev    = if ($rawBug -match '(?m)^-\s*\*\*Severity:\*\*\s*(.+)$') { $Matches[1].Trim() } else { '' }
    $bugCat    = if ($rawBug -match '(?m)^-\s*\*\*Category:\*\*\s*(.+)$') { $Matches[1].Trim() } else { '' }
    $bugClass  = if ($rawBug -match '(?m)^-\s*\*\*Classification:\*\*\s*(.+)$') { $Matches[1].Trim() } else { '' }
    $bugStatus = if ($rawBug -match '(?m)^-\s*\*\*Status:\*\*\s*(.+)$') { $Matches[1].Trim() } else { 'Open' }
    $bugSrc    = if ($rawBug -match '(?m)^-\s*\*\*Source validation report ID:\*\*\s*(.+)$') { $Matches[1].Trim() } else { '' }

    if ([string]::IsNullOrWhiteSpace($bugId) -or ($bugClass -notin @('Confirmed', 'Suspected'))) {
        $result.Message = "Invalid bug report schema in '$bp': missing Bug ID or valid Classification (Confirmed|Suspected)."
        Write-HandoffResultAndExit -Obj $result -Code 1 -AsJson:$Json
    }

    if (-not [string]::IsNullOrWhiteSpace($bugTaskId) -and $bugTaskId -ne 'Unassigned' -and $bugTaskId -cne $cleanTaskID) {
        $result.Message = "TaskID mismatch: requested '$cleanTaskID', bug report '$bugId' has '$bugTaskId'."
        Write-HandoffResultAndExit -Obj $result -Code 4 -AsJson:$Json
    }

    $desc = ''
    if ($rawBug -match '(?ms)^## Description\s*\r?\n-\s*(.+?)(?:\r?\n## |\z)') {
        $desc = ($Matches[1] -replace '\r?\n', ' ').Trim()
    }
    $affFiles = New-Object System.Collections.Generic.List[string]
    if ($rawBug -match '(?ms)^## Affected Files\s*\r?\n(.+?)(?:\r?\n## |\z)') {
        foreach ($line in ($Matches[1] -split '\r?\n')) {
            if ($line -match '^\s*-\s*`([^`]+)`') {
                $affFiles.Add($Matches[1].Trim())
            }
        }
    }

    $bugEntry = [ordered]@{
        BugID          = $bugId
        Severity       = $bugSev
        Category       = $bugCat
        Classification = $bugClass
        Status         = $bugStatus
        SourceReportID = $bugSrc
        Description    = $desc
        AffectedFiles  = @($affFiles.ToArray())
        ReportPath     = (Resolve-Path -LiteralPath $bp).Path
    }

    if ($bugClass -eq 'Confirmed') {
        $confirmedBugs.Add($bugEntry)
    } else {
        $suspectedIssues.Add($bugEntry)
    }
    if (-not $sourceReportIDs.Contains($bugId)) {
        $sourceReportIDs.Add($bugId)
    }
}

# 3. Validate optional WorkReportPath (reference only, bounded excerpt if IncludeEvidence)
$workReportRef = $null
$workExcerpt   = ''
if (-not [string]::IsNullOrWhiteSpace($WorkReportPath)) {
    if (-not (Test-Path -LiteralPath $WorkReportPath -PathType Leaf)) {
        $result.Message = "Work report not found: '$WorkReportPath'."
        Write-HandoffResultAndExit -Obj $result -Code 3 -AsJson:$Json
    }
    $workReportRef = (Resolve-Path -LiteralPath $WorkReportPath).Path
    $sourceReportIDs.Add([System.IO.Path]::GetFileName($workReportRef))
    if ($IncludeEvidence) {
        $wRaw = Get-Content -LiteralPath $workReportRef -Raw -Encoding UTF8
        if ($wRaw.Length -gt 400) { $workExcerpt = $wRaw.Substring(0, 400) + '...[truncated]' } else { $workExcerpt = $wRaw.Trim() }
    }
}

# 4. Extract validation summaries, warnings, skipped checks, limitations
$passedArr  = @($checksArr | Where-Object { $_.Status -eq 'Passed' }  | ForEach-Object { $_.CheckID })
$failedArr  = @($checksArr | Where-Object { $_.Status -eq 'Failed' }  | ForEach-Object { $_.CheckID })
$skippedObjs = @($checksArr | Where-Object { $_.Status -eq 'Skipped' } | ForEach-Object {
    [ordered]@{ CheckID = $_.CheckID; Category = $_.Category; Message = $_.Message }
})
$errorsArr   = @(if ($valProps -contains 'Errors' -and $null -ne $valObj.Errors) { @($valObj.Errors) })
$warningsArr = @(if ($valProps -contains 'Warnings' -and $null -ne $valObj.Warnings) { @($valObj.Warnings) })
$limitsArr   = @(if ($valProps -contains 'Limitations' -and $null -ne $valObj.Limitations) { @($valObj.Limitations) })
$affectedArr = @(if ($valProps -contains 'AffectedFiles' -and $null -ne $valObj.AffectedFiles) { @($valObj.AffectedFiles) })

$valSummary = [ordered]@{
    OverallStatus = "$($valObj.OverallStatus)"
    ProjectPath   = "$($valObj.ProjectPath)"
    SourceReport  = (Resolve-Path -LiteralPath $ValidationReportPath).Path
    ChecksRun     = $checksArr.Count
    ChecksPassed  = $passedArr.Count
    ChecksFailed  = $failedArr.Count
    ChecksSkipped = $skippedObjs.Count
    ErrorCount    = $errorsArr.Count
    WarningCount  = $warningsArr.Count
    AffectedFiles = $affectedArr
}

# 5. Bounded RelevantEvidence (only when -IncludeEvidence is set; never fabricate)
$evidenceItems = New-Object System.Collections.Generic.List[string]
$evidenceTruncated = $false
$charBudget = $MaxEvidenceChars
if ($IncludeEvidence) {
    foreach ($errLine in $errorsArr) {
        $entry = "ERROR: $errLine"
        if ($entry.Length -le $charBudget) {
            $evidenceItems.Add($entry)
            $charBudget -= $entry.Length
        } elseif ($charBudget -gt 20) {
            $evidenceItems.Add($entry.Substring(0, $charBudget - 14) + '...[truncated]')
            $charBudget = 0
            $evidenceTruncated = $true
            break
        } else {
            $evidenceTruncated = $true
            break
        }
    }
    if (-not $evidenceTruncated -and $workExcerpt) {
        $wEntry = "WORK_REPORT: $workExcerpt"
        if ($wEntry.Length -le $charBudget) {
            $evidenceItems.Add($wEntry)
            $charBudget -= $wEntry.Length
        } elseif ($charBudget -gt 20) {
            $evidenceItems.Add($wEntry.Substring(0, $charBudget - 14) + '...[truncated]')
            $evidenceTruncated = $true
        } else {
            $evidenceTruncated = $true
        }
    }
}

$relevantEvidence = [ordered]@{
    Included         = [bool]$IncludeEvidence
    MaxEvidenceChars = $MaxEvidenceChars
    Truncated        = $evidenceTruncated
    WorkReportPath   = $workReportRef
    Items            = @($evidenceItems.ToArray())
}

# 6. EscalationEligibility (only confirmed defects or failed deterministic checks; never warnings/suspected alone)
$hasConfirmedDefect = ($confirmedBugs.Count -gt 0) -or ($failedArr.Count -gt 0)
$escalationEligibility = [ordered]@{
    Eligible = $hasConfirmedDefect
    Reason   = if ($hasConfirmedDefect) {
        "Confirmed validation failure(s) ($($failedArr.Count)) and/or Confirmed bug report(s) ($($confirmedBugs.Count)) present."
    } elseif ($suspectedIssues.Count -gt 0 -or $warningsArr.Count -gt 0) {
        'Only warnings or Suspected issues present; requires confirmation before Gemini Neon escalation.'
    } elseif ($skippedObjs.Count -gt 0) {
        'Validation incomplete due to skipped checks; no confirmed code defect to escalate.'
    } else {
        'Validation passed with zero confirmed defects; no premium escalation required.'
    }
}

# 7. Generate unique HandoffID and collision-safe output path
$stamp = (Get-Date).ToString('yyyyMMdd-HHmmss')
$rand  = [Guid]::NewGuid().ToString('N').Substring(0, 6).ToUpperInvariant()
$safeTid = ($cleanTaskID -replace '[^A-Za-z0-9_-]', '')
$handoffID = "QA-HANDOFF-${safeTid}-${stamp}-${rand}"

if ([string]::IsNullOrWhiteSpace($OutputPath)) {
    if ([string]::IsNullOrWhiteSpace($OutputDirectory)) {
        $repoRoot = (Resolve-Path (Join-Path $PSScriptRoot '..\..\..')).Path
        $OutputDirectory = Join-Path $repoRoot 'QA\test_results'
    }
    if (-not (Test-Path -LiteralPath $OutputDirectory)) {
        New-Item -ItemType Directory -Path $OutputDirectory -Force | Out-Null
    }
    $OutputPath = Join-Path $OutputDirectory ("${handoffID}.json")
} else {
    $parentDir = Split-Path -Path $OutputPath -Parent
    if ($parentDir -and -not (Test-Path -LiteralPath $parentDir)) {
        New-Item -ItemType Directory -Path $parentDir -Force | Out-Null
    }
}

if (Test-Path -LiteralPath $OutputPath) {
    $result.Message = "Refusing to overwrite existing handoff package: '$OutputPath'."
    Write-HandoffResultAndExit -Obj $result -Code 2 -AsJson:$Json
}

$package = [ordered]@{
    SchemaVersion         = '1.0'
    HandoffID             = $handoffID
    TaskID                = $cleanTaskID
    CreatedAt             = (Get-Date).ToString('o')
    SourceReportIDs       = @($sourceReportIDs.ToArray())
    ValidationSummary     = $valSummary
    ConfirmedBugs         = @($confirmedBugs.ToArray())
    SuspectedIssues       = @($suspectedIssues.ToArray())
    Warnings              = $warningsArr
    SkippedChecks         = $skippedObjs
    RelevantEvidence      = $relevantEvidence
    ProjectLimitations    = $limitsArr
    RequestedAnalysis     = @(
        'Explain confirmed errors using provided evidence only.',
        'Keep Confirmed defects strictly separate from Suspected issues.',
        'Identify root-cause hypotheses with confidence and supporting evidence.',
        'List missing evidence, skipped-check gaps, and recommended investigation steps.',
        'Suggest fixes without applying code changes or approving the Git Manager QA Gate.',
        'Recommend Gemini Neon escalation only when a confirmed code defect justifies implementation.'
    )
    EscalationEligibility = $escalationEligibility
}

try {
    $pkgJson = $package | ConvertTo-Json -Depth 7
    $bytes   = (New-Object System.Text.UTF8Encoding($false)).GetBytes($pkgJson)
    $fs      = [System.IO.File]::Open($OutputPath, [System.IO.FileMode]::CreateNew, [System.IO.FileAccess]::Write)
    try {
        $fs.Write($bytes, 0, $bytes.Length)
    } finally {
        $fs.Dispose()
    }
} catch {
    $result.Message = "Failed to write handoff package '$OutputPath': $($_.Exception.Message)"
    Write-HandoffResultAndExit -Obj $result -Code 2 -AsJson:$Json
}

$result.Status                = 'Created'
$result.HandoffID             = $handoffID
$result.OutputPath            = (Resolve-Path -LiteralPath $OutputPath).Path
$result.EscalationEligibility = $escalationEligibility
$result.Message               = "Created QA handoff package '$handoffID' ($($confirmedBugs.Count) confirmed bug(s), $($suspectedIssues.Count) suspected issue(s))."
Write-HandoffResultAndExit -Obj $result -Code 0 -AsJson:$Json
