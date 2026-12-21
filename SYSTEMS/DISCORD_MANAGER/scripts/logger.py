"""
Structured logging with Discord integration.
Routes to 6 log channels + local JSONL files + offline queue.
"""

import json
import os
import sys
import time
import urllib.request
import urllib.error
from datetime import datetime
from typing import Any, Dict, List, Optional

try:
    from . import discord_api
except ImportError:
    import discord_api

DiscordClient = discord_api.DiscordClient


# Event type to log channel mapping
EVENT_TO_CHANNEL = {
    "task": "task-logs",
    "coding": "coding-logs",
    "agent": "agent-logs",
    "review": "review-logs",
    "qa": "qa-logs",
    "error": "error-logs",
}


MANAGER_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def get_log_dir() -> str:
    """Get logs directory path."""
    return os.path.join(MANAGER_ROOT, "logs")


def get_state_dir() -> str:
    """Get state directory path."""
    return os.path.join(MANAGER_ROOT, "state")


def get_channel_map() -> Optional[Dict[str, str]]:
    """Load channel name to ID mapping."""
    channel_map_path = os.path.join(get_state_dir(), "channel_map.json")
    if os.path.exists(channel_map_path):
        with open(channel_map_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return None


def format_timestamp() -> str:
    """Get ISO timestamp (timezone-aware)."""
    from datetime import datetime, timezone
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"


class DiscordLogger:
    """Structured logger with Discord integration."""
    
    def __init__(self):
        config = discord_api.load_config()
        self._token = config.get("DISCORD_BOT_TOKEN")
        self._client: Optional[DiscordClient] = None
        if self._token:
            self._client = DiscordClient(self._token)
        self._channel_map = get_channel_map()
    
    def _ensure_client(self) -> None:
        """Ensure Discord client is initialized."""
        if not self._token:
            raise RuntimeError("DISCORD_BOT_TOKEN not set")
        if not self._client:
            self._client = DiscordClient(self._token)
    
    def _get_log_channel_id(self, event_type: str) -> Optional[str]:
        """Get channel ID for event type."""
        if not self._channel_map:
            return None
        channel_name = EVENT_TO_CHANNEL.get(event_type)
        if channel_name:
            return self._channel_map.get(channel_name)
        return None
    
    def _build_embed(
        self,
        event_type: str,
        task_id: str,
        actor: str,
        status: str,
        summary: str,
        details: Any,
    ) -> Dict[str, Any]:
        """Build Discord embed from log record."""
        timestamp = format_timestamp()
        
        # Build fields
        fields = [
            {"name": "Event Type", "value": event_type, "inline": True},
            {"name": "Task ID", "value": f"`{task_id}`", "inline": True},
            {"name": "Actor", "value": actor, "inline": True},
            {"name": "Status", "value": status, "inline": True},
            {"name": "Timestamp", "value": timestamp, "inline": True},
        ]
        
        # Add details as a field if not empty
        if details:
            details_str = json.dumps(details, indent=2)
            # Discord has 1024 char field limit
            if len(details_str) > 1000:
                details_str = details_str[:997] + "..."
            fields.append({"name": "Details", "value": f"```json\n{details_str}\n```", "inline": False})
        
        embed = {
            "title": f"{event_type.upper()} Log",
            "description": summary,
            "color": self._get_color(event_type, status),
            "fields": fields,
            "footer": {
                "text": "ATLAS Discord Manager",
            },
            "timestamp": timestamp,
        }
        
        return embed
    
    def _get_color(self, event_type: str, status: str) -> int:
        """Get embed color based on event type and status."""
        colors = {
            ("task", "pending"): 15105570,  # Yellow
            ("task", "running"): 3447003,   # Blue
            ("task", "completed"): 5763719, # Green
            ("task", "failed"): 15158332,   # Red
            ("coding", "pending"): 15105570,
            ("coding", "running"): 3447003,
            ("coding", "completed"): 5763719,
            ("coding", "failed"): 15158332,
            ("agent", "pending"): 15105570,
            ("agent", "running"): 3447003,
            ("agent", "completed"): 5763719,
            ("agent", "failed"): 15158332,
            ("review", "pending"): 15105570,
            ("review", "running"): 3447003,
            ("review", "completed"): 5763719,
            ("review", "failed"): 15158332,
            ("qa", "pending"): 15105570,
            ("qa", "running"): 3447003,
            ("qa", "completed"): 5763719,
            ("qa", "failed"): 15158332,
            ("error", "pending"): 15158332,
            ("error", "running"): 15158332,
            ("error", "completed"): 15158332,
            ("error", "failed"): 15158332,
        }
        return colors.get((event_type, status), 5763719)  # Default green
    
    def _write_local_jsonl(
        self,
        event_type: str,
        record: Dict[str, Any],
    ) -> None:
        """Append record to local JSONL file."""
        log_dir = get_log_dir()
        os.makedirs(log_dir, exist_ok=True)
        
        log_file = os.path.join(log_dir, f"{event_type}.jsonl")
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(json.dumps(record) + "\n")
    
    def _send_to_discord(
        self,
        event_type: str,
        embed: Dict[str, Any],
    ) -> Optional[str]:
        """Send embed to Discord log channel. Returns message ID or None."""
        self._ensure_client()
        
        channel_id = self._get_log_channel_id(event_type)
        if not channel_id:
            return None
        
        try:
            message = self._client.send_message(channel_id=channel_id, embed=embed)
            return message.get("id")
        except Exception:
            return None
    
    def _queue_offline(self, event_type: str, record: Dict[str, Any]) -> None:
        """Queue record for offline delivery."""
        state_dir = get_state_dir()
        os.makedirs(state_dir, exist_ok=True)
        
        queue_file = os.path.join(state_dir, "offline_queue.jsonl")
        with open(queue_file, 'a', encoding='utf-8') as f:
            record["_queued_at"] = format_timestamp()
            record["_event_type"] = event_type
            f.write(json.dumps(record) + "\n")
    
    def log(
        self,
        event_type: str,
        task_id: str,
        actor: str,
        status: str,
        summary: str,
        details: Any = None,
        dry_run: bool = False,
    ) -> bool:
        """
        Log an event to JSONL and Discord.
        Returns True if successful (or queued for offline).
        """
        # Build record
        record = {
            "timestamp": format_timestamp(),
            "event_type": event_type,
            "task_id": task_id,
            "actor": actor,
            "status": status,
            "summary": summary,
            "details": details,
        }
        
        # Write local JSONL
        self._write_local_jsonl(event_type, record)
        
        if dry_run:
            return True
        
        # Send to Discord if token and channel available; otherwise queue offline
        if self._token and self._channel_map:
            try:
                self._ensure_client()
                embed = self._build_embed(event_type, task_id, actor, status, summary, details)
                sent_id = self._send_to_discord(event_type, embed)
                if not sent_id:
                    self._queue_offline(event_type, record)
                return True
            except Exception:
                self._queue_offline(event_type, record)
                return True
        else:
            self._queue_offline(event_type, record)
        
        return True
    
    def flush_offline_queue(self) -> Dict[str, int]:
        """
        Attempt to send all queued offline messages.
        Returns dict with counts: sent, failed, remaining.
        """
        state_dir = get_state_dir()
        queue_file = os.path.join(state_dir, "offline_queue.jsonl")
        
        if not os.path.exists(queue_file):
            return {"sent": 0, "failed": 0, "remaining": 0}
        
        self._ensure_client()
        
        # Read all queued messages
        with open(queue_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        if not lines:
            return {"sent": 0, "failed": 0, "remaining": 0}
        
        sent = 0
        failed = 0
        
        # Process each message
        new_lines = []
        for line in lines:
            if not line.strip():
                continue
            try:
                record = json.loads(line)
                event_type = record.get("_event_type") or record.get("event_type")
                if not event_type:
                    new_lines.append(line)
                    failed += 1
                    continue
                
                # Remove internal fields
                embed_record = {k: v for k, v in record.items() if not k.startswith("_")}
                embed = self._build_embed(
                    event_type,
                    embed_record.get("task_id", ""),
                    embed_record.get("actor", ""),
                    embed_record.get("status", ""),
                    embed_record.get("summary", ""),
                    embed_record.get("details"),
                )
                
                if self._send_to_discord(event_type, embed):
                    sent += 1
                else:
                    new_lines.append(line)
                    failed += 1
            except Exception:
                new_lines.append(line)
                failed += 1
        
        # Rewrite queue file with remaining messages
        with open(queue_file, 'w', encoding='utf-8') as f:
            f.writelines(new_lines)
        
        return {"sent": sent, "failed": failed, "remaining": len(new_lines)}


def log_event(
    event_type: str,
    task_id: str,
    actor: str,
    status: str,
    summary: str,
    details: Any = None,
    dry_run: bool = False,
) -> bool:
    """Convenience function for logging an event."""
    logger = DiscordLogger()
    return logger.log(event_type, task_id, actor, status, summary, details, dry_run)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Log an event")
    parser.add_argument("--type", required=True, choices=["task", "coding", "agent", "review", "qa", "error"])
    parser.add_argument("--task-id", default="UNSET")
    parser.add_argument("--actor", default="system")
    parser.add_argument("--status", default="pending")
    parser.add_argument("--summary", required=True)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    
    success = log_event(
        event_type=args.type,
        task_id=args.task_id,
        actor=args.actor,
        status=args.status,
        summary=args.summary,
        dry_run=args.dry_run,
    )
    
    exit(0 if success else 1)