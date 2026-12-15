# ATLAS Git Manager Implementation Roadmap

Phased implementation plan for `SYSTEMS/GIT_MANAGER/`, based on `KNOWLEDGE/git_manager_architecture.md`.

> **Current Status:** `ATLAS-GIT-001` through `ATLAS-GIT-007` are **Implemented & Verified** (7 test suites, 43/43 assertions passing via `Invoke-AtlasGitManagerTests.ps1`).

---

## ATLAS-GIT-002: Git Status Monitor

- **Objective:** Implement a read-only Git Status Monitor that inspects repository health, branch state, working tree changes, and scope compliance against a task's `Files in scope`.
- **Dependencies:** `ATLAS-GIT-001`
- **Deliverables:**
  - Status monitor script in `SYSTEMS/GIT_MANAGER/`
  - Scope-check output reporting clean/dirty state, modified/untracked/staged paths, and out-of-scope files
  - Usage documentation in `SYSTEMS/GIT_MANAGER/README.md`
- **Acceptance Criteria:**
  - [x] Accurately detects clean tree, modified files, untracked files, staged files, and active merge/rebase state.
  - [x] Flags any changed file outside provided `Files in scope`.
  - [x] Performs zero repository mutations (strictly read-only).
  - [x] Verified against real repository test cases with recorded command output.

---

## ATLAS-GIT-003: Checkpoint Manager

- **Objective:** Implement safe, non-destructive pre-task checkpoint creation and lookup tied to `Task ID`.
- **Dependencies:** `ATLAS-GIT-002`
- **Deliverables:**
  - Checkpoint creation and inspection script in `SYSTEMS/GIT_MANAGER/`
  - Checkpoint metadata format linking `Task ID`, commit hash, timestamp, and branch
- **Acceptance Criteria:**
  - [x] Verifies repository state via Git Status Monitor before creating a checkpoint.
  - [x] Refuses to create a checkpoint or touch files if unrelated uncommitted user work would be affected.
  - [x] Produces a verifiable Git ref/hash retrievable by `Task ID`.
  - [x] Never discards user work or rewrites Git history.

---

## ATLAS-GIT-004: Commit Manager

- **Objective:** Implement a scope-enforced Commit Manager and History Manager helper that stages only `Files in scope`, enforces Task ID commit messages, and exports verified commit metadata for `CHANGELOG/CHANGELOG.md`.
- **Dependencies:** `ATLAS-GIT-002`, `ATLAS-GIT-003`
- **Deliverables:**
  - Scoped commit script in `SYSTEMS/GIT_MANAGER/`
  - History query helper outputting commit hash, date, summary, and changed files
- **Acceptance Criteria:**
  - [x] Refuses to commit if out-of-scope files are staged or if `Files in scope` is empty/unverified.
  - [x] Formats commit message with `Task ID` and concise summary.
  - [x] Never executes `git push`, `--force`, `--amend`, or branch deletion.
  - [x] History helper returns exact `git log` data matching the repository.

---

## ATLAS-GIT-005: Rollback Protection

- **Objective:** Implement a guarded Rollback Manager that previews checkpoint restoration and enforces explicit user authorization before any destructive working-tree or history operation.
- **Dependencies:** `ATLAS-GIT-002`, `ATLAS-GIT-003`
- **Deliverables:**
  - Rollback manager script with mandatory dry-run/preview mode in `SYSTEMS/GIT_MANAGER/`
  - Authorization guard blocking destructive actions unless explicitly confirmed
- **Acceptance Criteria:**
  - [x] Refuses automatic rollback when checkpoint is missing or uncommitted unrelated user work exists.
  - [x] Defaults to dry-run preview listing exact affected files and target commit.
  - [x] Blocks destructive commands (`reset --hard`, `clean -fd`, `checkout --`) without explicit authorization flag/confirmation.
  - [x] Prefers history-preserving rollback (`git revert`) for committed changes.

---

## ATLAS-GIT-006: QA Gate Integration

- **Objective:** Implement the QA Gate check that validates a task's QA Review verdict (`Approved`) and diff integrity before allowing Level 3 conditional commits.
- **Dependencies:** `ATLAS-GIT-004`, `KNOWLEDGE/qa_review_standard.md`
- **Deliverables:**
  - QA Gate verification script in `SYSTEMS/GIT_MANAGER/`
  - Integration hook between QA Gate and Commit Manager (Level 3 mode)
- **Acceptance Criteria:**
  - [x] Allows Level 3 commit only when QA Review record explicitly shows `QA Verdict: Approved` with zero `Critical`/`Major` findings.
  - [x] Blocks commit on `Needs Revision`, `Rejected`, missing QA report, or post-review file drift.
  - [x] Outputs clear, factual block reasons for Hermes and the user.

---

## ATLAS-GIT-007: Integration Testing

- **Objective:** Verify end-to-end Git Manager workflows (Levels 1–3, safety rules, and failure recovery) in an isolated temporary Git repository without touching production ATLAS history.
- **Dependencies:** `ATLAS-GIT-002`, `ATLAS-GIT-003`, `ATLAS-GIT-004`, `ATLAS-GIT-005`, `ATLAS-GIT-006`
- **Deliverables:**
  - Reproducible integration test script using a disposable temp Git repo
  - Recorded test execution report saved in `QA/test_results/`
- **Acceptance Criteria:**
  - [x] Tests pass for clean status check, dirty/out-of-scope block, checkpoint creation, QA-gated commit, blocked failed-QA commit, missing-checkpoint refusal, and rollback protection.
  - [x] Confirms zero uncommitted user work is discarded across all negative test cases.
  - [x] Zero test commits or artifacts pollute the main `D:\ATLAS` Git history.
