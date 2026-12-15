# ATLAS Git Manager (`SYSTEMS/GIT_MANAGER`)

## 1. Complete Module Architecture

Standalone, deterministic PowerShell 5.1 Git automation module for Project ATLAS. Zero AI tokens, zero external dependencies, strictly acyclic script dependency graph:

```text
Invoke-AtlasGitManagerTests.ps1 ──► tests/*.ps1 (isolated temp repos)
New-AtlasCommit.ps1 ──────────────► Test-AtlasQAGate.ps1 ──► Get-AtlasGitStatus.ps1
New-AtlasCheckpoint.ps1 ──────────► Get-AtlasGitStatus.ps1
Restore-AtlasCheckpoint.ps1 ──────► Get-AtlasGitStatus.ps1
Get-AtlasGitHistory.ps1 (standalone read-only Git CLI wrapper)
```

- Architecture specification: `KNOWLEDGE/git_manager_architecture.md`
- Implementation roadmap: `KNOWLEDGE/git_manager_implementation_roadmap.md`

### Directory Structure

```text
SYSTEMS/GIT_MANAGER/
├── README.md
├── config/
├── logs/                                  # checkpoints.json (gitignored), rollback_history.json, test_failures_*.log
├── scripts/
│   ├── Get-AtlasGitStatus.ps1             # ATLAS-GIT-002 — Read-only Git Status Monitor
│   ├── New-AtlasCheckpoint.ps1            # ATLAS-GIT-003 — Safe Checkpoint Manager
│   ├── New-AtlasCommit.ps1                # ATLAS-GIT-004 + 006 — Scoped Commit Manager + QA Gate hook
│   ├── Get-AtlasGitHistory.ps1            # ATLAS-GIT-004 — Read-only History Helper
│   ├── Restore-AtlasCheckpoint.ps1        # ATLAS-GIT-005 — Protected Rollback & Recovery Manager
│   ├── Test-AtlasQAGate.ps1               # ATLAS-GIT-006 — Standalone QA Gate
│   └── Invoke-AtlasGitManagerTests.ps1    # ATLAS-GIT-007 — Master Test Runner
└── tests/
    ├── Test-GitStatusMonitor.ps1
    ├── Test-CheckpointManager.ps1
    ├── Test-CommitManager.ps1
    ├── Test-HistoryHelper.ps1
    ├── Test-RollbackProtection.ps1
    ├── Test-QAGate.ps1
    └── Test-GitManagerIntegration.ps1
```

---

## 2. Scripts, Parameters & Usage Examples

### A. `Get-AtlasGitStatus.ps1` (Read-Only Status Monitor)
- **Parameters:** `-Path` (default cwd), `-FilesInScope <string[]>`, `-Json`.
- **Example:**
```powershell
.\SYSTEMS\GIT_MANAGER\scripts\Get-AtlasGitStatus.ps1 -Path "D:\ATLAS" -FilesInScope @("SYSTEMS/GIT_MANAGER/README.md") -Json
```

### B. `New-AtlasCheckpoint.ps1` (Safe Checkpoint Manager)
- **Parameters:** `-TaskID` (required), `-Path` (default cwd), `-MetadataPath`, `-Json`.
- **Example:**
```powershell
.\SYSTEMS\GIT_MANAGER\scripts\New-AtlasCheckpoint.ps1 -TaskID "ATLAS-P3-TEST-001" -Json
```

### C. `New-AtlasCommit.ps1` (Scoped Commit Manager + QA Gate Hook)
- **Parameters:** `-TaskID` (required), `-CommitMessage` (required), `-FilesInScope <string[]>`, `-Approve`, `-QAReportPath`, `-ExpectedQAReportHash`, `-RequireQAGate`, `-Path`, `-Json`.
- **Example:**
```powershell
.\SYSTEMS\GIT_MANAGER\scripts\New-AtlasCommit.ps1 `
  -TaskID "ATLAS-P3-TEST-001" `
  -CommitMessage "Implement validation script" `
  -FilesInScope @("SYSTEMS/GIT_MANAGER/README.md") `
  -QAReportPath "QA/test_results/qa_review.md" `
  -Approve -Json
```

### D. `Get-AtlasGitHistory.ps1` (Read-Only History Helper)
- **Parameters:** `-Path`, `-Limit` (`1`–`500`, default `10`), `-TaskID`, `-CommitHash`, `-ListCheckpoints`, `-ResolveCheckpoint`, `-Json`.
- **Example:**
```powershell
.\SYSTEMS\GIT_MANAGER\scripts\Get-AtlasGitHistory.ps1 -TaskID "ATLAS-GIT-004" -ListCheckpoints -Json
```

### E. `Restore-AtlasCheckpoint.ps1` (Rollback Protection)
- **Parameters:** `-TaskID`, `-CheckpointTag`, `-Mode` (`Preview` | `ScopedRestore` | `FullRecovery`, default `Preview`), `-FilesInScope <string[]>`, `-Authorize`, `-Path`, `-CheckpointMetadataPath`, `-RollbackLogPath`, `-Json`.
- **Examples:**
```powershell
# Preview affected files (read-only)
.\SYSTEMS\GIT_MANAGER\scripts\Restore-AtlasCheckpoint.ps1 -TaskID "ATLAS-P3-TEST-001" -Mode Preview

# Authorized scoped restore of approved files
.\SYSTEMS\GIT_MANAGER\scripts\Restore-AtlasCheckpoint.ps1 -TaskID "ATLAS-P3-TEST-001" -Mode ScopedRestore -FilesInScope @("path/to/file.txt") -Authorize -Json

# Authorized history-preserving full recovery (uses git revert, never git reset --hard)
.\SYSTEMS\GIT_MANAGER\scripts\Restore-AtlasCheckpoint.ps1 -TaskID "ATLAS-P3-TEST-001" -Mode FullRecovery -Authorize -Json
```

### F. `Test-AtlasQAGate.ps1` (Standalone QA Gate)
- **Parameters:** `-TaskID` (required), `-QAReportPath` (required), `-FilesInScope <string[]>`, `-ExpectedReportHash`, `-Path`, `-Json`.
- **Example:**
```powershell
.\SYSTEMS\GIT_MANAGER\scripts\Test-AtlasQAGate.ps1 -TaskID "ATLAS-P3-TEST-001" -QAReportPath "QA/test_results/qa_review.md" -FilesInScope @("file.txt") -Json
```

### G. `Invoke-AtlasGitManagerTests.ps1` (Master Test Runner)
- **Parameters:** `-TempRoot`, `-KeepTempOnFailure`, `-Json`.
- **Example:**
```powershell
.\SYSTEMS\GIT_MANAGER\scripts\Invoke-AtlasGitManagerTests.ps1
```

---

## 3. Exit Codes Reference

| Script | Exit Codes |
| --- | --- |
| `Get-AtlasGitStatus.ps1` | `0` Clean \| `1` Dirty \| `2` Conflict \| `3` Invalid repo \| `4` Git missing \| `5` Error |
| `New-AtlasCheckpoint.ps1` | `0` Created \| `1` Dirty \| `2` Conflict/active op \| `3` Invalid repo/no commits \| `4` Git missing \| `5` Invalid TaskID/error \| `6` Duplicate checkpoint \| `7` Metadata error (tag preserved) \| `8` Tag verify failed |
| `New-AtlasCommit.ps1` | `0` Committed \| `1` No scoped changes \| `2` Conflict/active op \| `3` Invalid repo \| `4` Git missing \| `5` Invalid params/error \| `6` Invalid/empty scope \| `7` Missing `-Approve` \| `8` Out-of-scope staged files \| `9` Blocked by QA Gate |
| `Get-AtlasGitHistory.ps1` | `0` OK \| `3` Invalid repo \| `4` Git missing \| `5` Error \| `6` Commit/checkpoint not found |
| `Restore-AtlasCheckpoint.ps1` | `0` Preview/Restored \| `1` Dirty tree \| `2` Conflict/active op \| `3` Invalid repo \| `4` Git missing \| `5` Invalid params/error \| `6` Checkpoint/scope invalid \| `7` Missing `-Authorize` \| `8` Verify/metadata failed \| `9` Unsafe FullRecovery blocked |
| `Test-AtlasQAGate.ps1` | `0` Approved \| `1` Needs Revision \| `2` Rejected/Critical \| `3` Invalid report/hash mismatch \| `4` Task ID mismatch \| `5` Invalid repo \| `6` Out-of-scope changes \| `7` Missing/unverified evidence \| `8` Internal error |
| `Invoke-AtlasGitManagerTests.ps1` | `0` All suites passed \| `1` One or more suites failed \| `2` Missing tests directory |

---

## 4. JSON Output Examples

### QA Gate (`Test-AtlasQAGate.ps1 -Json`)
```json
{
  "TaskID": "ATLAS-INT-A",
  "ReportTaskID": "ATLAS-INT-A",
  "ReportHash": "<sha256>",
  "Verdict": "Approved",
  "GateStatus": "Approved",
  "FindingsSummary": { "Critical": 0, "Major": 0, "Minor": 0, "Informational": 0 },
  "EvidenceStatus": "Sufficient",
  "GitStatus": "Dirty",
  "ChangedFiles": ["core.txt"],
  "ScopeValidation": "Valid",
  "ApprovalEligibility": true,
  "BlockingReasons": [],
  "ExitCode": 0
}
```

### Rollback Protection (`Restore-AtlasCheckpoint.ps1 -Mode ScopedRestore -Authorize -Json`)
```json
{
  "RollbackID": "RB-20261215-140000-ATLAS-INT-D",
  "TaskID": "ATLAS-INT-D",
  "CheckpointTag": "checkpoint/ATLAS-INT-D",
  "RestorationMode": "ScopedRestore",
  "RestoredFiles": ["core.txt"],
  "CheckpointTagPreserved": true,
  "VerificationResult": "Verified",
  "OperationStatus": "Restored",
  "ExitCode": 0
}
```

---

## 5. Core Workflows

1. **Checkpoint Workflow:** Verify clean tree (`Get-AtlasGitStatus.ps1`) -> create annotated tag `checkpoint/<TaskID>` (`New-AtlasCheckpoint.ps1`) -> metadata logged to `logs/checkpoints.json`.
2. **QA Gate Workflow:** Free AI completes QA report (`QA/qa_review_template.md`) -> run `Test-AtlasQAGate.ps1` with `-TaskID`, `-QAReportPath`, `-FilesInScope`, and optional `-ExpectedReportHash` -> confirm `Exit 0` (`Approved`).
3. **Commit Workflow:** Run `New-AtlasCommit.ps1` with `-FilesInScope`, `-QAReportPath`, and `-Approve` -> validates QA Gate + scope + index -> stages only approved files -> verifies commit hash -> query history with `Get-AtlasGitHistory.ps1`.
4. **Rollback & Recovery Workflow:** Run `Restore-AtlasCheckpoint.ps1 -Mode Preview` -> inspect affected files -> authorize `ScopedRestore` (restores approved files via `git restore --source`) or `FullRecovery` (history-preserving `git revert`, never `git reset --hard`) -> verifies content hashes and logs to `logs/rollback_history.json`.

---

## 6. Safety Rules

- Never runs `git push`, `git push --force`, `git reset --hard`, `git clean`, `git commit --amend`, `git add .`, or branch/tag deletion.
- Never discards uncommitted user work or modifies unrelated staged/unstaged changes.
- Requires explicit `-Approve` for commits and `-Authorize` for restorations.
- QA Gate never converts missing/unverified evidence into approval and blocks on Critical/Major findings, Task ID mismatch, out-of-scope edits, or report hash tampering.

---

## 7. Integration Test Execution

Run the full isolated test suite (7 suites, 43 assertions, zero mutations to `D:\ATLAS`):

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\SYSTEMS\GIT_MANAGER\scripts\Invoke-AtlasGitManagerTests.ps1
```

---

## 8. Implemented vs. Planned Capabilities & Known Limitations

- **Implemented & Verified:** `ATLAS-GIT-001` through `ATLAS-GIT-007` (all 6 core components + master test runner + 7 test suites).
- **Planned (Future Phases):** Automated invocation by Hermes/OpenCode (Phase 3/6 Automation Layer), cross-platform PowerShell Core CI validation, and optional `.gitignore` rule for `SYSTEMS/GIT_MANAGER/logs/rollback_history.json` when used directly in `D:\ATLAS`.
- **Known Limitations:**
  - Verified on Windows PowerShell 5.1 with Git for Windows (`2.56.1.windows.1`).
  - `logs/checkpoints.json` is gitignored in `.gitignore`, while `logs/rollback_history.json` is not yet in `.gitignore` (will appear untracked if a rollback is executed directly inside `D:\ATLAS` until ignored or committed).
  - Offline/local Git only (`git fetch`/`git push` intentionally excluded).
