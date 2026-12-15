# Gemini Neon Implementation Handoff

> **Escalation Rule:** Escalate **only** confirmed code defects or technically complex issues that genuinely require implementation. Do **not** escalate warnings-only reports, unconfirmed `Suspected` issues, or raw full logs. Gemini Neon must independently inspect relevant source files before making changes.

1. **TaskID:** ATLAS-P<phase>-<AREA>-<NNN>
2. **Problem:** <Concise statement of the confirmed code defect>
3. **Evidence:** <SourceReportID, BugID, CheckID, and exact failing error message>
4. **RelevantFiles:** <Exact repo-relative file paths and line numbers where available>
5. **RootCauseAnalysis:** <Concise root-cause summary from Free AI analysis, distinguishing facts from hypotheses>
6. **ProposedFix:** <Targeted fix direction>
7. **Constraints:** <`Files in scope`, `PROJECT/coding_standards.md` rules, no Node.js APIs/timers in Bedrock scripts, no unrelated edits>
8. **AcceptanceCriteria:** <Exact offline validation checks and re-verification steps that must pass after fix>
