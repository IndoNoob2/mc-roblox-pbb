# ATLAS Work Report Standard

Standard completion report format for all executors in Project ATLAS. Aligned with `PROJECT/agent_rules.md`, `KNOWLEDGE/task_specification.md`, `KNOWLEDGE/task_lifecycle.md`, and `KNOWLEDGE/hermes_opencode_workflow.md`.

Use `QA/work_report_template.md` to generate reports.

## Required Fields

| Field | Requirement |
| --- | --- |
| **Task ID** | Exact ID from task spec (`ATLAS-P<phase>-<AREA>-<NNN>`). |
| **Task title** | Exact title from task spec. |
| **Execution status** | `Completed`, `Blocked`, or `Failed` (aligned with `KNOWLEDGE/task_lifecycle.md`). |
| **Objective** | One-sentence restatement of the task goal. |
| **Summary of work** | Concise bullet summary of what was implemented. |
| **Files created** | Exact relative paths created, or `None`. |
| **Files modified** | Exact relative paths modified, or `None`. |
| **Files deleted** | Exact relative paths deleted, or `None`. |
| **Verification performed** | Exact checks performed, explicitly labeled as **Manual Inspection** or **Command/Test Execution**. |
| **Test results** | Actual observed pass/fail output of executed checks, or `Not run (automated testing not implemented)`. |
| **Errors and warnings** | Verbatim error/warning messages encountered, or `None`. |
| **Git status** | Observed `git status --short` summary (branch/untracked/modified state). |
| **Known limitations** | Scope boundaries, missing integrations, or unverified runtime behavior. |
| **Remaining issues** | Open defects, blockers, or uncommitted changes. |
| **Recommended next action** | Single concrete next step for Hermes or the user. |

## Reporting Rules

1. **Separate evidence types:** Always distinguish **actual test/command output** from **manual inspection** (reading files/diffs). Never present manual inspection as automated test coverage.
2. **No fabricated tests:** Automated testing is not yet implemented (planned for Phase 3). If no test suite exists, state `Not run — no automated test suite configured` honestly.
3. **Facts only:** Report only observed results. Do not claim a task passed or game ran without evidence.
4. **Scope accountability:** Every file in `Files created`, `Files modified`, and `Files deleted` must match `Files in scope` from the task spec and `git status`.
5. **Security:** Never include API keys, tokens, or credentials (`PROJECT/agent_rules.md`).
6. **Token efficiency:** Use terse bullets and tables; omit narrative filler and raw logs unless needed to prove a failure.
7. **Storage:** Save archived reports under `QA/test_results/` when retained for audit.
