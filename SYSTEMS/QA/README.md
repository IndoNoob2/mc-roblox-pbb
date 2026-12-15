# ATLAS Quality Assurance Module (`SYSTEMS/QA`)

Lightweight, deterministic Tier 1 offline QA system for Project ATLAS (Windows PowerShell 5.1). Validates future Minecraft Bedrock Edition packs via configurable `-ProjectPath` without modifying project files or duplicating `SYSTEMS/GIT_MANAGER/`.

- Architecture: `KNOWLEDGE/qa_architecture.md`
- Roadmap: `KNOWLEDGE/qa_implementation_roadmap.md`
- Free AI Analysis Protocol: `KNOWLEDGE/free_ai_qa_analysis_protocol.md`

---

## 1. Directory Structure

```text
SYSTEMS/QA/
├── README.md
├── config/                                # Reserved for future configurable rules (unused in Phase 3)
├── logs/                                # Failure logs preserved when tests fail
├── scripts/
│   ├── Invoke-AtlasValidation.ps1       # ATLAS-P3-002 — Offline Automated Validation
│   ├── Export-AtlasTestLog.ps1          # ATLAS-P3-003 — Compact Test Log Collection
│   ├── New-AtlasBugReport.ps1           # ATLAS-P3-004 — Structured Bug Report System
│   ├── New-AtlasQAHandoff.ps1           # ATLAS-P3-005 — Free AI QA Handoff Package Generator
│   └── Invoke-AtlasQATests.ps1          # ATLAS-P3-006 — Master QA Test Runner
└── tests/
    ├── Test-AtlasValidation.ps1
    ├── Test-AtlasTestLog.ps1
    ├── Test-AtlasBugReport.ps1
    ├── Test-QAFoundationIntegration.ps1
    ├── Test-AtlasQAHandoff.ps1
    ├── Test-FreeAIAnalysisProtocol.ps1
    ├── Test-NeonEscalationHandoff.ps1
    └── Test-QAWorkflowIntegration.ps1
```

Templates in `QA/`:
- `QA/bug_report_template.md`
- `QA/ai_qa_review_template.md`
- `QA/neon_handoff_template.md`
- `QA/qa_review_template.md` (consumed by existing Git Manager QA Gate)

---

## 2. Scripts, Parameters & Exit Codes

### A. `Invoke-AtlasValidation.ps1` (`ATLAS-P3-002`)
- **Parameters:** `-ProjectPath` (required), `-TaskID`, `-OutputPath`, `-Json`.
- **Checks:** `STRUCT-001` (project structure), `JSON-001` (JSON syntax), `MANIFEST-001` (manifest fields/UUIDs/duplicates/dependency versions), `JS-SYNTAX-001` (optional Node.js `node --check`; marks `JsSyntaxCheckSkipped` if unavailable), `BEDROCK-API-001` (disallowed Node.js APIs + undeclared `@minecraft/*` imports), `REF-001` (manifest entry + relative JS imports), `CODING-STD-001` (`setTimeout`/`setInterval` errors, unbounded loop warnings).
- **Exit Codes:** `0` Passed | `1` Failed | `2` Invalid/missing `-ProjectPath` | `3` Incomplete (skipped checks, zero failures) | `4` Internal error.

### B. `Export-AtlasTestLog.ps1` (`ATLAS-P3-003`)
- **Parameters:** `-ValidationJsonPath`, `-ValidationJson` (pipeline), `-TaskID`, `-OutputDirectory` (default `QA/test_results/`), `-ReportPrefix`, `-Json`.
- **Exit Codes:** `0` Exported | `1` Malformed/incomplete JSON | `2` Collision/write error | `3` Input file not found.

### C. `New-AtlasBugReport.ps1` (`ATLAS-P3-004`)
- **Parameters:** `-ValidationReportPath` OR `-Manual` with `-TaskID`, `-Severity` (`Critical`|`Major`|`Minor`|`Informational`), `-Category`, `-Classification` (`Confirmed`|`Suspected`), `-Description`, `-AffectedFiles`, `-ErrorMessage`, `-ReproductionInfo`, `-Evidence`, `-ExpectedBehavior`, `-ActualBehavior`, `-SuggestedNextAction`, `-Status`, `-SourceReportID`, `-OutputDirectory` (default `QA/bug_reports/`), `-Json`.
- **Exit Codes:** `0` Completed | `1` Invalid parameters/severity/JSON | `2` Evidence/classification rule violation | `3` Input file not found | `4` Write error.

### D. `New-AtlasQAHandoff.ps1` (`ATLAS-P3-005`)
- **Parameters:** `-TaskID` (required), `-ValidationReportPath` (required), `-BugReportPath <string[]>`, `-WorkReportPath`, `-OutputPath`, `-OutputDirectory` (default `QA/test_results/`), `-IncludeEvidence`, `-MaxEvidenceChars` (`100`–`16000`, default `2000`), `-Json`.
- **Package Fields (13):** `HandoffID`, `TaskID`, `CreatedAt`, `SourceReportIDs`, `ValidationSummary`, `ConfirmedBugs`, `SuspectedIssues`, `Warnings`, `SkippedChecks`, `RelevantEvidence`, `ProjectLimitations`, `RequestedAnalysis`, `EscalationEligibility`.
- **Exit Codes:** `0` Created | `1` Invalid params/JSON/schema | `2` Output exists/write error | `3` Missing input file | `4` Task ID mismatch.

### E. `Invoke-AtlasQATests.ps1` (`ATLAS-P3-006`)
- **Parameters:** `-TempRoot`, `-KeepTempOnFailure`, `-Json`.
- **Exit Codes:** `0` All suites passed | `1` One or more suites failed | `2` Tests directory missing.

---

## 3. Full Manual QA Workflow & Git Manager Integration

> No external AI API connector exists in Phase 3. Free AI and Gemini Neon handoffs are **manual**.

```powershell
# 1. Offline validation
$val = .\SYSTEMS\QA\scripts\Invoke-AtlasValidation.ps1 -ProjectPath "D:\path\to\pack" -TaskID "ATLAS-P5-001" -Json

# 2. Export compact log to QA/test_results/
$log = ($val -join "`n") | .\SYSTEMS\QA\scripts\Export-AtlasTestLog.ps1 -Json | ConvertFrom-Json

# 3. Generate Confirmed bug reports if validation failed
$bugs = .\SYSTEMS\QA\scripts\New-AtlasBugReport.ps1 -ValidationReportPath $log.OutputPath -Json | ConvertFrom-Json

# 4. Build Free AI QA handoff package
$bugPaths = @($bugs.CreatedReports | ForEach-Object { $_.FilePath })
.\SYSTEMS\QA\scripts\New-AtlasQAHandoff.ps1 -TaskID "ATLAS-P5-001" -ValidationReportPath $log.OutputPath -BugReportPath $bugPaths -IncludeEvidence -Json
```

5. **Free AI manual review:** Copy the generated `QA-HANDOFF-*.json` and `QA/ai_qa_review_template.md` into the Free AI session following `KNOWLEDGE/free_ai_qa_analysis_protocol.md`. Save the advisory review in `QA/test_results/`.
6. **Optional Gemini Neon escalation:** Only if `EscalationEligibility.Eligible` is `true` (confirmed code defect / complex issue), populate the 8 fields in `QA/neon_handoff_template.md` and hand to Gemini Neon.
7. **Re-validation & Git Manager QA Gate:** After fixes, re-run Steps 1–2. Submit a completed `QA/qa_review_template.md` report to the existing `SYSTEMS/GIT_MANAGER/scripts/Test-AtlasQAGate.ps1` and `New-AtlasCommit.ps1 -Approve`. Free AI advisory analysis alone can never approve the QA Gate or authorize a commit.

---

## 4. Running the Master QA Test Runner

```powershell
# Terminal output
powershell -NoProfile -ExecutionPolicy Bypass -File .\SYSTEMS\QA\scripts\Invoke-AtlasQATests.ps1

# JSON output
powershell -NoProfile -ExecutionPolicy Bypass -File .\SYSTEMS\QA\scripts\Invoke-AtlasQATests.ps1 -Json
```

### Example JSON Outputs

`New-AtlasQAHandoff.ps1 -Json`:
```json
{
  "Status": "Created",
  "HandoffID": "QA-HANDOFF-ATLAS-P5-001-20261215-210000-A1B2C3",
  "TaskID": "ATLAS-P5-001",
  "OutputPath": "D:\\ATLAS\\QA\\test_results\\QA-HANDOFF-ATLAS-P5-001-20261215-210000-A1B2C3.json",
  "EscalationEligibility": { "Eligible": true, "Reason": "Confirmed validation failure(s) (1) and/or Confirmed bug report(s) (1) present." },
  "ExitCode": 0
}
```

`Invoke-AtlasQATests.ps1 -Json`:
```json
{
  "SuitesRun": 8,
  "TotalPassed": 49,
  "TotalFailed": 0,
  "OverallStatus": "PASSED",
  "FailureLogPath": null,
  "ExitCode": 0
}
```

---

## 5. Known Limitations

- **No Minecraft Bedrock runtime testing:** Offline Tier 1 checks (including `node --check`) do **not** guarantee Bedrock Script API runtime compatibility.
- **Game project not imported yet:** All tests run against isolated mock packs.
- **No external AI API integration:** Free AI and Gemini Neon handoffs remain manual until Phase 6 automation.
- **Unsupported reference types:** Dynamic `import()`, computed paths, texture/sound atlases, and entity/loot cross-references are not validated offline.
