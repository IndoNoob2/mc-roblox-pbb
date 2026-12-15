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
- **Not Yet Implemented (Planned):**
  - `ATLAS-GIT-003` — Checkpoint Manager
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
├── logs/                              # Created — reserved for future log output
└── scripts/
    └── Get-AtlasGitStatus.ps1         # Implemented (ATLAS-GIT-002) — read-only Git Status Monitor
```

---

## Implemented Functionality (`Get-AtlasGitStatus.ps1`)

**Script location:** `SYSTEMS/GIT_MANAGER/scripts/Get-AtlasGitStatus.ps1`

Read-only PowerShell script that:
- Detects whether a directory belongs to a valid Git repository and locates the repository root.
- Reports current branch (without assuming `main`), commit hash, working tree status (`Clean`, `Dirty`, `Conflict`), active operations (`Merge`, `Rebase`, `Cherry-Pick`, `Revert`), uncommitted change count, and lists of staged, modified, untracked, deleted, and conflicted files.
- Optionally checks changed files against `-FilesInScope` and reports `OutOfScopeFiles`.
- Supports human-readable terminal output and machine-readable JSON (`-Json`).
- Never runs mutating Git commands (`add`, `commit`, `reset`, `checkout`, `clean`, `push`).

### Usage Examples

```powershell
# Inspect current directory (readable terminal output)
.\SYSTEMS\GIT_MANAGER\scripts\Get-AtlasGitStatus.ps1

# Inspect a specific repository path
.\SYSTEMS\GIT_MANAGER\scripts\Get-AtlasGitStatus.ps1 -Path "D:\ATLAS"

# Output machine-readable JSON
.\SYSTEMS\GIT_MANAGER\scripts\Get-AtlasGitStatus.ps1 -Json

# Check scope compliance for a task
.\SYSTEMS\GIT_MANAGER\scripts\Get-AtlasGitStatus.ps1 -FilesInScope @("SYSTEMS/GIT_MANAGER/README.md", "SYSTEMS/GIT_MANAGER/scripts/Get-AtlasGitStatus.ps1") -Json
```

### JSON Output Example

```json
{
  "Timestamp": "2026-12-15T14:00:00.0000000+08:00",
  "TargetPath": "D:\\ATLAS",
  "IsGitRepository": true,
  "RepositoryRoot": "D:/ATLAS",
  "Branch": "master",
  "CommitHash": "0000000000000000000000000000000000000000",
  "CommitShortHash": "0000000",
  "WorkingTreeStatus": "Clean",
  "HasMergeConflicts": false,
  "ActiveOperations": [],
  "UncommittedChangeCount": 0,
  "StagedFiles": [],
  "ModifiedFiles": [],
  "UntrackedFiles": [],
  "DeletedFiles": [],
  "ConflictedFiles": [],
  "OutOfScopeFiles": [],
  "ExitCode": 0,
  "Error": null
}
```

### Exit Codes

| Exit Code | Meaning |
| --- | --- |
| `0` | Valid Git repository, working tree is `Clean`. |
| `1` | Valid Git repository, working tree is `Dirty` (uncommitted changes, no conflicts). |
| `2` | Valid Git repository, `Conflict` (merge conflicts detected). |
| `3` | Invalid path or directory is not inside a Git repository. |
| `4` | Git executable not found in `PATH`. |
| `5` | Unexpected Git execution error. |

---

## Known Limitations

- Read-only monitoring only; checkpointing, committing, rollback, and QA Gate enforcement are not implemented yet.
- Empty directories (`config/`, `logs/`) are not tracked by Git until populated.
- Tested on Windows PowerShell 5.1 with Git for Windows; cross-platform PowerShell Core behavior is not yet verified.
- Does not inspect remote tracking status (`git fetch` is intentionally avoided to remain offline and read-only).
