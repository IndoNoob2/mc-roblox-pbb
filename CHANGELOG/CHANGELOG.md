# Project ATLAS Changelog

Central change log for Project ATLAS. Follows `KNOWLEDGE/changelog_standard.md`.

## Format

- Entries are grouped under `## [Unreleased]` (pending commit/approval) and dated sections (`## YYYY-MM-DD`).
- Categories: **Added**, **Changed**, **Fixed**, **Removed**, **Security**.
- Every entry cites its Task ID (when applicable), affected files, verification status, and verified Git commit hash.
- Verification notes distinguish manual inspection from automated testing (automated testing is not yet implemented; planned for Phase 3).

---

## [Unreleased]

### Added
- **Task ID:** `ATLAS-GIT-005` | **Commit:** Pending commit | **Verification:** Command/Test Verified (`Test-RollbackProtection.ps1`, 7/7 passed)
  - Implemented safe Git Rollback Protection (`SYSTEMS/GIT_MANAGER/scripts/Restore-AtlasCheckpoint.ps1`) with `Preview`, `ScopedRestore`, and history-preserving `FullRecovery` (`git revert`), blob-hash verification, and `rollback_history.json` logging.
- **Task ID:** `ATLAS-GIT-006` | **Commit:** Pending commit | **Verification:** Command/Test Verified (`Test-QAGate.ps1`, 12/12 passed)
  - Implemented standalone QA Gate (`SYSTEMS/GIT_MANAGER/scripts/Test-AtlasQAGate.ps1`) with `QA/qa_review_template.md` parsing, verdict/severity/evidence enforcement, SHA-256 tamper detection, scope checks, and integration with `New-AtlasCommit.ps1`.
- **Task ID:** `ATLAS-GIT-007` | **Commit:** Pending commit | **Verification:** Command/Test Verified (`Invoke-AtlasGitManagerTests.ps1`, 7 suites, 43/43 passed)
  - Created full isolated Git Manager test suite (`SYSTEMS/GIT_MANAGER/tests/*.ps1`), master test runner (`SYSTEMS/GIT_MANAGER/scripts/Invoke-AtlasGitManagerTests.ps1`), and recorded test report (`QA/test_results/ATLAS-GIT-007_test_results.md`).
- **Task ID:** `ATLAS-P2-CHANGELOG-001` | **Commit:** Pending commit | **Verification:** Manual Inspection
  - Created ATLAS Change Documentation System (`KNOWLEDGE/changelog_standard.md`, `CHANGELOG/CHANGELOG.md`, `CHANGELOG/entry_template.md`).

### Changed
- **Task ID:** `ATLAS-GIT-005` / `ATLAS-GIT-006` / `ATLAS-GIT-007` | **Commit:** Pending commit | **Verification:** Command/Test Verified + Manual Inspection
  - Integrated QA Gate into `SYSTEMS/GIT_MANAGER/scripts/New-AtlasCommit.ps1`, updated `SYSTEMS/GIT_MANAGER/README.md`, and marked verified acceptance criteria in `KNOWLEDGE/git_manager_implementation_roadmap.md`.
- **Task ID:** `ATLAS-P2-CHANGELOG-001` | **Commit:** Pending commit | **Verification:** Manual Inspection
  - Updated `PROJECT/roadmap.md` Phase 2 checklist and marked Phase 2 `Completed`.

---

## 2026-12-15

### Added
- **Task ID:** `ATLAS-P2-REPORT-001` | **Commit:** `7b786fb` | **Verification:** Manual Inspection + `git status`
  - Created Work Report System and QA Review standards and templates (`KNOWLEDGE/work_report_standard.md`, `KNOWLEDGE/qa_review_standard.md`, `QA/work_report_template.md`, `QA/qa_review_template.md`).
- **Task ID:** `ATLAS-P2-WORKFLOW-001` | **Commit:** `6d1bc8e` | **Verification:** Manual Inspection + `git status`
  - Documented Hermes-to-OpenCode workflow and manual execution procedure (`KNOWLEDGE/hermes_opencode_workflow.md`).
- **Task ID:** `ATLAS-P2-TASK-001` | **Commit:** `4d666ea` | **Verification:** Manual Inspection + `git status`
  - Created ATLAS Task Management System (`KNOWLEDGE/task_specification.md`, `KNOWLEDGE/task_lifecycle.md`, `KNOWLEDGE/task_assignment_rules.md`).
- **Task ID:** N/A (Initial Bootstrap) | **Commit:** `1a8168a` | **Verification:** Verified in Git history
  - Initialized Project ATLAS repository and Phase 1 Foundation documentation (`PROJECT/vision.md`, `PROJECT/architecture.md`, `PROJECT/roadmap.md`, `PROJECT/coding_standards.md`, `PROJECT/asset_standards.md`, `PROJECT/agent_rules.md`, `README.md`).

### Changed
- **Task ID:** `ATLAS-P1-VERIFY-001` | **Commit:** `4e058d3` | **Verification:** Manual Inspection + Git verification
  - Verified Phase 1 deliverables and updated `PROJECT/roadmap.md` Phase 1 checklist to `Completed`.
