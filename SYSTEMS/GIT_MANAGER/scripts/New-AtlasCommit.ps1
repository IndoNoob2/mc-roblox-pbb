<#
.SYNOPSIS
    Safe Scoped Commit Manager for Project ATLAS (ATLAS-GIT-004).
.DESCRIPTION
    Stages only explicitly declared FilesInScope and creates a verified commit
    tagged with TaskID after explicit approval (-Approve).
    Never runs git add ., never amends, never resets/cleans, never pushes,
    and never modifies unrelated staged changes.
.PARAMETER TaskID
    Mandatory ATLAS Task ID (e.g. ATLAS-GIT-004).
.PARAMETER CommitMessage
    Mandatory concise commit summary. Formatted as "[<TaskID>] <CommitMessage>".
.PARAMETER FilesInScope
    Explicit list of repo-relative file paths approved for staging and commit.
.PARAMETER Approve
    Required explicit approval switch to allow staging and committing.
.PARAMETER QAReportPath
    Optional path to a completed QA Review report. When provided (or with -RequireQAGate),
    Test-AtlasQAGate.ps1 must return Approved (Exit 0) before staging or committing.
.PARAMETER ExpectedQAReportHash
    Optional SHA-256 hash of the approved QA report passed to Test-AtlasQAGate.ps1.
.PARAMETER RequireQAGate
    Enforces QA Gate verification before commit (requires -QAReportPath).
.PARAMETER Path
    Target Git repository directory. Defaults to current working directory.
.PARAMETER Json
    Output machine-readable JSON instead of the terminal report.
.NOTES
    Exit Codes:
      0 = Scoped commit created and verified
      1 = No pending changes in FilesInScope
      2 = Merge conflicts or active Git operation detected — aborted
      3 = Invalid path or not a Git repository
      4 = Git executable not found
      5 = Invalid TaskID/CommitMessage or unexpected Git error
      6 = Empty or invalid FilesInScope (wildcard, traversal, or missing file)
      7 = Explicit approval required (-Approve not specified)
      8 = Out-of-scope staged changes detected — aborted without modifying index
      9 = Blocked by QA Gate (missing, unapproved, or failed QA review)
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$TaskID,

    [Parameter(Mandatory = $true)]
    [string]$CommitMessage,

    [string[]]$FilesInScope = @(),

    [switch]$Approve,

    [string]$QAReportPath = '',

    [string]$ExpectedQAReportHash = '',

    [switch]$RequireQAGate,

    [string]$Path = (Get-Location).Path,

    [switch]$Json
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Invoke-GitSafe {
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
        if ($null -ne $item) {
            $lines += $item.ToString()
        }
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

function Write-CommitResultAndExit {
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

    Write-Output "=== ATLAS Git Commit Manager ==="
    Write-Output ("Task ID          : {0}" -f $Report.TaskID)
    Write-Output ("Commit Status    : {0}" -f $Report.CommitStatus)
    if ($Report.RepositoryRoot) {
        Write-Output ("Repository Root  : {0}" -f $Report.RepositoryRoot)
        Write-Output ("Branch           : {0}" -f $Report.Branch)
    }
    if ($Report.FormattedMessage) {
        Write-Output ("Commit Message   : {0}" -f $Report.FormattedMessage)
    }
    if ($Report.CommitHash) {
        Write-Output ("Commit Hash      : {0}" -f $Report.CommitHash)
        Write-Output ("Commit Verified  : {0}" -f $Report.CommitVerified)
    }
    if ($Report.Error) {
        Write-Output ("Error            : {0}" -f $Report.Error)
    }

    $sections = [ordered]@{
        'Committed Files'              = $Report.CommittedFiles
        'Out-of-Scope Staged Files'    = $Report.OutOfScopeStagedFiles
        'Remaining Uncommitted Files'  = $Report.RemainingChanges
    }
    foreach ($label in $sections.Keys) {
        $items = @($sections[$label])
        if ($items.Count -gt 0) {
            Write-Output ("{0} ({1}):" -f $label, $items.Count)
            foreach ($f in $items) {
                Write-Output ("  - {0}" -f $f)
            }
        }
    }

    Write-Output ("Exit Code        : {0}" -f $Code)
    exit $Code
}

$report = [ordered]@{
    TaskID                = $TaskID
    Timestamp             = (Get-Date).ToString('o')
    RepositoryRoot        = $null
    Branch                = $null
    CommitStatus          = 'Failed'
    Approved              = [bool]$Approve
    QAGateChecked         = $false
    QAGateStatus          = 'NotRequested'
    FormattedMessage      = $null
    CommitHash            = $null
    CommitVerified        = $false
    FilesInScope          = @()
    CommittedFiles        = @()
    OutOfScopeStagedFiles = @()
    RemainingChanges      = @()
    ExitCode              = 5
    Error                 = $null
}

# 1. Validate TaskID and CommitMessage
if ([string]::IsNullOrWhiteSpace($TaskID) -or $TaskID -notmatch '^[A-Za-z0-9][A-Za-z0-9._-]*$' -or $TaskID -match '\.\.') {
    $report.CommitStatus = 'InvalidTaskID'
    $report.Error = "Invalid TaskID '$TaskID'. Use only letters, digits, '.', '_', '-' without '..'."
    Write-CommitResultAndExit -Report $report -Code 5 -AsJson:$Json
}

if ([string]::IsNullOrWhiteSpace($CommitMessage)) {
    $report.CommitStatus = 'InvalidCommitMessage'
    $report.Error = 'CommitMessage cannot be empty or whitespace.'
    Write-CommitResultAndExit -Report $report -Code 5 -AsJson:$Json
}

$trimmedMsg = $CommitMessage.Trim()
if ($trimmedMsg.StartsWith("[$TaskID]")) {
    $report.FormattedMessage = $trimmedMsg
} else {
    $report.FormattedMessage = "[$TaskID] $trimmedMsg"
}

# 2. Validate FilesInScope (reject empty, wildcards, '.', absolute paths, traversal)
if ($null -eq $FilesInScope -or $FilesInScope.Count -eq 0) {
    $report.CommitStatus = 'InvalidScope'
    $report.Error = 'FilesInScope is empty. Explicit repo-relative file paths are required.'
    Write-CommitResultAndExit -Report $report -Code 6 -AsJson:$Json
}

$normalizedScope = New-Object System.Collections.Generic.List[string]
foreach ($rawFile in $FilesInScope) {
    if ([string]::IsNullOrWhiteSpace($rawFile)) {
        $report.CommitStatus = 'InvalidScope'
        $report.Error = 'FilesInScope contains an empty entry.'
        Write-CommitResultAndExit -Report $report -Code 6 -AsJson:$Json
    }
    $norm = Normalize-RepoPath -InputPath $rawFile
    if ($norm -eq '.' -or $norm -eq '*' -or $norm -match '[\*\?]' -or [System.IO.Path]::IsPathRooted($rawFile) -or ($norm -split '/') -contains '..') {
        $report.CommitStatus = 'InvalidScope'
        $report.Error = "Invalid path in FilesInScope: '$rawFile'. Wildcards, '.', absolute paths, and '..' traversal are forbidden."
        Write-CommitResultAndExit -Report $report -Code 6 -AsJson:$Json
    }
    if (-not $normalizedScope.Contains($norm)) {
        $normalizedScope.Add($norm)
    }
}
$report.FilesInScope = @($normalizedScope.ToArray())

# 3. Inspect working tree via Get-AtlasGitStatus.ps1
$statusScript = Join-Path $PSScriptRoot 'Get-AtlasGitStatus.ps1'
if (-not (Test-Path -LiteralPath $statusScript)) {
    $report.CommitStatus = 'DependencyMissing'
    $report.Error = "Required script not found: $statusScript"
    Write-CommitResultAndExit -Report $report -Code 5 -AsJson:$Json
}

$prevPref = $ErrorActionPreference
$ErrorActionPreference = 'Continue'
try {
    $statusRaw = & $statusScript -Path $Path -FilesInScope $report.FilesInScope -Json 2>&1
    $statusCode = $LASTEXITCODE
} finally {
    $ErrorActionPreference = $prevPref
}

$statusText = ($statusRaw | ForEach-Object { $_.ToString() }) -join "`n"
try {
    $statusObj = $statusText | ConvertFrom-Json
} catch {
    $report.CommitStatus = 'StatusCheckFailed'
    $report.Error = "Failed to parse Git Status Monitor output: $($_.Exception.Message)"
    Write-CommitResultAndExit -Report $report -Code 5 -AsJson:$Json
}

if ($statusCode -eq 4) {
    $report.CommitStatus = 'GitNotInstalled'
    $report.Error = $statusObj.Error
    Write-CommitResultAndExit -Report $report -Code 4 -AsJson:$Json
}
if ($statusCode -eq 3 -or -not $statusObj.IsGitRepository) {
    $report.CommitStatus = 'InvalidRepository'
    $report.Error = $statusObj.Error
    Write-CommitResultAndExit -Report $report -Code 3 -AsJson:$Json
}
if ($statusCode -eq 5) {
    $report.CommitStatus = 'GitError'
    $report.Error = $statusObj.Error
    Write-CommitResultAndExit -Report $report -Code 5 -AsJson:$Json
}

$repoRoot = $statusObj.RepositoryRoot
$preCommitHead = $statusObj.CommitHash
$report.RepositoryRoot = $repoRoot
$report.Branch = $statusObj.Branch

if ($statusCode -eq 2 -or $statusObj.HasMergeConflicts -or @($statusObj.ActiveOperations).Count -gt 0) {
    $report.CommitStatus = 'BlockedConflict'
    $report.Error = 'Repository has merge conflicts or active Git operations. Aborting commit.'
    Write-CommitResultAndExit -Report $report -Code 2 -AsJson:$Json
}

# 4. Detect staged changes outside declared scope (never modify unrelated staged files)
$outOfScopeStaged = New-Object System.Collections.Generic.List[string]
foreach ($stagedFile in @($statusObj.StagedFiles)) {
    $normStaged = Normalize-RepoPath -InputPath $stagedFile
    if (-not $normalizedScope.Contains($normStaged)) {
        $outOfScopeStaged.Add($normStaged)
    }
}
if ($outOfScopeStaged.Count -gt 0) {
    $report.OutOfScopeStagedFiles = @($outOfScopeStaged.ToArray())
    $report.CommitStatus = 'BlockedOutOfScopeStaged'
    $report.Error = "Unrelated staged files detected outside FilesInScope: $($outOfScopeStaged -join ', '). Aborting without modifying staging area."
    Write-CommitResultAndExit -Report $report -Code 8 -AsJson:$Json
}

# 5. Validate every scoped file exists or has a tracked change, and collect changed scoped files
$allChangedSet = New-Object System.Collections.Generic.HashSet[string]
foreach ($list in @($statusObj.StagedFiles, $statusObj.ModifiedFiles, $statusObj.UntrackedFiles, $statusObj.DeletedFiles)) {
    foreach ($f in @($list)) {
        [void]$allChangedSet.Add((Normalize-RepoPath -InputPath $f))
    }
}

$scopedChangedFiles = New-Object System.Collections.Generic.List[string]
foreach ($scopeFile in $normalizedScope) {
    $fullDiskPath = Join-Path $repoRoot ($scopeFile -replace '/', '\')
    $isDirectory = (Test-Path -LiteralPath $fullDiskPath -PathType Container)
    if ($isDirectory) {
        $report.CommitStatus = 'InvalidScope'
        $report.Error = "Directory path not allowed in FilesInScope: '$scopeFile'. Specify individual files only."
        Write-CommitResultAndExit -Report $report -Code 6 -AsJson:$Json
    }
    $existsOnDisk = Test-Path -LiteralPath $fullDiskPath -PathType Leaf
    $hasChange = $allChangedSet.Contains($scopeFile)
    if (-not $existsOnDisk -and -not $hasChange) {
        $report.CommitStatus = 'InvalidScope'
        $report.Error = "Scoped file does not exist and has no pending Git change: '$scopeFile'."
        Write-CommitResultAndExit -Report $report -Code 6 -AsJson:$Json
    }
    if ($hasChange) {
        $scopedChangedFiles.Add($scopeFile)
    }
}

if ($scopedChangedFiles.Count -eq 0) {
    $report.CommitStatus = 'NoScopedChanges'
    $report.Error = 'None of the files in FilesInScope have uncommitted changes.'
    Write-CommitResultAndExit -Report $report -Code 1 -AsJson:$Json
}

# 6. Enforce explicit approval BEFORE staging or committing
if (-not $Approve) {
    $report.CommitStatus = 'ApprovalRequired'
    $report.Error = 'Explicit approval required. Re-run with -Approve to stage FilesInScope and create commit.'
    Write-CommitResultAndExit -Report $report -Code 7 -AsJson:$Json
}

# 6b. Enforce QA Gate when -QAReportPath or -RequireQAGate is provided
if ($RequireQAGate -or -not [string]::IsNullOrWhiteSpace($QAReportPath)) {
    $report.QAGateChecked = $true
    if ([string]::IsNullOrWhiteSpace($QAReportPath)) {
        $report.QAGateStatus = 'MissingQAReport'
        $report.CommitStatus = 'BlockedByQAGate'
        $report.Error = 'QA Gate required (-RequireQAGate) but -QAReportPath was not provided.'
        Write-CommitResultAndExit -Report $report -Code 9 -AsJson:$Json
    }

    $qaScript = Join-Path $PSScriptRoot 'Test-AtlasQAGate.ps1'
    if (-not (Test-Path -LiteralPath $qaScript)) {
        $report.QAGateStatus = 'DependencyMissing'
        $report.CommitStatus = 'BlockedByQAGate'
        $report.Error = "Required QA Gate script not found: $qaScript"
        Write-CommitResultAndExit -Report $report -Code 9 -AsJson:$Json
    }

    $qaArgs = @{
        TaskID       = $TaskID
        QAReportPath = $QAReportPath
        FilesInScope = $report.FilesInScope
        Path         = $repoRoot
        Json         = $true
    }
    if (-not [string]::IsNullOrWhiteSpace($ExpectedQAReportHash)) {
        $qaArgs['ExpectedReportHash'] = $ExpectedQAReportHash
    }

    $prevPrefQa = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    try {
        $qaRaw = & $qaScript @qaArgs 2>&1
        $qaCode = $LASTEXITCODE
    } finally {
        $ErrorActionPreference = $prevPrefQa
    }

    try {
        $qaObj = (($qaRaw | ForEach-Object { $_.ToString() }) -join "`n") | ConvertFrom-Json
        $report.QAGateStatus = $qaObj.GateStatus
        if ($qaCode -ne 0 -or -not $qaObj.ApprovalEligibility) {
            $reasons = if (@($qaObj.BlockingReasons).Count -gt 0) { @($qaObj.BlockingReasons) -join '; ' } else { "QA Gate exit code $qaCode" }
            $report.CommitStatus = 'BlockedByQAGate'
            $report.Error = "QA Gate blocked commit ($($qaObj.GateStatus)): $reasons"
            Write-CommitResultAndExit -Report $report -Code 9 -AsJson:$Json
        }
    } catch {
        $report.QAGateStatus = 'ParseFailed'
        $report.CommitStatus = 'BlockedByQAGate'
        $report.Error = "Failed to parse QA Gate output (exit $qaCode): $($_.Exception.Message)"
        Write-CommitResultAndExit -Report $report -Code 9 -AsJson:$Json
    }
}

# 7. Stage ONLY explicitly approved files (never git add .)
foreach ($fileToStage in $scopedChangedFiles) {
    $addResult = Invoke-GitSafe -RepoPath $repoRoot -GitArgs @('add', '--', $fileToStage)
    if ($addResult.ExitCode -ne 0) {
        $report.CommitStatus = 'StageFailed'
        $report.Error = "Failed to stage '$fileToStage': $($addResult.Text)"
        Write-CommitResultAndExit -Report $report -Code 5 -AsJson:$Json
    }
}

# 8. Re-verify index contains ONLY FilesInScope before committing
$cachedCheck = Invoke-GitSafe -RepoPath $repoRoot -GitArgs @('diff', '--cached', '--name-only')
if ($cachedCheck.ExitCode -ne 0) {
    $report.CommitStatus = 'IndexVerifyFailed'
    $report.Error = "Failed to inspect staged files: $($cachedCheck.Text)"
    Write-CommitResultAndExit -Report $report -Code 5 -AsJson:$Json
}

$unexpectedStaged = New-Object System.Collections.Generic.List[string]
foreach ($cf in $cachedCheck.Lines) {
    if ([string]::IsNullOrWhiteSpace($cf)) { continue }
    $normCf = Normalize-RepoPath -InputPath $cf
    if (-not $normalizedScope.Contains($normCf)) {
        $unexpectedStaged.Add($normCf)
    }
}
if ($unexpectedStaged.Count -gt 0) {
    $report.OutOfScopeStagedFiles = @($unexpectedStaged.ToArray())
    $report.CommitStatus = 'BlockedOutOfScopeStaged'
    $report.Error = "Unexpected out-of-scope staged files found prior to commit: $($unexpectedStaged -join ', '). Aborting commit."
    Write-CommitResultAndExit -Report $report -Code 8 -AsJson:$Json
}

# 9. Create commit (never --amend, never push)
$commitResult = Invoke-GitSafe -RepoPath $repoRoot -GitArgs @('commit', '-m', $report.FormattedMessage)
if ($commitResult.ExitCode -ne 0) {
    $report.CommitStatus = 'CommitFailed'
    $report.Error = "git commit failed: $($commitResult.Text)"
    Write-CommitResultAndExit -Report $report -Code 5 -AsJson:$Json
}

# 10. Verify resulting commit hash and list committed files
$newHeadResult = Invoke-GitSafe -RepoPath $repoRoot -GitArgs @('rev-parse', 'HEAD')
if ($newHeadResult.ExitCode -ne 0 -or $newHeadResult.Text -notmatch '^[0-9a-fA-F]{40}$' -or $newHeadResult.Text -eq $preCommitHead) {
    $report.CommitStatus = 'CommitVerificationFailed'
    $report.Error = "Could not verify new commit hash (got '$($newHeadResult.Text)')."
    Write-CommitResultAndExit -Report $report -Code 5 -AsJson:$Json
}

$report.CommitHash = $newHeadResult.Text
$report.CommitVerified = $true

$committedFilesResult = Invoke-GitSafe -RepoPath $repoRoot -GitArgs @('diff-tree', '--no-commit-id', '--name-only', '-r', '--root', $report.CommitHash)
if ($committedFilesResult.ExitCode -eq 0) {
    $report.CommittedFiles = @($committedFilesResult.Lines | Where-Object { -not [string]::IsNullOrWhiteSpace($_) })
}

# 11. Report remaining uncommitted changes via Get-AtlasGitStatus.ps1
$prevPref2 = $ErrorActionPreference
$ErrorActionPreference = 'Continue'
try {
    $postRaw = & $statusScript -Path $repoRoot -Json 2>&1
} finally {
    $ErrorActionPreference = $prevPref2
}
try {
    $postObj = (($postRaw | ForEach-Object { $_.ToString() }) -join "`n") | ConvertFrom-Json
    $remSet = New-Object System.Collections.Generic.List[string]
    foreach ($list in @($postObj.StagedFiles, $postObj.ModifiedFiles, $postObj.UntrackedFiles, $postObj.DeletedFiles, $postObj.ConflictedFiles)) {
        foreach ($rf in @($list)) {
            if (-not $remSet.Contains($rf)) { $remSet.Add($rf) }
        }
    }
    $report.RemainingChanges = @($remSet.ToArray())
} catch {
    $report.RemainingChanges = @()
}

$report.CommitStatus = 'Committed'
Write-CommitResultAndExit -Report $report -Code 0 -AsJson:$Json
