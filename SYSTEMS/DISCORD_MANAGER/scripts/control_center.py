"""
Control center CLI for Discord Manager.
Unified interface for all operations.
"""

import argparse
import json
import os
import sys
import time
from datetime import datetime, timezone
from typing import Any, Dict, Optional

try:
    from . import discord_api, provision, logger, dashboard, prompt_router
except ImportError:
    import discord_api
    import provision
    import logger
    import dashboard
    import prompt_router


def load_config() -> Dict[str, Optional[str]]:
    """Load Discord configuration."""
    return discord_api.load_config()


def cmd_inspect(args) -> int:
    """Inspect current state: Hermes .env reuse, guild, channels, permissions."""
    config = load_config()
    
    result: Dict[str, Any] = {
        "hermes_env": {},
        "bot": {},
        "guild": {},
        "channels": [],
        "permissions": {},
        "missing_permissions": [],
    }
    
    # Check Hermes .env fallback path (read-only; NEVER expose secrets or unrelated keys)
    hermes_env_path = discord_api.get_hermes_env_path()
    if os.path.isfile(hermes_env_path):
        hermes_env = discord_api._load_hermes_env(hermes_env_path)
        result["hermes_env_path"] = hermes_env_path
        result["hermes_env"] = {
            "found": len(hermes_env) > 0,
            "DISCORD_BOT_TOKEN": "present" if hermes_env.get("DISCORD_BOT_TOKEN") else "not set",
            "DISCORD_ALLOWED_USERS": "present" if hermes_env.get("DISCORD_ALLOWED_USERS") else "not set",
            "DISCORD_HOME_CHANNEL": hermes_env.get("DISCORD_HOME_CHANNEL") or "not set",
        }
    
    # Check bot token availability (never print token prefix or value)
    token = config.get("DISCORD_BOT_TOKEN")
    result["bot_token_set"] = bool(token)
    
    guild_id = config.get("DISCORD_GUILD_ID")
    if token:
        client = discord_api.DiscordClient(token)
        try:
            me = client.get_me()
            result["bot"] = {"id": me.get("id"), "username": me.get("username")}
        except Exception as e:
            result["bot_error"] = discord_api.redact_token(str(e))
        
        try:
            guild_id = provision.resolve_guild_id(client, guild_id)
            result["guild_id"] = guild_id
            if guild_id:
                for g in client.get_guilds():
                    if g.get("id") == guild_id:
                        result["guild"] = {"id": g.get("id"), "name": g.get("name")}
                        break
        except Exception as e:
            result["guild_error"] = discord_api.redact_token(str(e))
        
        if guild_id and discord_api.is_valid_snowflake(guild_id):
            try:
                channels = client.get_guild_channels(guild_id)
                for ch in channels:
                    result["channels"].append({
                        "id": ch.get("id"),
                        "name": ch.get("name"),
                        "type": ch.get("type"),
                        "parent_id": ch.get("parent_id"),
                    })
            except Exception as e:
                result["channels_error"] = discord_api.redact_token(str(e))
            
            try:
                permissions = client.check_bot_permissions(guild_id)
                result["permissions"] = permissions
                result["missing_permissions"] = [p for p, has in permissions.items() if not has]
            except Exception as e:
                result["permissions_error"] = discord_api.redact_token(str(e))
    else:
        result["guild_id"] = guild_id
    
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("=== ATLAS Discord Manager - Inspect ===")
        print(f"Bot token set: {result['bot_token_set']}")
        if result.get("bot"):
            print(f"Bot: {result['bot'].get('username')} ({result['bot'].get('id')})")
        if result.get('hermes_env', {}).get('found'):
            print("Hermes .env found (read-only fallback)")
        if result.get('guild'):
            print(f"Guild: {result['guild'].get('name')} ({result['guild'].get('id')})")
        print(f"Channels: {len(result['channels'])}")
        print(f"Missing permissions: {', '.join(result['missing_permissions']) or 'None'}")
    
    return 0


def cmd_provision(args) -> int:
    """Provision categories, channels, permissions."""
    result = provision.run_provision(
        apply=args.apply,
        dry_run=args.dry_run or not args.apply,
    )
    
    if args.json and isinstance(result, int):
        print(json.dumps({"exit_code": result}, indent=2))
    
    return result


def cmd_sync_dashboards(args) -> int:
    """Sync dashboards to Discord channels."""
    result = dashboard.run_dashboards(
        dry_run=args.dry_run,
        force=args.force,
    )
    
    if "error" in result:
        print(f"Error: {result['error']}")
        return 1
    
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"Updated: {len(result.get('updated', []))}")
        print(f"Skipped: {len(result.get('skipped', []))}")
        if result.get('errors'):
            print(f"Errors: {len(result['errors'])}")
            for e in result['errors']:
                print(f"  {e}")
    
    return 0 if not result.get('errors') else 1


def cmd_emit_log(args) -> int:
    """Emit a log event to Discord."""
    success = logger.log_event(
        event_type=args.type,
        task_id=args.task_id or "UNSET",
        actor=args.actor or "system",
        status=args.status or "pending",
        summary=args.summary,
        dry_run=args.dry_run,
    )
    
    if args.json:
        print(json.dumps({"success": success}, indent=2))
    else:
        if success:
            print(f"Log emitted: {args.type}")
        else:
            print("Log failed")
    
    return 0 if success else 1


def cmd_route_prompt(args) -> int:
    """Route a prompt to Hermes."""
    result = prompt_router.route_prompt(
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
    
    return 0 if result.get("success", False) else 1


def cmd_hermes_snippet(args) -> int:
    """Print recommended Hermes config.yaml snippet."""
    snippet = prompt_router.generate_hermes_config_snippet()
    print(snippet)
    return 0


def cmd_run_daemon(args) -> int:
    """Run continuous daemon loop."""
    config = load_config()
    
    if not config.get("DISCORD_BOT_TOKEN"):
        print("Error: DISCORD_BOT_TOKEN not set")
        return 1
    
    if not config.get("DISCORD_GUILD_ID"):
        print("Error: DISCORD_GUILD_ID not set")
        return 1
    
    interval = args.interval or 30
    max_cycles = args.max_cycles or None
    dry_run = args.dry_run
    
    print(f"=== ATLAS Discord Manager Daemon ===")
    print(f"Interval: {interval}s, Max cycles: {max_cycles or 'unlimited'}")
    
    cycle = 0
    backoff = 1.0
    max_backoff = 60.0
    
    try:
        while True:
            if max_cycles and cycle >= max_cycles:
                print("Max cycles reached, exiting")
                break
            
            cycle += 1
            print(f"\n[Cycle {cycle}] {datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')}")
            
            try:
                # Poll prompt channels
                poll_result = prompt_router.poll_prompt_channels(dry_run=dry_run)
                if "error" not in poll_result:
                    print(f"  Poll: {len(poll_result.get('new_prompts', []))} new prompts")
                    if poll_result.get('new_prompts') and not dry_run:
                        for p in poll_result['new_prompts']:
                            prompt_router.route_prompt(
                                channel=p.get('channel', ''),
                                user_id=p.get('author_id', ''),
                                prompt=p.get('content', ''),
                                dry_run=False,
                                message_id=p.get('message_id'),
                            )
                else:
                    print(f"  Poll error: {poll_result.get('error')}")
                
                # Flush offline queue
                try:
                    log_client = logger.DiscordLogger()
                    flush_result = log_client.flush_offline_queue()
                    print(f"  Offline flush: {flush_result}")
                except Exception as e:
                    print(f"  Offline flush error: {str(e)}")
                
                # Sync dashboards
                dash_result = dashboard.run_dashboards(dry_run=dry_run)
                if "error" in dash_result:
                    print(f"  Dashboard sync error: {dash_result['error']}")
                else:
                    print(f"  Dashboards: {len(dash_result.get('updated', []))} updated")
                
                backoff = 1.0  # Reset backoff on success
                
            except Exception as e:
                print(f"  Cycle error: {str(e)}")
                print(f"  Retrying in {backoff}s...")
                time.sleep(backoff)
                backoff = min(backoff * 2, max_backoff)
                continue
            
            time.sleep(interval)
    
    except KeyboardInterrupt:
        print("\nDaemon interrupted, shutting down gracefully...")
    
    return 0


def main():
    parser = argparse.ArgumentParser(
        prog="atlas-discord",
        description="ATLAS Discord Manager CLI",
    )
    
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # inspect
    p_inspect = subparsers.add_parser("inspect", help="Inspect current state")
    p_inspect.add_argument("--json", action="store_true", help="Output as JSON")
    p_inspect.set_defaults(func=cmd_inspect)
    
    # provision
    p_prov = subparsers.add_parser("provision", help="Provision channels")
    p_prov.add_argument("--apply", action="store_true", help="Apply changes")
    p_prov.add_argument("--dry-run", action="store_true", help="Plan only")
    p_prov.add_argument("--json", action="store_true", help="Output as JSON")
    p_prov.set_defaults(func=cmd_provision)
    
    # sync-dashboards
    p_sync = subparsers.add_parser("sync-dashboards", help="Sync dashboard channels")
    p_sync.add_argument("--dry-run", action="store_true", help="Plan only")
    p_sync.add_argument("--force", action="store_true", help="Force update all")
    p_sync.add_argument("--json", action="store_true", help="Output as JSON")
    p_sync.set_defaults(func=cmd_sync_dashboards)
    
    # emit-log
    p_log = subparsers.add_parser("emit-log", help="Emit a log event")
    p_log.add_argument("--type", required=True, choices=["task", "coding", "agent", "review", "qa", "error"])
    p_log.add_argument("--summary", required=True)
    p_log.add_argument("--task-id", default="UNSET")
    p_log.add_argument("--actor", default="system")
    p_log.add_argument("--status", default="pending")
    p_log.add_argument("--dry-run", action="store_true")
    p_log.add_argument("--json", action="store_true")
    p_log.set_defaults(func=cmd_emit_log)
    
    # route-prompt
    p_route = subparsers.add_parser("route-prompt", help="Route a prompt")
    p_route.add_argument("--channel", required=True)
    p_route.add_argument("--user-id", required=True)
    p_route.add_argument("--prompt", required=True)
    p_route.add_argument("--dry-run", action="store_true")
    p_route.add_argument("--json", action="store_true")
    p_route.set_defaults(func=cmd_route_prompt)
    
    # hermes-snippet
    p_hermes = subparsers.add_parser("hermes-snippet", help="Print Hermes config snippet")
    p_hermes.set_defaults(func=cmd_hermes_snippet)
    
    # run-daemon
    p_daemon = subparsers.add_parser("run-daemon", help="Run continuous daemon")
    p_daemon.add_argument("--interval", type=int, default=30, help="Poll interval in seconds")
    p_daemon.add_argument("--max-cycles", type=int, default=None, help="Max cycles before exit")
    p_daemon.add_argument("--dry-run", action="store_true", help="No Discord writes")
    p_daemon.set_defaults(func=cmd_run_daemon)
    
    args = parser.parse_args()
    
    exit_code = args.func(args)
    exit(exit_code)


if __name__ == "__main__":
    main()