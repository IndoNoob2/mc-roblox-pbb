"""
Prompt router for Discord prompts.
Routes prompts to Hermes and persists task context.
"""

import json
import os
import re
import shutil
import subprocess
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from typing import Any, Callable, Dict, List, Optional, Tuple

try:
    from . import discord_api, logger
except ImportError:
    import discord_api
    import logger

DiscordClient = discord_api.DiscordClient
load_config = discord_api.load_config
is_valid_snowflake = discord_api.is_valid_snowflake
log_event = logger.log_event

_ANSI_RE = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")
_MAX_PROCESSED_IDS = 500
# ponytail: 30-min default timeout covers deep multi-doc/review prompts; override via HERMES_PROMPT_TIMEOUT env var.
_DEFAULT_HERMES_TIMEOUT = int(os.environ.get("HERMES_PROMPT_TIMEOUT", "1800"))
_ALLOWED_ATTACHMENT_HOSTS = frozenset({"cdn.discordapp.com", "media.discordapp.net"})
_TEXT_EXTENSIONS = frozenset({
    ".txt", ".md", ".markdown", ".prompt", ".json", ".yaml", ".yml", ".toml",
    ".ini", ".cfg", ".py", ".js", ".ts", ".ps1", ".sh", ".bat", ".csv",
    ".log", ".xml", ".html", ".css", ".sql",
})
_TEXT_MIME_PREFIXES = ("text/",)
_TEXT_MIME_EXACT = frozenset({
    "application/json", "application/xml", "application/javascript",
    "application/x-yaml", "application/yaml", "application/toml",
})
# ponytail: 256KB download / 28000-char CLI prompt cap fits Windows CreateProcessW 32767-char limit; switch to temp file if larger specs needed.
_MAX_ATTACHMENT_BYTES = 256 * 1024
_MAX_PROMPT_CHARS = 28000


def _strip_ansi(text: str) -> str:
    """Remove ANSI escape sequences from CLI output."""
    return _ANSI_RE.sub("", text or "")


def get_atlas_root() -> str:
    """Resolve ATLAS repository root directory."""
    env_root = os.environ.get("ATLAS_ROOT")
    if env_root and os.path.isdir(env_root):
        return env_root
    candidate = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
    return candidate if os.path.isdir(candidate) else os.getcwd()


def resolve_hermes_executable() -> Optional[str]:
    """Resolve the active Hermes CLI executable path safely (handles spaces on Windows)."""
    env_exe = os.environ.get("HERMES_EXECUTABLE")
    if env_exe and os.path.isfile(env_exe):
        return env_exe

    local_app_data = os.environ.get("LOCALAPPDATA")
    if local_app_data:
        win_exe = os.path.join(local_app_data, "hermes", "bin", "hermes.exe")
        if os.path.isfile(win_exe):
            return win_exe

    found = shutil.which("hermes")
    if found and os.path.isfile(found):
        return found
    return None


def chunk_discord_message(text: str, limit: int = 2000) -> List[str]:
    """Split text into Discord-safe chunks (each <= limit characters)."""
    s = (text or "").strip()
    if not s:
        return []
    if len(s) <= limit:
        return [s]

    chunks: List[str] = []
    remaining = s
    while remaining:
        if len(remaining) <= limit:
            chunks.append(remaining)
            break
        split_at = remaining.rfind("\n", 0, limit + 1)
        if split_at <= 0:
            split_at = remaining.rfind(" ", 0, limit + 1)
        if split_at <= 0:
            split_at = limit
        chunk = remaining[:split_at].rstrip()
        if not chunk:
            chunk = remaining[:limit]
            split_at = limit
        chunks.append(chunk)
        remaining = remaining[split_at:].lstrip("\n ")
    return chunks


def send_prompt_channel_file(
    client: Optional[DiscordClient],
    channel_id: Optional[str],
    summary_text: str,
    filename: str,
    file_text: str,
) -> Dict[str, Any]:
    """
    Send Hermes output as a text file attachment to the originating Discord channel.
    Falls back to chunked text messages if file upload fails.
    """
    if client is None or not channel_id or not is_valid_snowflake(str(channel_id)):
        return {"sent": False, "chunks": 0, "message_ids": [], "file_sent": False, "skipped": True}

    try:
        resp = client.send_message_with_file(
            channel_id=str(channel_id),
            filename=filename,
            file_bytes=(file_text or "").encode("utf-8"),
            content=summary_text[:1950],
            file_content_type="text/plain; charset=utf-8",
        )
        msg_id = str(resp.get("id", "")) if isinstance(resp, dict) else ""
        return {
            "sent": True,
            "file_sent": True,
            "filename": filename,
            "chunks": 1,
            "message_ids": [msg_id] if msg_id else [],
        }
    except Exception:
        fallback = send_prompt_channel_message(client, channel_id, f"{summary_text}\n{file_text}")
        fallback["file_sent"] = False
        return fallback


def send_prompt_channel_message(
    client: Optional[DiscordClient],
    channel_id: Optional[str],
    text: str,
) -> Dict[str, Any]:
    """Send chunked text message(s) to a Discord prompt channel."""
    if not client or not channel_id or not is_valid_snowflake(str(channel_id)):
        return {"sent": False, "chunks": 0, "error": "No valid Discord client or channel_id"}

    chunks = chunk_discord_message(text, limit=2000)
    if not chunks:
        return {"sent": False, "chunks": 0, "error": "Empty message"}

    sent_ids: List[str] = []
    try:
        for chunk in chunks:
            resp = client.send_message(channel_id=str(channel_id), content=chunk)
            if isinstance(resp, dict) and resp.get("id"):
                sent_ids.append(str(resp["id"]))
        return {"sent": True, "chunks": len(chunks), "message_ids": sent_ids}
    except Exception as e:
        return {
            "sent": False,
            "chunks": len(sent_ids),
            "message_ids": sent_ids,
            "error": discord_api.redact_token(str(e)),
        }


def _utc_now() -> datetime:
    """Return timezone-aware UTC datetime."""
    return datetime.now(timezone.utc)


def _utc_now_iso() -> str:
    """Return ISO-8601 UTC timestamp with Z suffix."""
    return _utc_now().isoformat().replace("+00:00", "Z")


def get_state_dir() -> str:
    """Get state directory path."""
    return os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        "state"
    )


def get_blueprint() -> Dict[str, Any]:
    """Load blueprint configuration."""
    blueprint_path = os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        "config",
        "blueprint.json"
    )
    with open(blueprint_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def get_channel_map() -> Optional[Dict[str, str]]:
    """Load channel name to ID mapping."""
    channel_map_path = os.path.join(get_state_dir(), "channel_map.json")
    if os.path.exists(channel_map_path):
        with open(channel_map_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return None


def get_allowed_users() -> List[str]:
    """Get list of allowed user IDs."""
    config = load_config()
    users_str = config.get("DISCORD_ALLOWED_USERS", "")
    users = [u.strip() for u in users_str.split(",") if u.strip()]
    return users


def get_router_state() -> Dict[str, Any]:
    """Load or initialize router state."""
    state_path = os.path.join(get_state_dir(), "router_state.json")
    if os.path.exists(state_path):
        with open(state_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {"last_message_id": None}


def save_router_state(state: Dict[str, Any]) -> None:
    """Save router state."""
    state_path = os.path.join(get_state_dir(), "router_state.json")
    os.makedirs(os.path.dirname(state_path), exist_ok=True)
    with open(state_path, 'w', encoding='utf-8') as f:
        json.dump(state, f, indent=2)


def get_task_registry() -> Dict[str, Any]:
    """Load or initialize task registry."""
    registry_path = os.path.join(get_state_dir(), "task_registry.json")
    if os.path.exists(registry_path):
        with open(registry_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {"next_seq": 1}


def save_task_registry(registry: Dict[str, Any]) -> None:
    """Save task registry."""
    registry_path = os.path.join(get_state_dir(), "task_registry.json")
    os.makedirs(os.path.dirname(registry_path), exist_ok=True)
    with open(registry_path, 'w', encoding='utf-8') as f:
        json.dump(registry, f, indent=2)


def generate_task_id() -> str:
    """Generate unique sequential task ID per UTC day: ATLAS-DISC-YYYYMMDD-NNN."""
    today = _utc_now().strftime("%Y%m%d")
    prefix = f"ATLAS-DISC-{today}-"
    registry = get_task_registry()
    tasks = registry.get("tasks", {})
    max_seq = 0
    if isinstance(tasks, dict):
        for tid in tasks.keys():
            if isinstance(tid, str) and tid.startswith(prefix):
                try:
                    max_seq = max(max_seq, int(tid.split("-")[-1]))
                except ValueError:
                    continue
    if registry.get("last_date") == today:
        next_seq = max(max_seq + 1, int(registry.get("next_seq", 1)))
    else:
        next_seq = max_seq + 1
    task_id = f"{prefix}{next_seq:03d}"
    registry["last_date"] = today
    registry["next_seq"] = next_seq + 1
    save_task_registry(registry)
    return task_id


def is_authorized(user_id: str) -> bool:
    """Fail-closed check: returns False if allowlist is empty or user not in it."""
    if not user_id:
        return False
    allowed = get_allowed_users()
    if not allowed:
        return False
    return str(user_id) in allowed


def route_prompt_to_hermes(
    task_id: str,
    prompt: str,
    channel: str,
    author_id: str,
    route_type: str,
    timeout: int = _DEFAULT_HERMES_TIMEOUT,
) -> Dict[str, Any]:
    """
    Dispatch prompt to the installed Hermes CLI using safe argument arrays.
    Verified invocation: <hermes.exe> -z <prompt> (one-shot mode, final response on stdout).
    Never marks a task completed unless Hermes returns exit code 0 with non-empty output.
    """
    result: Dict[str, Any] = {
        "task_id": task_id,
        "dispatched": False,
        "success": False,
        "method": "none",
        "exit_code": None,
        "stdout": "",
        "stderr": "",
        "message": "Hermes executable not found",
    }

    hermes_exe = resolve_hermes_executable()
    if not hermes_exe:
        return result

    full_prompt = (
        f"[ATLAS Discord Task {task_id} | channel=#{channel or 'unknown'} | route={route_type}]\n"
        f"{prompt}"
    )
    if len(full_prompt) > _MAX_PROMPT_CHARS:
        full_prompt = full_prompt[:_MAX_PROMPT_CHARS - 48] + "\n...[truncated to fit Windows CLI length limit]"
    cmd = [hermes_exe, "-z", full_prompt]
    result["method"] = "hermes-cli"

    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            encoding="utf-8",
            errors="replace",
            cwd=get_atlas_root(),
        )
        stdout_clean = _strip_ansi(proc.stdout or "").strip()
        stderr_clean = discord_api.redact_token(_strip_ansi(proc.stderr or "").strip())
        result["exit_code"] = proc.returncode
        result["stdout"] = stdout_clean
        result["stderr"] = stderr_clean

        if proc.returncode == 0 and stdout_clean:
            result["dispatched"] = True
            result["success"] = True
            result["message"] = "Hermes CLI execution succeeded"
        elif proc.returncode == 0:
            result["dispatched"] = True
            result["success"] = False
            result["message"] = "Hermes CLI returned exit code 0 with empty output"
        else:
            err_detail = stderr_clean or stdout_clean or f"exit code {proc.returncode}"
            result["message"] = f"Hermes CLI failed (exit {proc.returncode}): {err_detail[:400]}"
    except subprocess.TimeoutExpired:
        result["message"] = f"Hermes CLI timed out after {timeout}s"
    except Exception as e:
        result["message"] = f"Dispatch error: {discord_api.redact_token(str(e))}"

    return result


def persist_task_context(
    task_id: str,
    channel: str,
    author_id: str,
    prompt: str,
    route_type: str,
    response_summary: str = "",
    status: str = "pending",
) -> None:
    """Persist task context to registry and markdown file."""
    # Save to registry
    registry = get_task_registry()
    if "tasks" not in registry:
        registry["tasks"] = {}
    
    registry["tasks"][task_id] = {
        "task_id": task_id,
        "channel": channel,
        "author_id": author_id,
        "prompt": prompt,
        "created_at": _utc_now_iso(),
        "status": status,
        "route_type": route_type,
        "response_summary": response_summary,
    }
    save_task_registry(registry)
    
    # Write markdown file
    task_dir = os.path.join(get_state_dir(), "tasks")
    os.makedirs(task_dir, exist_ok=True)
    
    md_content = f"""# {task_id}

## Context
- **Channel**: {channel}
- **Author**: <@{author_id}>
- **Route Type**: {route_type}
- **Created At**: {registry['tasks'][task_id]['created_at']}

## Prompt
{prompt}

## Status
- **Current Status**: {status}
- **Response Summary**: {response_summary}

---
ATLAS Discord Manager - Task Context
"""
    
    md_path = os.path.join(task_dir, f"{task_id}.md")
    with open(md_path, 'w', encoding='utf-8') as f:
        f.write(md_content)


def _mark_message_processed(message_id: str) -> None:
    """Record a message_id in router_state.json to prevent duplicate execution."""
    if not message_id:
        return
    state = get_router_state()
    processed = [str(x) for x in state.get("processed_message_ids", []) if str(x)]
    mid = str(message_id)
    if mid not in processed:
        processed.append(mid)
    if len(processed) > _MAX_PROCESSED_IDS:
        processed = processed[-_MAX_PROCESSED_IDS:]
    state["processed_message_ids"] = processed
    save_router_state(state)


def _is_message_processed(message_id: Optional[str]) -> bool:
    """Check whether message_id has already been processed."""
    if not message_id:
        return False
    state = get_router_state()
    processed = {str(x) for x in state.get("processed_message_ids", [])}
    return str(message_id) in processed


def route_prompt(
    channel: str,
    user_id: str,
    prompt: str,
    dry_run: bool = False,
    dispatcher: Optional[Callable[..., Dict[str, Any]]] = None,
    message_id: Optional[str] = None,
    client: Optional[DiscordClient] = None,
) -> Dict[str, Any]:
    """
    Route a prompt to Hermes, acknowledge immediately in Discord, and post the final response.
    Enforces fail-closed authorization and duplicate message_id protection.
    """
    # Check authorization (fail-closed)
    if not is_authorized(user_id):
        log_event(
            event_type="error",
            task_id="AUTH-ERROR",
            actor="prompt_router",
            status="failed",
            summary=f"Unauthorized prompt attempt from {user_id}",
            details={"channel": channel, "user_id": user_id, "message_id": message_id},
            dry_run=dry_run,
        )
        return {
            "success": False,
            "error": "Unauthorized: user not in allowed list",
            "logged": True,
        }

    # Prevent duplicate processing by message_id
    if message_id and _is_message_processed(message_id):
        return {
            "success": True,
            "duplicate": True,
            "skipped": True,
            "channel": channel,
            "message_id": str(message_id),
        }

    # Get channel map and blueprint
    channel_map = get_channel_map()
    blueprint = get_blueprint()

    if not channel_map:
        return {
            "success": False,
            "error": "Channel map not found. Run provision first.",
        }

    # Find route type from channel name
    channel_to_type = blueprint.get("channel_to_prompt_type", {})
    route_type = channel_to_type.get(channel, "general")

    # Generate task ID
    task_id = generate_task_id()

    if dry_run:
        return {
            "success": True,
            "task_id": task_id,
            "channel": channel,
            "user_id": user_id,
            "route_type": route_type,
            "message_id": message_id,
            "action": "DRY_RUN",
        }

    # Mark message processed & persist initial pending state before execution
    if message_id:
        _mark_message_processed(str(message_id))
    persist_task_context(
        task_id=task_id,
        channel=channel,
        author_id=user_id,
        prompt=prompt,
        route_type=route_type,
        status="running",
        response_summary="Accepted; dispatching to Hermes",
    )

    # Resolve Discord client for channel ack + final response
    channel_id = channel_map.get(channel)
    active_client = client
    if active_client is None and channel_id and is_valid_snowflake(str(channel_id)):
        token = load_config().get("DISCORD_BOT_TOKEN")
        if token:
            active_client = DiscordClient(token)

    ack_result = send_prompt_channel_message(
        active_client,
        channel_id,
        f"[{task_id}] Accepted (#{channel} / {route_type}). Executing with Hermes...",
    )

    # Dispatch to Hermes (use injected dispatcher or real Hermes CLI)
    try:
        if dispatcher:
            dispatch_result = dispatcher(task_id, prompt, route_type, user_id)
        else:
            dispatch_result = route_prompt_to_hermes(
                task_id=task_id,
                prompt=prompt,
                channel=channel,
                author_id=user_id,
                route_type=route_type,
            )
    except Exception as e:
        dispatch_result = {
            "task_id": task_id,
            "dispatched": False,
            "success": False,
            "method": "error",
            "exit_code": None,
            "stdout": "",
            "stderr": discord_api.redact_token(str(e)),
            "message": f"Dispatch exception: {discord_api.redact_token(str(e))}",
        }

    # Only mark completed when execution actually succeeded
    succeeded = bool(
        dispatch_result.get("success")
        if "success" in dispatch_result
        else dispatch_result.get("dispatched")
    )
    final_status = "completed" if succeeded else "failed"
    response_text = str(dispatch_result.get("stdout") or "").strip()
    summary_text = (
        response_text[:500]
        if succeeded and response_text
        else str(dispatch_result.get("message") or "Execution failed")
    )

    # Update persisted task context with final status
    persist_task_context(
        task_id=task_id,
        channel=channel,
        author_id=user_id,
        prompt=prompt,
        route_type=route_type,
        status=final_status,
        response_summary=summary_text,
    )

    # Post final response or explicit failure back to originating prompt channel as a text file
    if succeeded:
        out_filename = f"{task_id}_response.txt"
        out_body = response_text or summary_text
        out_header = f"[{task_id}] Completed — full response attached ({out_filename})."
    else:
        out_filename = f"{task_id}_error.txt"
        err_parts = [f"Task: {task_id}", f"Status: failed", f"Reason: {summary_text}"]
        if dispatch_result.get("stderr"):
            err_parts.append(f"\n--- STDERR ---\n{dispatch_result['stderr']}")
        if response_text:
            err_parts.append(f"\n--- STDOUT ---\n{response_text}")
        out_body = "\n".join(err_parts)
        out_header = f"[{task_id}] Failed: {summary_text[:400]}"

    reply_result = send_prompt_channel_file(
        active_client,
        channel_id,
        summary_text=out_header,
        filename=out_filename,
        file_text=out_body,
    )

    # Log lifecycle event (task on success, error on failure)
    log_event(
        event_type="task" if succeeded else "error",
        task_id=task_id,
        actor=user_id,
        status=final_status,
        summary=f"Prompt {final_status} from #{channel}" if channel else f"Prompt {final_status}",
        details={
            "channel": channel,
            "message_id": message_id,
            "route_type": route_type,
            "exit_code": dispatch_result.get("exit_code"),
            "method": dispatch_result.get("method"),
            "ack_sent": ack_result.get("sent", False),
            "reply_sent": reply_result.get("sent", False),
            "reply_chunks": reply_result.get("chunks", 0),
        },
        dry_run=False,
    )

    return {
        "success": True,
        "executed": succeeded,
        "status": final_status,
        "task_id": task_id,
        "channel": channel,
        "message_id": message_id,
        "route_type": route_type,
        "dispatch_result": dispatch_result,
        "ack_result": ack_result,
        "reply_result": reply_result,
    }


def _is_text_attachment(att: Dict[str, Any]) -> bool:
    """Return True if Discord attachment looks like a readable text/prompt file."""
    content_type = str(att.get("content_type") or "").split(";", 1)[0].strip().lower()
    if content_type.startswith(_TEXT_MIME_PREFIXES) or content_type in _TEXT_MIME_EXACT:
        return True
    filename = str(att.get("filename") or "").lower()
    _, ext = os.path.splitext(filename)
    return ext in _TEXT_EXTENSIONS


def _download_discord_attachment(url: str, max_bytes: int = _MAX_ATTACHMENT_BYTES) -> str:
    """Download a text attachment strictly from Discord CDN hosts over HTTPS."""
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != "https" or (parsed.hostname or "").lower() not in _ALLOWED_ATTACHMENT_HOSTS:
        raise ValueError(f"Disallowed attachment host: {parsed.hostname}")
    req = urllib.request.Request(url, headers={"User-Agent": "ATLAS-DiscordManager/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        raw = resp.read(max_bytes + 1)
    truncated = len(raw) > max_bytes
    if truncated:
        raw = raw[:max_bytes]
    text = raw.decode("utf-8-sig", errors="replace").strip()
    if truncated:
        text += "\n...[attachment truncated at size limit]"
    return text


def extract_prompt_from_message(msg: Dict[str, Any]) -> Tuple[str, List[Dict[str, Any]]]:
    """
    Build combined prompt text from a Discord message's text content and any
    attached text files (.txt, .md, .json, .yaml, code files, text/*).
    Returns (combined_prompt, attachment_meta).
    """
    parts: List[str] = []
    content = str(msg.get("content") or "").strip()
    if content:
        parts.append(content)

    att_meta: List[Dict[str, Any]] = []
    for att in msg.get("attachments") or []:
        if not isinstance(att, dict):
            continue
        filename = str(att.get("filename") or "attachment.txt")
        url = str(att.get("url") or "")
        size = int(att.get("size") or 0)
        if not _is_text_attachment(att):
            att_meta.append({"filename": filename, "size": size, "status": "skipped_non_text"})
            continue
        if not url:
            att_meta.append({"filename": filename, "size": size, "status": "missing_url"})
            continue
        try:
            file_text = _download_discord_attachment(url)
            if file_text:
                parts.append(f"[Attached file: {filename}]\n{file_text}")
                att_meta.append({"filename": filename, "size": size, "status": "read"})
            else:
                att_meta.append({"filename": filename, "size": size, "status": "empty"})
        except Exception as e:
            att_meta.append({
                "filename": filename,
                "size": size,
                "status": "error",
                "error": discord_api.redact_token(str(e)),
            })

    combined = "\n\n".join(parts).strip()
    if len(combined) > _MAX_PROMPT_CHARS:
        combined = combined[:_MAX_PROMPT_CHARS - 40] + "\n...[prompt truncated at length limit]"
    return combined, att_meta


def poll_prompt_channels(dry_run: bool = False) -> Dict[str, Any]:
    """
    Poll prompt channels for new authorized messages since last_message_id.
    Enforces fail-closed authorization before returning any prompts.
    """
    config = load_config()
    
    if not config.get("DISCORD_BOT_TOKEN"):
        return {"error": "DISCORD_BOT_TOKEN not set"}
    
    client = DiscordClient(config["DISCORD_BOT_TOKEN"])
    channel_map = get_channel_map() or {}
    router_state = get_router_state()
    
    # Get prompt channels from blueprint
    blueprint = get_blueprint()
    prompt_channels = []
    
    for cat_name, cat_data in blueprint.get("categories", {}).items():
        if "PROMPT CENTER" in cat_name:
            for ch_name in cat_data.get("channels", []):
                if ch_name in channel_map:
                    prompt_channels.append(ch_name)
    
    result: Dict[str, Any] = {
        "polls": [],
        "new_prompts": [],
        "rejected": [],
    }
    
    max_seen_id: Optional[int] = None
    last_msg_id_raw = router_state.get("last_message_id")
    last_msg_id_int = int(last_msg_id_raw) if last_msg_id_raw and str(last_msg_id_raw).isdigit() else None
    processed_ids = {str(x) for x in router_state.get("processed_message_ids", [])}

    for channel_name in prompt_channels:
        channel_id = channel_map.get(channel_name)
        if not channel_id:
            continue

        try:
            messages = client.get_messages(channel_id=channel_id, limit=50)
            if not messages:
                result["polls"].append({"channel": channel_name, "status": "no_messages"})
                continue

            new_messages = []

            for msg in reversed(messages):
                msg_id = str(msg.get("id", ""))
                if not msg_id.isdigit():
                    continue
                msg_id_int = int(msg_id)
                # Skip messages already processed (cursor or explicit processed_message_ids)
                if last_msg_id_int is not None and msg_id_int <= last_msg_id_int:
                    continue
                if msg_id in processed_ids:
                    continue
                # Track highest seen ID
                if max_seen_id is None or msg_id_int > max_seen_id:
                    max_seen_id = msg_id_int
                # Skip bot messages
                if msg.get("author", {}).get("bot"):
                    continue
                
                author_id = str(msg.get("author", {}).get("id", ""))
                if not is_authorized(author_id):
                    log_event(
                        event_type="error",
                        task_id="AUTH-ERROR",
                        actor="prompt_router",
                        status="failed",
                        summary=f"Unauthorized poll message from {author_id} in #{channel_name}",
                        details={"channel": channel_name, "user_id": author_id, "message_id": msg_id},
                        dry_run=dry_run,
                    )
                    result["rejected"].append({
                        "channel": channel_name,
                        "message_id": msg_id,
                        "author_id": author_id,
                    })
                    continue
                
                combined_prompt, att_meta = extract_prompt_from_message(msg)
                if not combined_prompt:
                    continue

                new_messages.append({
                    "channel": channel_name,
                    "message_id": msg_id,
                    "content": combined_prompt,
                    "attachments": att_meta,
                    "author_id": author_id,
                    "created_at": msg.get("timestamp", ""),
                })
            
            if new_messages:
                result["new_prompts"].extend(new_messages)
            
            result["polls"].append({
                "channel": channel_name,
                "new_messages": len(new_messages),
            })
            
        except Exception as e:
            result["polls"].append({
                "channel": channel_name,
                "error": discord_api.redact_token(str(e)),
            })
    
    if max_seen_id is not None:
        result["last_message_id"] = str(max_seen_id)
        if not dry_run:
            router_state["last_message_id"] = str(max_seen_id)
            save_router_state(router_state)
    
    return result


def generate_hermes_config_snippet() -> str:
    """
    Generate recommended Hermes config.yaml snippet for free_response_channels.
    Never overwrites any file.
    """
    blueprint = get_blueprint()
    
    # Get prompt channels
    prompt_channels = []
    for cat_name, cat_data in blueprint.get("categories", {}).items():
        if "PROMPT CENTER" in cat_name:
            for ch_name in cat_data.get("channels", []):
                prompt_channels.append(ch_name)
    
    # Get route types
    channel_to_type = blueprint.get("channel_to_prompt_type", {})
    
    snippet = """# ATLAS Discord Manager - Hermes Config Snippet
# Free response channels for prompt routing
# Copy these into your Hermes config.yaml free_response_channels section

free_response_channels:
"""
    
    for ch_name in prompt_channels:
        route_type = channel_to_type.get(ch_name, "general")
        snippet += f"""  - channel: "{ch_name}"
    prompt_type: "{route_type}"
    response_template: "ATLAS-DISC-YYYYMMDD-NNN"
    auto_acknowledge: true
"""
    
    snippet += """
# End ATLAS Discord Manager snippet
"""
    
    return snippet


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Route Discord prompts")
    parser.add_argument("--channel", required=True, help="Source channel name")
    parser.add_argument("--user-id", required=True, help="Discord user ID")
    parser.add_argument("--prompt", required=True, help="Prompt text")
    parser.add_argument("--dry-run", action="store_true", help="Plan only, no changes")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    args = parser.parse_args()
    
    result = route_prompt(
        channel=args.channel,
        user_id=args.user_id,
        prompt=args.prompt,
        dry_run=args.dry_run,
    )
    
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        if result.get("success"):
            print(f"Task ID: {result['task_id']}")
            if "dispatch_result" in result:
                print(f"Dispatch: {result['dispatch_result'].get('message', 'N/A')}")
        else:
            print(f"Error: {result.get('error', 'Unknown error')}")
            if result.get("logged"):
                print("Error logged to #error-logs")
    
    exit(0 if result.get("success", False) else 1)