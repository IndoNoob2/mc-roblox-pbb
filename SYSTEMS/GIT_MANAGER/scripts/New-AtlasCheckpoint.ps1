<#
.SYNOPSIS
    Safe Git Checkpoint Manager for Project ATLAS (ATLAS-GIT-003).
.DESCRIPTION
    Creates an annotated Git tag checkpoint/<TaskID> on a verified clean repository
    and records checkpoint metadata in SYSTEMS/GIT_MANAGER/logs/checkpoints.json.
    Never stages, commits, resets, cleans, stashes, force-tags, pushes, or deletes tags.
.PARAMETER TaskID
    Mandatory ATLAS Task ID (e.g. ATLAS-GIT-003).
.PARAMETER Path
    Target Git repository directory. Defaults to current working directory.
.PARAMETER MetadataPath
    Optional path to checkpoints.json. Defaults to <RepoRoot>/SYSTEMS/GIT_MANAGER/logs/checkpoints.json.
.PARAMETER Json
    Output machine-readable JSON instead of the terminal report.
.NOTES
    Exit Codes:
      0 = Checkpoint created, verified, and recorded
      1 = Dirty repository (uncommitted changes) — aborted
      2 = Merge conflicts or active Git operation — aborted
      3 = Invalid repository or no commits yet
      4 = Git executable not found
      5 = Invalid TaskID or unexpected Git error
      6 = Duplicate Task ID or existing tag — aborted
      7 = Metadata read/write error (if after tag creation, orphaned tag reported)
      8 = Tag-to-commit verification failed (tag preserved)
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [ValidateNotNullOrEmpty()]
    [string]$TaskID,

    [string]$Path = (Get-Location).Path,

    [string]$MetadataPath = '',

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

function Write-CheckpointResultAndExit {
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

    Write-Output "=== ATLAS Git Checkpoint Manager ==="
    Write-Output ("Task ID           : {0}" -f $Report.TaskID)
    Write-Output ("Checkpoint Status : {0}" -f $Report.CheckpointStatus)
    if ($Report.RepositoryRoot) {
        Write-Output ("Repository Root   : {0}" -f $Report.RepositoryRoot)
        Write-Output ("Branch            : {0}" -f $Report.Branch)
        Write-Output ("Commit Hash       : {0}" -f $Report.CommitHash)
    }
    if ($Report.TagName) {
        Write-Output ("Tag Name          : {0}" -f $Report.TagName)
        Write-Output ("Tag Verified      : {0}" -f $Report.TagVerified)
    }
    if ($Report.MetadataPath) {
        Write-Output ("Metadata Path     : {0}" -f $Report.MetadataPath)
    }
    if ($Report.OrphanedTag) {
        Write-Output ("WARNING OrphanTag : {0} (tag was created and intentionally preserved)" -f $Report.OrphanedTag)
    }
    if ($Report.Error) {
        Write-Output ("Error             : {0}" -f $Report.Error)
    }

    $dirtySections = [ordered]@{
        'Conflicted Files' = $Report.ConflictedFiles
        'Staged Files'     = $Report.StagedFiles
        'Modified Files'   = $Report.ModifiedFiles
        'Untracked Files'  = $Report.UntrackedFiles
        'Deleted Files'    = $Report.DeletedFiles
    }
    foreach ($label in $dirtySections.Keys) {
        $items = @($dirtySections[$label])
        if ($items.Count -gt 0) {
            Write-Output ("{0} ({1}):" -f $label, $items.Count)
            foreach ($f in $items) {
                Write-Output ("  - {0}" -f $f)
            }
        }
    }

    Write-Output ("Exit Code         : {0}" -f $Code)
    exit $Code
}

$timestamp = (Get-Date).ToString('o')
$tagName = "checkpoint/$TaskID"

$report = [ordered]@{
    TaskID           = $TaskID
    Timestamp        = $timestamp
    RepositoryRoot   = $null
    Branch           = $null
    CommitHash       = $null
    TagName          = $tagName
    CheckpointStatus = 'Failed'
    TagVerified      = $false
    MetadataPath     = $null
    MetadataWritten  = $false
    OrphanedTag      = $null
    StagedFiles      = @()
    ModifiedFiles    = @()
    UntrackedFiles   = @()
    DeletedFiles     = @()
    ConflictedFiles  = @()
    ExitCode         = 5
    Error            = $null
}

# 1. Validate TaskID format (safe for Git ref names)
if ($TaskID -notmatch '^[A-Za-z0-9][A-Za-z0-9._-]*$' -or $TaskID -match '\.\.') {
    $report.CheckpointStatus = 'RejectedInvalidTaskID'
    $report.Error = "Invalid TaskID '$TaskID'. Use only letters, digits, '.', '_', '-' without '..'."
    Write-CheckpointResultAndExit -Report $report -Code 5 -AsJson:$Json
}

# 2. Verify repository state via Get-AtlasGitStatus.ps1
$statusScript = Join-Path $PSScriptRoot 'Get-AtlasGitStatus.ps1'
if (-not (Test-Path -LiteralPath $statusScript)) {
    $report.CheckpointStatus = 'DependencyMissing'
    $report.Error = "Required script not found: $statusScript"
    Write-CheckpointResultAndExit -Report $report -Code 5 -AsJson:$Json
}

$prevPref = $ErrorActionPreference
$ErrorActionPreference = 'Continue'
try {
    $statusRaw = & $statusScript -Path $Path -Json 2>&1
    $statusCode = $LASTEXITCODE
} finally {
    $ErrorActionPreference = $prevPref
}

$statusText = ($statusRaw | ForEach-Object { $_.ToString() }) -join "`n"
try {
    $statusObj = $statusText | ConvertFrom-Json
} catch {
    $report.CheckpointStatus = 'StatusCheckFailed'
    $report.Error = "Failed to parse Git Status Monitor output: $($_.Exception.Message)"
    Write-CheckpointResultAndExit -Report $report -Code 5 -AsJson:$Json
}

if ($statusCode -eq 4) {
    $report.CheckpointStatus = 'GitNotInstalled'
    $report.Error = $statusObj.Error
    Write-CheckpointResultAndExit -Report $report -Code 4 -AsJson:$Json
}
if ($statusCode -eq 3 -or -not $statusObj.IsGitRepository) {
    $report.CheckpointStatus = 'InvalidRepository'
    $report.Error = $statusObj.Error
    Write-CheckpointResultAndExit -Report $report -Code 3 -AsJson:$Json
}
if ($statusCode -eq 5) {
    $report.CheckpointStatus = 'GitError'
    $report.Error = $statusObj.Error
    Write-CheckpointResultAndExit -Report $report -Code 5 -AsJson:$Json
}

$repoRoot = $statusObj.RepositoryRoot
$report.RepositoryRoot = $repoRoot
$report.Branch = $statusObj.Branch
$report.CommitHash = $statusObj.CommitHash
$report.StagedFiles = @($statusObj.StagedFiles)
$report.ModifiedFiles = @($statusObj.ModifiedFiles)
$report.UntrackedFiles = @($statusObj.UntrackedFiles)
$report.DeletedFiles = @($statusObj.DeletedFiles)
$report.ConflictedFiles = @($statusObj.ConflictedFiles)

# 3. Abort if conflicts, active operations, or dirty working tree
if ($statusCode -eq 2 -or $statusObj.HasMergeConflicts -or @($statusObj.ActiveOperations).Count -gt 0) {
    $report.CheckpointStatus = 'BlockedConflict'
    $report.Error = 'Repository has merge conflicts or active Git operations. Aborting checkpoint.'
    Write-CheckpointResultAndExit -Report $report -Code 2 -AsJson:$Json
}

if ($statusCode -ne 0 -or $statusObj.WorkingTreeStatus -ne 'Clean') {
    $report.CheckpointStatus = 'BlockedDirtyTree'
    $report.Error = "Working tree is not clean ($($statusObj.UncommittedChangeCount) uncommitted change(s)). Aborting checkpoint without modifying any files."
    Write-CheckpointResultAndExit -Report $report -Code 1 -AsJson:$Json
}

if (-not $report.CommitHash -or $report.CommitHash -notmatch '^[0-9a-fA-F]{40}$') {
    $report.CheckpointStatus = 'InvalidRepository'
    $report.Error = 'Repository has no valid HEAD commit to checkpoint.'
    Write-CheckpointResultAndExit -Report $report -Code 3 -AsJson:$Json
}

# 4. Resolve metadata path and load existing metadata BEFORE creating tag
if ([string]::IsNullOrWhiteSpace($MetadataPath)) {
    $resolvedMetadataPath = Join-Path $repoRoot 'SYSTEMS\GIT_MANAGER\logs\checkpoints.json'
} else {
    $resolvedMetadataPath = $MetadataPath
}
$report.MetadataPath = $resolvedMetadataPath

$existingRecords = New-Object System.Collections.Generic.List[object]
if (Test-Path -LiteralPath $resolvedMetadataPath) {
    try {
        $rawMeta = Get-Content -LiteralPath $resolvedMetadataPath -Raw -Encoding UTF8
        if (-not [string]::IsNullOrWhiteSpace($rawMeta)) {
            $parsedMeta = $rawMeta | ConvertFrom-Json
            if ($parsedMeta -is [System.Array]) {
                foreach ($entry in $parsedMeta) { $existingRecords.Add($entry) }
            } elseif ($null -ne $parsedMeta) {
                $existingRecords.Add($parsedMeta)
            }
        }
    } catch {
        $report.CheckpointStatus = 'MetadataReadFailed'
        $report.Error = "Existing metadata file is invalid JSON ($resolvedMetadataPath): $($_.Exception.Message). Aborting before tag creation."
        Write-CheckpointResultAndExit -Report $report -Code 7 -AsJson:$Json
    }
}

# 5. Prevent duplicate Task ID in metadata or Git tags
foreach ($entry in $existingRecords) {
    if ($entry.TaskID -eq $TaskID -or $entry.TagName -eq $tagName) {
        $report.CheckpointStatus = 'DuplicateCheckpoint'
        $report.Error = "Checkpoint for TaskID '$TaskID' ($tagName) already exists in metadata."
        Write-CheckpointResultAndExit -Report $report -Code 6 -AsJson:$Json
    }
}

$tagExists = Invoke-GitSafe -RepoPath $repoRoot -GitArgs @('rev-parse', '--verify', '--quiet', "refs/tags/$tagName")
if ($tagExists.ExitCode -eq 0) {
    $report.CheckpointStatus = 'DuplicateCheckpoint'
    $report.Error = "Git tag '$tagName' already exists. Never overwriting existing tags."
    Write-CheckpointResultAndExit -Report $report -Code 6 -AsJson:$Json
}

# 6. Create annotated tag (never forced, never pushed)
$tagMessage = "ATLAS checkpoint for $TaskID at $timestamp"
$createTag = Invoke-GitSafe -RepoPath $repoRoot -GitArgs @('tag', '-a', $tagName, '-m', $tagMessage)
if ($createTag.ExitCode -ne 0) {
    $report.CheckpointStatus = 'TagCreationFailed'
    $report.Error = "Failed to create annotated tag '$tagName': $($createTag.Text)"
    Write-CheckpointResultAndExit -Report $report -Code 5 -AsJson:$Json
}

# 7. Verify tag points to expected commit (never auto-delete on failure)
$verifyTag = Invoke-GitSafe -RepoPath $repoRoot -GitArgs @('rev-list', '-n', '1', $tagName)
if ($verifyTag.ExitCode -ne 0 -or $verifyTag.Text -ne $report.CommitHash) {
    $report.CheckpointStatus = 'TagVerificationFailed'
    $report.OrphanedTag = $tagName
    $report.Error = "Tag '$tagName' verification failed. Expected '$($report.CommitHash)', got '$($verifyTag.Text)'. Tag was preserved."
    Write-CheckpointResultAndExit -Report $report -Code 8 -AsJson:$Json
}
$report.TagVerified = $true

# 8. Persist metadata safely (preserving existing records; atomic temp-file swap)
$newRecord = [ordered]@{
    TaskID         = $TaskID
    Timestamp      = $timestamp
    RepositoryRoot = $repoRoot
    Branch         = $report.Branch
    CommitHash     = $report.CommitHash
    TagName        = $tagName
    Status         = 'Verified'
}
$existingRecords.Add($newRecord)

try {
    $metaDir = Split-Path -Path $resolvedMetadataPath -Parent
    if ($metaDir -and -not (Test-Path -LiteralPath $metaDir)) {
        New-Item -ItemType Directory -Path $metaDir -Force | Out-Null
    }
    $jsonPayload = ConvertTo-Json -InputObject @($existingRecords.ToArray()) -Depth 5
    $tempFile = "$resolvedMetadataPath.tmp.$PID"
    [System.IO.File]::WriteAllText($tempFile, $jsonPayload, (New-Object System.Text.UTF8Encoding($false)))
    Move-Item -LiteralPath $tempFile -Destination $resolvedMetadataPath -Force
    $report.MetadataWritten = $true
} catch {
    if ($tempFile -and (Test-Path -LiteralPath $tempFile)) {
        Remove-Item -LiteralPath $tempFile -Force -ErrorAction SilentlyContinue
    }
    $report.CheckpointStatus = 'MetadataWriteFailed'
    $report.OrphanedTag = $tagName
    $report.Error = "Tag '$tagName' was created and verified, but failed to write metadata to '$resolvedMetadataPath': $($_.Exception.Message). Tag was NOT deleted."
    Write-CheckpointResultAndExit -Report $report -Code 7 -AsJson:$Json
}

$report.CheckpointStatus = 'Created'
Write-CheckpointResultAndExit -Report $report -Code 0 -AsJson:$Json
