"""
Discord API client using only Python 3 stdlib (urllib).
Rate-limit handling, exponential backoff, no external dependencies.
"""

import json
import os
import re
import time
import urllib.request
import urllib.error
import uuid
from typing import Any, Dict, List, Optional


# Discord API v10 permission bitmasks (least-privilege; ADMINISTRATOR never required)
PERM_ADMINISTRATOR = 1 << 3          # 8
PERM_MANAGE_CHANNELS = 1 << 4        # 16
PERM_VIEW_CHANNEL = 1 << 10          # 1024
PERM_SEND_MESSAGES = 1 << 11         # 2048
PERM_MANAGE_MESSAGES = 1 << 13       # 8192
PERM_EMBED_LINKS = 1 << 14           # 16384
PERM_READ_MESSAGE_HISTORY = 1 << 16  # 65536
PERM_MANAGE_ROLES = 1 << 28          # 268435456

REQUIRED_PROVISION_PERMISSIONS = {
    "MANAGE_CHANNELS": PERM_MANAGE_CHANNELS,
    "MANAGE_ROLES": PERM_MANAGE_ROLES,
    "VIEW_CHANNEL": PERM_VIEW_CHANNEL,
    "SEND_MESSAGES": PERM_SEND_MESSAGES,
    "EMBED_LINKS": PERM_EMBED_LINKS,
    "READ_MESSAGE_HISTORY": PERM_READ_MESSAGE_HISTORY,
}

# Snowflake ID pattern: 1-20 digits, no leading zeros
SNOWFLAKE_PATTERN = re.compile(r'^[1-9][0-9]{0,19}$')


def is_valid_snowflake(value: Any) -> bool:
    """Validate Discord snowflake ID."""
    return isinstance(value, str) and bool(SNOWFLAKE_PATTERN.match(value))


class DiscordClient:
    """Discord API v10 client using urllib.request."""
    
    BASE_URL = "https://discord.com/api/v10"
    
    def __init__(self, token: str):
        """Initialize with bot token. Token is never logged."""
        self._token = token
    
    def __repr__(self) -> str:
        """Return string representation without exposing token."""
        return "<DiscordClient token=***REDACTED***>"
    
    def _build_url(self, endpoint: str) -> str:
        """Build full URL for endpoint."""
        return f"{self.BASE_URL}{endpoint}"
    
    def _build_headers(self, content_type: str = "application/json") -> Dict[str, str]:
        """Build request headers with authorization."""
        return {
            "Authorization": f"Bot {self._token}",
            "Content-Type": content_type,
            "User-Agent": "ATLAS-DiscordManager/1.0 (+https://discord.com)",
        }
    
    def _request(
        self,
        method: str,
        endpoint: str,
        data: Optional[Dict[str, Any]] = None,
        timeout: float = 30.0,
        raw_body: Optional[bytes] = None,
        content_type: str = "application/json",
    ) -> Dict[str, Any]:
        """
        Make HTTP request to Discord API.
        Handles 429 rate limits with Retry-After header.
        Exponential backoff on 5xx, URLError, TimeoutError.
        """
        url = self._build_url(endpoint)
        headers = self._build_headers(content_type=content_type)
        
        retry_count = 0
        max_retries = 5
        base_delay = 1.0
        
        while retry_count <= max_retries:
            try:
                if raw_body is not None:
                    req_body = raw_body
                else:
                    req_body = json.dumps(data).encode('utf-8') if data else None
                
                request = urllib.request.Request(
                    url,
                    data=req_body,
                    headers=headers,
                    method=method,
                )
                
                with urllib.request.urlopen(request, timeout=timeout) as response:
                    response_body = response.read().decode('utf-8')
                    if response_body:
                        return json.loads(response_body)
                    return {}
                    
            except urllib.error.HTTPError as e:
                # Rate limit handling
                if e.code == 429:
                    retry_after = float(e.headers.get('Retry-After', 1.0))
                    time.sleep(retry_after)
                    retry_count += 1
                    continue
                
                # Server errors - exponential backoff
                if 500 <= e.code < 600:
                    if retry_count < max_retries:
                        delay = base_delay * (2 ** retry_count)
                        time.sleep(delay)
                        retry_count += 1
                        continue
                    raise
                
                # Other HTTP errors - attach Discord validation body (redacted) before raising
                try:
                    err_body = e.read().decode('utf-8', errors='replace').strip()
                    if err_body:
                        safe_body = redact_token(err_body) or err_body
                        if self._token:
                            safe_body = safe_body.replace(self._token, "[REDACTED]")
                        e.msg = f"{e.msg} | {safe_body[:500]}"
                except Exception:
                    pass
                raise
                
            except (urllib.error.URLError, TimeoutError) as e:
                # Network errors - exponential backoff
                if retry_count < max_retries:
                    delay = base_delay * (2 ** retry_count)
                    time.sleep(delay)
                    retry_count += 1
                    continue
                raise
                
            except json.JSONDecodeError:
                # Invalid JSON response
                raise
        
        raise RuntimeError(f"Max retries exceeded after {retry_count} attempts")
    
    def get_me(self) -> Dict[str, Any]:
        """Get current bot user."""
        return self._request("GET", "/users/@me")
    
    def get_application(self) -> Dict[str, Any]:
        """Get bot application info."""
        return self._request("GET", "/oauth2/applications/@me")
    
    def get_guilds(self) -> List[Dict[str, Any]]:
        """Get guilds the bot is in."""
        return self._request("GET", "/users/@me/guilds")
    
    def get_guild(self, guild_id: str) -> Dict[str, Any]:
        """Get guild info."""
        if not is_valid_snowflake(guild_id):
            raise ValueError(f"Invalid guild_id: {guild_id}")
        return self._request("GET", f"/guilds/{guild_id}")
    
    def get_guild_channels(self, guild_id: str) -> List[Dict[str, Any]]:
        """Get all channels in a guild."""
        if not is_valid_snowflake(guild_id):
            raise ValueError(f"Invalid guild_id: {guild_id}")
        return self._request("GET", f"/guilds/{guild_id}/channels")
    
    def get_guild_roles(self, guild_id: str) -> List[Dict[str, Any]]:
        """Get all roles in a guild."""
        if not is_valid_snowflake(guild_id):
            raise ValueError(f"Invalid guild_id: {guild_id}")
        return self._request("GET", f"/guilds/{guild_id}/roles")
    
    def create_channel(
        self,
        guild_id: str,
        name: str,
        channel_type: int,
        parent_id: Optional[str] = None,
        permission_overwrites: Optional[List[Dict[str, Any]]] = None,
    ) -> Dict[str, Any]:
        """Create a new channel in a guild."""
        if not is_valid_snowflake(guild_id):
            raise ValueError(f"Invalid guild_id: {guild_id}")
        
        payload = {
            "name": name,
            "type": channel_type,
        }
        
        if parent_id:
            if not is_valid_snowflake(parent_id):
                raise ValueError(f"Invalid parent_id: {parent_id}")
            payload["parent_id"] = parent_id
        
        if permission_overwrites:
            payload["permission_overwrites"] = permission_overwrites
        
        return self._request("POST", f"/guilds/{guild_id}/channels", data=payload)
    
    def edit_channel_permissions(
        self,
        channel_id: str,
        overwrite_id: str,
        allow: int,
        deny: int,
        type_: Any,
    ) -> None:
        """Edit channel permission overwrite (type: 0=role, 1=member)."""
        if not is_valid_snowflake(channel_id):
            raise ValueError(f"Invalid channel_id: {channel_id}")
        if not is_valid_snowflake(overwrite_id):
            raise ValueError(f"Invalid overwrite_id: {overwrite_id}")
        
        if isinstance(type_, str):
            type_int = 0 if type_.lower() == "role" else 1
        else:
            type_int = int(type_)
        
        payload = {
            "id": overwrite_id,
            "allow": str(int(allow)),
            "deny": str(int(deny)),
            "type": type_int,
        }
        
        self._request("PUT", f"/channels/{channel_id}/permissions/{overwrite_id}", data=payload)
    
    def send_message(
        self,
        channel_id: str,
        content: Optional[str] = None,
        embed: Optional[Dict[str, Any]] = None,
        embeds: Optional[List[Dict[str, Any]]] = None,
    ) -> Dict[str, Any]:
        """Send a message to a channel (Discord API v10 embeds array)."""
        if not is_valid_snowflake(channel_id):
            raise ValueError(f"Invalid channel_id: {channel_id}")
        
        payload: Dict[str, Any] = {}
        if content:
            payload["content"] = content
        if embeds:
            payload["embeds"] = embeds
        elif embed:
            payload["embeds"] = [embed]
        
        return self._request("POST", f"/channels/{channel_id}/messages", data=payload)

    def send_message_with_file(
        self,
        channel_id: str,
        filename: str,
        file_bytes: bytes,
        content: Optional[str] = None,
        file_content_type: str = "text/plain; charset=utf-8",
    ) -> Dict[str, Any]:
        """Send a Discord message with a single file attachment via multipart/form-data."""
        if not is_valid_snowflake(channel_id):
            raise ValueError(f"Invalid channel_id: {channel_id}")

        safe_name = re.sub(r'[^A-Za-z0-9._-]', '_', os.path.basename(filename or "output.txt")) or "output.txt"
        boundary = f"----ATLASDiscordBoundary{uuid.uuid4().hex}"
        crlf = b"\r\n"
        parts: List[bytes] = []

        if content:
            payload_json = json.dumps({"content": content[:2000]}).encode("utf-8")
            parts.append(
                f"--{boundary}\r\n"
                f'Content-Disposition: form-data; name="payload_json"\r\n'
                f"Content-Type: application/json\r\n\r\n".encode("utf-8")
                + payload_json
                + crlf
            )

        parts.append(
            f"--{boundary}\r\n"
            f'Content-Disposition: form-data; name="files[0]"; filename="{safe_name}"\r\n'
            f"Content-Type: {file_content_type}\r\n\r\n".encode("utf-8")
            + file_bytes
            + crlf
        )
        parts.append(f"--{boundary}--\r\n".encode("utf-8"))
        body = b"".join(parts)

        return self._request(
            "POST",
            f"/channels/{channel_id}/messages",
            raw_body=body,
            content_type=f"multipart/form-data; boundary={boundary}",
        )
    
    def edit_message(
        self,
        channel_id: str,
        message_id: str,
        content: Optional[str] = None,
        embed: Optional[Dict[str, Any]] = None,
        embeds: Optional[List[Dict[str, Any]]] = None,
    ) -> Dict[str, Any]:
        """Edit an existing message (Discord API v10 embeds array)."""
        if not is_valid_snowflake(channel_id):
            raise ValueError(f"Invalid channel_id: {channel_id}")
        if not is_valid_snowflake(message_id):
            raise ValueError(f"Invalid message_id: {message_id}")
        
        payload: Dict[str, Any] = {}
        if content is not None:
            payload["content"] = content
        if embeds is not None:
            payload["embeds"] = embeds
        elif embed is not None:
            payload["embeds"] = [embed]
        
        return self._request("PATCH", f"/channels/{channel_id}/messages/{message_id}", data=payload)
    
    def get_messages(self, channel_id: str, limit: int = 100) -> List[Dict[str, Any]]:
        """Get recent messages from a channel."""
        if not is_valid_snowflake(channel_id):
            raise ValueError(f"Invalid channel_id: {channel_id}")
        return self._request("GET", f"/channels/{channel_id}/messages?limit={limit}")
    
    def check_bot_permissions(self, guild_id: str) -> Dict[str, bool]:
        """
        Check if bot has required permissions in guild.
        Returns dict of permission -> has_permission.
        Never requires ADMINISTRATOR.
        """
        if not is_valid_snowflake(guild_id):
            raise ValueError(f"Invalid guild_id: {guild_id}")
        
        # Get bot's member info
        me = self.get_me()
        bot_id = me.get("id")
        
        # Get guild member for this bot
        try:
            member = self._request("GET", f"/guilds/{guild_id}/members/{bot_id}")
        except urllib.error.HTTPError as e:
            if e.code == 404:
                raise RuntimeError(f"Bot is not a member of guild {guild_id}")
            raise
        
        # Effective roles include @everyone (role_id == guild_id) plus assigned roles
        effective_role_ids = set(member.get("roles", [])) | {guild_id}
        
        # Get all roles in guild
        roles = self.get_guild_roles(guild_id)
        role_dict = {r["id"]: r for r in roles}
        
        # Calculate combined permissions (Discord API returns permissions as decimal string)
        admin_role = False
        combined_permissions = 0
        
        for role_id in effective_role_ids:
            role = role_dict.get(role_id)
            if not role:
                continue
            perms = int(role.get("permissions", 0))
            if perms & PERM_ADMINISTRATOR:
                admin_role = True
                break
            combined_permissions |= perms
        
        # Check if owner
        guild = self.get_guild(guild_id)
        if guild.get("owner_id") == bot_id:
            admin_role = True
        
        # Check each required permission
        result = {}
        for perm_name, perm_bit in REQUIRED_PROVISION_PERMISSIONS.items():
            result[perm_name] = True if admin_role else bool(combined_permissions & perm_bit)
        
        return result


def get_hermes_env_path(path: Optional[str] = None) -> str:
    """Resolve Hermes .env file path (read-only fallback)."""
    if path:
        return path
    env_override = os.environ.get("HERMES_ENV_PATH")
    if env_override:
        return env_override
    return os.path.join(
        os.environ.get("LOCALAPPDATA", ""),
        "hermes",
        ".env",
    )


def load_config() -> Dict[str, Optional[str]]:
    """Load Discord configuration from environment and optional Hermes .env fallback.
    
    Priority: env vars first, then read-only fallback to HERMES_ENV_PATH or %LOCALAPPDATA%\\hermes\\.env
    """
    config = {
        "DISCORD_BOT_TOKEN": os.environ.get("DISCORD_BOT_TOKEN"),
        "DISCORD_ALLOWED_USERS": os.environ.get("DISCORD_ALLOWED_USERS"),
        "DISCORD_GUILD_ID": os.environ.get("DISCORD_GUILD_ID"),
        "DISCORD_HOME_CHANNEL": os.environ.get("DISCORD_HOME_CHANNEL"),
        "HERMES_ENV_PATH": get_hermes_env_path(),
    }
    
    # Fallback to Hermes .env if any value missing (read-only, never modify)
    if not all(config[k] for k in ("DISCORD_BOT_TOKEN", "DISCORD_ALLOWED_USERS", "DISCORD_GUILD_ID", "DISCORD_HOME_CHANNEL")):
        hermes_env = _load_hermes_env(config["HERMES_ENV_PATH"])
        if hermes_env:
            for key in ("DISCORD_BOT_TOKEN", "DISCORD_ALLOWED_USERS", "DISCORD_GUILD_ID", "DISCORD_HOME_CHANNEL"):
                if not config[key]:
                    config[key] = hermes_env.get(key)
    
    return config


def _load_hermes_env(path: Optional[str] = None) -> Dict[str, str]:
    """
    Read Hermes .env file (read-only, never modify).
    Returns dict of key=value pairs.
    """
    env_path = get_hermes_env_path(path)
    
    if not env_path or not os.path.isfile(env_path):
        return {}
    
    result = {}
    try:
        with open(env_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                if '=' in line:
                    key, value = line.split('=', 1)
                    val = value.strip()
                    if len(val) >= 2 and val[0] == val[-1] and val[0] in ("'", '"'):
                        val = val[1:-1]
                    result[key.strip()] = val
    except Exception:
        pass
    
    return result


def redact_token(text: Optional[str]) -> Optional[str]:
    """Redact Discord token from text for safe logging."""
    if not text:
        return text
    return re.sub(r'Bot [A-Za-z0-9_.-]{20,}', '[REDACTED]', text)