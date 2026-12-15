# ATLAS Quality Assurance Architecture & Strategy

Lightweight, deterministic QA architecture for Project ATLAS (`ATLAS-P3-001`), designed to validate future **Minecraft Bedrock Edition** development work without unnecessary framework complexity. Aligned with `PROJECT/vision.md`, `PROJECT/architecture.md`, `PROJECT/coding_standards.md`, `PROJECT/agent_rules.md`, `KNOWLEDGE/task_lifecycle.md`, `KNOWLEDGE/work_report_standard.md`, `KNOWLEDGE/qa_review_standard.md`, and `SYSTEMS/GIT_MANAGER/README.md`.

> **Implementation Status:** `ATLAS-P3-001` through `ATLAS-P3-006` are **Implemented & Verified** (8 test suites, 49/49 assertions passing via `SYSTEMS/QA/scripts/Invoke-AtlasQATests.ps1`). The Minecraft Bedrock game project has **not yet been imported** into ATLAS; all validators accept a configurable `-ProjectPath` and remain strictly Tier 1 offline checks.

---

## 1. Component Responsibilities

| Component | Owner / Runtime | Responsibility | Explicit Boundary |
| --- | --- | --- | --- |
| **Automated Validation** *(Implemented: `P3-002`)* | PowerShell 5.1 (+ optional JS syntax engine) | Run deterministic offline checks against a configurable `-ProjectPath` (JSON, manifest, JS syntax, Bedrock static rules, file references, structure). | Cannot guarantee Minecraft Bedrock runtime behavior; never modifies project files. |
| **Test Log Collection** *(Implemented: `P3-003`)* | PowerShell 5.1 | Capture compact, structured validation results, errors, warnings, file/line/column, timestamps, and tool versions into `QA/test_results/`. | Collects actionable evidence only; no verbose raw dumps or database. |
| **Bug Report System** *(Implemented: `P3-004`)* | PowerShell 5.1 + Markdown templates | Generate consistent bug reports in `QA/bug_reports/` distinguishing **Confirmed** bugs from **Suspected** issues. | Never fabricates reproduction steps or marks unverified fixes resolved. |
| **Free AI QA Analyst** *(Implemented: `P3-005`)* | Free AI (manual handoff) | Analyze handoff packages, classify defects, hypothesize root causes, assess missing evidence, and produce advisory `QA/ai_qa_review_template.md` reviews per `KNOWLEDGE/free_ai_qa_analysis_protocol.md`. | Read-only analyst — never auto-edits code, never executes commands, never invents test results, never approves QA Gate alone. |
| **Gemini Neon Handoff** *(Implemented: `P3-005`)* | Manual 8-field escalation (`QA/neon_handoff_template.md`) | Escalate only confirmed defects requiring code changes or complex investigation using a minimal 8-field handoff payload. | Avoids sending unnecessary logs, warnings-only reports, or unconfirmed speculation; Neon must inspect source files before editing. |
| **QA Workflow Test Runner** *(Implemented: `P3-006`)* | `SYSTEMS/QA/scripts/Invoke-AtlasQATests.ps1` | Execute all 8 isolated QA unit and end-to-end workflow test suites (Scenarios A–F) without mutating `D:\ATLAS`. | Uses mock Bedrock packs in temp dirs; does not test Minecraft Bedrock runtime. |
| **Git Manager QA Gate** *(Implemented: `ATLAS-GIT-006`)* | `SYSTEMS/GIT_MANAGER/scripts/Test-AtlasQAGate.ps1` | Enforce QA approval verdict, finding severities, evidence sufficiency, scope compliance, and report SHA-256 integrity before `New-AtlasCommit.ps1`. | Reused directly as-is — **not** rebuilt or duplicated by Phase 3. |

---

## 2. Validation Categories (Strict 3-Tier Separation)

> **Critical Rule:** Ordinary JavaScript syntax validation does **not** guarantee Minecraft Bedrock Script API runtime compatibility. Every check must declare its tier honestly.

### Tier 1 — Offline Deterministic Checks (No Minecraft Required)
1. **JSON validation:** Strict JSON syntax parsing for manifests, entity/item/block definitions, and config files.
2. **Manifest validation:** Verify `manifest.json` required fields (`format_version`, `header.uuid`, `header.version`, `header.min_engine_version`, `modules`, `dependencies`), valid UUID format, and duplicate UUID detection.
3. **JavaScript syntax validation:** Parse `.js` files with an ECMAScript-compatible syntax checker (strictly syntax only; does not prove Bedrock runtime API support).
4. **Bedrock Script API static compatibility checks:** Verify `@minecraft/*` module import names/versions align with `manifest.json` `dependencies`; flag disallowed Node.js APIs (`require('fs')`, `process`, `Buffer`, `child_process`, etc.).
5. **ATLAS coding-standard static checks (`PROJECT/coding_standards.md`):** Flag `setTimeout` / `setInterval` usage (must use `waitTicks` or Bedrock scheduling) and obvious unbounded loops (`while (true)` / `for (;;)` without exit guard).
6. **Missing dependency & reference detection:** Verify relative JS imports and declared local file references exist on disk.
7. **Basic project structure validation:** Verify expected Behavior Pack / Resource Pack layout when present under `-ProjectPath`.

### Tier 2 — Minecraft Bedrock Runtime Checks (Requires Minecraft Bedrock)
- Actual Bedrock Script API runtime execution and engine version behavior.
- Tick scheduling (`waitTicks`), event subscriptions, entity/item/block interactions, and UI form rendering.
- In-game performance, memory, and tick-budget behavior.
- *Status:* Out of scope for offline Phase 3 scripts; must be recorded as `Not Verified Offline` unless actually run in Minecraft Bedrock.

### Tier 3 — Manual Testing (Requires Human Verification)
- Gameplay feel, combat/mechanics balance, and edge-case player interactions.
- Visual polish and stylized 3D quality (`PROJECT/asset_standards.md`).
- UI ergonomics and visual layout review (optionally assisted by Antigravity).

---

## 3. Data Flow & End-to-End QA Workflow

```text
1. Coding Task Completed (OpenCode / Gemini Neon)
       ↓
2. Work Report Generated (QA/work_report_template.md)
       ↓
3. Automated Validation Runs (SYSTEMS/QA/scripts/ -> Tier 1 offline checks on -ProjectPath)
       ↓
4. Test Logs Collected (QA/test_results/<TaskID>_validation.json)
       ↓
5. Bug Report Generated if Failures Exist (QA/bug_reports/<BugID>.md)
       ↓
6. Free AI QA Analyzes Logs & Reports (produces QA/qa_review_template.md review)
       ↓
   [Code fix needed?] ──Yes──► 7. Minimal Handoff to Gemini Neon
       │                              ↓
       No                      8. Fixes Implemented
       │                              ↓
       │                       9. Re-run Automated Validation (back to Step 3)
       ↓
10. Submit Completed QA Review to Existing Git Manager QA Gate
    (SYSTEMS/GIT_MANAGER/scripts/Test-AtlasQAGate.ps1 -> New-AtlasCommit.ps1)
```

---

## 4. File Organization

### Existing (Reused — Do Not Duplicate)
- `QA/work_report_template.md` — executor completion report template.
- `QA/qa_review_template.md` — QA review format consumed by `Test-AtlasQAGate.ps1`.
- `QA/test_results/` — stored validation logs and test execution reports.
- `QA/bug_reports/` — stored structured bug reports.
- `SYSTEMS/GIT_MANAGER/` — implemented Git Status, Checkpoint, Commit, History, Rollback, QA Gate, and Test Runner.

### Implemented (`ATLAS-P3-002` through `ATLAS-P3-006`)
```text
KNOWLEDGE/
└── free_ai_qa_analysis_protocol.md # Implemented (P3-005) — Free AI analyst contract

QA/
├── bug_report_template.md          # Implemented (P3-004)
├── ai_qa_review_template.md        # Implemented (P3-005) — Structured advisory AI review
└── neon_handoff_template.md        # Implemented (P3-005) — 8-field Gemini Neon escalation

SYSTEMS/QA/                         # Implemented (P3-002 through P3-006)
├── README.md
├── config/                         # Reserved for future configurable rules (unused in Phase 3)
├── logs/                           # Preserved failure logs when tests fail
├── scripts/
│   ├── Invoke-AtlasValidation.ps1  # Implemented (P3-002) — Tier 1 offline validator
│   ├── Export-AtlasTestLog.ps1     # Implemented (P3-003) — structured log collector
│   ├── New-AtlasBugReport.ps1      # Implemented (P3-004) — bug report generator
│   ├── New-AtlasQAHandoff.ps1      # Implemented (P3-005) — Free AI handoff package builder
│   └── Invoke-AtlasQATests.ps1     # Implemented (P3-006) — master QA test runner
└── tests/                          # Implemented (P3-002–P3-006) — 8 isolated QA test suites
```

---

## 5. Interfaces Between Components

### A. Validation -> Test Log Collection (`QA/test_results/<TaskID>_validation.json`)
Compact JSON schema containing only actionable data:
- `TaskID`, `Timestamp`, `ProjectPath`, `ValidationStatus` (`Passed` | `Failed` | `Partial`)
- `ToolVersions` (PowerShell version, JS syntax parser version if used)
- `Summary` (`ChecksRun`, `ChecksPassed`, `ChecksFailed`, `ErrorCount`, `WarningCount`)
- `FailedChecks[]` (`CheckName`, `Tier`, `Severity`, `File`, `Line`, `Column`, `Message`)
- `Warnings[]` (`CheckName`, `File`, `Line`, `Column`, `Message`)

### B. Test Log -> Bug Report (`QA/bug_reports/<BugID>.md`)
Standardized bug report fields:
1. **Bug ID** (`ATLAS-BUG-<NNN>`)
2. **Task ID** (`ATLAS-P<phase>-<AREA>-<NNN>`)
3. **Severity** (`Critical` | `Major` | `Minor` | `Informational`)
4. **Category** (`Syntax` | `Manifest` | `BedrockAPI` | `CodingStandard` | `Reference` | `Structure` | `Runtime` | `Logic`)
5. **Confirmation Status** (`Confirmed` — backed by reproducible check/log vs. `Suspected` — hypothesis requiring verification)
6. **Description**
7. **Affected files** (with line/column when available)
8. **Error message** (verbatim)
9. **Reproduction information** (command/input when available, or `Not yet reproduced`)
10. **Evidence** (reference to `QA/test_results/` log or observed output)
11. **Expected behavior**
12. **Actual behavior**
13. **Suggested next action**
14. **Status** (`Open` | `In Fix` | `Pending Verification` | `Resolved` | `Rejected`)

### C. Logs & Bug Reports -> Free AI QA Analyst
Free AI receives the task spec's acceptance criteria, Work Report, compact validation JSON, and any generated bug reports. It outputs a completed QA Review following `QA/qa_review_template.md` (`KNOWLEDGE/qa_review_standard.md`).

### D. Free AI QA -> Gemini Neon Escalation Handoff
Escalated **only** when confirmed code defects or technically complex issues genuinely require implementation (`QA/neon_handoff_template.md`). Lean 8-field payload (no raw log dumps or duplicate context):
1. **TaskID**
2. **Problem** (concise statement of the confirmed code defect)
3. **Evidence** (`SourceReportID`, `BugID`, `CheckID`, verbatim error message)
4. **RelevantFiles** (exact repo-relative paths + line numbers)
5. **RootCauseAnalysis** (concise root-cause summary from Free AI analysis)
6. **ProposedFix** (targeted fix direction)
7. **Constraints** (`Files in scope`, `PROJECT/coding_standards.md`, Bedrock API rules)
8. **AcceptanceCriteria** (exact checks that must pass on re-validation)

---

## 6. QA Report Lifecycle

1. **Generated (`Testing`):** Validation scripts produce `QA/test_results/<TaskID>_validation.json` and, on failure, `QA/bug_reports/<BugID>.md`.
2. **Analyzed (`QA Review`):** Free AI evaluates evidence and writes the `QA/qa_review_template.md` review (`Approved`, `Needs Revision`, or `Rejected`).
3. **Escalated (`In Progress`, if needed):** Confirmed code defects trigger a lean Gemini Neon handoff; fixes require re-running Step 3 validation before re-review.
4. **Gated (`QA Review` -> `Completed`):** `Test-AtlasQAGate.ps1` verifies the final `Approved` report before `New-AtlasCommit.ps1` commits scoped changes.

---

## 7. AI Reviewer Responsibilities (Free AI QA Analyst)

- Explain validation errors clearly in context of Minecraft Bedrock rules.
- Classify bugs by severity (`Critical`, `Major`, `Minor`, `Informational`) and category.
- Formulate root-cause hypotheses clearly labeled as hypotheses/assumptions.
- Suggest concrete investigation steps and fix directions.
- Flag missing evidence or Tier 2/3 runtime gaps so they are never mistaken for verified runtime tests.
- **Strict prohibitions:** Never auto-edit source code, never invent test results, never claim Minecraft ran without runtime evidence, and never mark a bug fixed without re-validation evidence.

---

## 8. Premium Model Escalation (Gemini Neon)

Escalate to Gemini Neon **only** when:
- A `Confirmed` bug requires source code changes beyond trivial config fixes.
- Root-cause investigation spans multiple scripts or Bedrock Script API design.
- Free AI QA identifies an architectural or logic defect in game systems/UI.

Do **not** escalate routine syntax/JSON formatting checks or unconfirmed speculation without evidence.

---

## 9. Git Manager Integration

Phase 3 integrates cleanly with the already-implemented `SYSTEMS/GIT_MANAGER/` without duplicating any Git functionality:
- `SYSTEMS/QA/` produces evidence (`QA/test_results/`, `QA/bug_reports/`) and supports Free AI producing a `QA/qa_review_template.md` report.
- `SYSTEMS/GIT_MANAGER/scripts/Test-AtlasQAGate.ps1` validates that report (Task ID, verdict, severities, evidence, scope, SHA-256 hash).
- `SYSTEMS/GIT_MANAGER/scripts/New-AtlasCommit.ps1` enforces `-QAReportPath` + `-Approve` before creating a scoped commit.
- `SYSTEMS/GIT_MANAGER/scripts/Restore-AtlasCheckpoint.ps1` handles safe rollback if a QA cycle fails catastrophically.

---

## 10. Known Limitations

- **Game project not imported yet:** All Phase 3 validators must work against configurable `-ProjectPath` fixtures until the Minecraft Bedrock project is imported.
- **No Bedrock runtime execution:** Offline validation cannot execute Minecraft Bedrock Script APIs or verify in-game behavior; runtime and manual checks remain required before release.
- **JS syntax validator dependency:** PowerShell 5.1 has no built-in ECMAScript parser; `P3-002` must choose a lightweight syntax validation mechanism (e.g., local `node --check` if Node.js is installed, or fallback reporting `JsSyntaxCheckSkipped` cleanly without pretending syntax passed).
- **Manual AI handoff:** Free AI and Gemini Neon handoffs remain manual copy/paste (consistent with `KNOWLEDGE/hermes_opencode_workflow.md`) until Phase 6 automation is built.
