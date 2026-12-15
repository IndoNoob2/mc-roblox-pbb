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
- **Not Yet Implemented (Planned):**
  - `ATLAS-GIT-004` — Commit Manager & History Helper
  - `ATLAS-GIT-005` — Rollback Protection
  - `ATLAS-GIT-006` — QA Gate Integration
  - `ATLAS-GIT-007` — Integration Testing

---

## Directory Structure

```text
SYSTEMS/GIT_MANAGER/
├── README.md                          # Implemented — module overview & usage
├── config/                            # Created — reserved for future module config
├── logs/                              # Created — stores checkpoints.json
└── scripts/
    ├── Get-AtlasGitStatus.ps1         # Implemented (ATLAS-GIT-002) — read-only Git Status Monitor
    └── New-AtlasCheckpoint.ps1        # Implemented (ATLAS-GIT-003) — safe Git Checkpoint Manager
```

---

## 1. Git Status Monitor (`Get-AtlasGitStatus.ps1`)

**Script location:** `SYSTEMS/GIT_MANAGER/scripts/Get-AtlasGitStatus.ps1`

Read-only PowerShell 5.1 script that detects repository validity, root, branch (never assumes `main`), commit hash, working tree status (`Clean`, `Dirty`, `Conflict`), active operations, uncommitted change count, file lists, and optional `-FilesInScope` drift.

### Usage Examples

```powershell
# Inspect current directory (readable terminal output)
.\SYSTEMS\GIT_MANAGER\scripts\Get-AtlasGitStatus.ps1

# Inspect a specific repository path
.\SYSTEMS\GIT_MANAGER\scripts\Get-AtlasGitStatus.ps1 -Path "D:\ATLAS"

# Output machine-readable JSON
.\SYSTEMS\GIT_MANAGER\scripts\Get-AtlasGitStatus.ps1 -Json

# Check scope compliance for a task
.\SYSTEMS\GIT_MANAGER\scripts\Get-AtlasGitStatus.ps1 -FilesInScope @("SYSTEMS/GIT_MANAGER/README.md") -Json
```

### Exit Codes (`Get-AtlasGitStatus.ps1`)

| Exit Code | Meaning |
| --- | --- |
| `0` | Valid Git repository, working tree is `Clean`. |
| `1` | Valid Git repository, working tree is `Dirty` (uncommitted changes, no conflicts). |
| `2` | Valid Git repository, `Conflict` (merge conflicts detected). |
| `3` | Invalid path or directory is not inside a Git repository. |
| `4` | Git executable not found in `PATH`. |
| `5` | Unexpected Git execution error. |

---

## 2. Checkpoint Manager (`New-AtlasCheckpoint.ps1`)

**Script location:** `SYSTEMS/GIT_MANAGER/scripts/New-AtlasCheckpoint.ps1`

Creates a verified annotated Git tag `checkpoint/<TaskID>` on a clean repository and appends checkpoint metadata to `SYSTEMS/GIT_MANAGER/logs/checkpoints.json`.

### Parameters

| Parameter | Required | Default | Description |
| --- | --- | --- | --- |
| `-TaskID` | Yes | *(none)* | ATLAS Task ID (letters, digits, `.`, `_`, `-`; no `..`). Used to name tag `checkpoint/<TaskID>`. |
| `-Path` | No | Current directory | Target Git repository path. |
| `-MetadataPath` | No | `<RepoRoot>\SYSTEMS\GIT_MANAGER\logs\checkpoints.json` | Override metadata output path. |
| `-Json` | No | `$false` | Output machine-readable JSON. |

### Usage Examples

```powershell
# Create a checkpoint in the current repository
.\SYSTEMS\GIT_MANAGER\scripts\New-AtlasCheckpoint.ps1 -TaskID "ATLAS-P3-TEST-001"

# Create a checkpoint with JSON output
.\SYSTEMS\GIT_MANAGER\scripts\New-AtlasCheckpoint.ps1 -TaskID "ATLAS-P3-TEST-001" -Json

# Target a specific repository
.\SYSTEMS\GIT_MANAGER\scripts\New-AtlasCheckpoint.ps1 -TaskID "ATLAS-P3-TEST-001" -Path "D:\ATLAS"
```

### Exit Codes (`New-AtlasCheckpoint.ps1`)

| Exit Code | Meaning |
| --- | --- |
| `0` | Checkpoint tag created, verified against `HEAD`, and recorded in `checkpoints.json`. |
| `1` | Dirty working tree — aborted without touching any files. |
| `2` | Merge conflicts or active Git operation detected — aborted. |
| `3` | Invalid repository path or repository has no commits yet. |
| `4` | Git executable not found in `PATH`. |
| `5` | Invalid `TaskID` or unexpected Git/script error. |
| `6` | Duplicate `TaskID` or existing `checkpoint/<TaskID>` tag — aborted. |
| `7` | Metadata read/write error (if after tag creation, orphaned tag is reported and preserved). |
| `8` | Tag-to-commit verification failed (tag preserved, not auto-deleted). |

### Safety Behavior

- Verifies repository cleanliness via `Get-AtlasGitStatus.ps1` before creating any tag.
- Never runs `git add`, `commit`, `reset`, `clean`, `stash`, `push`, `tag -f`, or `tag -d`.
- Rejects duplicate Task IDs in both `checkpoints.json` and `refs/tags/checkpoint/<TaskID>`.
- Verifies tag target commit with `git rev-list -n 1` after creation.
- Preserves existing records in `checkpoints.json` and writes atomically via temp-file swap.
- If metadata write fails after tag creation, reports `OrphanedTag` clearly and never auto-deletes the tag.

---

## Known Limitations

- Commit Manager, Rollback Manager, and QA Gate are not implemented yet (`ATLAS-GIT-004` through `ATLAS-GIT-006`).
- Writing `SYSTEMS/GIT_MANAGER/logs/checkpoints.json` inside a repository creates an untracked/modified file unless `SYSTEMS/GIT_MANAGER/logs/` is gitignored or committed before the next clean-tree check.
- Tested on Windows PowerShell 5.1 with Git for Windows; cross-platform PowerShell Core behavior is not yet verified.
- Does not inspect remote tracking status or push tags (`git fetch`/`git push` intentionally excluded).
