[CmdletBinding()]
param(
    [string]$TempRoot = [System.IO.Path]::GetTempPath(),
    [switch]$KeepTempOnFailure
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$scriptPath = (Resolve-Path (Join-Path $PSScriptRoot '..\scripts\New-AtlasCommit.ps1')).Path
$workDir = Join-Path $TempRoot ("atlas_test_commit_{0}" -f [Guid]::NewGuid().ToString('N').Substring(0, 8))
$repoDir = Join-Path $workDir 'repo'
$results = New-Object System.Collections.Generic.List[object]

function Add-Check([string]$Name, [bool]$Passed, [string]$Detail) {
    $results.Add([ordered]@{ Name = $Name; Passed = $Passed; Detail = $Detail })
}

$failed = $false
try {
    New-Item -ItemType Directory -Force -Path $repoDir | Out-Null
    git -C $repoDir init -b atlas-cm-dev | Out-Null
    git -C $repoDir config user.email "test@local"
    git -C $repoDir config user.name "Test"
    Set-Content -Path (Join-Path $repoDir 'base.txt') -Value "base"
    git -C $repoDir add base.txt | Out-Null
    git -C $repoDir commit -m "base" | Out-Null

    Set-Content -Path (Join-Path $repoDir 'in_scope.txt') -Value "scoped"
    Set-Content -Path (Join-Path $repoDir 'unrelated.txt') -Value "unrelated"

    # 1. Empty scope rejection
    $r1 = (& $scriptPath -TaskID 'ATLAS-CM-1' -CommitMessage 'Empty' -Path $repoDir -Approve -Json | ConvertFrom-Json); $c1 = $LASTEXITCODE
    Add-Check 'EmptyScopeRejection' ($c1 -eq 6 -and $r1.CommitStatus -eq 'InvalidScope') "Exit=$c1"

    # 2. Traversal / wildcard rejection
    $r2 = (& $scriptPath -TaskID 'ATLAS-CM-1' -CommitMessage 'Bad' -FilesInScope @('../bad.txt') -Path $repoDir -Approve -Json | ConvertFrom-Json); $c2 = $LASTEXITCODE
    Add-Check 'InvalidPathRejection' ($c2 -eq 6 -and $r2.CommitStatus -eq 'InvalidScope') "Exit=$c2"

    # 3. Approval required
    $r3 = (& $scriptPath -TaskID 'ATLAS-CM-1' -CommitMessage 'Add scoped' -FilesInScope @('in_scope.txt') -Path $repoDir -Json | ConvertFrom-Json); $c3 = $LASTEXITCODE
    Add-Check 'ApprovalRequired' ($c3 -eq 7 -and $r3.CommitStatus -eq 'ApprovalRequired') "Exit=$c3"

    # 4. Successful scoped commit leaving unrelated file intact
    $r4 = (& $scriptPath -TaskID 'ATLAS-CM-1' -CommitMessage 'Add scoped' -FilesInScope @('in_scope.txt') -Path $repoDir -Approve -Json | ConvertFrom-Json); $c4 = $LASTEXITCODE
    $ok4 = ($c4 -eq 0 -and $r4.CommitVerified -and ($r4.CommittedFiles -contains 'in_scope.txt') -and ($r4.RemainingChanges -contains 'unrelated.txt'))
    Add-Check 'ScopedCommitSuccess' $ok4 "Exit=$c4 Committed=$($r4.CommittedFiles -join ',') Remaining=$($r4.RemainingChanges -join ',')"

    # 5. Unrelated staged changes rejected without touching index
    Set-Content -Path (Join-Path $repoDir 'in_scope2.txt') -Value "scoped2"
    git -C $repoDir add unrelated.txt | Out-Null
    $r5 = (& $scriptPath -TaskID 'ATLAS-CM-2' -CommitMessage 'Second' -FilesInScope @('in_scope2.txt') -Path $repoDir -Approve -Json | ConvertFrom-Json); $c5 = $LASTEXITCODE
    $stillStaged = ((git -C $repoDir diff --cached --name-only) -contains 'unrelated.txt')
    Add-Check 'UnrelatedStagedRejection' ($c5 -eq 8 -and $r5.CommitStatus -eq 'BlockedOutOfScopeStaged' -and $stillStaged) "Exit=$c5 StillStaged=$stillStaged"

    $failed = (@($results | Where-Object { -not $_.Passed }).Count -gt 0)
} finally {
    if ((-not $failed) -or (-not $KeepTempOnFailure)) {
        if (Test-Path $workDir) { Remove-Item -Recurse -Force $workDir -ErrorAction SilentlyContinue }
    }
}

$summary = [ordered]@{
    SuiteName = 'Test-CommitManager'
    Passed    = @($results | Where-Object { $_.Passed }).Count
    Failed    = @($results | Where-Object { -not $_.Passed }).Count
    Tests     = @($results.ToArray())
}
$summary | ConvertTo-Json -Depth 5
exit $(if ($summary.Failed -eq 0) { 0 } else { 1 })
