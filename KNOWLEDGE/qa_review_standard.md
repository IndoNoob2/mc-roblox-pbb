# ATLAS QA Review Standard

Defines how the **Free AI (QA Analyst)** evaluates Work Reports before Hermes grants final approval. Aligned with `PROJECT/architecture.md`, `PROJECT/agent_rules.md`, `KNOWLEDGE/task_lifecycle.md`, and `KNOWLEDGE/work_report_standard.md`.

Use `QA/qa_review_template.md` for all QA reviews.

## 1. Review Procedure

For every task entering `QA Review`, the QA Analyst must:
1. **Check requirements vs. results:** Compare each item in the task's `Requirements`, `Files in scope`, and `Acceptance criteria` against the Work Report and `git diff`.
2. **Identify missing evidence:** Flag any claimed completion, check, or fix that lacks verifiable output or file proof.
3. **Identify incomplete work:** Flag unmet requirements, partial implementations, placeholder content, or edits outside `Files in scope`.
4. **Distinguish verified results from unverified claims:**
   - **Verified:** Backed by actual command output, diff, or direct file inspection.
   - **Manual inspection only:** Checked by reading files/diffs without runtime execution.
   - **Unverified claim:** Asserted in report without supporting evidence.
5. **Separate facts, assumptions, and recommendations** (`PROJECT/agent_rules.md`).
6. **Classify every finding** by severity and issue a single **QA Verdict**.

## 2. Finding Severity Levels

| Severity | Definition | Effect on Verdict |
| --- | --- | --- |
| **Critical** | Broken functionality, out-of-scope destructive/unauthorized edit, security/credential leak, or fabricated test claim. | Blocks approval (`Rejected` or `Needs Revision`). |
| **Major** | Unmet requirement, failed acceptance criterion, missing required verification evidence, or clear spec violation. | Blocks approval (`Needs Revision` or `Rejected`). |
| **Minor** | Small formatting, clarity, or non-blocking consistency gap that does not break acceptance criteria. | Does not block `Approved` unless user/Hermes requests fix. |
| **Informational** | Observation, known limitation (e.g., Phase 3 automated testing not yet built), or future improvement note. | Does not block `Approved`. |

## 3. QA Verdicts

| Verdict | Criteria | Next Lifecycle Transition |
| --- | --- | --- |
| **Approved** | Zero `Critical` or `Major` findings; all acceptance criteria verified with honest evidence. | Hermes may transition task to `Completed`. |
| **Needs Revision** | One or more fixable `Major` (or minor-blocking) findings, or missing verification evidence. | Return task to `In Progress` for targeted fix. |
| **Rejected** | `Critical` failure, major scope violation, fabricated results, or task cannot meet objective as designed. | Move task to `Failed` (or escalate to Hermes/User). |

## 4. QA Analyst Constraints

- Never claim the game or code was executed if only reports, logs, or diffs were reviewed.
- Never modify main project code without explicit permission (`PROJECT/agent_rules.md`).
- Do not demand automated test runs that are not yet implemented; verify against the task's actual `Testing requirements`.
- Keep reviews concise, structured, and token-efficient. Save defect reports in `QA/bug_reports/` and review records in `QA/test_results/` when archived.
