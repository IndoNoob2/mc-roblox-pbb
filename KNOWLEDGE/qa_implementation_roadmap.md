# ATLAS Phase 3 — QA Implementation Roadmap

Phased implementation plan for Project ATLAS Quality Assurance, based on `KNOWLEDGE/qa_architecture.md`.

> **Current Status:** `ATLAS-P3-001` through `ATLAS-P3-006` are **Implemented & Verified** (8 test suites, 49/49 assertions passing via `SYSTEMS/QA/scripts/Invoke-AtlasQATests.ps1`). Phase 3 QA foundation is complete; the actual Minecraft Bedrock game project has not yet been imported.

---

## ATLAS-P3-002: Automated Validation

- **Objective:** Implement a lightweight, deterministic, read-only PowerShell 5.1 validation script (`SYSTEMS/QA/scripts/Invoke-AtlasValidation.ps1`) supporting a configurable `-ProjectPath` for Tier 1 offline Minecraft Bedrock checks.
- **Deliverables:**
  - `SYSTEMS/QA/README.md` (with `SYSTEMS/QA/config/` reserved for future configurable rules; Phase 3 Tier 1 rules are built into `Invoke-AtlasValidation.ps1`)
  - `SYSTEMS/QA/scripts/Invoke-AtlasValidation.ps1` implementing:
    - JSON syntax validation
    - `manifest.json` structure, UUID, version, and dependency checks
    - JavaScript syntax validation (using installed local JS engine if available, or explicitly reporting `Skipped` — never faking pass)
    - Static Bedrock Script API & ATLAS coding-standard checks (disallowed Node.js APIs, `setTimeout`/`setInterval`, obvious unbounded loops)
    - Missing relative file/import reference checks and basic pack structure checks
- **Dependencies:** `ATLAS-P3-001`, `PROJECT/coding_standards.md`
- **Acceptance Criteria:**
  - [x] Accepts configurable `-ProjectPath` and never modifies target project files.
  - [x] Accurately catches invalid JSON, malformed `manifest.json`, forbidden Node.js APIs, `setTimeout`/`setInterval`, unbounded loop patterns, and broken local file references.
  - [x] Clearly labels every check as Tier 1 (offline) and never claims Minecraft Bedrock runtime compatibility.
  - [x] Outputs structured JSON and meaningful exit codes.
- **Verification Method:** Run against isolated temporary mock Bedrock pack fixtures (valid pack + negative fixtures for each rule) and inspect JSON output and exit codes.

---

## ATLAS-P3-003: Test Log Collection

- **Objective:** Implement compact, standardized validation log collection (`SYSTEMS/QA/scripts/Export-AtlasTestLog.ps1`) saving structured evidence to `QA/test_results/`.
- **Deliverables:**
  - `SYSTEMS/QA/scripts/Export-AtlasTestLog.ps1`
  - Documented log JSON schema in `SYSTEMS/QA/README.md`
- **Dependencies:** `ATLAS-P3-002`, `KNOWLEDGE/work_report_standard.md`
- **Acceptance Criteria:**
  - [x] Captures Task ID, timestamp, tool versions, validation status, passed/failed check counts, error messages, warnings, file paths, and line/column info when available.
  - [x] Omits unnecessary raw output to stay concise and token-efficient for Free AI QA.
  - [x] Writes valid JSON atomically to `QA/test_results/` without overwriting unrelated reports.
- **Verification Method:** Pipe `Invoke-AtlasValidation.ps1` outputs from passing and failing mock fixtures into `Export-AtlasTestLog.ps1`, parse saved JSON with `ConvertFrom-Json`, and verify all required fields.

---

## ATLAS-P3-004: Bug Report System

- **Objective:** Create a standardized bug report template and generator that converts validation failures into structured bug reports under `QA/bug_reports/`.
- **Deliverables:**
  - `QA/bug_report_template.md` (reusable Markdown template with all required fields)
  - `SYSTEMS/QA/scripts/New-AtlasBugReport.ps1` (generates `ATLAS-BUG-<NNN>` reports from collected validation logs or manual parameters)
- **Dependencies:** `ATLAS-P3-003`, `KNOWLEDGE/qa_review_standard.md`
- **Acceptance Criteria:**
  - [x] Includes Bug ID, Task ID, Severity, Category, Confirmation Status (`Confirmed` vs `Suspected`), Description, Affected files, Error message, Reproduction info, Evidence, Expected behavior, Actual behavior, Suggested next action, and Status.
  - [x] Automatically marks deterministic validation errors as `Confirmed` and preserves `Suspected` distinction for unverified hypotheses.
  - [x] Prevents duplicate Bug IDs and never overwrites existing bug reports.
- **Verification Method:** Generate bug reports in an isolated temp directory from failing validation logs and manual suspected-issue inputs; verify Markdown structure, fields, and duplicate-ID protection.

---

## ATLAS-P3-005: Free AI QA Integration

- **Objective:** Establish the structured Free AI QA analysis workflow and lean Gemini Neon escalation handoff templates/helpers compatible with `SYSTEMS/GIT_MANAGER/scripts/Test-AtlasQAGate.ps1`.
- **Deliverables:**
  - `SYSTEMS/QA/scripts/New-AtlasQAHandoff.ps1` (builds compact 13-field Free AI analysis package from validation logs, bug reports, and optional work report)
  - `KNOWLEDGE/free_ai_qa_analysis_protocol.md` (read-only Free AI analyst contract and manual handoff procedure)
  - `QA/ai_qa_review_template.md` (structured advisory Free AI review template)
  - `QA/neon_handoff_template.md` (8-field lean Gemini Neon escalation template)
  - Updated Free AI QA instructions in `SYSTEMS/QA/README.md`
- **Dependencies:** `ATLAS-P3-003`, `ATLAS-P3-004`, `KNOWLEDGE/qa_review_standard.md`, `KNOWLEDGE/task_assignment_rules.md`
- **Acceptance Criteria:**
  - [x] Free AI QA input packet stays concise and includes acceptance criteria, validation summary, and bug reports only.
  - [x] Resulting Free AI QA review conforms to `QA/qa_review_template.md` and passes `Test-AtlasQAGate.ps1` parsing.
  - [x] Gemini Neon handoff includes all 8 required fields and excludes unnecessary raw logs.
  - [x] Enforces analyst-only role boundaries (no auto-execution or unverified fix claims).
- **Verification Method:** Generate sample Free AI and Neon handoff packets from mock fixtures and verify compatibility with `Test-AtlasQAGate.ps1`.

---

## ATLAS-P3-006: QA Workflow Testing

- **Objective:** Verify the full Phase 3 QA workflow end-to-end (Validation -> Log Collection -> Bug Report -> QA Review -> Re-validation -> Existing Git Manager QA Gate) using isolated temporary repositories and mock Bedrock packs.
- **Deliverables:**
  - Isolated test suite under `SYSTEMS/QA/tests/`
  - Test runner script (`SYSTEMS/QA/scripts/Invoke-AtlasQATests.ps1`)
  - Recorded test execution report in `QA/test_results/`
- **Dependencies:** `ATLAS-P3-002`, `ATLAS-P3-003`, `ATLAS-P3-004`, `ATLAS-P3-005`, `SYSTEMS/GIT_MANAGER/scripts/Test-AtlasQAGate.ps1`
- **Acceptance Criteria:**
  - [x] End-to-end failing fixture produces validation error -> log -> Confirmed bug report -> QA Gate block.
  - [x] End-to-end fixed fixture passes re-validation -> updated log -> Approved QA report -> passes existing `Test-AtlasQAGate.ps1`.
  - [x] Zero temporary test files or commits pollute `D:\ATLAS`.
  - [x] Runner returns exit code `0` on full pass and non-zero on any failure.
- **Verification Method:** Execute `Invoke-AtlasQATests.ps1` in both terminal and `-Json` modes on Windows PowerShell 5.1 and record actual pass/fail counts in `QA/test_results/`.
