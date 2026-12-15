<#
.SYNOPSIS
    Read-only Git Status Monitor for Project ATLAS (ATLAS-GIT-002).
.DESCRIPTION
    Inspects a Git repository without modifying any files or Git history.
    Outputs a readable terminal report or machine-readable JSON (-Json).
.PARAMETER Path
    Target directory to inspect. Defaults to the current working directory.
.PARAMETER Json
    Output machine-readable JSON instead of the terminal report.
.PARAMETER FilesInScope
    Optional list of repo-relative paths allowed for a task. Changed files outside
    this list are reported in OutOfScopeFiles.
.NOTES
    Exit Codes:
      0 = Clean repository
      1 = Dirty repository (uncommitted changes, no conflicts)
      2 = Merge conflicts detected
      3 = Invalid path or not a Git repository
      4 = Git executable not found
      5 = Unexpected Git error
#>
[CmdletBinding()]
param(
    [string]$Path = (Get-Location).Path,
    [switch]$Json,
    [string[]]$FilesInScope = @()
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

function Write-ResultAndExit {
    param(
        [System.Collections.IDictionary]$Report,
        [int]$Code,
        [switch]$AsJson
    )
    if ($AsJson) {
        $Report | ConvertTo-Json -Depth 5
        exit $Code
    }

    Write-Output "=== ATLAS Git Status Monitor ==="
    Write-Output ("Status          : {0}" -f $Report.WorkingTreeStatus)
    Write-Output ("Valid Git Repo  : {0}" -f $Report.IsGitRepository)
    if ($Report.Error) {
        Write-Output ("Error           : {0}" -f $Report.Error)
        Write-Output ("Exit Code       : {0}" -f $Code)
        exit $Code
    }
    Write-Output ("Repository Root : {0}" -f $Report.RepositoryRoot)
    Write-Output ("Branch          : {0}" -f $Report.Branch)
    Write-Output ("Commit          : {0} ({1})" -f $Report.CommitShortHash, $Report.CommitHash)
    Write-Output ("Merge Conflicts : {0}" -f $Report.HasMergeConflicts)
    Write-Output ("Active Ops      : {0}" -f ($(if ($Report.ActiveOperations.Count -gt 0) { $Report.ActiveOperations -join ', ' } else { 'None' })))
    Write-Output ("Uncommitted     : {0}" -f $Report.UncommittedChangeCount)

    $sections = [ordered]@{
        'Conflicted Files'   = $Report.ConflictedFiles
        'Staged Files'       = $Report.StagedFiles
        'Modified Files'     = $Report.ModifiedFiles
        'Untracked Files'    = $Report.UntrackedFiles
        'Deleted Files'      = $Report.DeletedFiles
        'Out-of-Scope Files' = $Report.OutOfScopeFiles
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
    Write-Output ("Exit Code       : {0}" -f $Code)
    exit $Code
}

$baseReport = [ordered]@{
    Timestamp              = (Get-Date).ToString('o')
    TargetPath             = $Path
    IsGitRepository        = $false
    RepositoryRoot         = $null
    Branch                 = $null
    CommitHash             = $null
    CommitShortHash        = $null
    WorkingTreeStatus      = 'Error'
    HasMergeConflicts      = $false
    ActiveOperations       = @()
    UncommittedChangeCount = 0
    StagedFiles            = @()
    ModifiedFiles          = @()
    UntrackedFiles         = @()
    DeletedFiles           = @()
    ConflictedFiles        = @()
    OutOfScopeFiles        = @()
    ExitCode               = 5
    Error                  = $null
}

# 1. Check Git installation
if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    $baseReport.WorkingTreeStatus = 'GitNotInstalled'
    $baseReport.ExitCode = 4
    $baseReport.Error = 'Git executable not found in PATH.'
    Write-ResultAndExit -Report $baseReport -Code 4 -AsJson:$Json
}

# 2. Check target path exists
if (-not (Test-Path -LiteralPath $Path)) {
    $baseReport.WorkingTreeStatus = 'InvalidRepository'
    $baseReport.ExitCode = 3
    $baseReport.Error = "Target path does not exist: $Path"
    Write-ResultAndExit -Report $baseReport -Code 3 -AsJson:$Json
}

$resolvedPath = (Resolve-Path -LiteralPath $Path).Path
$baseReport.TargetPath = $resolvedPath

# 3. Verify directory is inside a Git work tree
$insideCheck = Invoke-GitReadOnly -RepoPath $resolvedPath -GitArgs @('rev-parse', '--is-inside-work-tree')
if ($insideCheck.ExitCode -ne 0 -or $insideCheck.Text -ne 'true') {
    $baseReport.WorkingTreeStatus = 'InvalidRepository'
    $baseReport.ExitCode = 3
    $baseReport.Error = 'Target path is not inside a valid Git working tree.'
    Write-ResultAndExit -Report $baseReport -Code 3 -AsJson:$Json
}

$baseReport.IsGitRepository = $true

# 4. Locate repository root and git dir
$rootResult = Invoke-GitReadOnly -RepoPath $resolvedPath -GitArgs @('rev-parse', '--show-toplevel')
if ($rootResult.ExitCode -ne 0) {
    $baseReport.ExitCode = 5
    $baseReport.Error = "Failed to locate repository root: $($rootResult.Text)"
    Write-ResultAndExit -Report $baseReport -Code 5 -AsJson:$Json
}
$repoRoot = $rootResult.Text
$baseReport.RepositoryRoot = $repoRoot

$gitDirResult = Invoke-GitReadOnly -RepoPath $repoRoot -GitArgs @('rev-parse', '--absolute-git-dir')
$gitDir = if ($gitDirResult.ExitCode -eq 0) { $gitDirResult.Text } else { $null }

# 5. Retrieve current branch (never assumes 'main')
$branchResult = Invoke-GitReadOnly -RepoPath $repoRoot -GitArgs @('symbolic-ref', '--short', 'HEAD')
if ($branchResult.ExitCode -eq 0 -and $branchResult.Text) {
    $baseReport.Branch = $branchResult.Text
} else {
    $abbrevResult = Invoke-GitReadOnly -RepoPath $repoRoot -GitArgs @('rev-parse', '--abbrev-ref', 'HEAD')
    if ($abbrevResult.ExitCode -eq 0 -and $abbrevResult.Text -eq 'HEAD') {
        $baseReport.Branch = 'HEAD (detached)'
    } elseif ($abbrevResult.ExitCode -eq 0) {
        $baseReport.Branch = $abbrevResult.Text
    } else {
        $baseReport.Branch = 'Unborn'
    }
}

# 6. Retrieve current commit hash (handles unborn repo gracefully)
$hashResult = Invoke-GitReadOnly -RepoPath $repoRoot -GitArgs @('rev-parse', 'HEAD')
if ($hashResult.ExitCode -eq 0 -and $hashResult.Text) {
    $baseReport.CommitHash = $hashResult.Text
    $shortResult = Invoke-GitReadOnly -RepoPath $repoRoot -GitArgs @('rev-parse', '--short', 'HEAD')
    $baseReport.CommitShortHash = if ($shortResult.ExitCode -eq 0) { $shortResult.Text } else { $hashResult.Text.Substring(0, [Math]::Min(7, $hashResult.Text.Length)) }
} else {
    $baseReport.CommitHash = 'None (no commits yet)'
    $baseReport.CommitShortHash = 'None'
}

# 7. Detect active merge/rebase/cherry-pick operations (read-only sentinel check)
$activeOps = New-Object System.Collections.Generic.List[string]
if ($gitDir) {
    if (Test-Path -LiteralPath (Join-Path $gitDir 'MERGE_HEAD')) { $activeOps.Add('Merge') }
    if ((Test-Path -LiteralPath (Join-Path $gitDir 'rebase-merge')) -or (Test-Path -LiteralPath (Join-Path $gitDir 'rebase-apply'))) { $activeOps.Add('Rebase') }
    if (Test-Path -LiteralPath (Join-Path $gitDir 'CHERRY_PICK_HEAD')) { $activeOps.Add('Cherry-Pick') }
    if (Test-Path -LiteralPath (Join-Path $gitDir 'REVERT_HEAD')) { $activeOps.Add('Revert') }
}
$baseReport.ActiveOperations = @($activeOps.ToArray())

# 8. Parse porcelain v1 status (-uall shows individual untracked files)
$statusResult = Invoke-GitReadOnly -RepoPath $repoRoot -GitArgs @('status', '--porcelain=v1', '-uall')
if ($statusResult.ExitCode -ne 0) {
    $baseReport.ExitCode = 5
    $baseReport.Error = "git status failed: $($statusResult.Text)"
    Write-ResultAndExit -Report $baseReport -Code 5 -AsJson:$Json
}

$staged = New-Object System.Collections.Generic.List[string]
$modified = New-Object System.Collections.Generic.List[string]
$untracked = New-Object System.Collections.Generic.List[string]
$deleted = New-Object System.Collections.Generic.List[string]
$conflicted = New-Object System.Collections.Generic.List[string]
$allChanged = New-Object System.Collections.Generic.List[string]

$conflictCodes = @('DD', 'AU', 'UD', 'UA', 'DU', 'AA', 'UU')

foreach ($line in $statusResult.Lines) {
    if ($line.Length -lt 4) { continue }
    $xy = $line.Substring(0, 2)
    $x = $xy[0]
    $y = $xy[1]
    $filePath = $line.Substring(3).Trim('"')
    # For renames/copies ("old -> new"), track destination path
    if (($x -eq 'R' -or $x -eq 'C') -and $filePath -match ' -> ') {
        $filePath = ($filePath -split ' -> ', 2)[1].Trim('"')
    }

    $allChanged.Add($filePath)

    if ($conflictCodes -contains $xy) {
        $conflicted.Add($filePath)
        continue
    }

    if ($xy -eq '??') {
        $untracked.Add($filePath)
        continue
    }

    if ($x -in @('A', 'M', 'D', 'R', 'C')) {
        $staged.Add($filePath)
    }
    if ($x -eq 'M' -or $y -eq 'M') {
        $modified.Add($filePath)
    }
    if ($x -eq 'D' -or $y -eq 'D') {
        $deleted.Add($filePath)
    }
}

# 9. Optional scope compliance check
$outOfScope = New-Object System.Collections.Generic.List[string]
if ($FilesInScope.Count -gt 0 -and $allChanged.Count -gt 0) {
    $normalizedScope = @($FilesInScope | ForEach-Object { ($_ -replace '\\', '/').TrimStart('./') })
    foreach ($changedFile in $allChanged) {
        $normChanged = ($changedFile -replace '\\', '/').TrimStart('./')
        if ($normalizedScope -notcontains $normChanged) {
            $outOfScope.Add($changedFile)
        }
    }
}

$baseReport.StagedFiles = @($staged.ToArray())
$baseReport.ModifiedFiles = @($modified.ToArray())
$baseReport.UntrackedFiles = @($untracked.ToArray())
$baseReport.DeletedFiles = @($deleted.ToArray())
$baseReport.ConflictedFiles = @($conflicted.ToArray())
$baseReport.OutOfScopeFiles = @($outOfScope.ToArray())
$baseReport.UncommittedChangeCount = $allChanged.Count
$baseReport.HasMergeConflicts = ($conflicted.Count -gt 0)

if ($baseReport.HasMergeConflicts) {
    $baseReport.WorkingTreeStatus = 'Conflict'
    $exitCode = 2
} elseif ($baseReport.UncommittedChangeCount -gt 0) {
    $baseReport.WorkingTreeStatus = 'Dirty'
    $exitCode = 1
} else {
    $baseReport.WorkingTreeStatus = 'Clean'
    $exitCode = 0
}

$baseReport.ExitCode = $exitCode
Write-ResultAndExit -Report $baseReport -Code $exitCode -AsJson:$Json
