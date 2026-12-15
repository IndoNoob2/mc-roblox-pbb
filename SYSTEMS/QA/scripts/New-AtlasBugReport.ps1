<#
.SYNOPSIS
    Structured Bug Report Generator for Project ATLAS (ATLAS-P3-004).
.DESCRIPTION
    Generates standardized Markdown bug reports under QA/bug_reports/ (or a
    configurable -OutputDirectory) from either:
      1) Actual validation JSON / exported QA test log (-ValidationReportPath), or
      2) Manual structured parameters (-Manual).
    Enforces Confirmed vs Suspected classification rules, valid severities,
    evidence requirements, duplicate prevention, and zero-overwrite file creation.
    Never creates bug reports for Passed checks.
.NOTES
    Exit Codes:
      0 = Completed (0 or more bug reports created, or skipped as duplicate)
      1 = Invalid parameters, invalid severity, or malformed input report
      2 = Evidence / classification rule violation (e.g., Confirmed without evidence, Critical without confirmation)
      3 = Input report file not found
      4 = File write / collision error
#>
[CmdletBinding()]
param(
    [string]$ValidationReportPath = '',

    [switch]$Manual,

    [string]$TaskID = '',

    [string]$Severity = 'Major',

    [string]$Category = 'Logic',

    [string]$Classification = 'Confirmed',

    [string]$Description = '',

    [string[]]$AffectedFiles = @(),

    [string]$ErrorMessage = '',

    [string]$ReproductionInfo = '',

    [string]$Evidence = '',

    [string]$ExpectedBehavior = '',

    [string]$ActualBehavior = '',

    [string]$SuggestedNextAction = '',

    [string]$Status = 'Open',

    [string]$SourceReportID = '',

    [string]$OutputDirectory = '',

    [switch]$Json
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Write-BugResultAndExit {
    param([System.Collections.IDictionary]$Obj, [int]$Code, [switch]$AsJson)
    $Obj.ExitCode = $Code
    if ($AsJson) {
        $Obj | ConvertTo-Json -Depth 6
        exit $Code
    }
    Write-Output "=== ATLAS Bug Report Generator ==="
    Write-Output ("Status          : {0}" -f $Obj.Status)
    Write-Output ("Reports Created : {0}" -f $Obj.ReportsCreated)
    Write-Output ("Skipped Dupes   : {0}" -f $Obj.DuplicatesSkipped)
    if ($Obj.Message) { Write-Output ("Message         : {0}" -f $Obj.Message) }
    foreach ($r in @($Obj.CreatedReports)) {
        Write-Output ("  - {0} [{1} | {2}] -> {3}" -f $r.BugID, $r.Classification, $r.Severity, $r.FilePath)
    }
    Write-Output ("Exit Code       : {0}" -f $Code)
    exit $Code
}

$result = [ordered]@{
    Status            = 'Failed'
    ReportsCreated    = 0
    DuplicatesSkipped = 0
    CreatedReports    = @()
    Message           = ''
    ExitCode          = 1
}

$validSeverities      = @('Critical', 'Major', 'Minor', 'Informational')
$validClassifications = @('Confirmed', 'Suspected')
$validStatuses        = @('Open', 'In Fix', 'Pending Verification', 'Resolved', 'Rejected')

if ($validSeverities -notcontains $Severity) {
    $result.Message = "Invalid Severity '$Severity'. Allowed: $($validSeverities -join ', ')."
    Write-BugResultAndExit -Obj $result -Code 1 -AsJson:$Json
}
if ($validClassifications -notcontains $Classification) {
    $result.Message = "Invalid Classification '$Classification'. Allowed: $($validClassifications -join ', ')."
    Write-BugResultAndExit -Obj $result -Code 1 -AsJson:$Json
}
if ($validStatuses -notcontains $Status) {
    $result.Message = "Invalid Status '$Status'. Allowed: $($validStatuses -join ', ')."
    Write-BugResultAndExit -Obj $result -Code 1 -AsJson:$Json
}

if ([string]::IsNullOrWhiteSpace($OutputDirectory)) {
    $repoRoot = (Resolve-Path (Join-Path $PSScriptRoot '..\..\..')).Path
    $OutputDirectory = Join-Path $repoRoot 'QA\bug_reports'
}
if (-not (Test-Path -LiteralPath $OutputDirectory)) {
    New-Item -ItemType Directory -Path $OutputDirectory -Force | Out-Null
}

function Get-NextBugNumber {
    param([string]$Dir)
    $maxNum = 0
    $existing = @(Get-ChildItem -LiteralPath $Dir -Filter 'ATLAS-BUG-*.md' -File -ErrorAction SilentlyContinue)
    foreach ($f in $existing) {
        if ($f.BaseName -match '^ATLAS-BUG-(\d+)$') {
            $n = [int]$Matches[1]
            if ($n -gt $maxNum) { $maxNum = $n }
        }
    }
    return ($maxNum + 1)
}

function Test-DuplicateBug {
    param([string]$Dir, [string]$Fingerprint)
    if ([string]::IsNullOrWhiteSpace($Fingerprint)) { return $false }
    $existing = @(Get-ChildItem -LiteralPath $Dir -Filter 'ATLAS-BUG-*.md' -File -ErrorAction SilentlyContinue)
    foreach ($f in $existing) {
        $content = Get-Content -LiteralPath $f.FullName -Raw -Encoding UTF8 -ErrorAction SilentlyContinue
        if ($content -and $content.Contains($Fingerprint)) {
            return $true
        }
    }
    return $false
}

function Write-BugMarkdown {
    param(
        [string]$Dir,
        [int]$BugNum,
        [hashtable]$Data,
        [string]$Fingerprint
    )
    $bugID = 'ATLAS-BUG-{0:D3}' -f $BugNum
    $filePath = Join-Path $Dir ("$bugID.md")
    $ts = (Get-Date).ToString('o')

    $filesSection = if (@($Data.AffectedFiles).Count -gt 0) {
        (@($Data.AffectedFiles) | ForEach-Object { "- ``$_``" }) -join "`n"
    } else {
        '- None specified'
    }

    $evidenceText = $Data.Evidence
    if ($Data.Classification -eq 'Suspected') {
        $evidenceText = "$evidenceText`n- **Unconfirmed Notice:** Classified as Suspected; missing reproducible confirmation and must NOT be treated as a verified defect until confirmed."
    }

    $md = @"
# Bug Report: $bugID

- **Bug ID:** $bugID
- **Task ID:** $($Data.TaskID)
- **Severity:** $($Data.Severity)
- **Category:** $($Data.Category)
- **Classification:** $($Data.Classification)
- **Status:** $($Data.Status)
- **Source validation report ID:** $($Data.SourceReportID)
- **Timestamp:** $ts

## Description
- $($Data.Description)

## Affected Files
$filesSection

## Error Message
``````text
$($Data.ErrorMessage)
``````

## Reproduction Information
- $($Data.ReproductionInfo)

## Evidence
- $evidenceText

## Expected Behavior
- $($Data.ExpectedBehavior)

## Actual Behavior
- $($Data.ActualBehavior)

## Suggested Next Action
- $($Data.SuggestedNextAction)

<!-- atlas-bug-fingerprint: $Fingerprint -->
"@

    $bytes = (New-Object System.Text.UTF8Encoding($false)).GetBytes($md)
    $fs = [System.IO.File]::Open($filePath, [System.IO.FileMode]::CreateNew, [System.IO.FileAccess]::Write)
    try {
        $fs.Write($bytes, 0, $bytes.Length)
    } finally {
        $fs.Dispose()
    }

    return [ordered]@{
        BugID          = $bugID
        TaskID         = $Data.TaskID
        Severity       = $Data.Severity
        Category       = $Data.Category
        Classification = $Data.Classification
        Status         = $Data.Status
        SourceReportID = $Data.SourceReportID
        FilePath       = $filePath
        Timestamp      = $ts
    }
}

$createdList = New-Object System.Collections.Generic.List[object]
$dupCount    = 0

if ($Manual) {
    if ([string]::IsNullOrWhiteSpace($Description)) {
        $result.Message = 'Manual bug report requires -Description.'
        Write-BugResultAndExit -Obj $result -Code 1 -AsJson:$Json
    }
    if ($Classification -eq 'Confirmed' -and [string]::IsNullOrWhiteSpace($Evidence)) {
        $result.Message = 'Confirmed bug reports require actual validation or reproducible -Evidence.'
        Write-BugResultAndExit -Obj $result -Code 2 -AsJson:$Json
    }
    if ($Severity -eq 'Critical' -and ($Classification -ne 'Confirmed' -or [string]::IsNullOrWhiteSpace($Evidence))) {
        $result.Message = 'Critical severity requires Confirmed classification with actual -Evidence.'
        Write-BugResultAndExit -Obj $result -Code 2 -AsJson:$Json
    }

    $effTask = if ([string]::IsNullOrWhiteSpace($TaskID)) { 'Unassigned' } else { $TaskID.Trim() }
    $effSrc  = if ([string]::IsNullOrWhiteSpace($SourceReportID)) { 'Manual' } else { $SourceReportID.Trim() }
    $effEvid = if ([string]::IsNullOrWhiteSpace($Evidence)) { 'No reproducible evidence recorded yet (confirmation required).' } else { $Evidence.Trim() }
    $effRepro = if ([string]::IsNullOrWhiteSpace($ReproductionInfo)) {
        if ($Classification -eq 'Suspected') { 'Not yet reproduced — confirmation required.' } else { 'See Evidence section.' }
    } else { $ReproductionInfo.Trim() }

    $fp = "MANUAL|$effTask|$Category|$Classification|$($Description.Trim())"
    if (Test-DuplicateBug -Dir $OutputDirectory -Fingerprint $fp) {
        $dupCount++
        $result.Status = 'SkippedDuplicate'
        $result.DuplicatesSkipped = $dupCount
        $result.Message = 'Matching bug report already exists; skipped duplicate creation.'
        Write-BugResultAndExit -Obj $result -Code 0 -AsJson:$Json
    }

    $bugNum = Get-NextBugNumber -Dir $OutputDirectory
    try {
        $rec = Write-BugMarkdown -Dir $OutputDirectory -BugNum $bugNum -Fingerprint $fp -Data @{
            TaskID              = $effTask
            Severity            = $Severity
            Category            = $Category
            Classification      = $Classification
            Status              = $Status
            SourceReportID      = $effSrc
            Description         = $Description.Trim()
            AffectedFiles       = @($AffectedFiles)
            ErrorMessage        = if ([string]::IsNullOrWhiteSpace($ErrorMessage)) { 'None recorded' } else { $ErrorMessage.Trim() }
            ReproductionInfo    = $effRepro
            Evidence            = $effEvid
            ExpectedBehavior    = if ([string]::IsNullOrWhiteSpace($ExpectedBehavior)) { 'Operation completes without defect.' } else { $ExpectedBehavior.Trim() }
            ActualBehavior      = if ([string]::IsNullOrWhiteSpace($ActualBehavior)) { $Description.Trim() } else { $ActualBehavior.Trim() }
            SuggestedNextAction = if ([string]::IsNullOrWhiteSpace($SuggestedNextAction)) {
                if ($Classification -eq 'Suspected') { 'Reproduce and gather verifiable validation evidence before escalation.' } else { 'Investigate affected files and re-run validation after fix.' }
            } else { $SuggestedNextAction.Trim() }
        }
        $createdList.Add($rec)
    } catch {
        $result.Message = "Failed to write bug report: $($_.Exception.Message)"
        Write-BugResultAndExit -Obj $result -Code 4 -AsJson:$Json
    }

    $result.Status         = 'Created'
    $result.ReportsCreated = $createdList.Count
    $result.CreatedReports = @($createdList.ToArray())
    $result.Message        = "Created manual $Classification bug report $($rec.BugID)."
    Write-BugResultAndExit -Obj $result -Code 0 -AsJson:$Json
}

# Validation-report driven mode
if ([string]::IsNullOrWhiteSpace($ValidationReportPath)) {
    $result.Message = 'Provide -ValidationReportPath or use -Manual.'
    Write-BugResultAndExit -Obj $result -Code 1 -AsJson:$Json
}
if (-not (Test-Path -LiteralPath $ValidationReportPath -PathType Leaf)) {
    $result.Message = "Validation report file not found: '$ValidationReportPath'."
    Write-BugResultAndExit -Obj $result -Code 3 -AsJson:$Json
}

$parsed = $null
try {
    $parsed = Get-Content -LiteralPath $ValidationReportPath -Raw -Encoding UTF8 | ConvertFrom-Json
} catch {
    $result.Message = "Malformed validation report JSON: $($_.Exception.Message)"
    Write-BugResultAndExit -Obj $result -Code 1 -AsJson:$Json
}

$props = @($parsed.PSObject.Properties.Name)
if ($props -notcontains 'Checks' -or $null -eq $parsed.Checks) {
    $result.Message = "Validation report missing required 'Checks' array."
    Write-BugResultAndExit -Obj $result -Code 1 -AsJson:$Json
}

$failedChecks = @($parsed.Checks | Where-Object { $_.Status -eq 'Failed' })
if ($failedChecks.Count -eq 0) {
    $result.Status  = 'NoFailures'
    $result.Message = 'No failed checks found in validation report; no bug reports created.'
    Write-BugResultAndExit -Obj $result -Code 0 -AsJson:$Json
}

$effTaskID = if (-not [string]::IsNullOrWhiteSpace($TaskID)) {
    $TaskID.Trim()
} elseif (($props -contains 'TaskID') -and -not [string]::IsNullOrWhiteSpace("$($parsed.TaskID)")) {
    "$($parsed.TaskID)".Trim()
} else {
    'Unassigned'
}

$effReportID = if (-not [string]::IsNullOrWhiteSpace($SourceReportID)) {
    $SourceReportID.Trim()
} elseif (($props -contains 'ReportID') -and -not [string]::IsNullOrWhiteSpace("$($parsed.ReportID)")) {
    "$($parsed.ReportID)".Trim()
} else {
    [System.IO.Path]::GetFileNameWithoutExtension($ValidationReportPath)
}

$allErrors = @(if ($props -contains 'Errors' -and $null -ne $parsed.Errors) { @($parsed.Errors) })
$projPath  = if ($props -contains 'ProjectPath') { "$($parsed.ProjectPath)" } else { '<ProjectPath>' }

# Auto-generated bugs never default to Critical without explicit evidence/confirmation
$autoSeverity = if ($Severity -eq 'Critical') { 'Major' } else { $Severity }
$nextBugNum   = Get-NextBugNumber -Dir $OutputDirectory

foreach ($fc in $failedChecks) {
    $fcProps = @($fc.PSObject.Properties.Name)
    $chkID   = "$($fc.CheckID)"
    $chkCat  = "$($fc.Category)"
    $chkMsg  = "$($fc.Message)"
    $chkEvid = if ($fcProps -contains 'Evidence' -and -not [string]::IsNullOrWhiteSpace("$($fc.Evidence)")) { "$($fc.Evidence)" } else { '' }
    $chkFiles = @(if ($fcProps -contains 'AffectedFiles' -and $null -ne $fc.AffectedFiles) { @($fc.AffectedFiles) })

    # Match relevant detailed error lines
    $matchedErrs = @()
    if ($chkFiles.Count -gt 0 -and $allErrors.Count -gt 0) {
        $matchedErrs = @($allErrors | Where-Object {
            $eLine = $_
            $hit = $false
            foreach ($af in $chkFiles) { if ($eLine -like "*$af*") { $hit = $true; break } }
            $hit
        })
    }
    $errBlock = if ($matchedErrs.Count -gt 0) {
        ($matchedErrs -join "`n")
    } else {
        $chkMsg
    }

    $evidenceFull = if ($chkEvid) {
        "CheckID=$chkID | SourceReport=$effReportID | $chkEvid"
    } else {
        "CheckID=$chkID | SourceReport=$effReportID | Observed failure message: $chkMsg"
    }

    $fp = "VAL|$effReportID|$chkID|$chkCat|$chkMsg"
    if (Test-DuplicateBug -Dir $OutputDirectory -Fingerprint $fp) {
        $dupCount++
        continue
    }

    try {
        $rec = Write-BugMarkdown -Dir $OutputDirectory -BugNum $nextBugNum -Fingerprint $fp -Data @{
            TaskID              = $effTaskID
            Severity            = $autoSeverity
            Category            = $chkCat
            Classification      = 'Confirmed'
            Status              = 'Open'
            SourceReportID      = $effReportID
            Description         = "Automated validation check $chkID ($chkCat) failed: $chkMsg"
            AffectedFiles       = $chkFiles
            ErrorMessage        = $errBlock
            ReproductionInfo    = "Run Invoke-AtlasValidation.ps1 -ProjectPath `"$projPath`" -Json"
            Evidence            = $evidenceFull
            ExpectedBehavior    = "Validation check $chkID ($chkCat) passes with zero errors."
            ActualBehavior      = $chkMsg
            SuggestedNextAction = "Review affected file(s) for $chkCat errors, apply fix, and re-run Invoke-AtlasValidation.ps1."
        }
        $createdList.Add($rec)
        $nextBugNum++
    } catch {
        $result.Message = "Failed to write bug report for ${chkID}: $($_.Exception.Message)"
        Write-BugResultAndExit -Obj $result -Code 4 -AsJson:$Json
    }
}

$result.Status            = if ($createdList.Count -gt 0) { 'Created' } else { 'SkippedDuplicate' }
$result.ReportsCreated    = $createdList.Count
$result.DuplicatesSkipped = $dupCount
$result.CreatedReports    = @($createdList.ToArray())
$result.Message           = "Processed $($failedChecks.Count) failed check(s): created $($createdList.Count), skipped $dupCount duplicate(s)."
Write-BugResultAndExit -Obj $result -Code 0 -AsJson:$Json
