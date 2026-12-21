"""
Dashboard builder for Discord embeds.
Updates channels only when state hash changes.
"""

import hashlib
import json
import os
from typing import Any, Dict, List, Optional

try:
    from . import discord_api, collectors
except ImportError:
    import discord_api
    import collectors

DiscordClient = discord_api.DiscordClient
load_config = discord_api.load_config


def get_state_dir() -> str:
    """Get state directory path."""
    return os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        "state"
    )


def get_channel_map() -> Optional[Dict[str, str]]:
    """Load channel name to ID mapping."""
    channel_map_path = os.path.join(get_state_dir(), "channel_map.json")
    if os.path.exists(channel_map_path):
        with open(channel_map_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return None


def get_dashboard_state() -> Dict[str, Any]:
    """Load or initialize dashboard state."""
    state_path = os.path.join(get_state_dir(), "dashboard_state.json")
    if os.path.exists(state_path):
        with open(state_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {
        "project-overview": {"message_id": None, "content_hash": None},
        "task-board": {"message_id": None, "content_hash": None},
        "agent-status": {"message_id": None, "content_hash": None},
        "qa-dashboard": {"message_id": None, "content_hash": None},
        "git-dashboard": {"message_id": None, "content_hash": None},
    }


def save_dashboard_state(state: Dict[str, Any]) -> None:
    """Save dashboard state."""
    state_path = os.path.join(get_state_dir(), "dashboard_state.json")
    os.makedirs(os.path.dirname(state_path), exist_ok=True)
    with open(state_path, 'w', encoding='utf-8') as f:
        json.dump(state, f, indent=2)


def _strip_volatile_fields(obj: Any) -> Any:
    """Recursively strip volatile timestamp fields before hashing."""
    if isinstance(obj, dict):
        return {
            k: _strip_volatile_fields(v)
            for k, v in obj.items()
            if k not in ("timestamp", "collected_at")
        }
    if isinstance(obj, list):
        return [_strip_volatile_fields(item) for item in obj]
    return obj


def compute_content_hash(embeds: List[Dict[str, Any]]) -> str:
    """Compute timestamp-independent SHA-256 hash of embed content."""
    canonical = _strip_volatile_fields(embeds)
    content = json.dumps(canonical, sort_keys=True, separators=(',', ':'))
    return hashlib.sha256(content.encode('utf-8')).hexdigest()


def format_project_overview(data: Dict[str, Any]) -> Dict[str, Any]:
    """Format project overview as Discord embed."""
    return {
        "title": "Project Overview",
        "description": f"ATLAS Root: `{data.get('atlas_root', 'N/A')}`",
        "color": 3447003,
        "fields": [
            {"name": "Active Tasks", "value": str(data.get('active_tasks', 0)), "inline": True},
            {"name": "Completed Tasks", "value": str(data.get('completed_tasks', 0)), "inline": True},
            {"name": "Failed Tasks", "value": str(data.get('failed_tasks', 0)), "inline": True},
            {"name": "Total Tasks", "value": str(data.get('total_tasks', 0)), "inline": True},
            {"name": "Hermes Gateway", "value": data.get('hermes_gateway_status', 'unknown'), "inline": True},
            {"name": "Latest Commit", "value": data.get('latest_git_commit', 'N/A') or 'N/A', "inline": False},
        ],
        "footer": {"text": "ATLAS Discord Manager"},
        "timestamp": data.get('collected_at', ''),
    }


def _truncate_text(text: Any, max_len: int) -> str:
    """Truncate text to max_len characters, adding '...' when shortened."""
    s = "" if text is None else str(text)
    if len(s) <= max_len:
        return s
    if max_len <= 3:
        return s[:max_len]
    return s[: max_len - 3] + "..."


def _summarize_task_preview(filename: str, preview: str, max_summary: int = 120) -> str:
    """Extract a clean single-line summary from a task markdown preview."""
    task_id = os.path.splitext(str(filename or "unknown"))[0]
    text = str(preview or "").strip()
    summary = ""
    if "## Prompt" in text:
        after_prompt = text.split("## Prompt", 1)[1]
        for line in after_prompt.splitlines():
            stripped = line.strip()
            if stripped.startswith("##"):
                break
            if stripped:
                summary = stripped
                break
    if not summary:
        for line in text.splitlines():
            stripped = line.strip().lstrip("#").strip()
            if stripped and stripped != task_id and stripped.lower() != "context":
                summary = stripped
                break
    summary = " ".join(summary.split())
    if not summary:
        return f"• {task_id}"
    return f"• {task_id}: {_truncate_text(summary, max_summary)}"


def sanitize_embed(embed: Dict[str, Any]) -> Dict[str, Any]:
    """Enforce Discord API v10 embed limits (title/desc/fields/footer/total<=6000)."""
    clean: Dict[str, Any] = dict(embed)
    if "title" in clean and clean["title"] is not None:
        clean["title"] = _truncate_text(clean["title"], 256)
    if "description" in clean and clean["description"] is not None:
        clean["description"] = _truncate_text(clean["description"], 4096)
    if isinstance(clean.get("footer"), dict) and "text" in clean["footer"]:
        clean["footer"] = {
            **clean["footer"],
            "text": _truncate_text(clean["footer"]["text"], 2048),
        }
    if not clean.get("timestamp"):
        clean.pop("timestamp", None)

    raw_fields = clean.get("fields") or []
    sanitized_fields: List[Dict[str, Any]] = []
    for f in raw_fields[:25]:
        if not isinstance(f, dict):
            continue
        name = _truncate_text(str(f.get("name") or "").strip() or "Field", 256)
        val = _truncate_text(str(f.get("value") or "").strip() or "N/A", 1024)
        sanitized_fields.append({
            "name": name,
            "value": val,
            "inline": bool(f.get("inline", False)),
        })
    clean["fields"] = sanitized_fields

    # Enforce Discord's 6000-character combined embed budget
    def _embed_len(emb: Dict[str, Any]) -> int:
        total = len(emb.get("title", "") or "") + len(emb.get("description", "") or "")
        total += len((emb.get("footer") or {}).get("text", "") or "")
        for fld in emb.get("fields", []):
            total += len(fld.get("name", "")) + len(fld.get("value", ""))
        return total

    while _embed_len(clean) > 6000 and clean["fields"]:
        overflow = _embed_len(clean) - 6000
        longest = max(clean["fields"], key=lambda x: len(x["value"]))
        if len(longest["value"]) <= 4:
            break
        new_len = max(4, len(longest["value"]) - overflow)
        longest["value"] = _truncate_text(longest["value"], new_len)

    if _embed_len(clean) > 6000 and clean.get("description"):
        overflow = _embed_len(clean) - 6000
        clean["description"] = _truncate_text(clean["description"], max(0, len(clean["description"]) - overflow))
    if _embed_len(clean) > 6000 and isinstance(clean.get("footer"), dict) and clean["footer"].get("text"):
        overflow = _embed_len(clean) - 6000
        clean["footer"]["text"] = _truncate_text(clean["footer"]["text"], max(0, len(clean["footer"]["text"]) - overflow))
    while _embed_len(clean) > 6000 and clean["fields"]:
        clean["fields"].pop()

    return clean


def format_task_board(data: Dict[str, Any]) -> Dict[str, Any]:
    """Format task board as Discord embed."""
    tasks_by_status = data.get('tasks_by_status', {})
    recent = data.get('recent_tasks', [])

    lines: List[str] = []
    for t in recent[-5:]:
        if isinstance(t, dict):
            lines.append(_summarize_task_preview(t.get('filename', ''), t.get('preview', '')))
        else:
            lines.append(f"• {_truncate_text(str(t), 120)}")
    recent_str = _truncate_text("\n".join(lines), 1024) if lines else "No recent tasks"

    return sanitize_embed({
        "title": "Task Board",
        "description": "Current task distribution",
        "color": 15105570,
        "fields": [
            {"name": "Active", "value": str(len(tasks_by_status.get('active', []))), "inline": True},
            {"name": "Completed", "value": str(len(tasks_by_status.get('completed', []))), "inline": True},
            {"name": "Failed", "value": str(len(tasks_by_status.get('failed', []))), "inline": True},
            {"name": "Registry Entries", "value": str(len(data.get('registry', {}))), "inline": True},
            {"name": "Recent Tasks", "value": recent_str, "inline": False},
        ],
        "footer": {"text": "ATLAS Discord Manager"},
        "timestamp": data.get('collected_at', ''),
    })


def format_agent_status(data: Dict[str, Any]) -> Dict[str, Any]:
    """Format agent status as Discord embed."""
    gateway = data.get('hermes_gateway', {})
    opencode = data.get('opencode', {})
    models = data.get('models', [])
    
    model_str = "\n".join(
        f"• {m['id']}: {'✅' if m.get('reachable') else '❌'}"
        for m in models
    ) if models else "No models checked"
    
    return {
        "title": "Agent Status",
        "description": "Gateway and model health",
        "color": 5763719,
        "fields": [
            {"name": "Gateway State", "value": gateway.get('state', 'unknown'), "inline": True},
            {"name": "Gateway PID", "value": str(gateway.get('pid', 'N/A')), "inline": True},
            {"name": "OpenCode CLI", "value": '✅ Available' if opencode.get('cli_available') else '❌ Unavailable', "inline": True},
            {"name": "OpenCode Version", "value": opencode.get('version', 'N/A') or 'N/A', "inline": True},
            {"name": "Router Models", "value": model_str, "inline": False},
        ],
        "footer": {"text": "ATLAS Discord Manager"},
        "timestamp": data.get('collected_at', ''),
    }


def format_qa_dashboard(data: Dict[str, Any]) -> Dict[str, Any]:
    """Format QA dashboard as Discord embed."""
    results = data.get('test_results', {})
    
    return {
        "title": "QA Dashboard",
        "description": f"Review Phase: {data.get('review_phase', 'unknown')}",
        "color": 3447003,
        "fields": [
            {"name": "Passed Tests", "value": str(results.get('passed', 0)), "inline": True},
            {"name": "Failed Tests", "value": str(results.get('failed', 0)), "inline": True},
            {"name": "Skipped Tests", "value": str(results.get('skipped', 0)), "inline": True},
            {"name": "Bug Reports", "value": str(data.get('bug_reports', 0)), "inline": True},
            {"name": "QA Status", "value": json.dumps(data.get('systems_qa_status', {}), indent=2)[:1000] or "N/A", "inline": False},
        ],
        "footer": {"text": "ATLAS Discord Manager"},
        "timestamp": data.get('collected_at', ''),
    }


def _bucket_count(value: Any) -> int:
    """Return item count for either a list of paths or an integer count."""
    if isinstance(value, list):
        return len(value)
    if isinstance(value, int) and not isinstance(value, bool):
        return max(0, value)
    return 0


def _format_git_bucket(label: str, value: Any, max_items: int = 5) -> Optional[str]:
    """Format a Git status bucket that may be a list of file paths or an integer count."""
    if isinstance(value, list):
        if not value:
            return None
        preview = ", ".join(str(item) for item in value[:max_items])
        extra = f" (+{len(value) - max_items} more)" if len(value) > max_items else ""
        return f"{label} ({len(value)}): {preview}{extra}"
    if isinstance(value, int) and not isinstance(value, bool):
        if value > 0:
            return f"{label}: {value}"
    return None


def format_git_dashboard(data: Dict[str, Any]) -> Dict[str, Any]:
    """Format Git dashboard as Discord embed (supports both list-based and count-based status)."""
    status = data.get('status') or {}
    if not isinstance(status, dict):
        status = {}
    history = data.get('history') or []
    if not isinstance(history, list):
        history = []

    buckets = [
        ("Conflicted", status.get("conflicted") if "conflicted" in status else status.get("ConflictedFiles")),
        ("Staged", status.get("staged") if "staged" in status else status.get("StagedFiles")),
        ("Added", status.get("added") if "added" in status else status.get("AddedFiles")),
        ("Modified", status.get("modified") if "modified" in status else status.get("ModifiedFiles")),
        ("Deleted", status.get("deleted") if "deleted" in status else status.get("DeletedFiles")),
        ("Untracked", status.get("untracked") if "untracked" in status else status.get("UntrackedFiles")),
    ]

    status_lines: List[str] = []
    computed_total = 0
    for label, val in buckets:
        line = _format_git_bucket(label, val)
        if line:
            status_lines.append(line)
        computed_total += _bucket_count(val)

    raw_total = status.get("total")
    if not isinstance(raw_total, int) or isinstance(raw_total, bool):
        raw_total = status.get("UncommittedChangeCount")
    if not isinstance(raw_total, int) or isinstance(raw_total, bool):
        counts = status.get("counts")
        raw_total = counts.get("total") if isinstance(counts, dict) else None
    total_changes = (
        raw_total
        if isinstance(raw_total, int) and not isinstance(raw_total, bool)
        else computed_total
    )

    branch = status.get("branch") or status.get("Branch") or "N/A"
    tree_state = status.get("status") or status.get("WorkingTreeStatus") or ("dirty" if total_changes > 0 else "clean")

    history_lines = []
    for h in history[:5]:
        if not isinstance(h, dict):
            continue
        sha = str(h.get("hash") or h.get("sha") or h.get("CommitHash") or h.get("ShortHash") or "")[:8]
        msg = str(h.get("message") or h.get("Message") or "").splitlines()[0]
        author = str(h.get("author") or h.get("Author") or "")
        author_suffix = f" ({author})" if author else ""
        history_lines.append(f"• {sha} {msg}{author_suffix}".strip())
    history_str = "\n".join(history_lines) if history_lines else "No recent commits"

    return {
        "title": "Git Dashboard",
        "description": f"Repository status: {tree_state}",
        "color": 15158332,
        "fields": [
            {"name": "Branch", "value": str(branch), "inline": True},
            {"name": "Changes", "value": str(total_changes), "inline": True},
            {"name": "Status", "value": ("\n".join(status_lines) or "Clean")[:1024], "inline": False},
            {"name": "Recent Commits", "value": history_str[:1024], "inline": False},
        ],
        "footer": {"text": "ATLAS Discord Manager"},
        "timestamp": data.get('collected_at', ''),
    }


def build_dashboard_embeds(data: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
    """Build all dashboard embeds from collected data, enforcing Discord API v10 limits."""
    return {
        "project-overview": sanitize_embed(format_project_overview(data.get('project_overview', {}))),
        "task-board": sanitize_embed(format_task_board(data.get('task_board', {}))),
        "agent-status": sanitize_embed(format_agent_status(data.get('agent_status', {}))),
        "qa-dashboard": sanitize_embed(format_qa_dashboard(data.get('qa_dashboard', {}))),
        "git-dashboard": sanitize_embed(format_git_dashboard(data.get('git_dashboard', {}))),
    }


def sync_dashboards(
    client: DiscordClient,
    channel_map: Dict[str, str],
    embeds: Dict[str, Dict[str, Any]],
    state: Dict[str, Any],
    dry_run: bool = False,
) -> Dict[str, Any]:
    """
    Sync dashboards to Discord channels.
    Only updates when content hash changes.
    Returns summary of actions taken.
    """
    result = {
        "updated": [],
        "skipped": [],
        "errors": [],
    }
    
    for channel_name, embed in embeds.items():
        channel_id = channel_map.get(channel_name)
        if not channel_id:
            result["errors"].append({
                "channel": channel_name,
                "error": "Channel ID not found in map",
            })
            continue
        
        content_hash = compute_content_hash([embed])
        channel_state = state.get(channel_name, {"message_id": None, "content_hash": None})
        
        if channel_state.get("content_hash") == content_hash:
            result["skipped"].append(channel_name)
            continue
        
        if dry_run:
            result["updated"].append({
                "channel": channel_name,
                "message_id": channel_state.get("message_id"),
                "action": "DRY_RUN_UPDATE",
            })
            channel_state["content_hash"] = content_hash
            continue
        
        # Update or create message
        message_id = channel_state.get("message_id")
        try:
            if message_id:
                client.edit_message(channel_id=channel_id, message_id=message_id, embed=embed)
                result["updated"].append({
                    "channel": channel_name,
                    "message_id": message_id,
                    "action": "EDIT",
                })
            else:
                msg = client.send_message(channel_id=channel_id, embed=embed)
                message_id = msg.get("id")
                result["updated"].append({
                    "channel": channel_name,
                    "message_id": message_id,
                    "action": "CREATE",
                })
        except Exception as e:
            result["errors"].append({
                "channel": channel_name,
                "error": str(e),
            })
            continue
        
        channel_state["message_id"] = message_id
        channel_state["content_hash"] = content_hash
    
    return result


def run_dashboards(dry_run: bool = False, force: bool = False) -> Dict[str, Any]:
    """Main entry point for dashboard sync."""
    config = load_config()
    
    if not config.get("DISCORD_BOT_TOKEN"):
        return {"error": "DISCORD_BOT_TOKEN not set"}
    
    if not config.get("DISCORD_GUILD_ID"):
        return {"error": "DISCORD_GUILD_ID not set"}
    
    client = DiscordClient(config["DISCORD_BOT_TOKEN"])
    channel_map = get_channel_map()
    
    if not channel_map:
        return {"error": "Channel map not found. Run provision first."}
    
    # Collect real state
    project_overview = collectors.collect_project_overview(None)
    task_board = collectors.collect_task_board(None, get_state_dir())
    agent_status = collectors.collect_agent_status(None, None)
    qa_dashboard = collectors.collect_qa_dashboard(None)
    git_dashboard = collectors.collect_git_dashboard(None)
    
    data = {
        "project_overview": project_overview,
        "task_board": task_board,
        "agent_status": agent_status,
        "qa_dashboard": qa_dashboard,
        "git_dashboard": git_dashboard,
    }
    
    embeds = build_dashboard_embeds(data)
    
    if force:
        state = get_dashboard_state()
        for k in state:
            state[k]["content_hash"] = None
    else:
        state = get_dashboard_state()
    
    return sync_dashboards(client, channel_map, embeds, state, dry_run)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Sync Discord dashboards")
    parser.add_argument("--dry-run", action="store_true", help="Plan only, no changes")
    parser.add_argument("--force", action="store_true", help="Force update all channels")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    args = parser.parse_args()
    
    result = run_dashboards(dry_run=args.dry_run, force=args.force)
    
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        if "error" in result:
            print(f"Error: {result['error']}")
            exit(1)
        print(f"Updated: {len(result.get('updated', []))}")
        print(f"Skipped: {len(result.get('skipped', []))}")
        if result.get('errors'):
            print(f"Errors: {len(result['errors'])}")
            for e in result['errors']:
                print(f"  {e}")
    
    exit(0)