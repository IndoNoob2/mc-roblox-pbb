# ATLAS Discord Manager

Discord integration for ATLAS systems. Pure Python 3 stdlib, zero external pip dependencies.

## Setup

### Bot Permissions (least-privilege, no Administrator)

```
MANAGE_CHANNELS
MANAGE_ROLES
VIEW_CHANNEL
SEND_MESSAGES
MANAGE_MESSAGES
EMBED_LINKS
READ_MESSAGE_HISTORY
```

### Environment Variables

```powershell
$env:DISCORD_BOT_TOKEN="Bot <token>"
$env:DISCORD_ALLOWED_USERS="123456789012345678,987654321098765432"
$env:DISCORD_GUILD_ID="123456789012345678"
$env:DISCORD_HOME_CHANNEL="987654321098765432"
```

Or set `HERMES_ENV_PATH` pointing to a `.env` file with the same keys (read-only fallback).

## CLI Usage

```bash
# Inspect current state
python -m scripts.control_center inspect [--json]

# Provision categories and channels (dry-run by default)
python -m scripts.control_center provision [--dry-run] [--apply]

# Sync dashboard channels
python -m scripts.control_center sync-dashboards [--dry-run] [--force] [--json]

# Emit log event
python -m scripts.control_center emit-log --type <task|coding|agent|review|qa|error> --summary "text" [--task-id ID] [--actor NAME] [--status STATUS]

# Route a prompt
python -m scripts.control_center route-prompt --channel <name> --user-id <id> --prompt "<text>"

# Generate Hermes config snippet
python -m scripts.control_center hermes-snippet

# Run daemon (poll channels, sync dashboards)
python -m scripts.control_center run-daemon [--interval 30] [--max-cycles N] [--dry-run]
```

## Hermes Integration

1. Copy `hermes-snippet` output into `config.yaml`:

```yaml
free_response_channels:
  - channel: "general-prompt"
    prompt_type: "general"
    response_template: "ATLAS-DISC-YYYYMMDD-NNN"
    auto_acknowledge: true
  # ...
```

2. Hermes receives prompts via `route-prompt` and dispatches to `hermes-prompt.py` if present.

## State Files

| File | Purpose |
|------|---------|
| `state/channel_map.json` | Channel name → ID mapping |
| `state/dashboard_state.json` | Dashboard embed state (message_id, content_hash) |
| `state/router_state.json` | Last poll message ID for prompt channels |
| `state/task_registry.json` | Task registry with sequence counter and task details |
| `state/tasks/*.md` | Task context markdown files |
| `logs/*.jsonl` | Local JSONL log files per event type |
| `state/offline_queue.jsonl` | Queued messages for offline delivery |

## Maintenance

- Logs rotate by event type (task, coding, agent, review, qa, error)
- Offline queue flushes on reconnect (automatic in daemon)
- Dashboard sync skips unchanged content (SHA-256 hash check)
- Task IDs: `ATLAS-DISC-YYYYMMDD-NNN` (sequential per day)

## Troubleshooting

| Issue | Check |
|-------|-------|
| Bot can't create channels | Missing `MANAGE_CHANNELS` or `MANAGE_ROLES` permissions |
| Dashboard not updating | Content hash unchanged (force with `--force`) |
| Prompts not routing | User not in `DISCORD_ALLOWED_USERS`, channel map missing |
| Hermes CLI error | `hermes-prompt.py` missing, check `HERMES_HOME` |
