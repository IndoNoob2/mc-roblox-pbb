<#
.SYNOPSIS
    Standalone QA Gate for Project ATLAS (ATLAS-GIT-006).
.DESCRIPTION
    Parses a completed ATLAS QA Review report (QA/qa_review_template.md format),
    validates verdict, findings severity, requirements, evidence sufficiency,
    optional SHA-256 report hash, Git repository state, checkpoint/commit linkage,
    and FilesInScope compliance. Strictly read-only: never commits or modifies files.
.PARAMETER TaskID
    Mandatory ATLAS Task ID to validate against the QA report and Git state.
.PARAMETER QAReportPath
    Path to the completed QA Review Markdown document.
.PARAMETER FilesInScope
    Optional list of repo-relative files permitted for the task.
.PARAMETER ExpectedReportHash
    Optional SHA-256 hex digest of the approved QA report to detect post-approval modification.
.PARAMETER Path
    Target Git repository directory. Defaults to current working directory.
.PARAMETER Json
    Output machine-readable JSON instead of the terminal report.
.NOTES
    Exit Codes:
      0 = Approved (eligible for commit approval)
      1 = Needs Revision (Major findings, incomplete requirements, or Needs Revision verdict)
      2 = Rejected (Critical findings or Rejected verdict)
      3 = Invalid QA report (missing file, malformed/template report, or hash mismatch)
      4 = Task ID mismatch
      5 = Invalid Git repository or Git not installed
      6 = Out-of-scope file changes detected
      7 = Missing or unverified evidence
      8 = Internal error
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$TaskID,

    [Parameter(Mandatory = $true)]
    [string]$QAReportPath,

    [string[]]$FilesInScope = @(),

    [string]$ExpectedReportHash = '',

    [string]$Path = (Get-Location).Path,

    [switch]$Json
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Invoke-GitReadOnly {
    param(
        [string]$RepoPath,
        [string[]]$GitArgs
    )
    $prevPref = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    try {
        $output = & git -C $RepoPath -c core.quotepath=false @GitArgs 2>&1
        $code = $LASTEXITCODE
    } finally {
        $ErrorActionPreference = $prevPref
    }
    $lines = @()
    foreach ($item in $output) {
        if ($null -ne $item) { $lines += $item.ToString() }
    }
    return [pscustomobject]@{
        ExitCode = $code
        Lines    = $lines
        Text     = ($lines -join "`n").Trim()
    }
}

function Normalize-RepoPath {
    param([string]$InputPath)
    $p = $InputPath.Trim() -replace '\\', '/'
    while ($p.StartsWith('./')) { $p = $p.Substring(2) }
    return $p
}

function Test-IsPlaceholderOrEmpty {
    param([string]$Value)
    if ([string]::IsNullOrWhiteSpace($Value)) { return $true }
    $v = $Value.Trim()
    if ($v -match '^<.*>$') { return $true }
    if ($v -eq 'ATLAS-P<phase>-<AREA>-<NNN>') { return $true }
    return $false
}

function Test-IsNoneValue {
    param([string]$Value)
    if ([string]::IsNullOrWhiteSpace($Value)) { return $true }
    $v = $Value.Trim().ToLowerInvariant()
    return ($v -in @('none', 'n/a', 'na', 'none.', 'no', '-'))
}

function Write-QAGateResultAndExit {
    param(
        [System.Collections.IDictionary]$Report,
        [int]$Code,
        [switch]$AsJson
    )
    $Report.ExitCode = $Code
    if ($AsJson) {
        $Report | ConvertTo-Json -Depth 6
        exit $Code
    }

    Write-Output "=== ATLAS QA Gate ==="
    Write-Output ("Task ID              : {0}" -f $Report.TaskID)
    Write-Output ("Report Task ID       : {0}" -f $Report.ReportTaskID)
    Write-Output ("Verdict              : {0}" -f $Report.Verdict)
    Write-Output ("Gate Status          : {0}" -f $Report.GateStatus)
    Write-Output ("Approval Eligibility : {0}" -f $Report.ApprovalEligibility)
    Write-Output ("Evidence Status      : {0}" -f $Report.EvidenceStatus)
    Write-Output ("Git Status           : {0}" -f $Report.GitStatus)
    Write-Output ("Scope Validation     : {0}" -f $Report.ScopeValidation)
    Write-Output ("Report Hash (SHA256) : {0}" -f $Report.ReportHash)
    Write-Output ("Findings             : Critical={0}, Major={1}, Minor={2}, Informational={3}" -f `
        $Report.FindingsSummary.Critical, $Report.FindingsSummary.Major, $Report.FindingsSummary.Minor, $Report.FindingsSummary.Informational)
    if (@($Report.BlockingReasons).Count -gt 0) {
        Write-Output ("Blocking Reasons ({0}):" -f @($Report.BlockingReasons).Count)
        foreach ($r in @($Report.BlockingReasons)) {
            Write-Output ("  - {0}" -f $r)
        }
    }
    Write-Output ("Exit Code            : {0}" -f $Code)
    exit $Code
}

$blockingReasons = New-Object System.Collections.Generic.List[string]

$result = [ordered]@{
    TaskID              = $TaskID
    ReportTaskID        = $null
    QAReportPath        = $QAReportPath
    ReportHash          = $null
    HashVerified        = $null
    Verdict             = 'Unknown'
    GateStatus          = 'InternalError'
    FindingsSummary     = [ordered]@{
        Critical      = 0
        Major         = 0
        Minor         = 0
        Informational = 0
    }
    RequirementsSummary = [ordered]@{
        Total      = 0
        Met        = 0
        Partial    = 0
        Missing    = 0
        Unverified = 0
    }
    EvidenceStatus      = 'Unknown'
    VerificationStatus  = 'Unknown'
    RemainingIssues     = $null
    GitStatus           = 'Unknown'
    CheckpointFound     = $false
    CheckpointCommit    = $null
    ChangedFiles        = @()
    OutOfScopeFiles     = @()
    ScopeValidation     = 'NotChecked'
    ApprovalEligibility = $false
    BlockingReasons     = @()
    Timestamp           = (Get-Date).ToString('o')
    ExitCode            = 8
}

try {
    # 1. Verify QA report file exists and compute SHA-256 hash
    if ([string]::IsNullOrWhiteSpace($QAReportPath) -or -not (Test-Path -LiteralPath $QAReportPath -PathType Leaf)) {
        $blockingReasons.Add("QA report file not found: '$QAReportPath'.")
        $result.GateStatus = 'InvalidQAReport'
        $result.BlockingReasons = @($blockingReasons.ToArray())
        Write-QAGateResultAndExit -Report $result -Code 3 -AsJson:$Json
    }

    $actualHash = (Get-FileHash -LiteralPath $QAReportPath -Algorithm SHA256).Hash.ToLowerInvariant()
    $result.ReportHash = $actualHash

    if (-not [string]::IsNullOrWhiteSpace($ExpectedReportHash)) {
        $expectedNorm = $ExpectedReportHash.Trim().ToLowerInvariant()
        if ($actualHash -ne $expectedNorm) {
            $result.HashVerified = $false
            $blockingReasons.Add("QA report SHA-256 mismatch (modified after approval). Expected '$expectedNorm', got '$actualHash'.")
            $result.GateStatus = 'InvalidQAReport'
            $result.BlockingReasons = @($blockingReasons.ToArray())
            Write-QAGateResultAndExit -Report $result -Code 3 -AsJson:$Json
        }
        $result.HashVerified = $true
    }

    # 2. Parse QA report Markdown (QA/qa_review_template.md format)
    $lines = Get-Content -LiteralPath $QAReportPath -Encoding UTF8
    if ($null -eq $lines -or @($lines).Count -eq 0) {
        $blockingReasons.Add('QA report file is empty.')
        $result.GateStatus = 'InvalidQAReport'
        $result.BlockingReasons = @($blockingReasons.ToArray())
        Write-QAGateResultAndExit -Report $result -Code 3 -AsJson:$Json
    }

    $section = ''
    $reportTaskId = $null
    $verdict = $null
    $verifiedResultsText = $null
    $unverifiedClaimsText = $null
    $scopeCheckText = $null
    $verificationStatusText = $null
    $remainingIssuesText = $null

    $reqTotal = 0; $reqMet = 0; $reqPartial = 0; $reqMissing = 0; $reqUnverified = 0
    $fCrit = 0; $fMaj = 0; $fMin = 0; $fInfo = 0

    foreach ($rawLine in $lines) {
        $line = $rawLine.Trim()

        if ($line -match '^##\s+(.+)$') {
            $section = $Matches[1].Trim().ToLowerInvariant()
            continue
        }

        if ($line -match '^-\s*\*\*Task ID:\*\*\s*(.+)$') {
            $reportTaskId = $Matches[1].Trim().Trim('`')
            continue
        }
        if ($line -match '^-\s*\*\*QA Verdict:\*\*\s*(.+)$') {
            $verdict = $Matches[1].Trim().Trim('`')
            continue
        }
        if ($line -match '^-\s*\*\*Verified results:\*\*\s*(.+)$') {
            $verifiedResultsText = $Matches[1].Trim()
            continue
        }
        if ($line -match '^-\s*\*\*Unverified claims:\*\*\s*(.+)$') {
            $unverifiedClaimsText = $Matches[1].Trim()
            continue
        }
        if ($line -match '^-\s*\*\*Scope check:\*\*\s*(.+)$') {
            $scopeCheckText = $Matches[1].Trim()
            continue
        }
        if ($line -match '^-\s*\*\*Verification status:\*\*\s*(.+)$') {
            $verificationStatusText = $Matches[1].Trim()
            continue
        }
        if ($line -match '^-\s*\*\*Remaining issues:\*\*\s*(.+)$') {
            $remainingIssuesText = $Matches[1].Trim()
            continue
        }

        # Parse Markdown table rows in Requirement Check & Findings sections
        if ($line.StartsWith('|') -and $line.EndsWith('|')) {
            $cells = @($line.Trim('|').Split('|') | ForEach-Object { $_.Trim().Trim('`') })
            if ($cells.Count -lt 3) { continue }
            # Skip separator rows (---) and header rows
            if ($cells[0] -match '^[-:\s]+$') { continue }

            if ($section -like '*requirement*') {
                if ($cells[0] -match '^Requirement' -or (Test-IsPlaceholderOrEmpty $cells[0])) { continue }
                $reqStatus = $cells[1].ToLowerInvariant()
                $reqEvid = $cells[2].ToLowerInvariant()
                if ((Test-IsPlaceholderOrEmpty $reqStatus) -or (Test-IsPlaceholderOrEmpty $reqEvid)) { continue }
                $reqTotal++
                if ($reqStatus -eq 'met') { $reqMet++ }
                elseif ($reqStatus -eq 'partial') { $reqPartial++ }
                elseif ($reqStatus -eq 'missing') { $reqMissing++ }
                else { $reqMissing++ }

                if ($reqEvid -like '*unverified*' -or $reqEvid -like '*none*' -or $reqEvid -like '*missing*') {
                    $reqUnverified++
                }
            } elseif ($section -like '*finding*') {
                if ($cells[0] -match '^ID$' -or (Test-IsPlaceholderOrEmpty $cells[1])) { continue }
                $sev = $cells[1].ToLowerInvariant()
                if (Test-IsNoneValue $sev) { continue }
                if ($sev -eq 'critical') { $fCrit++ }
                elseif ($sev -eq 'major') { $fMaj++ }
                elseif ($sev -eq 'minor') { $fMin++ }
                elseif ($sev -eq 'informational' -or $sev -eq 'info') { $fInfo++ }
            }
        }
    }

    $result.ReportTaskID = $reportTaskId
    $result.VerificationStatus = if ($verificationStatusText) { $verificationStatusText } else { 'InferredFromRequirements' }
    $result.RemainingIssues = $remainingIssuesText
    $result.FindingsSummary.Critical = $fCrit
    $result.FindingsSummary.Major = $fMaj
    $result.FindingsSummary.Minor = $fMin
    $result.FindingsSummary.Informational = $fInfo
    $result.RequirementsSummary.Total = $reqTotal
    $result.RequirementsSummary.Met = $reqMet
    $result.RequirementsSummary.Partial = $reqPartial
    $result.RequirementsSummary.Missing = $reqMissing
    $result.RequirementsSummary.Unverified = $reqUnverified

    # Validate required header fields (reject unfilled template or malformed report)
    if ((Test-IsPlaceholderOrEmpty $reportTaskId) -or [string]::IsNullOrWhiteSpace($verdict)) {
        $blockingReasons.Add('QA report is missing valid Task ID or QA Verdict (or is an unfilled template).')
        $result.GateStatus = 'InvalidQAReport'
        $result.BlockingReasons = @($blockingReasons.ToArray())
        Write-QAGateResultAndExit -Report $result -Code 3 -AsJson:$Json
    }

    $allowedVerdicts = @('Approved', 'Needs Revision', 'Rejected')
    $matchedVerdict = $allowedVerdicts | Where-Object { $_.ToLowerInvariant() -eq $verdict.ToLowerInvariant() } | Select-Object -First 1
    if (-not $matchedVerdict) {
        $blockingReasons.Add("Invalid QA Verdict '$verdict'. Expected: Approved, Needs Revision, or Rejected.")
        $result.GateStatus = 'InvalidQAReport'
        $result.BlockingReasons = @($blockingReasons.ToArray())
        Write-QAGateResultAndExit -Report $result -Code 3 -AsJson:$Json
    }
    $result.Verdict = $matchedVerdict

    # 3. Verify Task ID matches requested task
    if ($reportTaskId -ne $TaskID) {
        $blockingReasons.Add("Task ID mismatch: requested '$TaskID', but QA report is for '$reportTaskId'.")
        $result.GateStatus = 'TaskIDMismatch'
        $result.BlockingReasons = @($blockingReasons.ToArray())
        Write-QAGateResultAndExit -Report $result -Code 4 -AsJson:$Json
    }

    # 4. Git Integration via Get-AtlasGitStatus.ps1
    $statusScript = Join-Path $PSScriptRoot 'Get-AtlasGitStatus.ps1'
    if (-not (Test-Path -LiteralPath $statusScript)) {
        $blockingReasons.Add("Required script not found: $statusScript")
        $result.GateStatus = 'InternalError'
        $result.BlockingReasons = @($blockingReasons.ToArray())
        Write-QAGateResultAndExit -Report $result -Code 8 -AsJson:$Json
    }

    $normalizedScope = New-Object System.Collections.Generic.List[string]
    foreach ($sf in $FilesInScope) {
        if (-not [string]::IsNullOrWhiteSpace($sf)) {
            $normalizedScope.Add((Normalize-RepoPath -InputPath $sf))
        }
    }

    $prevPref = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    try {
        if ($normalizedScope.Count -gt 0) {
            $statusRaw = & $statusScript -Path $Path -FilesInScope @($normalizedScope.ToArray()) -Json 2>&1
        } else {
            $statusRaw = & $statusScript -Path $Path -Json 2>&1
        }
        $statusCode = $LASTEXITCODE
    } finally {
        $ErrorActionPreference = $prevPref
    }

    $statusObj = (($statusRaw | ForEach-Object { $_.ToString() }) -join "`n") | ConvertFrom-Json
    if ($statusCode -in @(3, 4, 5) -or -not $statusObj.IsGitRepository) {
        $result.GitStatus = $statusObj.WorkingTreeStatus
        $blockingReasons.Add("Invalid Git repository: $($statusObj.Error)")
        $result.GateStatus = 'InvalidRepository'
        $result.BlockingReasons = @($blockingReasons.ToArray())
        Write-QAGateResultAndExit -Report $result -Code 5 -AsJson:$Json
    }

    $repoRoot = $statusObj.RepositoryRoot
    $result.GitStatus = $statusObj.WorkingTreeStatus

    # Check checkpoint tag linkage
    $cpTag = "checkpoint/$TaskID"
    $cpCheck = Invoke-GitReadOnly -RepoPath $repoRoot -GitArgs @('rev-parse', '--verify', '--quiet', "refs/tags/$cpTag")
    if ($cpCheck.ExitCode -eq 0) {
        $cpHashRes = Invoke-GitReadOnly -RepoPath $repoRoot -GitArgs @('rev-list', '-n', '1', $cpTag)
        if ($cpHashRes.ExitCode -eq 0) {
            $result.CheckpointFound = $true
            $result.CheckpointCommit = $cpHashRes.Text
        }
    }

    # Collect changed files (working tree)
    $changedList = New-Object System.Collections.Generic.List[string]
    foreach ($list in @($statusObj.StagedFiles, $statusObj.ModifiedFiles, $statusObj.UntrackedFiles, $statusObj.DeletedFiles, $statusObj.ConflictedFiles)) {
        foreach ($cf in @($list)) {
            $normCf = Normalize-RepoPath -InputPath $cf
            if (-not $changedList.Contains($normCf)) { $changedList.Add($normCf) }
        }
    }
    $result.ChangedFiles = @($changedList.ToArray())

    # Validate FilesInScope if provided
    if ($normalizedScope.Count -gt 0) {
        $oos = @($statusObj.OutOfScopeFiles)
        $result.OutOfScopeFiles = $oos
        if ($oos.Count -gt 0) {
            $result.ScopeValidation = 'OutOfScopeDetected'
            $blockingReasons.Add("Out-of-scope file changes detected: $($oos -join ', ').")
        } else {
            $result.ScopeValidation = 'Valid'
        }
    } else {
        $result.ScopeValidation = 'NotProvided'
    }

    if ($statusCode -eq 2 -or $statusObj.HasMergeConflicts) {
        $blockingReasons.Add('Repository contains merge conflicts.')
    }

    # 5. Evaluate Evidence Sufficiency
    $missingEvidenceReasons = New-Object System.Collections.Generic.List[string]
    if ($reqTotal -eq 0) {
        $missingEvidenceReasons.Add('No completed Requirement Check rows found in QA report.')
    }
    if ($reqUnverified -gt 0) {
        $missingEvidenceReasons.Add("$reqUnverified requirement(s) marked with Unverified evidence.")
    }
    if ((Test-IsPlaceholderOrEmpty $verifiedResultsText) -or (Test-IsNoneValue $verifiedResultsText)) {
        $missingEvidenceReasons.Add('Evidence Audit has no Verified results.')
    }
    if (-not (Test-IsPlaceholderOrEmpty $unverifiedClaimsText) -and -not (Test-IsNoneValue $unverifiedClaimsText)) {
        $missingEvidenceReasons.Add("Unverified claims present in Evidence Audit: $unverifiedClaimsText")
    }
    if ($scopeCheckText -and $scopeCheckText -match '^No\b') {
        $blockingReasons.Add("QA report Scope check failed: $scopeCheckText")
    }

    $result.EvidenceStatus = if ($missingEvidenceReasons.Count -eq 0) { 'Sufficient' } else { 'Insufficient' }

    # 6. Apply Verdict & Blocking Priority Rules
    if ($matchedVerdict -eq 'Rejected' -or $fCrit -gt 0) {
        if ($matchedVerdict -eq 'Rejected') { $blockingReasons.Add('QA Verdict is Rejected.') }
        if ($fCrit -gt 0) { $blockingReasons.Add("$fCrit unresolved Critical finding(s) block approval.") }
        $result.GateStatus = 'Rejected'
        $result.ApprovalEligibility = $false
        $result.BlockingReasons = @($blockingReasons.ToArray())
        Write-QAGateResultAndExit -Report $result -Code 2 -AsJson:$Json
    }

    if ($result.ScopeValidation -eq 'OutOfScopeDetected') {
        $result.GateStatus = 'OutOfScopeChanges'
        $result.ApprovalEligibility = $false
        $result.BlockingReasons = @($blockingReasons.ToArray())
        Write-QAGateResultAndExit -Report $result -Code 6 -AsJson:$Json
    }

    if ($matchedVerdict -eq 'Needs Revision' -or $fMaj -gt 0 -or $reqMissing -gt 0 -or $reqPartial -gt 0) {
        if ($matchedVerdict -eq 'Needs Revision') { $blockingReasons.Add('QA Verdict is Needs Revision.') }
        if ($fMaj -gt 0) { $blockingReasons.Add("$fMaj unresolved Major finding(s) block approval.") }
        if ($reqMissing -gt 0) { $blockingReasons.Add("$reqMissing requirement(s) marked Missing.") }
        if ($reqPartial -gt 0) { $blockingReasons.Add("$reqPartial requirement(s) marked Partial.") }
        $result.GateStatus = 'NeedsRevision'
        $result.ApprovalEligibility = $false
        $result.BlockingReasons = @($blockingReasons.ToArray())
        Write-QAGateResultAndExit -Report $result -Code 1 -AsJson:$Json
    }

    if ($missingEvidenceReasons.Count -gt 0) {
        foreach ($mer in $missingEvidenceReasons) { $blockingReasons.Add($mer) }
        $result.GateStatus = 'MissingEvidence'
        $result.ApprovalEligibility = $false
        $result.BlockingReasons = @($blockingReasons.ToArray())
        Write-QAGateResultAndExit -Report $result -Code 7 -AsJson:$Json
    }

    if ($blockingReasons.Count -gt 0) {
        $result.GateStatus = 'Rejected'
        $result.ApprovalEligibility = $false
        $result.BlockingReasons = @($blockingReasons.ToArray())
        Write-QAGateResultAndExit -Report $result -Code 2 -AsJson:$Json
    }

    $result.GateStatus = 'Approved'
    $result.ApprovalEligibility = $true
    $result.BlockingReasons = @()
    Write-QAGateResultAndExit -Report $result -Code 0 -AsJson:$Json
} catch {
    $blockingReasons.Add("Internal QA Gate error: $($_.Exception.Message)")
    $result.GateStatus = 'InternalError'
    $result.ApprovalEligibility = $false
    $result.BlockingReasons = @($blockingReasons.ToArray())
    Write-QAGateResultAndExit -Report $result -Code 8 -AsJson:$Json
}
