<#
.SYNOPSIS
    Read-only Git History Helper for Project ATLAS (ATLAS-GIT-004).
.DESCRIPTION
    Queries commit history, filters by Task ID, lists changed files for a commit,
    lists checkpoint/* tags, and resolves checkpoint tags to commit hashes.
    Strictly read-only; never modifies repository files or Git state.
.PARAMETER Path
    Target Git repository directory. Defaults to current working directory.
.PARAMETER Limit
    Maximum number of recent commits to return. Defaults to 10.
.PARAMETER TaskID
    Optional ATLAS Task ID filter for commit messages (fixed-string match).
.PARAMETER CommitHash
    Optional commit hash to inspect for changed files and details.
.PARAMETER ListCheckpoints
    Include all checkpoint/* tags and their resolved commit hashes.
.PARAMETER ResolveCheckpoint
    Resolve a specific checkpoint tag (either "checkpoint/<TaskID>" or "<TaskID>") to its commit hash.
.PARAMETER Json
    Output machine-readable JSON instead of the terminal report.
.NOTES
    Exit Codes:
      0 = History query succeeded
      3 = Invalid path or not a Git repository
      4 = Git executable not found
      5 = Unexpected Git or script error
      6 = Requested CommitHash or checkpoint tag not found
#>
[CmdletBinding()]
param(
    [string]$Path = (Get-Location).Path,

    [ValidateRange(1, 500)]
    [int]$Limit = 10,

    [string]$TaskID = '',

    [string]$CommitHash = '',

    [switch]$ListCheckpoints,

    [string]$ResolveCheckpoint = '',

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

function Write-HistoryResultAndExit {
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

    Write-Output "=== ATLAS Git History Helper ==="
    if ($Report.Error) {
        Write-Output ("Error           : {0}" -f $Report.Error)
        Write-Output ("Exit Code       : {0}" -f $Code)
        exit $Code
    }
    Write-Output ("Repository Root : {0}" -f $Report.RepositoryRoot)
    Write-Output ("Branch          : {0}" -f $Report.Branch)

    if ($Report.FilterTaskID) {
        Write-Output ("Filter Task ID  : {0}" -f $Report.FilterTaskID)
    }

    if ($null -ne $Report.SelectedCommit) {
        $sc = $Report.SelectedCommit
        Write-Output "Selected Commit :"
        Write-Output ("  Hash    : {0} ({1})" -f $sc.ShortHash, $sc.CommitHash)
        Write-Output ("  Date    : {0}" -f $sc.Date)
        Write-Output ("  Author  : {0}" -f $sc.Author)
        Write-Output ("  Message : {0}" -f $sc.Message)
        Write-Output ("  Changed Files ({0}):" -f @($sc.ChangedFiles).Count)
        foreach ($cf in @($sc.ChangedFiles)) {
            Write-Output ("    - [{0}] {1}" -f $cf.Status, $cf.Path)
        }
    }

    if ($null -ne $Report.ResolvedCheckpoint) {
        $rc = $Report.ResolvedCheckpoint
        Write-Output "Resolved Checkpoint:"
        Write-Output ("  Tag        : {0}" -f $rc.TagName)
        Write-Output ("  CommitHash : {0}" -f $rc.CommitHash)
    }

    if (@($Report.Checkpoints).Count -gt 0) {
        Write-Output ("Checkpoints ({0}):" -f @($Report.Checkpoints).Count)
        foreach ($cp in @($Report.Checkpoints)) {
            Write-Output ("  - {0} -> {1}" -f $cp.TagName, $cp.CommitHash)
        }
    }

    if (@($Report.Commits).Count -gt 0) {
        Write-Output ("Commits ({0}):" -f @($Report.Commits).Count)
        foreach ($c in @($Report.Commits)) {
            Write-Output ("  - {0} | {1} | {2} | {3}" -f $c.ShortHash, $c.Date, $c.Author, $c.Message)
        }
    } elseif ($null -eq $Report.SelectedCommit -and $null -eq $Report.ResolvedCheckpoint -and -not $ListCheckpoints) {
        Write-Output "Commits (0): None matching query."
    }

    Write-Output ("Exit Code       : {0}" -f $Code)
    exit $Code
}

$report = [ordered]@{
    Timestamp          = (Get-Date).ToString('o')
    RepositoryRoot     = $null
    Branch             = $null
    FilterTaskID       = if ([string]::IsNullOrWhiteSpace($TaskID)) { $null } else { $TaskID }
    Commits            = @()
    SelectedCommit     = $null
    Checkpoints        = @()
    ResolvedCheckpoint = $null
    ExitCode           = 5
    Error              = $null
}

# 1. Check Git installation and valid repository
if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    $report.Error = 'Git executable not found in PATH.'
    Write-HistoryResultAndExit -Report $report -Code 4 -AsJson:$Json
}

if (-not (Test-Path -LiteralPath $Path)) {
    $report.Error = "Target path does not exist: $Path"
    Write-HistoryResultAndExit -Report $report -Code 3 -AsJson:$Json
}

$resolvedPath = (Resolve-Path -LiteralPath $Path).Path
$insideCheck = Invoke-GitReadOnly -RepoPath $resolvedPath -GitArgs @('rev-parse', '--is-inside-work-tree')
if ($insideCheck.ExitCode -ne 0 -or $insideCheck.Text -ne 'true') {
    $report.Error = 'Target path is not inside a valid Git working tree.'
    Write-HistoryResultAndExit -Report $report -Code 3 -AsJson:$Json
}

$rootRes = Invoke-GitReadOnly -RepoPath $resolvedPath -GitArgs @('rev-parse', '--show-toplevel')
if ($rootRes.ExitCode -ne 0) {
    $report.Error = "Failed to locate repository root: $($rootRes.Text)"
    Write-HistoryResultAndExit -Report $report -Code 5 -AsJson:$Json
}
$repoRoot = $rootRes.Text
$report.RepositoryRoot = $repoRoot

$branchRes = Invoke-GitReadOnly -RepoPath $repoRoot -GitArgs @('symbolic-ref', '--short', 'HEAD')
$report.Branch = if ($branchRes.ExitCode -eq 0 -and $branchRes.Text) { $branchRes.Text } else { 'HEAD (detached)' }

$sep = [char]31

# 2. Inspect specific commit if -CommitHash provided
if (-not [string]::IsNullOrWhiteSpace($CommitHash)) {
    $verifyCommit = Invoke-GitReadOnly -RepoPath $repoRoot -GitArgs @('rev-parse', '--verify', "$CommitHash^{commit}")
    if ($verifyCommit.ExitCode -ne 0) {
        $report.Error = "Commit not found: '$CommitHash'."
        Write-HistoryResultAndExit -Report $report -Code 6 -AsJson:$Json
    }
    $fullHash = $verifyCommit.Text
    $metaRes = Invoke-GitReadOnly -RepoPath $repoRoot -GitArgs @('show', '-s', "--format=%H%x1f%h%x1f%aI%x1f%an%x1f%s", $fullHash)
    $parts = $metaRes.Text -split $sep

    $filesRes = Invoke-GitReadOnly -RepoPath $repoRoot -GitArgs @('diff-tree', '--no-commit-id', '--name-status', '-r', '--root', $fullHash)
    $changedFiles = New-Object System.Collections.Generic.List[object]
    foreach ($line in $filesRes.Lines) {
        if ([string]::IsNullOrWhiteSpace($line)) { continue }
        $cols = $line -split "`t"
        if ($cols.Count -ge 2) {
            $changedFiles.Add([ordered]@{
                Status = $cols[0]
                Path   = $cols[$cols.Count - 1]
            })
        }
    }

    $report.SelectedCommit = [ordered]@{
        CommitHash   = $parts[0]
        ShortHash    = $parts[1]
        Date         = $parts[2]
        Author       = $parts[3]
        Message      = if ($parts.Count -ge 5) { $parts[4] } else { '' }
        ChangedFiles = @($changedFiles.ToArray())
    }
}

# 3. Resolve specific checkpoint tag if -ResolveCheckpoint provided
if (-not [string]::IsNullOrWhiteSpace($ResolveCheckpoint)) {
    $tagToResolve = if ($ResolveCheckpoint.StartsWith('checkpoint/')) { $ResolveCheckpoint } else { "checkpoint/$ResolveCheckpoint" }
    $tagCheck = Invoke-GitReadOnly -RepoPath $repoRoot -GitArgs @('rev-parse', '--verify', '--quiet', "refs/tags/$tagToResolve")
    if ($tagCheck.ExitCode -ne 0) {
        $report.Error = "Checkpoint tag not found: '$tagToResolve'."
        Write-HistoryResultAndExit -Report $report -Code 6 -AsJson:$Json
    }
    $targetHashRes = Invoke-GitReadOnly -RepoPath $repoRoot -GitArgs @('rev-list', '-n', '1', $tagToResolve)
    if ($targetHashRes.ExitCode -ne 0) {
        $report.Error = "Failed to resolve checkpoint tag '$tagToResolve': $($targetHashRes.Text)"
        Write-HistoryResultAndExit -Report $report -Code 5 -AsJson:$Json
    }
    $report.ResolvedCheckpoint = [ordered]@{
        TagName    = $tagToResolve
        CommitHash = $targetHashRes.Text
    }
}

# 4. List checkpoint tags if -ListCheckpoints specified
if ($ListCheckpoints) {
    $tagsRes = Invoke-GitReadOnly -RepoPath $repoRoot -GitArgs @('tag', '-l', 'checkpoint/*')
    $cpList = New-Object System.Collections.Generic.List[object]
    foreach ($tag in $tagsRes.Lines) {
        if ([string]::IsNullOrWhiteSpace($tag)) { continue }
        $tHash = Invoke-GitReadOnly -RepoPath $repoRoot -GitArgs @('rev-list', '-n', '1', $tag)
        $cpList.Add([ordered]@{
            TagName    = $tag
            CommitHash = if ($tHash.ExitCode -eq 0) { $tHash.Text } else { $null }
        })
    }
    $report.Checkpoints = @($cpList.ToArray())
}

# 5. Query recent commits (always runs unless only -CommitHash / -ResolveCheckpoint / -ListCheckpoints were requested without -TaskID)
$shouldQueryLog = (-not [string]::IsNullOrWhiteSpace($TaskID)) -or ([string]::IsNullOrWhiteSpace($CommitHash) -and [string]::IsNullOrWhiteSpace($ResolveCheckpoint) -and -not $ListCheckpoints)
if ($shouldQueryLog) {
    $logArgs = @('log', "-n", "$Limit", "--format=%H%x1f%h%x1f%aI%x1f%an%x1f%s")
    if (-not [string]::IsNullOrWhiteSpace($TaskID)) {
        $logArgs += @('--fixed-strings', "--grep=$TaskID")
    }
    $logRes = Invoke-GitReadOnly -RepoPath $repoRoot -GitArgs $logArgs
    $commitList = New-Object System.Collections.Generic.List[object]
    if ($logRes.ExitCode -eq 0) {
        foreach ($line in $logRes.Lines) {
            if ([string]::IsNullOrWhiteSpace($line)) { continue }
            $parts = $line -split $sep
            if ($parts.Count -ge 4) {
                $commitList.Add([ordered]@{
                    CommitHash = $parts[0]
                    ShortHash  = $parts[1]
                    Date       = $parts[2]
                    Author     = $parts[3]
                    Message    = if ($parts.Count -ge 5) { $parts[4] } else { '' }
                })
            }
        }
    }
    $report.Commits = @($commitList.ToArray())
}

Write-HistoryResultAndExit -Report $report -Code 0 -AsJson:$Json
