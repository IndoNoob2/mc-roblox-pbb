# Project ATLAS Changelog

Central change log for Project ATLAS. Follows `KNOWLEDGE/changelog_standard.md`.

## Format

- Entries are grouped under `## [Unreleased]` (pending commit/approval) and dated sections (`## YYYY-MM-DD`).
- Categories: **Added**, **Changed**, **Fixed**, **Removed**, **Security**.
- Every entry cites its Task ID (when applicable), affected files, verification status, and verified Git commit hash.
- Verification notes distinguish manual inspection from automated testing (`SYSTEMS/GIT_MANAGER` and `SYSTEMS/QA` provide isolated offline test suites).

---

## [Unreleased]

### Added
- **Task ID:** `ATLAS-P3-001` | **Commit:** Pending commit | **Verification:** Manual Inspection
  - Created Phase 3 QA Architecture & Strategy (`KNOWLEDGE/qa_architecture.md`) and QA Implementation Roadmap (`KNOWLEDGE/qa_implementation_roadmap.md`).
- **Task ID:** `ATLAS-P3-002` | **Commit:** Pending commit | **Verification:** Command/Test Verified (`Test-AtlasValidation.ps1`, 10/10 passed)
  - Implemented read-only Tier 1 offline validator (`SYSTEMS/QA/scripts/Invoke-AtlasValidation.ps1`) with deterministic built-in checks and optional Node.js `node --check` syntax validation.
- **Task ID:** `ATLAS-P3-003` | **Commit:** Pending commit | **Verification:** Command/Test Verified (`Test-AtlasTestLog.ps1`, 6/6 passed)
  - Implemented compact validation log exporter (`SYSTEMS/QA/scripts/Export-AtlasTestLog.ps1`) with schema validation, unique report IDs, and overwrite protection.
- **Task ID:** `ATLAS-P3-004` | **Commit:** Pending commit | **Verification:** Command/Test Verified (`Test-AtlasBugReport.ps1`, 7/7 passed; `Test-QAFoundationIntegration.ps1`, 2/2 passed)
  - Created bug report template (`QA/bug_report_template.md`), generator (`SYSTEMS/QA/scripts/New-AtlasBugReport.ps1`), `SYSTEMS/QA/README.md`, and isolated unit/integration tests (`SYSTEMS/QA/tests/`).
- **Task ID:** `ATLAS-P3-005` | **Commit:** Pending commit | **Verification:** Command/Test Verified (`Test-AtlasQAHandoff.ps1` 8/8, `Test-FreeAIAnalysisProtocol.ps1` 5/5, `Test-NeonEscalationHandoff.ps1` 5/5)
  - Implemented manual Free AI QA handoff generator (`SYSTEMS/QA/scripts/New-AtlasQAHandoff.ps1`), Free AI analysis protocol (`KNOWLEDGE/free_ai_qa_analysis_protocol.md`), structured AI review template (`QA/ai_qa_review_template.md`), and 8-field Gemini Neon escalation template (`QA/neon_handoff_template.md`).
- **Task ID:** `ATLAS-P3-006` | **Commit:** Pending commit | **Verification:** Command/Test Verified (`Invoke-AtlasQATests.ps1`, 8 suites, 49/49 passed)
  - Implemented master QA test runner (`SYSTEMS/QA/scripts/Invoke-AtlasQATests.ps1`), 4 new QA/workflow test suites (`SYSTEMS/QA/tests/Test-AtlasQAHandoff.ps1`, `Test-FreeAIAnalysisProtocol.ps1`, `Test-NeonEscalationHandoff.ps1`, `Test-QAWorkflowIntegration.ps1`), and recorded test report (`QA/test_results/ATLAS-P3-006_test_results.md`).

---

## 2026-12-15

### Added
- **Task ID:** `ATLAS-GIT-007` | **Commit:** `e8727ca` | **Verification:** Command/Test Verified (`Invoke-AtlasGitManagerTests.ps1`, 7 suites, 43/43 passed)
  - Created full isolated Git Manager test suite (`SYSTEMS/GIT_MANAGER/tests/*.ps1`), master test runner (`SYSTEMS/GIT_MANAGER/scripts/Invoke-AtlasGitManagerTests.ps1`), and recorded test report (`QA/test_results/ATLAS-GIT-007_test_results.md`).
- **Task ID:** `ATLAS-GIT-006` | **Commit:** `e8727ca` | **Verification:** Command/Test Verified (`Test-QAGate.ps1`, 12/12 passed)
  - Implemented standalone QA Gate (`SYSTEMS/GIT_MANAGER/scripts/Test-AtlasQAGate.ps1`) with `QA/qa_review_template.md` parsing, verdict/severity/evidence enforcement, SHA-256 tamper detection, scope checks, and integration with `New-AtlasCommit.ps1`.
- **Task ID:** `ATLAS-GIT-005` | **Commit:** `e8727ca` | **Verification:** Command/Test Verified (`Test-RollbackProtection.ps1`, 7/7 passed)
  - Implemented safe Git Rollback Protection (`SYSTEMS/GIT_MANAGER/scripts/Restore-AtlasCheckpoint.ps1`) with `Preview`, `ScopedRestore`, and history-preserving `FullRecovery` (`git revert`), blob-hash verification, and `rollback_history.json` logging.
- **Task ID:** `ATLAS-P2-CHANGELOG-001` | **Commit:** `11dc878` | **Verification:** Manual Inspection
  - Created ATLAS Change Documentation System (`KNOWLEDGE/changelog_standard.md`, `CHANGELOG/CHANGELOG.md`, `CHANGELOG/entry_template.md`).
- **Task ID:** `ATLAS-P2-REPORT-001` | **Commit:** `7b786fb` | **Verification:** Manual Inspection + `git status`
  - Created Work Report System and QA Review standards and templates (`KNOWLEDGE/work_report_standard.md`, `KNOWLEDGE/qa_review_standard.md`, `QA/work_report_template.md`, `QA/qa_review_template.md`).
- **Task ID:** `ATLAS-P2-WORKFLOW-001` | **Commit:** `6d1bc8e` | **Verification:** Manual Inspection + `git status`
  - Documented Hermes-to-OpenCode workflow and manual execution procedure (`KNOWLEDGE/hermes_opencode_workflow.md`).
- **Task ID:** `ATLAS-P2-TASK-001` | **Commit:** `4d666ea` | **Verification:** Manual Inspection + `git status`
  - Created ATLAS Task Management System (`KNOWLEDGE/task_specification.md`, `KNOWLEDGE/task_lifecycle.md`, `KNOWLEDGE/task_assignment_rules.md`).
- **Task ID:** N/A (Initial Bootstrap) | **Commit:** `1a8168a` | **Verification:** Verified in Git history
  - Initialized Project ATLAS repository and Phase 1 Foundation documentation (`PROJECT/vision.md`, `PROJECT/architecture.md`, `PROJECT/roadmap.md`, `PROJECT/coding_standards.md`, `PROJECT/asset_standards.md`, `PROJECT/agent_rules.md`, `README.md`).

### Changed
- **Task ID:** `ATLAS-GIT-005` / `ATLAS-GIT-006` / `ATLAS-GIT-007` | **Commit:** `e8727ca` | **Verification:** Command/Test Verified + Manual Inspection
  - Integrated QA Gate into `SYSTEMS/GIT_MANAGER/scripts/New-AtlasCommit.ps1`, updated `SYSTEMS/GIT_MANAGER/README.md`, and marked verified acceptance criteria in `KNOWLEDGE/git_manager_implementation_roadmap.md`.
- **Task ID:** `ATLAS-P2-CHANGELOG-001` | **Commit:** `11dc878` | **Verification:** Manual Inspection
  - Updated `PROJECT/roadmap.md` Phase 2 checklist and marked Phase 2 `Completed`.
- **Task ID:** `ATLAS-P1-VERIFY-001` | **Commit:** `4e058d3` | **Verification:** Manual Inspection + Git verification
  - Verified Phase 1 deliverables and updated `PROJECT/roadmap.md` Phase 1 checklist to `Completed`.
