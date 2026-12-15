# ATLAS Git Manager (`SYSTEMS/GIT_MANAGER`)

## Module Purpose

Standalone, deterministic Git automation module for Project ATLAS. Protects repository integrity, enforces `Files in scope` boundaries, manages pre-task checkpoints, gates commits on QA approval, and supplies verified Git history to `CHANGELOG/CHANGELOG.md`.

Architecture specification: `KNOWLEDGE/git_manager_architecture.md`
Implementation roadmap: `KNOWLEDGE/git_manager_implementation_roadmap.md`

---

## Current Implementation Status

- **Status:** Design Complete (`ATLAS-GIT-001`) — **Not Implemented**
- **Implemented files:** `README.md` only (documentation).
- **Implemented scripts:** None (0 scripts).
- **Next planned task:** `ATLAS-GIT-002` (Git Status Monitor).

---

## Planned Directory Structure

*(Directories and scripts below do not exist yet; they will be created incrementally during `ATLAS-GIT-002` through `ATLAS-GIT-007`.)*

```text
SYSTEMS/GIT_MANAGER/
├── README.md                  # Implemented — module overview & status
├── status_monitor.*           # Planned (ATLAS-GIT-002) — read-only repo & scope check
├── checkpoint_manager.*       # Planned (ATLAS-GIT-003) — safe pre-task checkpoints
├── commit_manager.*           # Planned (ATLAS-GIT-004) — scoped commits & history export
├── rollback_manager.*         # Planned (ATLAS-GIT-005) — guarded rollback with dry-run
├── qa_gate.*                  # Planned (ATLAS-GIT-006) — QA verdict verification gate
└── tests/                     # Planned (ATLAS-GIT-007) — isolated temp-repo integration tests
```

---

## Planned Capabilities

- **Level 1 (Automatic Monitoring):** Read-only branch, working tree, conflict, and `Files in scope` checks.
- **Level 2 (Automatic Checkpoints):** Non-destructive pre-task checkpoint creation linked to `Task ID`.
- **Level 3 (Conditional Commits):** Scoped local commits permitted only after QA Gate confirms `Approved` verdict.
- **Safety Guarantees:** Never discards uncommitted user work, never overwrites unrelated changes, never auto force-pushes or deletes branches, preserves Git history, and requires explicit authorization for destructive operations.
