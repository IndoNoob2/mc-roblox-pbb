"""
Provision Discord categories and channels per blueprint.json.
Idempotent: creates only missing resources, never deletes.
"""

import json
import os
from typing import Any, Dict, List, Optional

try:
    from . import discord_api
except ImportError:
    import discord_api

DiscordClient = discord_api.DiscordClient
is_valid_snowflake = discord_api.is_valid_snowflake
load_config = discord_api.load_config
redact_token = discord_api.redact_token


MANAGER_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_blueprint() -> Dict[str, Any]:
    """Load the channel blueprint configuration."""
    blueprint_path = os.path.join(MANAGER_ROOT, "config", "blueprint.json")
    with open(blueprint_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_channel_map(channel_map: Dict[str, str]) -> str:
    """Persist channel name -> ID map to state/channel_map.json."""
    state_dir = os.path.join(MANAGER_ROOT, "state")
    os.makedirs(state_dir, exist_ok=True)
    path = os.path.join(state_dir, "channel_map.json")
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(channel_map, f, indent=2, sort_keys=True)
    return path


def resolve_guild_id(client: DiscordClient, configured_guild_id: Optional[str]) -> Optional[str]:
    """Return configured guild_id or auto-discover when bot is in exactly one guild."""
    if configured_guild_id and is_valid_snowflake(configured_guild_id):
        return configured_guild_id
    guilds = client.get_guilds()
    if len(guilds) == 1 and is_valid_snowflake(guilds[0].get("id", "")):
        return guilds[0]["id"]
    return None


def get_or_find_channel(channels: List[Dict], name: str) -> Optional[Dict]:
    """Find channel by name (case-insensitive) or return None."""
    name_lower = name.lower()
    for channel in channels:
        if channel.get("name", "").lower() == name_lower:
            return channel
    return None


def get_or_find_category(channels: List[Dict], name: str) -> Optional[Dict]:
    """Find category by name (case-insensitive) or return None."""
    name_lower = name.lower()
    for channel in channels:
        if (
            channel.get("name", "").lower() == name_lower
            and channel.get("type") == 4  # Category type
        ):
            return channel
    return None


def _normalize_overwrite_type(raw_type: Any) -> int:
    """Convert overwrite type to Discord API v10 int (0=role, 1=member)."""
    if isinstance(raw_type, int):
        return raw_type
    return 0 if str(raw_type).lower() == "role" else 1


def build_permission_overwrites(
    template: Dict,
    bot_id: str,
    authorized_users: List[str],
    guild_id: Optional[str] = None,
) -> List[Dict[str, Any]]:
    """Build Discord API v10 permission overwrites from template."""
    overwrites = []
    
    for overwrite in template.get("overwrites", []):
        type_int = _normalize_overwrite_type(overwrite.get("type", 0))
        overwrite_id = overwrite.get("id", "")
        allow_str = str(int(overwrite.get("allow", 0)))
        deny_str = str(int(overwrite.get("deny", 0)))
        
        if overwrite_id == "@everyone":
            if not guild_id or not is_valid_snowflake(guild_id):
                continue
            overwrite_id = guild_id
            type_int = 0
        elif overwrite_id == "${BOT_ID}":
            overwrite_id = bot_id
            type_int = 1
        elif overwrite_id == "${AUTHORIZED_USERS}":
            for user_id in authorized_users:
                if not is_valid_snowflake(user_id):
                    continue
                overwrites.append({
                    "id": user_id,
                    "allow": allow_str,
                    "deny": deny_str,
                    "type": 1,
                })
            continue
        
        if not is_valid_snowflake(overwrite_id):
            continue
        
        overwrites.append({
            "id": overwrite_id,
            "allow": allow_str,
            "deny": deny_str,
            "type": type_int,
        })
    
    return overwrites


def provision_channels(
    client: DiscordClient,
    guild_id: str,
    blueprint: Dict[str, Any],
    dry_run: bool = False,
) -> Dict[str, Any]:
    """
    Provision categories and channels per blueprint.
    Idempotent: creates only missing resources.
    Returns dict with created, already_existed, and errors.
    """
    if not is_valid_snowflake(guild_id):
        raise ValueError(f"Invalid guild_id: {guild_id}")
    
    result = {
        "created": [],
        "already_existed": [],
        "errors": [],
    }
    
    # Get existing channels
    existing_channels = client.get_guild_channels(guild_id)
    
    # Get bot info for permission templates
    me = client.get_me()
    bot_id = me.get("id")
    
    # Parse authorized users
    config = load_config()
    allowed_users_str = config.get("DISCORD_ALLOWED_USERS", "")
    authorized_users = [
        u.strip() for u in allowed_users_str.split(",")
        if u.strip() and is_valid_snowflake(u.strip())
    ]
    
    # Process categories
    for category_name, category_data in blueprint.get("categories", {}).items():
        # Find or create category
        existing_category = get_or_find_category(existing_channels, category_name)
        
        if existing_category:
            result["already_existed"].append({
                "type": "category",
                "name": category_name,
                "id": existing_category["id"],
            })
            category_id = existing_category["id"]
        else:
            if not dry_run:
                try:
                    category = client.create_channel(
                        guild_id=guild_id,
                        name=category_name,
                        channel_type=4,  # Category
                    )
                    category_id = category.get("id")
                    result["created"].append({
                        "type": "category",
                        "name": category_name,
                        "id": category_id,
                    })
                except Exception as e:
                    result["errors"].append({
                        "type": "category",
                        "name": category_name,
                        "error": str(e),
                    })
                    continue
            else:
                result["created"].append({
                    "type": "category",
                    "name": category_name,
                    "id": "DRY_RUN_WOULD_CREATE",
                })
                category_id = "DRY_RUN_WOULD_CREATE"
        
        # Create channels under this category
        for channel_name in category_data.get("channels", []):
            existing_channel = get_or_find_channel(existing_channels, channel_name)
            
            if existing_channel:
                result["already_existed"].append({
                    "type": "channel",
                    "name": channel_name,
                    "id": existing_channel["id"],
                })
            else:
                # Determine channel type and permission template
                if "PROMPT CENTER" in category_name:
                    channel_type = 0  # Text
                    template_name = "prompt_channel"
                elif "DASHBOARD" in category_name:
                    channel_type = 0  # Text
                    template_name = "dashboard_channel"
                elif "OUTPUT LOGS" in category_name:
                    channel_type = 0  # Text
                    template_name = "log_channel"
                else:
                    channel_type = 0  # Text
                    template_name = "log_channel"
                
                if not dry_run:
                    try:
                        # Get permission template
                        perm_template = blueprint.get("permission_templates", {}).get(template_name, {})
                        
                        # Build overwrites
                        overwrites = build_permission_overwrites(
                            perm_template,
                            bot_id,
                            authorized_users,
                            guild_id=guild_id,
                        )
                        
                        # Create channel
                        channel = client.create_channel(
                            guild_id=guild_id,
                            name=channel_name,
                            channel_type=channel_type,
                            parent_id=category_id,
                            permission_overwrites=overwrites if overwrites else None,
                        )
                        result["created"].append({
                            "type": "channel",
                            "name": channel_name,
                            "id": channel.get("id"),
                        })
                    except Exception as e:
                        result["errors"].append({
                            "type": "channel",
                            "name": channel_name,
                            "error": redact_token(str(e)),
                        })
                else:
                    result["created"].append({
                        "type": "channel",
                        "name": channel_name,
                        "id": "DRY_RUN_WOULD_CREATE",
                    })
    
    # Persist channel_map on live apply
    if not dry_run:
        channel_map: Dict[str, str] = {}
        for item in result["already_existed"] + result["created"]:
            if item["type"] == "channel" and is_valid_snowflake(item.get("id", "")):
                channel_map[item["name"]] = item["id"]
        if channel_map:
            save_channel_map(channel_map)
    
    return result


def run_provision(apply: bool = False, dry_run: bool = False) -> int:
    """
    Main entry point for provisioning.
    Returns 0 on success, 1 on failure.
    """
    effective_dry_run = dry_run or not apply
    config = load_config()
    
    # Validate required config
    bot_token = config.get("DISCORD_BOT_TOKEN")
    if not bot_token:
        print("Error: DISCORD_BOT_TOKEN not set")
        return 1
    
    client = DiscordClient(bot_token)
    
    guild_id = resolve_guild_id(client, config.get("DISCORD_GUILD_ID"))
    if not guild_id:
        print("Error: DISCORD_GUILD_ID not set and could not auto-discover a single guild")
        return 1
    
    # Load blueprint
    blueprint = load_blueprint()
    
    # Pre-check permissions
    print("Checking bot permissions...")
    permissions = client.check_bot_permissions(guild_id)
    missing = [p for p, has in permissions.items() if not has]
    
    if missing:
        print(f"Missing required permissions: {', '.join(missing)}")
        if not effective_dry_run:
            print("Provisioning aborted (grant missing least-privilege permissions, NOT Administrator).")
            return 1
        print("[DRY RUN] Continuing plan preview despite missing permissions.")
    else:
        print("Bot has all required permissions.")
    
    if effective_dry_run:
        print("\n[DRY RUN] Planning actions only - no changes will be made.")
    
    print(f"\nProvisioning for guild {guild_id}...")
    result = provision_channels(client, guild_id, blueprint, dry_run=effective_dry_run)
    
    # Print summary
    print(f"\n=== Provisioning Summary ===")
    print(f"Created: {len(result['created'])}")
    for item in result['created']:
        print(f"  + {item['type'].upper()}: {item['name']} (ID: {item['id']})")
    
    print(f"Already existed: {len(result['already_existed'])}")
    for item in result['already_existed']:
        print(f"  = {item['type'].upper()}: {item['name']} (ID: {item['id']})")
    
    if result['errors']:
        print(f"Errors: {len(result['errors'])}")
        for err in result['errors']:
            print(f"  ! {err['type'].upper()}: {err['name']} - {err['error']}")
    
    if result['errors']:
        return 1
    
    return 0


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Provision Discord channels")
    parser.add_argument("--apply", action="store_true", help="Apply changes (default: dry-run)")
    parser.add_argument("--dry-run", action="store_true", help="Plan only, no changes")
    args = parser.parse_args()
    
    exit_code = run_provision(apply=args.apply, dry_run=args.dry_run)
    exit(exit_code)