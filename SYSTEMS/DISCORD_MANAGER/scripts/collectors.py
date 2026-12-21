"""
Collectors for real-time system state.
Reads actual data from filesystem, Git, Hermes, and OpenCode.
"""

import json
import os
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional


def _utc_now_iso() -> str:
    """Return timezone-aware UTC ISO-8601 timestamp."""
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def get_atlas_root() -> str:
    """Get ATLAS root directory."""
    default_root = os.path.dirname(
        os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    )
    return os.environ.get("ATLAS_ROOT") or default_root or "D:\\ATLAS"


def get_hermes_home() -> str:
    """Get Hermes home directory."""
    env_home = os.environ.get("HERMES_HOME")
    if env_home:
        return env_home
    local_app = os.environ.get("LOCALAPPDATA")
    if local_app:
        candidate = os.path.join(local_app, "hermes")
        if os.path.isdir(candidate):
            return candidate
    return os.path.join(os.path.expanduser("~"), ".hermes")


def get_opencode_config_path() -> str:
    """Get OpenCode config path."""
    return os.environ.get(
        "OPENCODE_CONFIG",
        os.path.join(os.path.expanduser("~"), ".config", "opencode", "opencode.json"),
    )


def collect_project_overview(atlas_root: str) -> Dict[str, Any]:
    """Collect real project overview from directory structure."""
    atlas_root = atlas_root or get_atlas_root()
    
    # Count task directories
    tasks_dir = os.path.join(atlas_root, "TASKS")
    active_count = 0
    completed_count = 0
    failed_count = 0
    
    if os.path.isdir(tasks_dir):
        for status_dir in ["active", "completed", "failed"]:
            status_path = os.path.join(tasks_dir, status_dir)
            if os.path.isdir(status_path):
                count = len([f for f in os.listdir(status_path) if os.path.isfile(os.path.join(status_path, f))])
                if status_dir == "active":
                    active_count = count
                elif status_dir == "completed":
                    completed_count = count
                elif status_dir == "failed":
                    failed_count = count
    
    # Get latest git commit
    latest_commit = None
    try:
        result = subprocess.run(
            ["git", "-C", atlas_root, "log", "-1", "--oneline"],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0 and result.stdout.strip():
            latest_commit = result.stdout.strip()
    except Exception:
        pass
    
    # Check Hermes gateway status
    gateway_status = "unknown"
    gateway_pid = None
    hermes_home = get_hermes_home()
    gateway_state_path = os.path.join(hermes_home, "gateway_state.json")
    
    if os.path.isfile(gateway_state_path):
        try:
            with open(gateway_state_path, 'r', encoding='utf-8') as f:
                state = json.load(f)
                gateway_status = state.get("gateway_state") or state.get("state") or "unknown"
                gateway_pid = state.get("pid")
        except Exception:
            pass
    
    # Get system inventory (key directories)
    system_dirs = []
    systems_path = os.path.join(atlas_root, "SYSTEMS")
    if os.path.isdir(systems_path):
        for item in os.listdir(systems_path):
            item_path = os.path.join(systems_path, item)
            if os.path.isdir(item_path):
                system_dirs.append(item)
    
    return {
        "atlas_root": atlas_root,
        "active_tasks": active_count,
        "completed_tasks": completed_count,
        "failed_tasks": failed_count,
        "total_tasks": active_count + completed_count + failed_count,
        "latest_git_commit": latest_commit,
        "hermes_gateway_status": gateway_status,
        "hermes_gateway_pid": gateway_pid,
        "system_inventory": system_dirs,
        "collected_at": _utc_now_iso(),
    }


def collect_task_board(atlas_root: str, state_dir: str) -> Dict[str, Any]:
    """Collect task board state from filesystem."""
    atlas_root = atlas_root or get_atlas_root()
    state_dir = state_dir or os.path.join(atlas_root, "SYSTEMS", "DISCORD_MANAGER", "state")
    
    # Read task registry
    registry_path = os.path.join(state_dir, "task_registry.json")
    registry = {}
    if os.path.isfile(registry_path):
        try:
            with open(registry_path, 'r', encoding='utf-8') as f:
                registry = json.load(f)
        except Exception:
            pass
    
    # Count tasks by status from filesystem
    tasks_dir = os.path.join(atlas_root, "TASKS")
    tasks_by_status = {
        "active": [],
        "completed": [],
        "failed": [],
    }
    
    for status in ["active", "completed", "failed"]:
        status_path = os.path.join(tasks_dir, status)
        if os.path.isdir(status_path):
            for item in os.listdir(status_path):
                if item.endswith(".json") or item.endswith(".md"):
                    tasks_by_status[status].append(item)
    
    # Collect recent task files
    recent_tasks = []
    task_dir = os.path.join(state_dir, "tasks")
    if os.path.isdir(task_dir):
        for item in sorted(os.listdir(task_dir))[-5:]:
            if item.endswith(".md"):
                item_path = os.path.join(task_dir, item)
                try:
                    with open(item_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        recent_tasks.append({
                            "filename": item,
                            "preview": content[:200] if len(content) > 200 else content,
                        })
                except Exception:
                    pass
    
    return {
        "registry": registry,
        "tasks_by_status": tasks_by_status,
        "recent_tasks": recent_tasks,
        "collected_at": _utc_now_iso(),
    }


def collect_agent_status(hermes_home: str, opencode_config_path: str) -> Dict[str, Any]:
    """Collect agent status from Hermes gateway and OpenCode."""
    hermes_home = hermes_home or get_hermes_home()
    opencode_config_path = opencode_config_path or get_opencode_config_path()
    
    # Hermes gateway state
    gateway_state = {}
    gateway_state_path = os.path.join(hermes_home, "gateway_state.json")
    if os.path.isfile(gateway_state_path):
        try:
            with open(gateway_state_path, 'r', encoding='utf-8') as f:
                gateway_state = json.load(f)
        except Exception:
            pass
    
    # Check OpenCode CLI availability (resolve .cmd/.exe on Windows via shutil.which)
    opencode_version = None
    opencode_reachable = False
    try:
        import shutil
        opencode_bin = shutil.which("opencode")
        if opencode_bin:
            result = subprocess.run(
                [opencode_bin, "--version"],
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0:
                opencode_version = result.stdout.strip()
                opencode_reachable = True
    except Exception:
        pass
    
    # Check 9Router health (ATLAS-WORKER, ATLAS-REVIEW models)
    router_models = []
    try:
        import urllib.request
        req = urllib.request.Request(
            "http://localhost:20128/v1/models",
            headers={"User-Agent": "ATLAS-DiscordManager/1.0"}
        )
        with urllib.request.urlopen(req, timeout=2) as response:
            data = json.loads(response.read().decode('utf-8'))
            models = data.get("data", [])
            # Filter for our models
            target_models = {"ATLAS-WORKER", "ATLAS-REVIEW"}
            for model in models:
                model_id = model.get("id", "")
                if model_id in target_models:
                    router_models.append({
                        "id": model_id,
                        "reachable": True,
                    })
    except Exception:
        pass
    
    return {
        "hermes_gateway": gateway_state,
        "opencode": {
            "cli_available": opencode_reachable,
            "version": opencode_version,
        },
        "models": router_models,
        "collected_at": _utc_now_iso(),
    }


def collect_qa_dashboard(atlas_root: str) -> Dict[str, Any]:
    """Collect QA dashboard state from real files."""
    atlas_root = atlas_root or get_atlas_root()
    
    qa_dir = os.path.join(atlas_root, "QA")
    
    # Count test results
    test_results = {
        "passed": 0,
        "failed": 0,
        "skipped": 0,
    }
    test_results_dir = os.path.join(qa_dir, "test_results")
    if os.path.isdir(test_results_dir):
        for item in os.listdir(test_results_dir):
            if item.endswith(".json"):
                try:
                    with open(os.path.join(test_results_dir, item), 'r', encoding='utf-8') as f:
                        result = json.load(f)
                        status = result.get("status", "unknown")
                        if status in test_results:
                            test_results[status] += 1
                        else:
                            test_results["failed"] += 1
                except Exception:
                    pass
    
    # Count bug reports
    bug_reports_count = 0
    bug_reports_dir = os.path.join(qa_dir, "bug_reports")
    if os.path.isdir(bug_reports_dir):
        bug_reports_count = len([f for f in os.listdir(bug_reports_dir) if f.endswith(".json")])
    
    # Check QA review phase
    review_phase = "not_started"
    review_path = os.path.join(qa_dir, "qa_review_phase3.md")
    if os.path.isfile(review_path):
        try:
            with open(review_path, 'r', encoding='utf-8') as f:
                content = f.read()
                if " phase 3 " in content.lower():
                    review_phase = "phase3"
                elif " phase 2 " in content.lower():
                    review_phase = "phase2"
                elif " phase 1 " in content.lower():
                    review_phase = "phase1"
                else:
                    review_phase = "in_progress"
        except Exception:
            pass
    
    # Check SYSTEMS\QA status
    systems_qa_status = {}
    systems_qa_path = os.path.join(atlas_root, "SYSTEMS", "QA")
    if os.path.isdir(systems_qa_path):
        status_path = os.path.join(systems_qa_path, "status.json")
        if os.path.isfile(status_path):
            try:
                with open(status_path, 'r', encoding='utf-8') as f:
                    systems_qa_status = json.load(f)
            except Exception:
                pass
    
    return {
        "test_results": test_results,
        "bug_reports": bug_reports_count,
        "review_phase": review_phase,
        "systems_qa_status": systems_qa_status,
        "collected_at": _utc_now_iso(),
    }


def _as_str_list(value: Any) -> List[str]:
    """Normalize PowerShell JSON array/string/None into a list of non-empty strings."""
    if isinstance(value, list):
        return [str(item) for item in value if item is not None and str(item).strip()]
    if isinstance(value, str) and value.strip():
        return [value.strip()]
    return []


def _normalize_git_status_from_ps1(raw: Dict[str, Any], atlas_root: str) -> Dict[str, Any]:
    """Normalize Get-AtlasGitStatus.ps1 JSON output into canonical git status schema."""
    staged = _as_str_list(raw.get("StagedFiles"))
    modified = _as_str_list(raw.get("ModifiedFiles"))
    untracked = _as_str_list(raw.get("UntrackedFiles"))
    deleted = _as_str_list(raw.get("DeletedFiles"))
    conflicted = _as_str_list(raw.get("ConflictedFiles"))
    added = _as_str_list(raw.get("AddedFiles"))

    raw_total = raw.get("UncommittedChangeCount")
    total = (
        raw_total
        if isinstance(raw_total, int) and not isinstance(raw_total, bool)
        else len(set(staged + modified + untracked + deleted + conflicted + added))
    )

    working_status = str(raw.get("WorkingTreeStatus") or "").strip().lower()
    if not working_status:
        working_status = "conflict" if conflicted else ("dirty" if total > 0 else "clean")

    repo_root = raw.get("RepositoryRoot") or atlas_root
    return {
        "repo": os.path.basename(os.path.normpath(str(repo_root))),
        "branch": raw.get("Branch") or "N/A",
        "status": working_status,
        "staged": staged,
        "modified": modified,
        "added": added,
        "deleted": deleted,
        "untracked": untracked,
        "conflicted": conflicted,
        "counts": {
            "staged": len(staged),
            "modified": len(modified),
            "added": len(added),
            "deleted": len(deleted),
            "untracked": len(untracked),
            "conflicted": len(conflicted),
            "total": total,
        },
        "total": total,
    }


def collect_git_dashboard(atlas_root: str) -> Dict[str, Any]:
    """Collect Git dashboard state using PowerShell scripts with git CLI fallback."""
    atlas_root = atlas_root or get_atlas_root()
    
    git_manager_dir = os.path.join(atlas_root, "SYSTEMS", "GIT_MANAGER", "scripts")
    
    # Get Git status via PowerShell (exit 0=clean, 1=dirty, 2=conflicts all return valid JSON)
    git_status: Dict[str, Any] = {}
    ps1_status = os.path.join(git_manager_dir, "Get-AtlasGitStatus.ps1")
    if os.path.isfile(ps1_status):
        try:
            result = subprocess.run(
                [
                    "powershell",
                    "-NoProfile",
                    "-ExecutionPolicy", "Bypass",
                    "-File", ps1_status,
                    "-Path", atlas_root,
                    "-Json"
                ],
                capture_output=True,
                text=True,
                timeout=10
            )
            if result.returncode in (0, 1, 2) and result.stdout.strip():
                raw_status = json.loads(result.stdout.strip())
                if isinstance(raw_status, dict) and raw_status.get("IsGitRepository"):
                    git_status = _normalize_git_status_from_ps1(raw_status, atlas_root)
        except Exception:
            pass
    
    # Get Git history via PowerShell
    git_history = []
    ps1_history = os.path.join(git_manager_dir, "Get-AtlasGitHistory.ps1")
    if os.path.isfile(ps1_history):
        try:
            result = subprocess.run(
                [
                    "powershell",
                    "-NoProfile",
                    "-ExecutionPolicy", "Bypass",
                    "-File", ps1_history,
                    "-Path", atlas_root,
                    "-Limit", "5",
                    "-Json"
                ],
                capture_output=True,
                text=True,
                timeout=10
            )
            if result.returncode == 0 and result.stdout.strip():
                raw_history = json.loads(result.stdout.strip())
                if isinstance(raw_history, dict) and isinstance(raw_history.get("Commits"), list):
                    git_history = [
                        {
                            "hash": c.get("CommitHash") or c.get("ShortHash") or "",
                            "message": c.get("Message") or "",
                            "author": c.get("Author") or "",
                            "date": c.get("Date") or "",
                        }
                        for c in raw_history["Commits"]
                    ]
                elif isinstance(raw_history, list):
                    git_history = raw_history
        except Exception:
            pass
    
    # Fallback to git CLI if PowerShell Git Manager scripts returned empty
    if not git_status:
        try:
            branch_res = subprocess.run(
                ["git", "-C", atlas_root, "rev-parse", "--abbrev-ref", "HEAD"],
                capture_output=True, text=True, timeout=5,
            )
            porcelain_res = subprocess.run(
                ["git", "-C", atlas_root, "status", "--porcelain"],
                capture_output=True, text=True, timeout=5,
            )
            if branch_res.returncode == 0:
                lines = [l for l in porcelain_res.stdout.splitlines() if l.strip()]
                staged: List[str] = []
                modified: List[str] = []
                added: List[str] = []
                deleted: List[str] = []
                untracked: List[str] = []
                conflicted: List[str] = []
                for line in lines:
                    if len(line) < 4:
                        continue
                    x, y = line[0], line[1]
                    path = line[3:].strip()
                    if x == "?" and y == "?":
                        untracked.append(path)
                        continue
                    if "U" in (x, y) or (x == "A" and y == "A") or (x == "D" and y == "D"):
                        conflicted.append(path)
                        continue
                    if x == "A":
                        added.append(path)
                        staged.append(path)
                    elif x not in (" ", "?"):
                        staged.append(path)
                    if x == "D" or y == "D":
                        deleted.append(path)
                    elif y == "M":
                        modified.append(path)
                total = len(lines)
                git_status = {
                    "repo": os.path.basename(os.path.normpath(atlas_root)),
                    "branch": branch_res.stdout.strip(),
                    "status": "conflict" if conflicted else ("clean" if total == 0 else "dirty"),
                    "staged": staged,
                    "modified": modified,
                    "added": added,
                    "deleted": deleted,
                    "untracked": untracked,
                    "conflicted": conflicted,
                    "counts": {
                        "staged": len(staged),
                        "modified": len(modified),
                        "added": len(added),
                        "deleted": len(deleted),
                        "untracked": len(untracked),
                        "conflicted": len(conflicted),
                        "total": total,
                    },
                    "total": total,
                }
        except Exception:
            pass
    
    if not git_history:
        try:
            log_res = subprocess.run(
                ["git", "-C", atlas_root, "log", "-5", "--pretty=format:%H|%s"],
                capture_output=True, text=True, timeout=5,
            )
            if log_res.returncode == 0 and log_res.stdout.strip():
                for line in log_res.stdout.splitlines():
                    if "|" in line:
                        h, msg = line.split("|", 1)
                        git_history.append({"hash": h, "message": msg})
        except Exception:
            pass
    
    return {
        "status": git_status,
        "history": git_history,
        "collected_at": _utc_now_iso(),
    }


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Collect system state")
    parser.add_argument("collector", choices=["project", "task", "agent", "qa", "git"])
    parser.add_argument("--root", default=None)
    parser.add_argument("--state-dir", default=None)
    parser.add_argument("--hermes-home", default=None)
    parser.add_argument("--opencode-config", default=None)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    
    if args.collector == "project":
        result = collect_project_overview(args.root)
    elif args.collector == "task":
        result = collect_task_board(args.root, args.state_dir)
    elif args.collector == "agent":
        result = collect_agent_status(args.hermes_home, args.opencode_config)
    elif args.collector == "qa":
        result = collect_qa_dashboard(args.root)
    elif args.collector == "git":
        result = collect_git_dashboard(args.root)
    
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(json.dumps(result, indent=2))