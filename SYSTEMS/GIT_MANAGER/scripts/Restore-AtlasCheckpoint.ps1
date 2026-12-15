<#
.SYNOPSIS
    Safe Git Rollback & Recovery Protection for Project ATLAS (ATLAS-GIT-005).
.DESCRIPTION
    Resolves an ATLAS checkpoint by TaskID or tag, inspects repository safety,
    previews affected files, and performs authorized ScopedRestore or history-preserving
    FullRecovery (using git revert, never git reset --hard).
    Verifies restored contents against the checkpoint and logs to rollback_history.json.
.PARAMETER TaskID
    ATLAS Task ID associated with checkpoint/<TaskID>.
.PARAMETER CheckpointTag
    Explicit checkpoint tag name (e.g. checkpoint/ATLAS-TEST-001).
.PARAMETER Mode
    Preview (default, read-only), ScopedRestore (restore FilesInScope), or FullRecovery (history-preserving revert).
.PARAMETER FilesInScope
    Explicit repo-relative files approved for ScopedRestore (or filtered Preview).
.PARAMETER Authorize
    Required explicit user authorization switch for ScopedRestore and FullRecovery.
.PARAMETER Path
    Target Git repository directory. Defaults to current working directory.
.PARAMETER CheckpointMetadataPath
    Optional override for checkpoints.json path.
.PARAMETER RollbackLogPath
    Optional override for rollback_history.json path.
.PARAMETER Json
    Output machine-readable JSON instead of the terminal report.
.NOTES
    Exit Codes:
      0 = Preview succeeded or restoration completed and verified
      1 = Dirty working tree — aborted without modifying user work
      2 = Merge conflicts or active Git operation — aborted
      3 = Invalid path or not a Git repository
      4 = Git executable not found
      5 = Invalid parameters or unexpected Git error
      6 = Checkpoint not found, invalid tag/commit, or invalid FilesInScope
      7 = Explicit authorization required (-Authorize omitted) — preview shown
      8 = Restoration verification failed or rollback metadata write failed
      9 = Unsafe FullRecovery blocked (manual recovery instructions provided)
#>
[CmdletBinding()]
param(
    [string]$TaskID = '',

    [string]$CheckpointTag = '',

    [ValidateSet('Preview', 'ScopedRestore', 'FullRecovery')]
    [string]$Mode = 'Preview',

    [string[]]$FilesInScope = @(),

    [switch]$Authorize,

    [string]$Path = (Get-Location).Path,

    [string]$CheckpointMetadataPath = '',

    [string]$RollbackLogPath = '',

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

function Save-RollbackMetadata {
    param(
        [string]$LogFilePath,
        [System.Collections.IDictionary]$Record
    )
    $existing = New-Object System.Collections.Generic.List[object]
    if (Test-Path -LiteralPath $LogFilePath) {
        $raw = Get-Content -LiteralPath $LogFilePath -Raw -Encoding UTF8
        if (-not [string]::IsNullOrWhiteSpace($raw)) {
            $parsed = $raw | ConvertFrom-Json
            if ($parsed -is [System.Array]) {
                foreach ($item in $parsed) { $existing.Add($item) }
            } elseif ($null -ne $parsed) {
                $existing.Add($parsed)
            }
        }
    }
    $existing.Add($Record)
    $dir = Split-Path -Path $LogFilePath -Parent
    if ($dir -and -not (Test-Path -LiteralPath $dir)) {
        New-Item -ItemType Directory -Path $dir -Force | Out-Null
    }
    $payload = ConvertTo-Json -InputObject @($existing.ToArray()) -Depth 6
    $tmp = "$LogFilePath.tmp.$PID"
    try {
        [System.IO.File]::WriteAllText($tmp, $payload, (New-Object System.Text.UTF8Encoding($false)))
        Move-Item -LiteralPath $tmp -Destination $LogFilePath -Force
    } catch {
        if (Test-Path -LiteralPath $tmp) {
            Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
        }
        throw
    }
}

function Write-RestoreResultAndExit {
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

    Write-Output "=== ATLAS Git Rollback Protection ==="
    Write-Output ("Rollback ID        : {0}" -f $Report.RollbackID)
    Write-Output ("Mode               : {0}" -f $Report.RestorationMode)
    Write-Output ("Operation Status   : {0}" -f $Report.OperationStatus)
    Write-Output ("Task ID            : {0}" -f $Report.TaskID)
    Write-Output ("Checkpoint Tag     : {0}" -f $Report.CheckpointTag)
    if ($Report.CheckpointCommitHash) {
        Write-Output ("Checkpoint Commit  : {0}" -f $Report.CheckpointCommitHash)
        Write-Output ("Checkpoint Time    : {0}" -f $Report.CheckpointTimestamp)
        Write-Output ("Checkpoint Branch  : {0}" -f $Report.CheckpointBranch)
        Write-Output ("Metadata Found     : {0}" -f $Report.CheckpointMetadataFound)
    }
    if ($Report.PreviousHead) {
        Write-Output ("Previous HEAD      : {0}" -f $Report.PreviousHead)
        Write-Output ("Current Branch     : {0}" -f $Report.CurrentBranch)
    }
    Write-Output ("Verification       : {0}" -f $Report.VerificationResult)
    if ($Report.Error) {
        Write-Output ("Error              : {0}" -f $Report.Error)
    }
    if ($Report.ManualRecoveryGuide) {
        Write-Output ("Manual Recovery    : {0}" -f $Report.ManualRecoveryGuide)
    }

    $sections = [ordered]@{
        'Changes Since Checkpoint' = $Report.ChangesSinceCheckpoint
        'Preview Affected Files'   = $Report.PreviewAffectedFiles
        'Restored Files'           = $Report.RestoredFiles
        'Files Not Restored'       = $Report.FilesNotRestored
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

    Write-Output ("Exit Code          : {0}" -f $Code)
    exit $Code
}

$now = Get-Date
$timestamp = $now.ToString('o')

# 1. Resolve TaskID and CheckpointTag inputs
$resolvedTag = ''
$resolvedTaskId = ''
if (-not [string]::IsNullOrWhiteSpace($CheckpointTag)) {
    $resolvedTag = $CheckpointTag.Trim()
    if ($resolvedTag.StartsWith('checkpoint/')) {
        $resolvedTaskId = $resolvedTag.Substring('checkpoint/'.Length)
    } else {
        $resolvedTaskId = if ([string]::IsNullOrWhiteSpace($TaskID)) { $resolvedTag } else { $TaskID.Trim() }
        $resolvedTag = "checkpoint/$resolvedTag"
    }
} elseif (-not [string]::IsNullOrWhiteSpace($TaskID)) {
    $resolvedTaskId = $TaskID.Trim()
    $resolvedTag = "checkpoint/$resolvedTaskId"
}

$rollbackId = "RB-{0}-{1}" -f $now.ToString('yyyyMMdd-HHmmss'), ($(if ($resolvedTaskId) { $resolvedTaskId } else { 'UNKNOWN' }))

$report = [ordered]@{
    RollbackID              = $rollbackId
    TaskID                  = $resolvedTaskId
    CheckpointTag           = $resolvedTag
    CheckpointCommitHash    = $null
    CheckpointTimestamp     = $null
    CheckpointBranch        = $null
    CheckpointMetadataFound = $false
    RepositoryRoot          = $null
    CurrentBranch           = $null
    PreviousHead            = $null
    CurrentHead             = $null
    Timestamp               = $timestamp
    RestorationMode         = $Mode
    Authorized              = [bool]$Authorize
    ApprovedFiles           = @()
    ChangesSinceCheckpoint  = @()
    PreviewAffectedFiles    = @()
    RestoredFiles           = @()
    FilesNotRestored        = @()
    PostRestoreGitStatus    = $null
    CheckpointTagPreserved  = $false
    RollbackLogPath         = $null
    RollbackMetadataWritten = $false
    VerificationResult      = 'NotRun'
    OperationStatus         = 'Failed'
    ManualRecoveryGuide     = $null
    ExitCode                = 5
    Error                   = $null
}

if ([string]::IsNullOrWhiteSpace($resolvedTag)) {
    $report.OperationStatus = 'InvalidParameters'
    $report.Error = 'Either -TaskID or -CheckpointTag must be specified.'
    Write-RestoreResultAndExit -Report $report -Code 5 -AsJson:$Json
}

# 2. Repository Safety Inspection via Get-AtlasGitStatus.ps1
$statusScript = Join-Path $PSScriptRoot 'Get-AtlasGitStatus.ps1'
if (-not (Test-Path -LiteralPath $statusScript)) {
    $report.OperationStatus = 'DependencyMissing'
    $report.Error = "Required script not found: $statusScript"
    Write-RestoreResultAndExit -Report $report -Code 5 -AsJson:$Json
}

$prevPref = $ErrorActionPreference
$ErrorActionPreference = 'Continue'
try {
    $statusRaw = & $statusScript -Path $Path -Json 2>&1
    $statusCode = $LASTEXITCODE
} finally {
    $ErrorActionPreference = $prevPref
}

try {
    $statusObj = (($statusRaw | ForEach-Object { $_.ToString() }) -join "`n") | ConvertFrom-Json
} catch {
    $report.OperationStatus = 'StatusCheckFailed'
    $report.Error = "Failed to parse Git Status Monitor output: $($_.Exception.Message)"
    Write-RestoreResultAndExit -Report $report -Code 5 -AsJson:$Json
}

if ($statusCode -eq 4) {
    $report.OperationStatus = 'GitNotInstalled'
    $report.Error = $statusObj.Error
    Write-RestoreResultAndExit -Report $report -Code 4 -AsJson:$Json
}
if ($statusCode -eq 3 -or -not $statusObj.IsGitRepository) {
    $report.OperationStatus = 'InvalidRepository'
    $report.Error = $statusObj.Error
    Write-RestoreResultAndExit -Report $report -Code 3 -AsJson:$Json
}
if ($statusCode -eq 5) {
    $report.OperationStatus = 'GitError'
    $report.Error = $statusObj.Error
    Write-RestoreResultAndExit -Report $report -Code 5 -AsJson:$Json
}

$repoRoot = $statusObj.RepositoryRoot
$report.RepositoryRoot = $repoRoot
$report.CurrentBranch = $statusObj.Branch
$report.PreviousHead = $statusObj.CommitHash
$report.CurrentHead = $statusObj.CommitHash

if ($statusCode -eq 2 -or $statusObj.HasMergeConflicts -or @($statusObj.ActiveOperations).Count -gt 0) {
    $report.OperationStatus = 'BlockedConflict'
    $report.Error = 'Repository has merge conflicts or active Git operations. Aborting rollback.'
    Write-RestoreResultAndExit -Report $report -Code 2 -AsJson:$Json
}

# 3. Resolve & Verify Checkpoint Tag and Commit
$tagVerify = Invoke-GitSafe -RepoPath $repoRoot -GitArgs @('rev-parse', '--verify', '--quiet', "refs/tags/$resolvedTag")
if ($tagVerify.ExitCode -ne 0) {
    $report.OperationStatus = 'CheckpointNotFound'
    $report.Error = "Checkpoint tag '$resolvedTag' does not exist."
    Write-RestoreResultAndExit -Report $report -Code 6 -AsJson:$Json
}

$cpCommitRes = Invoke-GitSafe -RepoPath $repoRoot -GitArgs @('rev-list', '-n', '1', $resolvedTag)
if ($cpCommitRes.ExitCode -ne 0 -or $cpCommitRes.Text -notmatch '^[0-9a-fA-F]{40}$') {
    $report.OperationStatus = 'InvalidCheckpoint'
    $report.Error = "Checkpoint tag '$resolvedTag' does not resolve to a valid commit."
    Write-RestoreResultAndExit -Report $report -Code 6 -AsJson:$Json
}
$cpCommit = $cpCommitRes.Text

$commitObjCheck = Invoke-GitSafe -RepoPath $repoRoot -GitArgs @('rev-parse', '--verify', "$cpCommit^{commit}")
if ($commitObjCheck.ExitCode -ne 0) {
    $report.OperationStatus = 'InvalidCheckpoint'
    $report.Error = "Resolved hash '$cpCommit' is not a valid commit object."
    Write-RestoreResultAndExit -Report $report -Code 6 -AsJson:$Json
}
$report.CheckpointCommitHash = $cpCommit
$report.CheckpointTagPreserved = $true

# 4. Load Checkpoint Metadata (non-fatal if missing; fallback to Git commit date)
$cpMetaFile = if ([string]::IsNullOrWhiteSpace($CheckpointMetadataPath)) {
    Join-Path $repoRoot 'SYSTEMS\GIT_MANAGER\logs\checkpoints.json'
} else {
    $CheckpointMetadataPath
}
if (Test-Path -LiteralPath $cpMetaFile) {
    try {
        $rawCpMeta = Get-Content -LiteralPath $cpMetaFile -Raw -Encoding UTF8
        if (-not [string]::IsNullOrWhiteSpace($rawCpMeta)) {
            $parsedCp = $rawCpMeta | ConvertFrom-Json
            $cpArray = if ($parsedCp -is [System.Array]) { $parsedCp } else { @($parsedCp) }
            foreach ($entry in $cpArray) {
                if ($entry.TagName -eq $resolvedTag -or $entry.TaskID -eq $resolvedTaskId) {
                    $report.CheckpointMetadataFound = $true
                    $report.CheckpointTimestamp = $entry.Timestamp
                    $report.CheckpointBranch = $entry.Branch
                    break
                }
            }
        }
    } catch {
        $report.CheckpointMetadataFound = $false
    }
}
if (-not $report.CheckpointMetadataFound) {
    $dateRes = Invoke-GitSafe -RepoPath $repoRoot -GitArgs @('show', '-s', '--format=%aI', $cpCommit)
    $report.CheckpointTimestamp = if ($dateRes.ExitCode -eq 0) { $dateRes.Text } else { 'Unknown' }
    $report.CheckpointBranch = 'Unknown (metadata missing)'
}

# 5. Identify changes made after checkpoint
$diffSinceRes = Invoke-GitSafe -RepoPath $repoRoot -GitArgs @('diff', '--name-only', $cpCommit, 'HEAD')
$changesSince = New-Object System.Collections.Generic.List[string]
if ($diffSinceRes.ExitCode -eq 0) {
    foreach ($line in $diffSinceRes.Lines) {
        if (-not [string]::IsNullOrWhiteSpace($line)) {
            $changesSince.Add((Normalize-RepoPath -InputPath $line))
        }
    }
}
$report.ChangesSinceCheckpoint = @($changesSince.ToArray())

# 6. Validate FilesInScope when provided or required by ScopedRestore
$normalizedScope = New-Object System.Collections.Generic.List[string]
if ($FilesInScope.Count -gt 0) {
    foreach ($rf in $FilesInScope) {
        if ([string]::IsNullOrWhiteSpace($rf)) {
            $report.OperationStatus = 'InvalidScope'
            $report.Error = 'FilesInScope contains an empty entry.'
            Write-RestoreResultAndExit -Report $report -Code 6 -AsJson:$Json
        }
        $norm = Normalize-RepoPath -InputPath $rf
        if ($norm -eq '.' -or $norm -eq '*' -or $norm -match '[\*\?]' -or [System.IO.Path]::IsPathRooted($rf) -or ($norm -split '/') -contains '..') {
            $report.OperationStatus = 'InvalidScope'
            $report.Error = "Invalid path in FilesInScope: '$rf'. Wildcards, '.', absolute paths, and '..' traversal are forbidden."
            Write-RestoreResultAndExit -Report $report -Code 6 -AsJson:$Json
        }
        if (-not $normalizedScope.Contains($norm)) {
            $normalizedScope.Add($norm)
        }
    }
}

if ($Mode -eq 'ScopedRestore' -and $normalizedScope.Count -eq 0) {
    $report.OperationStatus = 'InvalidScope'
    $report.Error = 'ScopedRestore requires explicit -FilesInScope paths.'
    Write-RestoreResultAndExit -Report $report -Code 6 -AsJson:$Json
}

$report.ApprovedFiles = @($normalizedScope.ToArray())

# Compute preview affected files
if ($normalizedScope.Count -gt 0) {
    $report.PreviewAffectedFiles = @($normalizedScope.ToArray())
} else {
    $report.PreviewAffectedFiles = @($changesSince.ToArray())
}

# 7. Mode 1: Preview (always read-only)
if ($Mode -eq 'Preview') {
    $report.OperationStatus = 'PreviewOnly'
    $report.VerificationResult = 'PreviewOnly'
    $report.PostRestoreGitStatus = $statusObj.WorkingTreeStatus
    Write-RestoreResultAndExit -Report $report -Code 0 -AsJson:$Json
}

# 8. Rollback protection: refuse dirty working tree for ScopedRestore & FullRecovery
if ($statusCode -ne 0 -or $statusObj.WorkingTreeStatus -ne 'Clean') {
    $report.OperationStatus = 'BlockedDirtyTree'
    $report.Error = "Working tree is not clean ($($statusObj.UncommittedChangeCount) uncommitted change(s)). Refusing restoration to protect uncommitted user work."
    Write-RestoreResultAndExit -Report $report -Code 1 -AsJson:$Json
}

# 9. Require explicit authorization (-Authorize)
if (-not $Authorize) {
    $report.OperationStatus = 'AuthorizationRequired'
    $report.Error = "Explicit authorization required for $Mode. Review PreviewAffectedFiles and re-run with -Authorize."
    Write-RestoreResultAndExit -Report $report -Code 7 -AsJson:$Json
}

$resolvedRollbackLog = if ([string]::IsNullOrWhiteSpace($RollbackLogPath)) {
    Join-Path $repoRoot 'SYSTEMS\GIT_MANAGER\logs\rollback_history.json'
} else {
    $RollbackLogPath
}
$report.RollbackLogPath = $resolvedRollbackLog

$restored = New-Object System.Collections.Generic.List[string]
$notRestored = New-Object System.Collections.Generic.List[string]
$verificationPassed = $true
$finalCode = 0

# 10. Mode 2: ScopedRestore
if ($Mode -eq 'ScopedRestore') {
    foreach ($targetFile in $normalizedScope) {
        $blobCheck = Invoke-GitSafe -RepoPath $repoRoot -GitArgs @('cat-file', '-e', "$cpCommit`:$targetFile")
        if ($blobCheck.ExitCode -ne 0) {
            $notRestored.Add("$targetFile (not present in checkpoint)")
            $verificationPassed = $false
            continue
        }

        $restoreRes = Invoke-GitSafe -RepoPath $repoRoot -GitArgs @('restore', "--source=$cpCommit", '--worktree', '--', $targetFile)
        if ($restoreRes.ExitCode -ne 0) {
            $notRestored.Add("$targetFile (restore failed: $($restoreRes.Text))")
            $verificationPassed = $false
            continue
        }

        # Verify restored working-tree file blob hash matches checkpoint blob hash
        $expectedBlob = Invoke-GitSafe -RepoPath $repoRoot -GitArgs @('rev-parse', "$cpCommit`:$targetFile")
        $fullDiskPath = Join-Path $repoRoot ($targetFile -replace '/', '\')
        $actualBlob = Invoke-GitSafe -RepoPath $repoRoot -GitArgs @('hash-object', $fullDiskPath)
        if ($expectedBlob.ExitCode -eq 0 -and $actualBlob.ExitCode -eq 0 -and $expectedBlob.Text -eq $actualBlob.Text) {
            $restored.Add($targetFile)
        } else {
            $notRestored.Add("$targetFile (verification hash mismatch)")
            $verificationPassed = $false
        }
    }

    $report.RestoredFiles = @($restored.ToArray())
    $report.FilesNotRestored = @($notRestored.ToArray())

    if ($verificationPassed -and $restored.Count -eq $normalizedScope.Count) {
        $report.VerificationResult = 'Verified'
        $report.OperationStatus = 'Restored'
        $finalCode = 0
    } else {
        $report.VerificationResult = 'Failed'
        $report.OperationStatus = if ($restored.Count -gt 0) { 'PartialRestoration' } else { 'VerificationFailed' }
        $report.Error = "One or more scoped files could not be restored or verified: $($notRestored -join '; ')."
        $finalCode = 8
    }
}

# 11. Mode 3: FullRecovery (history-preserving revert; NEVER git reset --hard)
if ($Mode -eq 'FullRecovery') {
    if ($cpCommit -eq $report.PreviousHead) {
        $report.VerificationResult = 'Verified'
        $report.OperationStatus = 'AlreadyAtCheckpoint'
        $finalCode = 0
    } else {
        $ancestorCheck = Invoke-GitSafe -RepoPath $repoRoot -GitArgs @('merge-base', '--is-ancestor', $cpCommit, 'HEAD')
        if ($ancestorCheck.ExitCode -ne 0) {
            $report.OperationStatus = 'BlockedUnsafeRecovery'
            $report.VerificationResult = 'Blocked'
            $report.Error = "Checkpoint commit '$cpCommit' is not a direct ancestor of HEAD. Safe linear revert cannot be guaranteed."
            $report.ManualRecoveryGuide = "Inspect 'git log --graph --oneline' and manually create a recovery branch via 'git checkout -b recovery/$resolvedTaskId $resolvedTag'."
            Write-RestoreResultAndExit -Report $report -Code 9 -AsJson:$Json
        }

        $revertRes = Invoke-GitSafe -RepoPath $repoRoot -GitArgs @('revert', '--no-commit', "$cpCommit..HEAD")
        if ($revertRes.ExitCode -ne 0) {
            # Safely abort in-progress revert only (repo was verified clean before revert started)
            Invoke-GitSafe -RepoPath $repoRoot -GitArgs @('revert', '--abort') | Out-Null
            $report.OperationStatus = 'BlockedUnsafeRecovery'
            $report.VerificationResult = 'Blocked'
            $report.Error = "History-preserving revert encountered a conflict and was safely aborted: $($revertRes.Text)"
            $report.ManualRecoveryGuide = "Create an isolated recovery branch manually: 'git checkout -b recovery/$resolvedTaskId $resolvedTag'."
            Write-RestoreResultAndExit -Report $report -Code 9 -AsJson:$Json
        }

        $commitMsg = "[$resolvedTaskId] Safe full recovery to $resolvedTag"
        $commitRes = Invoke-GitSafe -RepoPath $repoRoot -GitArgs @('commit', '-m', $commitMsg)
        if ($commitRes.ExitCode -ne 0) {
            Invoke-GitSafe -RepoPath $repoRoot -GitArgs @('revert', '--abort') | Out-Null
            $report.OperationStatus = 'RecoveryCommitFailed'
            $report.VerificationResult = 'Failed'
            $report.Error = "Failed to finalize recovery commit: $($commitRes.Text)"
            Write-RestoreResultAndExit -Report $report -Code 8 -AsJson:$Json
        }

        $newHeadRes = Invoke-GitSafe -RepoPath $repoRoot -GitArgs @('rev-parse', 'HEAD')
        $report.CurrentHead = $newHeadRes.Text

        # Verify tree now matches checkpoint commit exactly
        $postTreeDiff = Invoke-GitSafe -RepoPath $repoRoot -GitArgs @('diff', '--name-only', $cpCommit, 'HEAD')
        if ($postTreeDiff.ExitCode -eq 0 -and $postTreeDiff.Lines.Count -eq 0) {
            $report.RestoredFiles = @($changesSince.ToArray())
            $report.VerificationResult = 'Verified'
            $report.OperationStatus = 'FullRecoveryCompleted'
            $finalCode = 0
        } else {
            $report.FilesNotRestored = @($postTreeDiff.Lines)
            $report.VerificationResult = 'Failed'
            $report.OperationStatus = 'VerificationFailed'
            $report.Error = "Tree after recovery differs from checkpoint on: $($postTreeDiff.Lines -join ', ')."
            $finalCode = 8
        }
    }
}

# 12. Verify checkpoint tag is preserved and capture post-restore Git status
$postTagCheck = Invoke-GitSafe -RepoPath $repoRoot -GitArgs @('rev-list', '-n', '1', $resolvedTag)
$report.CheckpointTagPreserved = ($postTagCheck.ExitCode -eq 0 -and $postTagCheck.Text -eq $cpCommit)
if (-not $report.CheckpointTagPreserved) {
    $report.VerificationResult = 'Failed'
    $finalCode = 8
}

$prevPref2 = $ErrorActionPreference
$ErrorActionPreference = 'Continue'
try {
    $postStatusRaw = & $statusScript -Path $repoRoot -Json 2>&1
    $postStatusObj = (($postStatusRaw | ForEach-Object { $_.ToString() }) -join "`n") | ConvertFrom-Json
    $report.PostRestoreGitStatus = $postStatusObj.WorkingTreeStatus
} catch {
    $report.PostRestoreGitStatus = 'Unknown'
} finally {
    $ErrorActionPreference = $prevPref2
}

# 13. Record restoration metadata in rollback_history.json
$logRecord = [ordered]@{
    RollbackID           = $report.RollbackID
    TaskID               = $report.TaskID
    CheckpointTag        = $report.CheckpointTag
    CheckpointCommitHash = $report.CheckpointCommitHash
    PreviousHead         = $report.PreviousHead
    Timestamp            = $report.Timestamp
    RestorationMode      = $report.RestorationMode
    ApprovedFiles        = $report.ApprovedFiles
    RestoredFiles        = $report.RestoredFiles
    VerificationResult   = $report.VerificationResult
    OperationStatus      = $report.OperationStatus
}

try {
    Save-RollbackMetadata -LogFilePath $resolvedRollbackLog -Record $logRecord
    $report.RollbackMetadataWritten = $true
} catch {
    $report.RollbackMetadataWritten = $false
    $report.Error = "Restoration ran ($($report.OperationStatus)), but failed to write rollback metadata: $($_.Exception.Message)"
    $finalCode = 8
}

Write-RestoreResultAndExit -Report $report -Code $finalCode -AsJson:$Json
