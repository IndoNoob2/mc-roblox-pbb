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
- **Task ID:** `ATLAS-P2-CHANGELOG-001` | **Commit:** Pending commit | **Verification:** Manual Inspection
  - Created ATLAS Change Documentation System (`KNOWLEDGE/changelog_standard.md`, `CHANGELOG/CHANGELOG.md`, `CHANGELOG/entry_template.md`).

### Changed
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
