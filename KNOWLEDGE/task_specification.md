# ATLAS Task Specification

Standard task definition format for Project ATLAS. Aligned with `PROJECT/architecture.md`, `PROJECT/agent_rules.md`, and `TASKS/` (`active/`, `completed/`, `failed/`).

## Required Fields

| Field | Format / Allowed Values | Purpose |
| --- | --- | --- |
| **Task ID** | `ATLAS-P<phase>-<AREA>-<NNN>` (e.g., `ATLAS-P2-TASK-001`) | Unique identifier for tracking, Git references, and completion reports. |
| **Title** | Short imperative summary | Human-readable task name. |
| **Description** | 1–3 sentences | Context and problem statement. |
| **Priority** | `Critical`, `High`, `Medium`, `Low` | Execution order set by Hermes (Director). |
| **Assigned agent** | `Hermes`, `Executor (OpenCode)`, `QA Analyst (Free AI)`, `Automation` | Responsible agent/layer per `PROJECT/architecture.md`. |
| **Model selection** | `Gemini Neon`, `Free AI`, `None (Deterministic)` | Model routed via 9Router, or `None` for script-only work. |
| **Objective** | Single clear outcome | What the task must achieve. |
| **Requirements** | Numbered checklist | Concrete deliverables and constraints. |
| **Dependencies** | List of Task IDs or `None` | Prerequisite tasks that must reach `Completed` first. |
| **Files in scope** | Explicit file/folder paths | Only files permitted for read/write; prevents concurrent edit conflicts. |
| **Testing requirements** | Verification steps to run | Checks required before completion. *Note: Automated testing does not exist yet (planned for Phase 3); specify manual/available checks only.* |
| **Acceptance criteria** | Verifiable pass/fail conditions | Objective criteria Hermes uses to verify completion. |
| **Completion status** | State from `KNOWLEDGE/task_lifecycle.md` | Current lifecycle state (`Pending` through `Completed`/`Failed`/`Blocked`). |

## Standard Task Template

```markdown
# <Task ID>: <Title>

- **Task ID:** ATLAS-P<phase>-<AREA>-<NNN>
- **Title:** <Short title>
- **Description:** <Brief context>
- **Priority:** Critical | High | Medium | Low
- **Assigned agent:** Hermes | Executor (OpenCode) | QA Analyst (Free AI) | Automation
- **Model selection:** Gemini Neon | Free AI | None (Deterministic)
- **Completion status:** Pending

## Objective
<Single clear goal>

## Requirements
1. <Requirement 1>
2. <Requirement 2>

## Dependencies
- None (or list of Task IDs)

## Files in Scope
- `<path/to/file>`

## Testing Requirements
- <Available verification commands or manual checks; do not claim automated tests that are not implemented>

## Acceptance Criteria
- [ ] <Verifiable criterion 1>
- [ ] <Verifiable criterion 2>
```

## Storage & Completion Rules

1. Active tasks live in `TASKS/active/`, finished tasks in `TASKS/completed/`, and failed tasks in `TASKS/failed/`.
2. Every completed or failed task must include the Completion Report required by `PROJECT/agent_rules.md`: Task ID, Status, Modified/Created Files, Tests Run, Test Results, and Remaining Issues.
3. No agent may edit files outside `Files in scope` without updated task approval.
4. No agent may mark a task complete without verified evidence against `Acceptance criteria`.
