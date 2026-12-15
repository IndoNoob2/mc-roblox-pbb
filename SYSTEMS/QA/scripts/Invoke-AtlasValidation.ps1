<#
.SYNOPSIS
    Offline Automated Validation for Project ATLAS (ATLAS-P3-002).
.DESCRIPTION
    Performs deterministic Tier 1 offline validation on a configurable Minecraft Bedrock
    project path (-ProjectPath). Read-only: never modifies target project files.
    Uses Node.js (node --check) as an OPTIONAL JavaScript syntax checker.
    Never claims offline checks guarantee Minecraft Bedrock runtime compatibility.
.PARAMETER ProjectPath
    Configurable path to the target project directory.
.PARAMETER TaskID
    Optional ATLAS Task ID associated with this validation run.
.PARAMETER OutputPath
    Optional file path to save the structured JSON validation report.
.PARAMETER Json
    Output machine-readable JSON instead of the terminal summary.
.NOTES
    Exit Codes:
      0 = Passed (all applicable checks passed, zero skipped)
      1 = Failed (one or more checks failed)
      2 = Invalid or missing ProjectPath
      3 = Incomplete (zero failures, but one or more checks were skipped)
      4 = Unexpected internal error
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$ProjectPath,

    [string]$TaskID = '',

    [string]$OutputPath = '',

    [switch]$Json
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Get-RelativePath {
    param([string]$BaseDir, [string]$FullPath)
    $baseNorm = $BaseDir.TrimEnd('\', '/') + '\'
    if ($FullPath.StartsWith($baseNorm, [System.StringComparison]::OrdinalIgnoreCase)) {
        return ($FullPath.Substring($baseNorm.Length) -replace '\\', '/')
    }
    return ($FullPath -replace '\\', '/')
}

function Write-ValidationOutputAndExit {
    param(
        [System.Collections.IDictionary]$Report,
        [int]$Code,
        [string]$OutFile,
        [switch]$AsJson
    )
    $Report.ExitCode = $Code
    $jsonText = $Report | ConvertTo-Json -Depth 7

    if (-not [string]::IsNullOrWhiteSpace($OutFile)) {
        $dir = Split-Path -Path $OutFile -Parent
        if ($dir -and -not (Test-Path -LiteralPath $dir)) {
            New-Item -ItemType Directory -Path $dir -Force | Out-Null
        }
        [System.IO.File]::WriteAllText($OutFile, $jsonText, (New-Object System.Text.UTF8Encoding($false)))
    }

    if ($AsJson) {
        Write-Output $jsonText
        exit $Code
    }

    Write-Output "=== ATLAS Automated Validation (Tier 1 Offline) ==="
    if ($Report.TaskID) { Write-Output ("Task ID        : {0}" -f $Report.TaskID) }
    Write-Output ("Project Path   : {0}" -f $Report.ProjectPath)
    Write-Output ("Overall Status : {0}" -f $Report.OverallStatus)
    Write-Output ("Counts         : Passed={0}, Failed={1}, Skipped={2}, Warnings={3}" -f `
        @($Report.PassedChecks).Count, @($Report.FailedChecks).Count, @($Report.SkippedChecks).Count, @($Report.Warnings).Count)
    foreach ($chk in @($Report.Checks)) {
        Write-Output ("  [{0}] {1} ({2}): {3}" -f $chk.Status.ToUpperInvariant(), $chk.CheckID, $chk.Category, $chk.Message)
    }
    if (@($Report.Errors).Count -gt 0) {
        Write-Output ("Errors ({0}):" -f @($Report.Errors).Count)
        foreach ($e in @($Report.Errors)) {
            Write-Output ("  - {0}" -f $e)
        }
    }
    if (@($Report.Warnings).Count -gt 0) {
        Write-Output ("Warnings ({0}):" -f @($Report.Warnings).Count)
        foreach ($w in @($Report.Warnings)) {
            Write-Output ("  - {0}" -f $w)
        }
    }
    Write-Output ("Exit Code      : {0}" -f $Code)
    exit $Code
}

$checksList    = New-Object System.Collections.Generic.List[object]
$errorsList    = New-Object System.Collections.Generic.List[string]
$warningsList  = New-Object System.Collections.Generic.List[string]
$affectedSet   = New-Object System.Collections.Generic.HashSet[string]

function Add-Check {
    param(
        [string]$CheckID,
        [string]$Category,
        [ValidateSet('Passed', 'Failed', 'Warning', 'Skipped')]
        [string]$Status,
        [string]$Message,
        [string]$Evidence,
        [string[]]$Files = @()
    )
    $cleanFiles = @($Files | Where-Object { -not [string]::IsNullOrWhiteSpace($_) } | Select-Object -Unique)
    foreach ($f in $cleanFiles) { [void]$affectedSet.Add($f) }
    $checksList.Add([ordered]@{
        CheckID       = $CheckID
        Category      = $Category
        Status        = $Status
        Message       = $Message
        Evidence      = $Evidence
        AffectedFiles = $cleanFiles
    })
}

# Tool versions
$nodeCmd = Get-Command node -ErrorAction SilentlyContinue
$nodeVersion = $null
if ($nodeCmd) {
    $prevP = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
    try {
        $nv = & node --version 2>&1
        if ($LASTEXITCODE -eq 0) { $nodeVersion = ($nv | Out-String).Trim() }
    } finally { $ErrorActionPreference = $prevP }
}

$limitations = @(
    'Tier 1 offline validation only; does NOT guarantee Minecraft Bedrock runtime compatibility.',
    'Dynamic import(), computed file paths, and texture/sound atlas references are not validated offline.',
    'In-game tick scheduling (waitTicks), UI rendering, and gameplay behavior require Minecraft Bedrock runtime and manual testing.'
)

$report = [ordered]@{
    TaskID        = if ([string]::IsNullOrWhiteSpace($TaskID)) { $null } else { $TaskID.Trim() }
    ProjectPath   = $ProjectPath
    Timestamp     = (Get-Date).ToString('o')
    OverallStatus = 'Failed'
    ToolVersions  = [ordered]@{
        PowerShell = $PSVersionTable.PSVersion.ToString()
        NodeJS     = if ($nodeVersion) { $nodeVersion } else { 'Unavailable' }
    }
    Checks        = @()
    PassedChecks  = @()
    FailedChecks  = @()
    SkippedChecks = @()
    Errors        = @()
    Warnings      = @()
    AffectedFiles = @()
    Limitations   = $limitations
    ExitCode      = 4
}

# A. Project Structure Check
if ([string]::IsNullOrWhiteSpace($ProjectPath) -or -not (Test-Path -LiteralPath $ProjectPath -PathType Container)) {
    $msg = "Project path does not exist or is not a directory: '$ProjectPath'."
    $errorsList.Add($msg)
    Add-Check -CheckID 'STRUCT-001' -Category 'ProjectStructure' -Status 'Failed' -Message $msg -Evidence 'Test-Path -PathType Container returned False'
    $report.Checks = @($checksList.ToArray())
    $report.FailedChecks = @('STRUCT-001')
    $report.Errors = @($errorsList.ToArray())
    $report.OverallStatus = 'Failed'
    Write-ValidationOutputAndExit -Report $report -Code 2 -OutFile $OutputPath -AsJson:$Json
}

$resolvedRoot = (Resolve-Path -LiteralPath $ProjectPath).Path
$report.ProjectPath = $resolvedRoot

# Collect project files excluding .git and node_modules
$allFiles = @(Get-ChildItem -LiteralPath $resolvedRoot -Recurse -File -ErrorAction SilentlyContinue | Where-Object {
    $rel = Get-RelativePath -BaseDir $resolvedRoot -FullPath $_.FullName
    ($rel -notmatch '(^|/)\.git(/|$)') -and ($rel -notmatch '(^|/)node_modules(/|$)')
})
$jsonFiles     = @($allFiles | Where-Object { $_.Extension -ieq '.json' })
$manifestFiles = @($allFiles | Where-Object { $_.Name -ieq 'manifest.json' })
$jsFiles       = @($allFiles | Where-Object { $_.Extension -ieq '.js' })

if ($allFiles.Count -eq 0) {
    $warningsList.Add('Project directory is empty; no pack files found.')
    Add-Check -CheckID 'STRUCT-001' -Category 'ProjectStructure' -Status 'Warning' -Message 'Project directory exists but contains no files.' -Evidence '0 files discovered'
} elseif ($manifestFiles.Count -eq 0) {
    $warningsList.Add('No manifest.json found under ProjectPath (expected for Minecraft Bedrock packs).')
    Add-Check -CheckID 'STRUCT-001' -Category 'ProjectStructure' -Status 'Warning' -Message "Project path exists ($($allFiles.Count) file(s)), but no manifest.json detected." -Evidence "json=$($jsonFiles.Count), js=$($jsFiles.Count), manifest=0"
} else {
    Add-Check -CheckID 'STRUCT-001' -Category 'ProjectStructure' -Status 'Passed' -Message "Project structure detected: $($manifestFiles.Count) manifest(s), $($jsonFiles.Count) JSON, $($jsFiles.Count) JS file(s)." -Evidence "Files discovered under $resolvedRoot"
}

# B. JSON Validation
$parsedManifests = New-Object System.Collections.Generic.List[object]
if ($jsonFiles.Count -eq 0) {
    Add-Check -CheckID 'JSON-001' -Category 'JsonValidation' -Status 'Skipped' -Message 'No JSON files found to validate.' -Evidence '0 *.json files'
} else {
    $badJsonFiles = New-Object System.Collections.Generic.List[string]
    foreach ($jf in $jsonFiles) {
        $rel = Get-RelativePath -BaseDir $resolvedRoot -FullPath $jf.FullName
        try {
            $raw = Get-Content -LiteralPath $jf.FullName -Raw -Encoding UTF8
            $parsed = $raw | ConvertFrom-Json
            if ($jf.Name -ieq 'manifest.json') {
                $parsedManifests.Add([pscustomobject]@{
                    FullPath = $jf.FullName
                    RelPath  = $rel
                    PackDir  = $jf.DirectoryName
                    Data     = $parsed
                })
            }
        } catch {
            $badJsonFiles.Add($rel)
            $errorsList.Add("JSON parse error in ${rel}: $($_.Exception.Message)")
        }
    }
    if ($badJsonFiles.Count -gt 0) {
        Add-Check -CheckID 'JSON-001' -Category 'JsonValidation' -Status 'Failed' -Message "$($badJsonFiles.Count) malformed JSON file(s) detected." -Evidence "Failed files: $($badJsonFiles -join ', ')" -Files @($badJsonFiles.ToArray())
    } else {
        Add-Check -CheckID 'JSON-001' -Category 'JsonValidation' -Status 'Passed' -Message "All $($jsonFiles.Count) JSON file(s) parsed cleanly." -Evidence "ConvertFrom-Json succeeded on $($jsonFiles.Count) file(s)"
    }
}

# C. Manifest Validation (structure, UUIDs, duplicates, dependency version reporting)
$uuidRegex = '^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$'
$declaredMinecraftDeps = New-Object System.Collections.Generic.HashSet[string]
$reportedDeps = New-Object System.Collections.Generic.List[string]

if ($manifestFiles.Count -eq 0) {
    Add-Check -CheckID 'MANIFEST-001' -Category 'ManifestValidation' -Status 'Skipped' -Message 'No manifest.json files found.' -Evidence '0 manifest.json files'
} elseif ($parsedManifests.Count -eq 0) {
    Add-Check -CheckID 'MANIFEST-001' -Category 'ManifestValidation' -Status 'Failed' -Message 'manifest.json exists but failed JSON parsing.' -Evidence 'See JSON-001 errors' -Files @($manifestFiles | ForEach-Object { Get-RelativePath -BaseDir $resolvedRoot -FullPath $_.FullName })
} else {
    $manifestErrors = New-Object System.Collections.Generic.List[string]
    $manifestBadFiles = New-Object System.Collections.Generic.List[string]
    $seenUuids = @{}

    foreach ($mf in $parsedManifests) {
        $d = $mf.Data
        $rel = $mf.RelPath
        $fileHasErr = $false

        if (-not ($d.PSObject.Properties.Name -contains 'format_version')) {
            $manifestErrors.Add("${rel}: missing required field 'format_version'.")
            $fileHasErr = $true
        }
        if (-not ($d.PSObject.Properties.Name -contains 'header') -or $null -eq $d.header) {
            $manifestErrors.Add("${rel}: missing required object 'header'.")
            $fileHasErr = $true
        } else {
            foreach ($hf in @('name', 'uuid', 'version')) {
                if (-not ($d.header.PSObject.Properties.Name -contains $hf) -or $null -eq $d.header.$hf) {
                    $manifestErrors.Add("${rel}: missing required field 'header.$hf'.")
                    $fileHasErr = $true
                }
            }
            if ($d.header.PSObject.Properties.Name -contains 'uuid' -and $d.header.uuid) {
                $hu = $d.header.uuid.ToString()
                if ($hu -notmatch $uuidRegex) {
                    $manifestErrors.Add("${rel}: invalid header.uuid format '$hu'.")
                    $fileHasErr = $true
                } else {
                    $key = $hu.ToLowerInvariant()
                    if ($seenUuids.ContainsKey($key)) {
                        $manifestErrors.Add("${rel}: duplicate UUID '$hu' (already used in $($seenUuids[$key])).")
                        $fileHasErr = $true
                    } else {
                        $seenUuids[$key] = "${rel} (header)"
                    }
                }
            }
        }

        if (-not ($d.PSObject.Properties.Name -contains 'modules') -or $null -eq $d.modules -or @($d.modules).Count -eq 0) {
            $manifestErrors.Add("${rel}: missing or empty 'modules' array.")
            $fileHasErr = $true
        } else {
            $mIdx = 0
            foreach ($mod in @($d.modules)) {
                foreach ($mfld in @('type', 'uuid', 'version')) {
                    if (-not ($mod.PSObject.Properties.Name -contains $mfld) -or $null -eq $mod.$mfld) {
                        $manifestErrors.Add("${rel}: modules[$mIdx] missing '$mfld'.")
                        $fileHasErr = $true
                    }
                }
                if ($mod.PSObject.Properties.Name -contains 'uuid' -and $mod.uuid) {
                    $mu = $mod.uuid.ToString()
                    if ($mu -notmatch $uuidRegex) {
                        $manifestErrors.Add("${rel}: modules[$mIdx] invalid uuid '$mu'.")
                        $fileHasErr = $true
                    } else {
                        $key = $mu.ToLowerInvariant()
                        if ($seenUuids.ContainsKey($key)) {
                            $manifestErrors.Add("${rel}: duplicate UUID '$mu' in modules[$mIdx] (already used in $($seenUuids[$key])).")
                            $fileHasErr = $true
                        } else {
                            $seenUuids[$key] = "${rel} (modules[$mIdx])"
                        }
                    }
                }
                $mIdx++
            }
        }

        if ($d.PSObject.Properties.Name -contains 'dependencies' -and $null -ne $d.dependencies) {
            $depIdx = 0
            foreach ($dep in @($d.dependencies)) {
                $hasModName = ($dep.PSObject.Properties.Name -contains 'module_name') -and $dep.module_name
                $hasUuid    = ($dep.PSObject.Properties.Name -contains 'uuid') -and $dep.uuid
                $hasVer     = ($dep.PSObject.Properties.Name -contains 'version') -and $dep.version
                if (-not $hasModName -and -not $hasUuid) {
                    $manifestErrors.Add("${rel}: dependencies[$depIdx] must declare 'module_name' or 'uuid'.")
                    $fileHasErr = $true
                }
                if (-not $hasVer) {
                    $manifestErrors.Add("${rel}: dependencies[$depIdx] missing 'version'.")
                    $fileHasErr = $true
                }
                if ($hasUuid -and ($dep.uuid.ToString() -notmatch $uuidRegex)) {
                    $manifestErrors.Add("${rel}: dependencies[$depIdx] invalid uuid '$($dep.uuid)'.")
                    $fileHasErr = $true
                }
                if ($hasModName) {
                    $mn = $dep.module_name.ToString()
                    [void]$declaredMinecraftDeps.Add($mn)
                    $verStr = if ($dep.version -is [System.Array]) { $dep.version -join '.' } else { "$($dep.version)" }
                    $reportedDeps.Add("${mn}@${verStr}")
                }
                $depIdx++
            }
        }

        if ($fileHasErr -and -not $manifestBadFiles.Contains($rel)) {
            $manifestBadFiles.Add($rel)
        }
    }

    foreach ($me in $manifestErrors) { $errorsList.Add($me) }
    $depSummary = if ($reportedDeps.Count -gt 0) { "Declared dependencies: $($reportedDeps -join ', ')" } else { 'No module_name dependencies declared' }
    if ($manifestErrors.Count -gt 0) {
        Add-Check -CheckID 'MANIFEST-001' -Category 'ManifestValidation' -Status 'Failed' -Message "$($manifestErrors.Count) manifest validation error(s) detected." -Evidence $depSummary -Files @($manifestBadFiles.ToArray())
    } else {
        Add-Check -CheckID 'MANIFEST-001' -Category 'ManifestValidation' -Status 'Passed' -Message "Validated $($parsedManifests.Count) manifest file(s) with unique UUIDs." -Evidence $depSummary
    }
}

# D. JavaScript Syntax Validation (Optional Node.js node --check)
if ($jsFiles.Count -eq 0) {
    Add-Check -CheckID 'JS-SYNTAX-001' -Category 'JavaScriptSyntax' -Status 'Skipped' -Message 'No .js files found to validate.' -Evidence '0 *.js files'
} elseif (-not $nodeCmd) {
    $warningsList.Add('JsSyntaxCheckSkipped: Node.js is not available in PATH; JavaScript syntax was NOT verified.')
    Add-Check -CheckID 'JS-SYNTAX-001' -Category 'JavaScriptSyntax' -Status 'Skipped' -Message 'JsSyntaxCheckSkipped: Node.js not found in PATH.' -Evidence "Skipped $($jsFiles.Count) .js file(s); syntax NOT verified"
} else {
    $jsSyntaxBad = New-Object System.Collections.Generic.List[string]
    foreach ($jsf in $jsFiles) {
        $rel = Get-RelativePath -BaseDir $resolvedRoot -FullPath $jsf.FullName
        $prevP = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
        try {
            $nodeOut = & node --check $jsf.FullName 2>&1
            $nodeCode = $LASTEXITCODE
        } finally { $ErrorActionPreference = $prevP }

        if ($nodeCode -ne 0) {
            $jsSyntaxBad.Add($rel)
            $errLine = (($nodeOut | ForEach-Object { $_.ToString() }) -join ' ').Trim()
            if ($errLine.Length -gt 240) { $errLine = $errLine.Substring(0, 240) + '...' }
            $errorsList.Add("JS syntax error in ${rel}: $errLine")
        }
    }
    if ($jsSyntaxBad.Count -gt 0) {
        Add-Check -CheckID 'JS-SYNTAX-001' -Category 'JavaScriptSyntax' -Status 'Failed' -Message "$($jsSyntaxBad.Count) JavaScript file(s) failed node --check syntax validation." -Evidence "Node $nodeVersion; failed: $($jsSyntaxBad -join ', ')" -Files @($jsSyntaxBad.ToArray())
    } else {
        Add-Check -CheckID 'JS-SYNTAX-001' -Category 'JavaScriptSyntax' -Status 'Passed' -Message "All $($jsFiles.Count) JavaScript file(s) passed node --check syntax check (syntax only; does not prove Bedrock runtime compatibility)." -Evidence "Node $nodeVersion"
    }
}

# E. Static Bedrock API Checks (Node.js built-ins + undeclared @minecraft/* imports)
if ($jsFiles.Count -eq 0) {
    Add-Check -CheckID 'BEDROCK-API-001' -Category 'StaticBedrockAPI' -Status 'Skipped' -Message 'No .js files found for static Bedrock API checks.' -Evidence '0 *.js files'
} else {
    $nodeApiPattern = '(?:\brequire\s*\(\s*["''](node:)?(fs|path|os|child_process|http|https|net|crypto|stream|url|worker_threads)["'']\s*\)|\bfrom\s+["''](node:)?(fs|path|os|child_process|http|https|net|crypto|stream|url|worker_threads)["'']|\bprocess\.(exit|env|cwd)\b)'
    $mcImportPattern = '\bfrom\s+["''](@minecraft/[a-zA-Z0-9_-]+)["'']'
    $apiViolations = New-Object System.Collections.Generic.List[string]
    $apiBadFiles   = New-Object System.Collections.Generic.List[string]

    foreach ($jsf in $jsFiles) {
        $rel = Get-RelativePath -BaseDir $resolvedRoot -FullPath $jsf.FullName
        $lines = @(Get-Content -LiteralPath $jsf.FullName -Encoding UTF8)
        for ($i = 0; $i -lt $lines.Count; $i++) {
            $ln = $lines[$i]
            if ($ln -match '^\s*//') { continue }
            if ($ln -match $nodeApiPattern) {
                $apiViolations.Add("${rel}:$($i + 1): disallowed Node.js API reference '$($Matches[0])'")
                if (-not $apiBadFiles.Contains($rel)) { $apiBadFiles.Add($rel) }
            }
            if ($declaredMinecraftDeps.Count -gt 0 -and $ln -match $mcImportPattern) {
                $impMod = $Matches[1]
                if (-not $declaredMinecraftDeps.Contains($impMod)) {
                    $apiViolations.Add("${rel}:$($i + 1): imports '$impMod' not declared in manifest.json dependencies")
                    if (-not $apiBadFiles.Contains($rel)) { $apiBadFiles.Add($rel) }
                }
            }
        }
    }

    foreach ($av in $apiViolations) { $errorsList.Add("Bedrock API check: $av") }
    if ($apiViolations.Count -gt 0) {
        Add-Check -CheckID 'BEDROCK-API-001' -Category 'StaticBedrockAPI' -Status 'Failed' -Message "$($apiViolations.Count) static Bedrock API compatibility issue(s) found." -Evidence "Disallowed Node.js APIs or undeclared @minecraft/* imports (offline static check only)" -Files @($apiBadFiles.ToArray())
    } else {
        Add-Check -CheckID 'BEDROCK-API-001' -Category 'StaticBedrockAPI' -Status 'Passed' -Message "No disallowed Node.js APIs or undeclared @minecraft/* imports found in $($jsFiles.Count) file(s) (static check only)." -Evidence 'Static inspection of JS imports/references'
    }
}

# F. Local References Check (manifest script entry + relative JS imports)
if ($parsedManifests.Count -eq 0 -and $jsFiles.Count -eq 0) {
    Add-Check -CheckID 'REF-001' -Category 'LocalReferences' -Status 'Skipped' -Message 'No manifests or JS files to inspect for local references.' -Evidence '0 manifests, 0 JS files'
} else {
    $refErrors   = New-Object System.Collections.Generic.List[string]
    $refBadFiles = New-Object System.Collections.Generic.List[string]

    # Check manifest script module entry paths
    foreach ($mf in $parsedManifests) {
        if ($mf.Data.PSObject.Properties.Name -contains 'modules' -and $null -ne $mf.Data.modules) {
            foreach ($mod in @($mf.Data.modules)) {
                if ($mod.PSObject.Properties.Name -contains 'entry' -and -not [string]::IsNullOrWhiteSpace("$($mod.entry)")) {
                    $entryRel = "$($mod.entry)" -replace '/', '\'
                    $entryFull = Join-Path $mf.PackDir $entryRel
                    if (-not (Test-Path -LiteralPath $entryFull -PathType Leaf)) {
                        $refErrors.Add("$($mf.RelPath): script module entry not found: '$($mod.entry)'")
                        if (-not $refBadFiles.Contains($mf.RelPath)) { $refBadFiles.Add($mf.RelPath) }
                    }
                }
            }
        }
    }

    # Check static relative JS imports ('./...' or '../...')
    $relImportPattern = '\b(?:import\s+[^;]*?from|export\s+[^;]*?from|import)\s+["''](\.\.?/[^"'']+)["'']'
    foreach ($jsf in $jsFiles) {
        $rel = Get-RelativePath -BaseDir $resolvedRoot -FullPath $jsf.FullName
        $lines = @(Get-Content -LiteralPath $jsf.FullName -Encoding UTF8)
        for ($i = 0; $i -lt $lines.Count; $i++) {
            $ln = $lines[$i]
            if ($ln -match '^\s*//') { continue }
            if ($ln -match $relImportPattern) {
                $targetRel = $Matches[1]
                $cand1 = Join-Path $jsf.DirectoryName ($targetRel -replace '/', '\')
                $cand2 = "$cand1.js"
                if (-not (Test-Path -LiteralPath $cand1 -PathType Leaf) -and -not (Test-Path -LiteralPath $cand2 -PathType Leaf)) {
                    $refErrors.Add("${rel}:$($i + 1): missing local JS import '$targetRel'")
                    if (-not $refBadFiles.Contains($rel)) { $refBadFiles.Add($rel) }
                }
            }
        }
    }

    foreach ($re in $refErrors) { $errorsList.Add("Reference check: $re") }
    if ($refErrors.Count -gt 0) {
        Add-Check -CheckID 'REF-001' -Category 'LocalReferences' -Status 'Failed' -Message "$($refErrors.Count) missing local file reference(s) detected." -Evidence "Checked manifest entries and static relative JS imports" -Files @($refBadFiles.ToArray())
    } else {
        Add-Check -CheckID 'REF-001' -Category 'LocalReferences' -Status 'Passed' -Message 'All checked manifest entries and relative JS imports exist on disk.' -Evidence 'Static path resolution succeeded'
    }
}

# G. Coding Standards Check (strictly PROJECT/coding_standards.md deterministic rules)
if ($jsFiles.Count -eq 0) {
    Add-Check -CheckID 'CODING-STD-001' -Category 'CodingStandards' -Status 'Skipped' -Message 'No .js files found for coding-standard checks.' -Evidence '0 *.js files'
} else {
    $timerErrors   = New-Object System.Collections.Generic.List[string]
    $loopWarnings  = New-Object System.Collections.Generic.List[string]
    $stdBadFiles   = New-Object System.Collections.Generic.List[string]

    foreach ($jsf in $jsFiles) {
        $rel = Get-RelativePath -BaseDir $resolvedRoot -FullPath $jsf.FullName
        $lines = @(Get-Content -LiteralPath $jsf.FullName -Encoding UTF8)
        for ($i = 0; $i -lt $lines.Count; $i++) {
            $ln = $lines[$i]
            if ($ln -match '^\s*//') { continue }
            if ($ln -match '\b(setTimeout|setInterval)\s*\(') {
                $timerErrors.Add("${rel}:$($i + 1): forbidden '$($Matches[1])' (use Bedrock waitTicks/scheduling)")
                if (-not $stdBadFiles.Contains($rel)) { $stdBadFiles.Add($rel) }
            }
            if ($ln -match '\bwhile\s*\(\s*true\s*\)' -or $ln -match '\bfor\s*\(\s*;\s*;\s*\)') {
                $loopWarnings.Add("${rel}:$($i + 1): potential unbounded loop detected")
                if (-not $stdBadFiles.Contains($rel)) { $stdBadFiles.Add($rel) }
            }
        }
    }

    foreach ($te in $timerErrors) { $errorsList.Add("Coding standard: $te") }
    foreach ($lw in $loopWarnings) { $warningsList.Add("Coding standard warning: $lw") }

    if ($timerErrors.Count -gt 0) {
        Add-Check -CheckID 'CODING-STD-001' -Category 'CodingStandards' -Status 'Failed' -Message "$($timerErrors.Count) forbidden timer call(s) (setTimeout/setInterval) detected." -Evidence 'PROJECT/coding_standards.md Bedrock rule 5' -Files @($stdBadFiles.ToArray())
    } elseif ($loopWarnings.Count -gt 0) {
        Add-Check -CheckID 'CODING-STD-001' -Category 'CodingStandards' -Status 'Warning' -Message "$($loopWarnings.Count) potential unbounded loop(s) flagged for review." -Evidence 'PROJECT/coding_standards.md Bedrock rule 7' -Files @($stdBadFiles.ToArray())
    } else {
        Add-Check -CheckID 'CODING-STD-001' -Category 'CodingStandards' -Status 'Passed' -Message "No forbidden setTimeout/setInterval or unbounded loop patterns found in $($jsFiles.Count) file(s)." -Evidence 'PROJECT/coding_standards.md deterministic checks'
    }
}

# Finalize OverallStatus (never report Passed if any check failed or was skipped)
$passedIds  = @($checksList | Where-Object { $_.Status -eq 'Passed' }  | ForEach-Object { $_.CheckID })
$failedIds  = @($checksList | Where-Object { $_.Status -eq 'Failed' }  | ForEach-Object { $_.CheckID })
$skippedIds = @($checksList | Where-Object { $_.Status -eq 'Skipped' } | ForEach-Object { $_.CheckID })

$report.Checks        = @($checksList.ToArray())
$report.PassedChecks  = $passedIds
$report.FailedChecks  = $failedIds
$report.SkippedChecks = $skippedIds
$report.Errors        = @($errorsList.ToArray())
$report.Warnings      = @($warningsList.ToArray())
$report.AffectedFiles = @($affectedSet)

if ($failedIds.Count -gt 0) {
    $report.OverallStatus = 'Failed'
    $finalCode = 1
} elseif ($skippedIds.Count -gt 0) {
    $report.OverallStatus = 'Incomplete'
    $finalCode = 3
} else {
    $report.OverallStatus = 'Passed'
    $finalCode = 0
}

Write-ValidationOutputAndExit -Report $report -Code $finalCode -OutFile $OutputPath -AsJson:$Json
