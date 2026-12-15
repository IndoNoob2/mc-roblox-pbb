# ATLAS Task Lifecycle

Defines valid task states and transitions for Project ATLAS, aligned with the main workflow in `PROJECT/architecture.md` and verification rules in `PROJECT/agent_rules.md`.

## Task States

| State | Meaning | Folder (`TASKS/`) |
| --- | --- | --- |
| **Pending** | Task created and queued, not yet planned or started. | `TASKS/active/` |
| **Planning** | Hermes defines scope, dependencies, files in scope, model selection, and acceptance criteria. | `TASKS/active/` |
| **In Progress** | Assigned executor is actively implementing the task. | `TASKS/active/` |
| **Testing** | Implementation finished; available verification checks are running. *Note: Automated test suite is not yet implemented (Phase 3); manual/available checks apply.* | `TASKS/active/` |
| **QA Review** | QA Analyst (Free AI) reviews outputs/logs against specs, and Hermes reviews results before approval. | `TASKS/active/` |
| **Completed** | All acceptance criteria verified with evidence and approved by Hermes. Terminal state. | `TASKS/completed/` |
| **Failed** | Task could not meet acceptance criteria or hit an unrecoverable error without re-scoping. | `TASKS/failed/` |
| **Blocked** | Task cannot proceed due to unmet dependency, file lock conflict, missing decision, or external issue. | `TASKS/active/` |

## Valid State Transitions

| From | Allowed Next States | Trigger / Condition |
| --- | --- | --- |
| **Pending** | `Planning`, `Blocked` | Hermes picks up task for planning, or missing prerequisite blocks it. |
| **Planning** | `In Progress`, `Blocked`, `Failed` | Plan approved and assigned (`In Progress`); dependency/conflict found (`Blocked`); task invalidated (`Failed`). |
| **In Progress** | `Testing`, `Blocked`, `Failed` | Execution complete (`Testing`); blocker/file conflict hit (`Blocked`); execution error unrecoverable (`Failed`). |
| **Testing** | `QA Review`, `In Progress`, `Blocked`, `Failed` | Verification evidence collected (`QA Review`); check failed and needs rework (`In Progress`); environment blocker (`Blocked`); critical failure (`Failed`). |
| **QA Review** | `Completed`, `In Progress`, `Blocked`, `Failed` | Hermes verifies all acceptance criteria (`Completed`); QA finds defects needing fix (`In Progress`); needs escalation/user decision (`Blocked`); rejected (`Failed`). |
| **Blocked** | `Planning`, `In Progress`, `Failed` | Blocker resolved and re-planned (`Planning`) or resumed (`In Progress`); abandoned (`Failed`). |
| **Failed** | `Pending`, `Planning` | Only when explicitly re-opened/re-scoped by Hermes or the user as a retry. |
| **Completed** | *(None — terminal)* | Create a new Task ID for follow-up work. |

## Lifecycle Rules

1. **No skipped verification:** A task cannot jump directly from `In Progress` to `Completed` without passing through `Testing` and `QA Review`.
2. **Evidence required:** Hermes must not transition a task to `Completed` without real verification output; no agent may claim tests ran if they did not.
3. **Git checkpoints:** Before major `In Progress` changes, create a Git checkpoint so rollback is clean if the task moves to `Failed`.
4. **Honest testing status:** Until Phase 3 introduces automated testing, `Testing` covers syntax checks, file/diff inspection, and any explicitly available manual verification.
