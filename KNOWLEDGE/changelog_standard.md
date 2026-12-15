# ATLAS Changelog Standard

Standard for documenting changes in Project ATLAS (`CHANGELOG/CHANGELOG.md`). Aligned with `PROJECT/vision.md`, `PROJECT/architecture.md`, `PROJECT/agent_rules.md`, `KNOWLEDGE/work_report_standard.md`, and `KNOWLEDGE/qa_review_standard.md`.

Use `CHANGELOG/entry_template.md` when drafting entries.

## 1. What Changes Must Be Documented

Document every meaningful change that affects project state, behavior, workflow, or standards:
- New documentation, standards, workflows, templates, scripts, systems, or assets.
- Behavior or rule changes to existing systems, standards, or roadmap phase statuses.
- Bug fixes and defect resolutions.
- Removals or deprecations of files, rules, or features.
- Security, permission, or credential-handling updates.

Trivial typos or temporary scratch edits that do not change meaning or behavior do not require a separate changelog entry.

## 2. Change Categories

Every entry must use one of these five categories:

| Category | Use For |
| --- | --- |
| **Added** | New files, features, standards, templates, scripts, or assets. |
| **Changed** | Updates to existing functionality, workflows, standards, or phase status. |
| **Fixed** | Bug fixes, broken behavior corrections, or spec compliance fixes. |
| **Removed** | Deleted files, deprecated rules, or removed features. |
| **Security** | Permission boundaries, secret/credential protection, or safety fixes. |

## 3. Required Entry Format

Each changelog entry must include:
- **Date:** `YYYY-MM-DD` (verified commit/completion date, or `Unreleased` if not yet committed).
- **Task ID:** `ATLAS-P<phase>-<AREA>-<NNN>` (or `N/A` only for pre-task bootstrap commits).
- **Category:** `Added`, `Changed`, `Fixed`, `Removed`, or `Security`.
- **Summary:** Concise one-line description of the change.
- **Affected files:** Exact relative paths.
- **Verification status:** `Manual Inspection`, `Command/Test Verified`, or `Pending QA`. *(Note: Automated testing does not exist yet — planned for Phase 3.)*
- **Related Git commit:** Short commit hash (e.g., `7b786fb`), or `Pending commit` while under `[Unreleased]`.

## 4. Relationship to Git Commits

1. Every committed milestone or completed task in `CHANGELOG/CHANGELOG.md` must reference its real Git commit hash (`git log`).
2. Never invent, guess, or pre-assign a Git commit hash.
3. Work in progress or uncommitted changes belong only under `## [Unreleased]` with `Related Git commit: Pending commit`.
4. After Git commit and final Hermes approval, move the entry from `[Unreleased]` into a dated section with the verified commit hash.

## 5. Rules Against Unverified Claims

1. Never document an unverified, incomplete, or `Blocked`/`Failed` task as `Completed`.
2. Never claim automated tests passed when only manual inspection was performed (`KNOWLEDGE/work_report_standard.md`).
3. Never record historical changes that cannot be verified in Git history or repository files.
4. Keep entries concise, factual, and token-efficient.
