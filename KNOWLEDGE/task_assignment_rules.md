# ATLAS Task Assignment Rules

Rules for routing work across models, scripts, and agents in Project ATLAS. Aligned with `PROJECT/vision.md`, `PROJECT/architecture.md`, and `PROJECT/agent_rules.md`.

## 1. When to Assign to Gemini Neon (Premium Executor)

Assign to **Gemini Neon** (via OpenCode + 9Router) only for high-value work:
- Implementing core game systems, scripts, or complex features.
- Building or fixing UI components.
- Deep root-cause analysis and fixing complex bugs escalated from QA/Hermes.
- Multi-file refactoring or architecture-sensitive implementation.

**Do not use Gemini Neon for:**
- Routine file existence checks, formatting validation, or repetitive boilerplate checks.
- Work that a deterministic script can perform reliably.
- Simple log reading when Free AI QA is sufficient.

## 2. When to Use Deterministic Scripts (Automation Layer)

Use deterministic scripts instead of AI tokens whenever logic is rule-based and repeatable:
- Directory and file structure verification.
- JSON, config, and manifest format validation.
- Asset size, resolution, and naming checks.
- Syntax/lint checks and deterministic test execution.
- Log collection and report bundling.

*Status note: The Automation Layer and automated test scripts are planned for Phase 3 and are not yet implemented. Until built, do not claim automated checks exist; run only available manual commands.*

## 3. When Free AI (QA Analyst) Should Analyze Results

Assign to **Free AI (QA Analyst)** for evaluation and reporting:
- Analyzing logs and verification outputs after `Testing`.
- Comparing implementation diffs and outputs against `Acceptance criteria` and `PROJECT/` standards.
- Identifying potential bugs and drafting QA reports.
- Recommending fixes while clearly separating **facts**, **assumptions**, and **recommendations**.

**QA Analyst constraints (`PROJECT/agent_rules.md`):**
- Never claim the game was run if only logs or code were read.
- Never modify main source code without explicit permission.

## 4. Escalation Rules

Follow the escalation chain defined in `PROJECT/agent_rules.md`:

| Issue Level | Route To |
| --- | --- |
| Simple / repeatable validation issue | Automation (deterministic script, once available) |
| Log analysis / spec mismatch review | QA Analyst (Free AI) |
| Complex bug / deep code fix | Gemini Neon (Premium Executor) |
| Architecture or workflow change | Director (Hermes) & Architect |
| Destructive action, permission boundary, or major trade-off | User (final decision maker) |

## 5. Preventing Concurrent File Edits

Per `PROJECT/architecture.md` and `PROJECT/agent_rules.md`, two agents must never edit the same file at the same time:

1. **Explicit scope lock:** Every task must list exact paths in `Files in scope` (`KNOWLEDGE/task_specification.md`).
2. **Pre-assignment conflict check:** Before moving a task to `In Progress`, Hermes checks all active tasks in `TASKS/active/` for overlapping `Files in scope`.
3. **Serialize overlapping work:** If two tasks share any file, set the dependent task to `Blocked` until the first reaches `Completed` or `Failed`.
4. **Strict executor boundary:** Executors must not modify files outside their assigned `Files in scope`.
5. **Git checkpoints:** Create a Git commit/checkpoint before major edits and after task completion so every change is isolated and reversible.
