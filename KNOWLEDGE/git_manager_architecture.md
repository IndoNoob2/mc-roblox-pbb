# ATLAS Git Manager Architecture

Standalone, deterministic Git automation module for Project ATLAS (`SYSTEMS/GIT_MANAGER/`). Aligned with `PROJECT/architecture.md`, `PROJECT/agent_rules.md`, `KNOWLEDGE/task_specification.md`, `KNOWLEDGE/task_lifecycle.md`, `KNOWLEDGE/qa_review_standard.md`, and `KNOWLEDGE/changelog_standard.md`.

> **Implementation Status:** Architecture design only (`ATLAS-GIT-001`). **No scripts or runtime integrations are implemented yet.** All automated capabilities below are **planned** unless explicitly marked otherwise.

---

## A. Module Architecture

### 1. Independent Module
- Lives in `SYSTEMS/GIT_MANAGER/` as a self-contained deterministic layer wrapping standard Git CLI commands.
- Uses zero AI tokens and zero game-code dependencies.
- Can be invoked manually via CLI today (once implemented) and later integrated into the Phase 3+ Automation Layer.

### 2. Responsibilities & Boundaries
- **Owns:** Repository state inspection, pre-task checkpointing, scope-checked staging/committing, safe rollback execution, Git history queries, and QA Gate enforcement before commit.
- **Does NOT own:** Editing project/game files, running AI models, deciding task priorities, overriding QA verdicts, or pushing to remote repositories without explicit user authorization.

### 3. Communication with ATLAS Agents
*(Planned CLI/file-based contract; no automated agent bus is configured yet.)*
- **Hermes (Orchestrator / Director):** Requests pre-task repo checks, checkpoint creation, and final commit after approval; receives structured pass/fail/blocked status.
- **OpenCode (Executor):** Queries read-only status/diff during execution; never bypasses QA Gate to finalize commits.
- **QA Engine / Free AI (QA Analyst):** Reads diff/status outputs for review and produces a QA review record (`QA/qa_review_template.md`) whose verdict is checked by the QA Gate.
- **Other Agents / Automation Layer:** Read-only access to status/history queries; write operations require Task ID and gate checks.

### 4. Task ID Integration
- Every operation accepts a valid `Task ID` (`ATLAS-P<phase>-<AREA>-<NNN>` or `ATLAS-GIT-<NNN>`).
- Checkpoint references, commit messages, and audit records include the `Task ID` to link Git history directly to `TASKS/`, `QA/`, and `CHANGELOG/CHANGELOG.md`.

---

## B. Core Components (Planned)

| Component | Role | Mutates Repo? |
| --- | --- | --- |
| **Git Status Monitor** | Inspects branch, clean/dirty state, staged/unstaged/untracked files, and compares changed paths against `Files in scope`. | No (read-only) |
| **Checkpoint Manager** | Creates verifiable, non-destructive pre-task checkpoints (e.g., lightweight checkpoint tags or clean baseline commits) and records checkpoint metadata per Task ID. | Yes (safe/additive only) |
| **Commit Manager** | Stages only verified `Files in scope`, formats commit messages with Task ID, validates repo state, and executes standard commits. | Yes (gated) |
| **Rollback Manager** | Restores repository to a verified checkpoint using safe, non-destructive preview + explicit authorization for any destructive action; refuses to wipe unrelated uncommitted work. | Yes (explicitly authorized) |
| **History Manager** | Queries `git log`, commit hashes, dates, and file stats in structured format for `CHANGELOG/CHANGELOG.md` and audit reporting. | No (read-only) |
| **QA Gate** | Validates that a task's QA Review verdict is `Approved` (zero `Critical`/`Major` findings per `KNOWLEDGE/qa_review_standard.md`) and matches current diff before allowing Level 3 commit. | No (gate check) |

---

## C. Automation Levels (Planned)

| Level | Mode | Allowed Actions | Risk & Control |
| --- | --- | --- | --- |
| **Level 1** | Automatic Monitoring | Run Git Status Monitor and History Manager automatically (branch check, dirty check, scope drift detection). | Read-only; zero repo mutation. |
| **Level 2** | Automatic Checkpoints | Create Checkpoint Manager baseline before a task starts, only if repository state is verified clean/safe. | Additive only; never discards or overwrites work. |
| **Level 3** | Conditional Commits After QA Approval | Execute Commit Manager for `Files in scope` only after QA Gate confirms `Approved` verdict, diff matches reviewed state, and Task ID is valid. | Scoped local commit only; never auto-push or force-push. |

---

## D. Safety Rules (Mandatory)

Every component in `SYSTEMS/GIT_MANAGER/` must enforce these non-negotiable rules:
1. **Never discard uncommitted user work.** Abort if unexpected unstaged/staged/untracked user files exist.
2. **Never overwrite unrelated changes.** Only touch paths explicitly listed in the task's `Files in scope`.
3. **Never automatically force-push.** Remote force-push (`--force` / `--force-with-lease`) is strictly forbidden in automation.
4. **Never automatically delete branches.** Branch deletion requires manual user execution or explicit user authorization.
5. **Require explicit authorization for destructive operations.** Any `reset --hard`, `clean -fd`, `checkout --`, or history-altering command must be blocked unless explicitly approved by the user.
6. **Preserve Git history.** Prefer additive commits or `git revert` over history rewriting (`rebase`, `amend`, `reset`).
7. **Verify repository state before every operation.** Confirm `.git/` validity, current branch, no active merge/rebase/cherry-pick conflict, and exact working tree status before running any command.

---

## E. Failure Recovery

| Failure Scenario | Detection | Recovery Procedure |
| --- | --- | --- |
| **Interrupted task** | Dirty working tree with partial edits and no completion report. | Git Status Monitor reports exact modified/untracked files; preserve working tree (do not auto-discard); user/Hermes decides whether to resume or authorize rollback to checkpoint. |
| **Failed commit** | Non-zero Git exit code (hook failure, lock file, empty staging, out-of-scope mismatch). | Abort commit without altering working tree; report verbatim Git error and `git status`; leave task in `Blocked`/`Failed` until resolved. |
| **Conflicting changes** | Unrelated modified files or merge conflict markers detected. | Block operation immediately; never overwrite or auto-resolve conflicts; report conflicting paths to Hermes/User for manual resolution. |
| **Failed QA** | QA Gate reads `Needs Revision` or `Rejected` verdict (or missing QA report). | Block Level 3 commit; keep changes uncommitted (or in isolated checkpoint if authorized); return task to `In Progress` (`Needs Revision`) or `Failed` (`Rejected`). |
| **Missing checkpoints** | Rollback requested but no verified checkpoint record/ref exists for Task ID. | Refuse automatic rollback; list recent verified commits via History Manager and require explicit user target selection before any restore action. |
