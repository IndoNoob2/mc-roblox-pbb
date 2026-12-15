# ATLAS Hermes-to-OpenCode Workflow

Defines the task execution workflow between **Hermes** (Orchestrator / Director) and **OpenCode** (Coding Environment running **Gemini Neon** via 9Router). Aligned with `PROJECT/architecture.md`, `PROJECT/agent_rules.md`, `KNOWLEDGE/task_specification.md`, `KNOWLEDGE/task_lifecycle.md`, and `KNOWLEDGE/task_assignment_rules.md`.

> **Current Capability Boundary:** Direct automated invocation of OpenCode by Hermes is **not configured or verified**. Automated testing and script-based task dispatch are **not yet implemented** (planned for Phase 3+). This document clearly separates the **immediately usable manual workflow** from **intended future automation**.

---

## 1. Workflow Overview

| Step | Lifecycle State | Actor | Current Status |
| --- | --- | --- | --- |
| 1. **Task creation** | `Pending` -> `Planning` | Hermes / User | Manual task spec in `TASKS/active/` |
| 2. **Task assignment** | `Planning` | Hermes | Manual model/agent selection + file-scope conflict check |
| 3. **Task handoff (Hermes -> OpenCode)** | `Planning` -> `In Progress` | User relays Hermes task prompt to OpenCode | Manual handoff *(future: automated dispatch)* |
| 4. **Execution by Gemini Neon** | `In Progress` -> `Testing` | OpenCode + Gemini Neon (via 9Router) | Active now; reads context, edits scoped files, runs available checks |
| 5. **Completion report** | `Testing` | OpenCode | Structured report returned in session output |
| 6. **QA review by Free AI** | `QA Review` | Free AI (QA Analyst) | Manual handoff of diff, report, and logs; outputs saved to `QA/` |
| 7. **Final approval** | `QA Review` -> `Completed` (or rework) | Hermes + User | Hermes verifies against `Acceptance criteria`; user commits Git checkpoint and moves task file to `TASKS/completed/` or `TASKS/failed/` |

---

## 2. Responsibilities

### Hermes (Orchestrator / Director)
- Break user goals into small, scoped tasks using `KNOWLEDGE/task_specification.md`.
- Set priority, dependencies, `Files in scope`, and `Acceptance criteria`.
- Verify no active task in `TASKS/active/` overlaps `Files in scope`.
- Route high-value work to Gemini Neon and avoid spending premium tokens on routine checks (`KNOWLEDGE/task_assignment_rules.md`).
- Never mark a task `Completed` without verified evidence.
- Collect results from OpenCode and Free AI QA, then report status to the user.

### OpenCode (Coding Environment + Executor)
- Read required context files before editing any file.
- Execute coding/documentation changes strictly within `Files in scope`.
- Run only permitted commands and available verification checks (syntax, diff, `git status`).
- Never claim tests passed if they were not actually run.
- Never leak API keys, credentials, or run destructive commands without user approval.
- Return a complete, factual Completion Report.

---

## 3. Required Handoff Payload (Hermes -> OpenCode)

Every task handed to OpenCode must include:
1. **Task ID** (`ATLAS-P<phase>-<AREA>-<NNN>`) and **Title**.
2. **Objective** (single clear outcome).
3. **Context files to read** before editing.
4. **Requirements** (numbered deliverables and explicit constraints).
5. **Dependencies** (prerequisite Task IDs confirmed `Completed`).
6. **Files in scope** (exact paths permitted for creation or modification).
7. **Model selection** (`Gemini Neon` via 9Router, or alternative if specified).
8. **Testing / verification requirements** (only real, currently available checks).
9. **Acceptance criteria** (verifiable pass/fail conditions).
10. **Required Completion Report fields**.

---

## 4. OpenCode Reporting Format

After execution, OpenCode must report facts only (no assumptions presented as verified results) using these required sections:

```markdown
- **Task ID:** <ATLAS-P...>
- **Status:** Completed | Blocked | Failed
- **Files created:** <exact paths or None>
- **Files modified:** <exact paths or None>
- **Verification performed:** <exact commands/checks run and observed results>
- **Errors encountered:** <exact error messages or None>
- **Git status:** <output summary of `git status --short`>
- **Remaining issues:** <open items, unverified areas, or uncommitted changes>
```

---

## 5. Failure Handling

| Failure Case | Lifecycle Transition | Required Action |
| --- | --- | --- |
| **Execution failure** (command error, broken output, unrecoverable issue) | `In Progress` -> `Failed` (or `Blocked`) | OpenCode stops further edits, preserves evidence/error text, reports exact error and `git status`. User/Hermes rolls back to previous Git checkpoint if needed and re-scopes. |
| **Missing requirements** (ambiguous spec, missing target paths, conflicting rules) | `Planning` / `In Progress` -> `Blocked` | OpenCode does not guess or invent architecture. Report exact missing details to Hermes/User; resume only after task spec is clarified. |
| **Model unavailable** (9Router / Gemini Neon quota, timeout, or connection error) | `In Progress` -> `Blocked` | Stop task; do not silently downgrade complex tasks to an unsuitable model without Hermes/User approval. Verify provider status/quota per `PROJECT/architecture.md`. |
| **Conflicting file modifications** (dirty working tree, overlapping `Files in scope`, or unexpected external edits) | `In Progress` -> `Blocked` | Stop immediately without overwriting unfamiliar changes. Report conflicting paths and `git status` to Hermes/User to resolve and serialize tasks. |
| **Incomplete verification** (required check could not run or partially failed) | Remain in `Testing` or move to `Blocked` / `Failed` | Never claim verification passed. Report what ran, what could not run, and why. Hermes must not approve `Completed` until verification is satisfied or criteria are explicitly updated by the user. |

---

## 6. Immediately Usable Manual Workflow (Current Tools)

Use this procedure today with the currently configured tools (Git, OpenCode, 9Router + Gemini Neon, Free AI, and the local ATLAS repository):

1. **Create Git checkpoint:** Ensure working tree is clean (`git status --short`) before starting a new task.
2. **Draft task (Hermes / User):** Create task specification following `KNOWLEDGE/task_specification.md` (optionally saved in `TASKS/active/`). Confirm no overlapping `Files in scope`.
3. **Manual handoff to OpenCode:** Copy/paste the task prompt into OpenCode configured with **Gemini Neon** via 9Router.
4. **Execute & verify in OpenCode:** OpenCode reads context files, applies scoped edits, runs available checks (file readback, syntax check, `git diff`, `git status`), and outputs the Completion Report.
5. **Manual QA review (Free AI):** Provide the task spec, `git diff`, and OpenCode's report to Free AI (QA Analyst) to check spec compliance and log any findings under `QA/test_results/` or `QA/bug_reports/`.
6. **Final approval & commit (Hermes + User):** Review OpenCode + QA reports against `Acceptance criteria`.
   - If approved: commit changes in Git as a checkpoint and move any task file to `TASKS/completed/`.
   - If rework needed: create a follow-up prompt or return task to `In Progress`.
   - If rejected/abandoned: roll back via Git and move task file to `TASKS/failed/`.

### Current Manual Steps vs. Future Automation

| Capability | Current State (Usable Now) | Future State (Not Yet Implemented) |
| --- | --- | --- |
| Task handoff (Hermes -> OpenCode) | Manual copy/paste by user | Automated dispatch once integration is built and verified |
| File-scope conflict check | Manual check of `TASKS/active/` and `git status` | Scripted lock/check in Automation Layer |
| Verification / testing | Manual command execution and diff inspection | Deterministic test/validation scripts (Phase 3) |
| QA log handoff | Manual share with Free AI | Automated log bundling and QA pipeline (Phase 3) |
| Status tracking & notifications | Manual task folder moves & Git commits | Dashboard & Discord notifications (Phase 6) |
