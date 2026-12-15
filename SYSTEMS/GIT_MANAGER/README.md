# ATLAS Git Manager (`SYSTEMS/GIT_MANAGER`)

## Module Purpose

Standalone, deterministic Git automation module for Project ATLAS. Protects repository integrity, enforces `Files in scope` boundaries, manages pre-task checkpoints, gates commits on QA approval, and supplies verified Git history to `CHANGELOG/CHANGELOG.md`.

- Architecture specification: `KNOWLEDGE/git_manager_architecture.md`
- Implementation roadmap: `KNOWLEDGE/git_manager_implementation_roadmap.md`

---

## Current Implementation Status

- **Implemented:**
  - `ATLAS-GIT-001` — Architecture & Roadmap design
  - `ATLAS-GIT-002` — Git Status Monitor (`SYSTEMS/GIT_MANAGER/scripts/Get-AtlasGitStatus.ps1`)
  - `ATLAS-GIT-003` — Checkpoint Manager (`SYSTEMS/GIT_MANAGER/scripts/New-AtlasCheckpoint.ps1`)
  - `ATLAS-GIT-004` — Commit Manager & History Helper (`SYSTEMS/GIT_MANAGER/scripts/New-AtlasCommit.ps1`, `SYSTEMS/GIT_MANAGER/scripts/Get-AtlasGitHistory.ps1`)
- **Not Yet Implemented (Planned):**
  - `ATLAS-GIT-005` — Rollback Protection
  - `ATLAS-GIT-006` — QA Gate Integration
  - `ATLAS-GIT-007` — Integration Testing

---

## Directory Structure

```text
SYSTEMS/GIT_MANAGER/
├── README.md                          # Implemented — module overview & usage
├── config/                            # Created — reserved for future module config
├── logs/                              # Created — stores checkpoints.json (gitignored)
└── scripts/
    ├── Get-AtlasGitStatus.ps1         # Implemented (ATLAS-GIT-002) — read-only Git Status Monitor
    ├── New-AtlasCheckpoint.ps1        # Implemented (ATLAS-GIT-003) — safe Git Checkpoint Manager
    ├── New-AtlasCommit.ps1            # Implemented (ATLAS-GIT-004) — scoped Commit Manager
    └── Get-AtlasGitHistory.ps1        # Implemented (ATLAS-GIT-004) — read-only History Helper
```

---

## 1. Git Status Monitor (`Get-AtlasGitStatus.ps1`)

Read-only script detecting repo validity, root, branch (never assumes `main`), commit hash, working tree status, active operations, file lists, and optional `-FilesInScope` drift.

```powershell
.\SYSTEMS\GIT_MANAGER\scripts\Get-AtlasGitStatus.ps1
.\SYSTEMS\GIT_MANAGER\scripts\Get-AtlasGitStatus.ps1 -Path "D:\ATLAS" -Json
.\SYSTEMS\GIT_MANAGER\scripts\Get-AtlasGitStatus.ps1 -FilesInScope @("SYSTEMS/GIT_MANAGER/README.md") -Json
```

**Exit codes:** `0` Clean | `1` Dirty | `2` Conflict | `3` Invalid repo | `4` Git missing | `5` Unexpected error.

---

## 2. Checkpoint Manager (`New-AtlasCheckpoint.ps1`)

Creates an annotated Git tag `checkpoint/<TaskID>` on a verified clean repository and appends metadata to `SYSTEMS/GIT_MANAGER/logs/checkpoints.json` (ignored via `.gitignore`).

```powershell
.\SYSTEMS\GIT_MANAGER\scripts\New-AtlasCheckpoint.ps1 -TaskID "ATLAS-P3-TEST-001"
.\SYSTEMS\GIT_MANAGER\scripts\New-AtlasCheckpoint.ps1 -TaskID "ATLAS-P3-TEST-001" -Json
```

**Parameters:** `-TaskID` (required), `-Path` (default cwd), `-MetadataPath` (optional), `-Json`.
**Exit codes:** `0` Created | `1` Dirty tree | `2` Conflict/active op | `3` Invalid repo | `4` Git missing | `5` Invalid TaskID/error | `6` Duplicate checkpoint | `7` Metadata error (orphaned tag preserved) | `8` Tag verification failed.

---

## 3. Commit Manager (`New-AtlasCommit.ps1`)

Stages only explicitly approved `FilesInScope` (never `git add .`) and creates a verified commit formatted as `[<TaskID>] <CommitMessage>` when `-Approve` is passed.

### Parameters (`New-AtlasCommit.ps1`)

| Parameter | Required | Default | Description |
| --- | --- | --- | --- |
| `-TaskID` | Yes | *(none)* | ATLAS Task ID prefixed to the commit message. |
| `-CommitMessage` | Yes | *(none)* | Concise commit summary. |
| `-FilesInScope` | Yes | `@()` | Explicit repo-relative file paths (no wildcards, `.`, directories, or `..`). |
| `-Approve` | Yes (to commit) | `$false` | Explicit approval switch; omitting aborts safely before staging. |
| `-Path` | No | Current directory | Target Git repository path. |
| `-Json` | No | `$false` | Output machine-readable JSON. |

### Usage Examples (`New-AtlasCommit.ps1`)

```powershell
# Dry check without -Approve (returns Exit 7, modifies nothing)
.\SYSTEMS\GIT_MANAGER\scripts\New-AtlasCommit.ps1 -TaskID "ATLAS-GIT-004" -CommitMessage "Add commit manager" -FilesInScope @("SYSTEMS/GIT_MANAGER/README.md")

# Approved scoped commit
.\SYSTEMS\GIT_MANAGER\scripts\New-AtlasCommit.ps1 -TaskID "ATLAS-GIT-004" -CommitMessage "Add commit manager" -FilesInScope @("SYSTEMS/GIT_MANAGER/README.md") -Approve -Json
```

### Exit Codes (`New-AtlasCommit.ps1`)

| Exit Code | Meaning |
| --- | --- |
| `0` | Scoped commit created and commit hash verified. |
| `1` | No uncommitted changes found in `FilesInScope`. |
| `2` | Merge conflicts or active Git operation detected — aborted. |
| `3` | Invalid path or not inside a Git repository. |
| `4` | Git executable not found in `PATH`. |
| `5` | Invalid `TaskID`/`CommitMessage` or unexpected Git error. |
| `6` | Empty or invalid `FilesInScope` (wildcard, `.`, directory, traversal, or missing file). |
| `7` | Explicit approval required (`-Approve` omitted) — aborted before staging. |
| `8` | Out-of-scope staged changes detected — aborted without modifying index. |

---

## 4. History Helper (`Get-AtlasGitHistory.ps1`)

Strictly read-only helper for recent commits, Task ID filtering, per-commit changed files, checkpoint tag listing, and checkpoint-to-commit resolution.

### Parameters (`Get-AtlasGitHistory.ps1`)

| Parameter | Required | Default | Description |
| --- | --- | --- | --- |
| `-Path` | No | Current directory | Target Git repository path. |
| `-Limit` | No | `10` | Maximum number of commits to return (`1`–`500`). |
| `-TaskID` | No | `''` | Filter commits containing `TaskID` (fixed-string match). |
| `-CommitHash` | No | `''` | Inspect a specific commit and list its changed files. |
| `-ListCheckpoints` | No | `$false` | List all `checkpoint/*` tags with resolved commit hashes. |
| `-ResolveCheckpoint` | No | `''` | Resolve `checkpoint/<TaskID>` (or `<TaskID>`) to its commit hash. |
| `-Json` | No | `$false` | Output machine-readable JSON. |

### Usage Examples (`Get-AtlasGitHistory.ps1`)

```powershell
# Recent commits
.\SYSTEMS\GIT_MANAGER\scripts\Get-AtlasGitHistory.ps1 -Limit 5

# Filter commits by Task ID (JSON)
.\SYSTEMS\GIT_MANAGER\scripts\Get-AtlasGitHistory.ps1 -TaskID "ATLAS-GIT-004" -Json

# Inspect changed files for a specific commit
.\SYSTEMS\GIT_MANAGER\scripts\Get-AtlasGitHistory.ps1 -CommitHash "HEAD"

# List and resolve checkpoint tags
.\SYSTEMS\GIT_MANAGER\scripts\Get-AtlasGitHistory.ps1 -ListCheckpoints
.\SYSTEMS\GIT_MANAGER\scripts\Get-AtlasGitHistory.ps1 -ResolveCheckpoint "ATLAS-TEST-001" -Json
```

### Exit Codes (`Get-AtlasGitHistory.ps1`)

| Exit Code | Meaning |
| --- | --- |
| `0` | Query succeeded. |
| `3` | Invalid path or not inside a Git repository. |
| `4` | Git executable not found in `PATH`. |
| `5` | Unexpected Git or script error. |
| `6` | Requested `CommitHash` or checkpoint tag not found. |

---

## Safety Limitations & Boundaries

- **No destructive operations:** Scripts never run `git add .`, `git commit --amend`, `git reset`, `git clean`, `git push`, `git push --force`, or branch/tag deletion.
- **No automatic QA Gate yet:** `New-AtlasCommit.ps1` enforces explicit `-Approve`, but automated QA verdict enforcement is planned for `ATLAS-GIT-006`.
- **No Rollback Manager yet:** Planned for `ATLAS-GIT-005`.
- **Platform:** Verified on Windows PowerShell 5.1 with Git for Windows.
