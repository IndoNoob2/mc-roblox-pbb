"""
Test suite for ATLAS Discord Manager.
Covers Snowflake validation, Discord v10 permissions, idempotent provisioning,
fail-closed prompt routing & polling, dashboard SHA-256 change detection,
structured logging, offline queue, and real collectors smoke tests.
"""

import json
import os
import pathlib
import sys
import tempfile
import unittest
from unittest.mock import MagicMock, patch

# Add scripts to path
scripts_dir = pathlib.Path(__file__).parent.parent / "scripts"
sys.path.insert(0, str(scripts_dir))


class TestSnowflakeValidation(unittest.TestCase):
    """Test Snowflake ID validation and token redaction."""

    def setUp(self):
        from discord_api import DiscordClient, is_valid_snowflake, redact_token

        self.is_valid_snowflake = is_valid_snowflake
        self.DiscordClient = DiscordClient
        self.redact_token = redact_token

    def test_valid_snowflake(self):
        """Valid Discord snowflake IDs."""
        self.assertTrue(self.is_valid_snowflake("123456789012345678"))
        self.assertTrue(self.is_valid_snowflake("999999999999999999"))
        self.assertTrue(self.is_valid_snowflake("1"))

    def test_invalid_snowflake(self):
        """Invalid Snowflake IDs."""
        self.assertFalse(self.is_valid_snowflake("0123456789"))
        self.assertFalse(self.is_valid_snowflake("abc"))
        self.assertFalse(self.is_valid_snowflake(""))
        self.assertFalse(self.is_valid_snowflake("123456789012345678901"))
        self.assertFalse(self.is_valid_snowflake(None))

    def test_token_redaction(self):
        """Token redaction in repr and logs."""
        fake_token = "MTIzNDU2Nzg5MDEyMzQ1Njc4.GhIjKl.MnOpQrStUvWxYz0123456789"
        client = self.DiscordClient(fake_token)

        repr_str = repr(client)
        self.assertIn("***REDACTED***", repr_str)
        self.assertNotIn("MTIzNDU2", repr_str)

        text = f"Auth failed for Bot {fake_token} on request"
        redacted = self.redact_token(text)
        self.assertIn("[REDACTED]", redacted)
        self.assertNotIn("MTIzNDU2", redacted)


class TestPermissionChecks(unittest.TestCase):
    """Test Discord API v10 permission bitmask calculations."""

    def setUp(self):
        from discord_api import (
            DiscordClient,
            PERM_ADMINISTRATOR,
            PERM_EMBED_LINKS,
            PERM_MANAGE_CHANNELS,
            PERM_MANAGE_MESSAGES,
            PERM_MANAGE_ROLES,
            PERM_READ_MESSAGE_HISTORY,
            PERM_SEND_MESSAGES,
            PERM_VIEW_CHANNEL,
        )

        self.client = DiscordClient("test_token")
        self.perms = {
            "ADMINISTRATOR": PERM_ADMINISTRATOR,
            "MANAGE_CHANNELS": PERM_MANAGE_CHANNELS,
            "VIEW_CHANNEL": PERM_VIEW_CHANNEL,
            "SEND_MESSAGES": PERM_SEND_MESSAGES,
            "MANAGE_MESSAGES": PERM_MANAGE_MESSAGES,
            "EMBED_LINKS": PERM_EMBED_LINKS,
            "READ_MESSAGE_HISTORY": PERM_READ_MESSAGE_HISTORY,
            "MANAGE_ROLES": PERM_MANAGE_ROLES,
        }

    def test_discord_v10_bitmask_constants(self):
        """Verify official Discord API v10 permission bit values."""
        self.assertEqual(self.perms["ADMINISTRATOR"], 8)
        self.assertEqual(self.perms["MANAGE_CHANNELS"], 16)
        self.assertEqual(self.perms["VIEW_CHANNEL"], 1024)
        self.assertEqual(self.perms["SEND_MESSAGES"], 2048)
        self.assertEqual(self.perms["MANAGE_MESSAGES"], 8192)
        self.assertEqual(self.perms["EMBED_LINKS"], 16384)
        self.assertEqual(self.perms["READ_MESSAGE_HISTORY"], 65536)
        self.assertEqual(self.perms["MANAGE_ROLES"], 268435456)

    def test_missing_manage_channels_and_roles(self):
        """Detect missing MANAGE_CHANNELS and MANAGE_ROLES while including @everyone."""
        guild_id = "1177515182759628800"
        everyone_perms = str(
            self.perms["VIEW_CHANNEL"]
            | self.perms["SEND_MESSAGES"]
            | self.perms["EMBED_LINKS"]
            | self.perms["READ_MESSAGE_HISTORY"]
        )
        with patch.object(self.client, "_request") as mock_req:
            mock_req.side_effect = [
                {"id": "1581006748167180492"},
                {"roles": ["1581007303199424512"], "user": {"id": "1581006748167180492"}},
                [
                    {"id": guild_id, "permissions": everyone_perms},
                    {"id": "1581007303199424512", "permissions": "0"},
                ],
                {"id": guild_id, "owner_id": "695959814735659076"},
            ]
            permissions = self.client.check_bot_permissions(guild_id)

        self.assertFalse(permissions["MANAGE_CHANNELS"])
        self.assertFalse(permissions["MANAGE_ROLES"])
        self.assertTrue(permissions["VIEW_CHANNEL"])
        self.assertTrue(permissions["SEND_MESSAGES"])
        self.assertTrue(permissions["EMBED_LINKS"])
        self.assertTrue(permissions["READ_MESSAGE_HISTORY"])

    def test_administrator_bypass(self):
        """ADMINISTRATOR permission grants all checks."""
        guild_id = "1177515182759628800"
        with patch.object(self.client, "_request") as mock_req:
            mock_req.side_effect = [
                {"id": "123"},
                {"roles": ["999"], "user": {"id": "123"}},
                [{"id": "999", "permissions": "8"}],
                {"id": guild_id, "owner_id": "789"},
            ]
            permissions = self.client.check_bot_permissions(guild_id)

        self.assertTrue(permissions["MANAGE_CHANNELS"])
        self.assertTrue(permissions["MANAGE_ROLES"])


class TestIdempotentProvisioning(unittest.TestCase):
    """Test idempotent channel provisioning and permission overwrite building."""

    def setUp(self):
        from provision import build_permission_overwrites, load_blueprint, provision_channels

        self.provision_channels = provision_channels
        self.load_blueprint = load_blueprint
        self.build_permission_overwrites = build_permission_overwrites

        self.client = MagicMock()
        self.client.get_me.return_value = {"id": "1581006748167180492"}
        self.client.get_guild_channels.return_value = []
        self.client.create_channel.return_value = {"id": "987654321098765432"}

    def test_create_missing_channels_skips_existing(self):
        """Create only missing channels, skip existing categories and channels."""
        blueprint = self.load_blueprint()

        existing_channels = [
            {"id": "1001", "name": "PROMPT CENTER", "type": 4},
            {"id": "1002", "name": "general-prompt", "type": 0, "parent_id": "1001"},
        ]
        self.client.get_guild_channels.return_value = existing_channels

        result = self.provision_channels(
            client=self.client,
            guild_id="1177515182759628800",
            blueprint=blueprint,
            dry_run=True,
        )

        skipped_names = {c["name"] for c in result["already_existed"]}
        created_names = {c["name"] for c in result["created"]}
        self.assertIn("PROMPT CENTER", skipped_names)
        self.assertIn("general-prompt", skipped_names)
        self.assertNotIn("PROMPT CENTER", created_names)
        self.assertNotIn("general-prompt", created_names)
        self.assertIn("coding-prompt", created_names)
        self.assertIn("DASHBOARD", created_names)
        self.assertIn("OUTPUT LOGS", created_names)
        self.assertEqual(self.client.create_channel.call_count, 0)

    def test_permission_overwrites_discord_v10_format(self):
        """Verify @everyone uses guild_id (type 0) and members use type 1 with string bitmasks."""
        blueprint = self.load_blueprint()
        template = blueprint["permission_templates"]["prompt_channel"]
        overwrites = self.build_permission_overwrites(
            template=template,
            bot_id="1581006748167180492",
            authorized_users=["695959814735659076"],
            guild_id="1177515182759628800",
        )
        everyone_ow = next(o for o in overwrites if o["id"] == "1177515182759628800")
        user_ow = next(o for o in overwrites if o["id"] == "695959814735659076")
        bot_ow = next(o for o in overwrites if o["id"] == "1581006748167180492")

        self.assertEqual(everyone_ow["type"], 0)
        self.assertIsInstance(everyone_ow["allow"], str)
        self.assertIsInstance(everyone_ow["deny"], str)
        self.assertEqual(user_ow["type"], 1)
        self.assertEqual(bot_ow["type"], 1)

    def test_dry_run_no_writes(self):
        """Dry run makes zero Discord writes."""
        blueprint = self.load_blueprint()

        self.provision_channels(
            client=self.client,
            guild_id="1177515182759628800",
            blueprint=blueprint,
            dry_run=True,
        )

        self.assertEqual(self.client.create_channel.call_count, 0)
        self.assertEqual(self.client.edit_channel_permissions.call_count, 0)

    def test_permission_missing_aborts_on_apply(self):
        """--apply aborts cleanly (exit 1) when required permissions are missing."""
        from provision import run_provision

        mock_client = MagicMock()
        mock_client.check_bot_permissions.return_value = {
            "MANAGE_CHANNELS": False,
            "MANAGE_ROLES": False,
            "VIEW_CHANNEL": True,
            "SEND_MESSAGES": True,
            "EMBED_LINKS": True,
            "READ_MESSAGE_HISTORY": True,
        }

        with patch("provision.load_config", return_value={
            "DISCORD_BOT_TOKEN": "test_token",
            "DISCORD_GUILD_ID": "1177515182759628800",
        }), patch("provision.DiscordClient", return_value=mock_client):
            exit_code = run_provision(apply=True, dry_run=False)

        self.assertEqual(exit_code, 1)
        self.assertEqual(mock_client.create_channel.call_count, 0)


class TestPromptRouting(unittest.TestCase):
    """Test fail-closed prompt routing, polling, and task persistence."""

    def setUp(self):
        from prompt_router import generate_task_id, is_authorized, poll_prompt_channels, route_prompt

        self.route_prompt = route_prompt
        self.is_authorized = is_authorized
        self.generate_task_id = generate_task_id
        self.poll_prompt_channels = poll_prompt_channels

    def test_fail_closed_empty_allowed_users(self):
        """Empty DISCORD_ALLOWED_USERS denies all users (fail-closed)."""
        with patch("prompt_router.load_config", return_value={"DISCORD_ALLOWED_USERS": ""}):
            self.assertFalse(self.is_authorized("695959814735659076"))

    def test_authorized_user_succeeds(self):
        """Authorized user gets task ID and context persisted."""
        with tempfile.TemporaryDirectory() as tmpdir:
            with patch("prompt_router.get_state_dir", return_value=tmpdir), \
                 patch("logger.get_state_dir", return_value=tmpdir), \
                 patch("logger.get_log_dir", return_value=os.path.join(tmpdir, "logs")), \
                 patch("prompt_router.load_config", return_value={
                     "DISCORD_BOT_TOKEN": "test",
                     "DISCORD_GUILD_ID": "1177515182759628800",
                     "DISCORD_ALLOWED_USERS": "695959814735659076",
                 }), \
                 patch("prompt_router.get_channel_map", return_value={"general-prompt": "123456"}), \
                 patch("prompt_router.get_blueprint", return_value={"channel_to_prompt_type": {"general-prompt": "general"}}), \
                 patch("prompt_router.route_prompt_to_hermes", return_value={"dispatched": False, "method": "queued", "message": "Queued"}):
                result = self.route_prompt(
                    channel="general-prompt",
                    user_id="695959814735659076",
                    prompt="Test prompt",
                    dry_run=False,
                )

            self.assertTrue(result.get("success"))
            self.assertIn("ATLAS-DISC-", result.get("task_id", ""))
            self.assertEqual(result.get("route_type"), "general")
            task_md = os.path.join(tmpdir, "tasks", f"{result['task_id']}.md")
            self.assertTrue(os.path.isfile(task_md))

    def test_unauthorized_user_rejected(self):
        """Unauthorized user rejected and error logged."""
        with tempfile.TemporaryDirectory() as tmpdir:
            with patch("prompt_router.get_state_dir", return_value=tmpdir), \
                 patch("logger.get_state_dir", return_value=tmpdir), \
                 patch("logger.get_log_dir", return_value=os.path.join(tmpdir, "logs")), \
                 patch("prompt_router.load_config", return_value={
                     "DISCORD_BOT_TOKEN": "test",
                     "DISCORD_GUILD_ID": "1177515182759628800",
                     "DISCORD_ALLOWED_USERS": "695959814735659076",
                 }):
                result = self.route_prompt(
                    channel="general-prompt",
                    user_id="999999999999999999",
                    prompt="Bad prompt",
                    dry_run=False,
                )

            self.assertFalse(result.get("success"))
            self.assertIn("Unauthorized", result.get("error", ""))
            self.assertTrue(result.get("logged", False))

    def test_poll_prompt_channels_enforces_auth(self):
        """Polling rejects unauthorized authors and keeps authorized ones."""
        mock_client = MagicMock()
        mock_client.get_messages.return_value = [
            {"id": "200", "content": "ok prompt", "author": {"id": "695959814735659076", "bot": False}, "timestamp": "2026-12-16T00:00:00Z"},
            {"id": "201", "content": "bad prompt", "author": {"id": "999999999999999999", "bot": False}, "timestamp": "2026-12-16T00:01:00Z"},
            {"id": "202", "content": "bot msg", "author": {"id": "1581006748167180492", "bot": True}, "timestamp": "2026-12-16T00:02:00Z"},
        ]
        with tempfile.TemporaryDirectory() as tmpdir:
            with patch("prompt_router.get_state_dir", return_value=tmpdir), \
                 patch("logger.get_state_dir", return_value=tmpdir), \
                 patch("logger.get_log_dir", return_value=os.path.join(tmpdir, "logs")), \
                 patch("prompt_router.load_config", return_value={
                     "DISCORD_BOT_TOKEN": "test",
                     "DISCORD_ALLOWED_USERS": "695959814735659076",
                 }), \
                 patch("prompt_router.DiscordClient", return_value=mock_client), \
                 patch("prompt_router.get_channel_map", return_value={"general-prompt": "123456"}):
                res = self.poll_prompt_channels(dry_run=True)

        self.assertEqual(len(res["new_prompts"]), 1)
        self.assertEqual(res["new_prompts"][0]["author_id"], "695959814735659076")
        self.assertEqual(len(res["rejected"]), 1)
        self.assertEqual(res["rejected"][0]["author_id"], "999999999999999999")

    def test_task_id_sequential(self):
        """Task IDs are sequential per UTC day: ATLAS-DISC-YYYYMMDD-NNN."""
        today = "20261216"
        with tempfile.TemporaryDirectory() as tmpdir:
            with patch("prompt_router.get_state_dir", return_value=tmpdir), \
                 patch("prompt_router._utc_now") as mock_now:
                mock_now.return_value.strftime.return_value = today
                task1 = self.generate_task_id()
                task2 = self.generate_task_id()

        self.assertEqual(task1, f"ATLAS-DISC-{today}-001")
        self.assertEqual(task2, f"ATLAS-DISC-{today}-002")

    def test_all_five_prompt_channels_route_types_preserved(self):
        """All 5 Prompt Center channels map to their exact route_type and preserve channel/message_id."""
        expected = {
            "general-prompt": "general",
            "coding-prompt": "coding",
            "asset-prompt": "asset",
            "bugfix-prompt": "bugfix",
            "review-prompt": "review",
        }
        channel_map = {ch: f"158245054382841059{i}" for i, ch in enumerate(expected)}
        mock_client = MagicMock()
        mock_client.send_message.return_value = {"id": "1582450543828499999"}
        with tempfile.TemporaryDirectory() as tmpdir:
            with patch("prompt_router.get_state_dir", return_value=tmpdir), \
                 patch("logger.get_state_dir", return_value=tmpdir), \
                 patch("logger.get_log_dir", return_value=os.path.join(tmpdir, "logs")), \
                 patch("prompt_router.load_config", return_value={
                     "DISCORD_BOT_TOKEN": "test_tok",
                     "DISCORD_ALLOWED_USERS": "695959814735659076",
                 }), \
                 patch("prompt_router.get_channel_map", return_value=channel_map), \
                 patch("prompt_router.get_blueprint", return_value={"channel_to_prompt_type": expected}):
                for idx, (ch_name, expected_type) in enumerate(expected.items()):
                    res = self.route_prompt(
                        channel=ch_name,
                        user_id="695959814735659076",
                        prompt=f"Prompt for {ch_name}",
                        dry_run=False,
                        message_id=f"158245698347729710{idx}",
                        client=mock_client,
                        dispatcher=lambda tid, p, rt, uid: {
                            "task_id": tid, "dispatched": True, "success": True,
                            "method": "hermes-cli", "exit_code": 0, "stdout": f"Done {rt}", "stderr": "",
                            "message": "ok",
                        },
                    )
                    self.assertTrue(res["success"])
                    self.assertTrue(res["executed"])
                    self.assertEqual(res["status"], "completed")
                    self.assertEqual(res["channel"], ch_name)
                    self.assertEqual(res["route_type"], expected_type)
                    self.assertEqual(res["message_id"], f"158245698347729710{idx}")

    def test_hermes_cli_dispatch_success_failure_and_timeout(self):
        """Hermes CLI uses safe arg array with spaces, marks completed only on exit 0 + output."""
        import subprocess
        from prompt_router import route_prompt_to_hermes

        win_exe = r"C:\Users\acer nitro 5\AppData\Local\hermes\bin\hermes.exe"
        ok_proc = MagicMock(returncode=0, stdout="ATLAS structure OK\n", stderr="")
        with patch("prompt_router.resolve_hermes_executable", return_value=win_exe), \
             patch("prompt_router.subprocess.run", return_value=ok_proc) as mock_run:
            res = route_prompt_to_hermes("ATLAS-DISC-20261216-001", "Inspect ATLAS", "general-prompt", "695959814735659076", "general")
        self.assertTrue(res["success"])
        self.assertEqual(res["exit_code"], 0)
        self.assertEqual(res["stdout"], "ATLAS structure OK")
        called_cmd = mock_run.call_args[0][0]
        self.assertIsInstance(called_cmd, list)
        self.assertEqual(called_cmd[0], win_exe)
        self.assertEqual(called_cmd[1], "-z")
        self.assertFalse(mock_run.call_args[1].get("shell", False))

        fail_proc = MagicMock(returncode=1, stdout="", stderr="model error")
        with patch("prompt_router.resolve_hermes_executable", return_value=win_exe), \
             patch("prompt_router.subprocess.run", return_value=fail_proc):
            res_fail = route_prompt_to_hermes("ATLAS-DISC-20261216-002", "Inspect", "general-prompt", "695959814735659076", "general")
        self.assertFalse(res_fail["success"])
        self.assertEqual(res_fail["exit_code"], 1)
        self.assertIn("failed", res_fail["message"].lower())

        with patch("prompt_router.resolve_hermes_executable", return_value=win_exe), \
             patch("prompt_router.subprocess.run", side_effect=subprocess.TimeoutExpired(cmd=[win_exe], timeout=5)):
            res_to = route_prompt_to_hermes("ATLAS-DISC-20261216-003", "Inspect", "general-prompt", "695959814735659076", "general", timeout=5)
        self.assertFalse(res_to["success"])
        self.assertIn("timed out", res_to["message"].lower())

    def test_discord_ack_chunked_response_and_duplicate_prevention(self):
        """Acknowledges prompt, sends full response as .txt file attachment, falls back to <=2000-char chunks, skips duplicate message_id."""
        from prompt_router import send_prompt_channel_file

        mock_client = MagicMock()
        mock_client.send_message.return_value = {"id": "1582450543828499998"}
        mock_client.send_message_with_file.return_value = {"id": "1582450543828499997"}
        long_output = "\n".join(f"Line {i}: " + ("A" * 120) for i in range(25))  # >3000 chars
        call_count = {"n": 0}

        def fake_dispatch(tid, p, rt, uid):
            call_count["n"] += 1
            return {
                "task_id": tid, "dispatched": True, "success": True,
                "method": "hermes-cli", "exit_code": 0, "stdout": long_output, "stderr": "",
                "message": "Hermes CLI execution succeeded",
            }

        with tempfile.TemporaryDirectory() as tmpdir:
            with patch("prompt_router.get_state_dir", return_value=tmpdir), \
                 patch("logger.get_state_dir", return_value=tmpdir), \
                 patch("logger.get_log_dir", return_value=os.path.join(tmpdir, "logs")), \
                 patch("prompt_router.load_config", return_value={
                     "DISCORD_BOT_TOKEN": "test_tok",
                     "DISCORD_ALLOWED_USERS": "695959814735659076",
                 }), \
                 patch("prompt_router.get_channel_map", return_value={"general-prompt": "1582450543828410599"}), \
                 patch("prompt_router.get_blueprint", return_value={"channel_to_prompt_type": {"general-prompt": "general"}}):
                res1 = self.route_prompt(
                    channel="general-prompt",
                    user_id="695959814735659076",
                    prompt="Long report",
                    dry_run=False,
                    message_id="1582456983477297999",
                    client=mock_client,
                    dispatcher=fake_dispatch,
                )
                # Duplicate call with same message_id must be skipped
                res2 = self.route_prompt(
                    channel="general-prompt",
                    user_id="695959814735659076",
                    prompt="Long report",
                    dry_run=False,
                    message_id="1582456983477297999",
                    client=mock_client,
                    dispatcher=fake_dispatch,
                )

        self.assertTrue(res1["executed"])
        self.assertTrue(res1["ack_result"]["sent"])
        self.assertTrue(res1["reply_result"]["sent"])
        self.assertTrue(res1["reply_result"]["file_sent"])
        self.assertTrue(res1["reply_result"]["filename"].endswith("_response.txt"))
        self.assertTrue(res2.get("duplicate"))
        self.assertTrue(res2.get("skipped"))
        self.assertEqual(call_count["n"], 1)
        # Verify ack via send_message and full text uploaded via send_message_with_file
        mock_client.send_message.assert_called_once()
        mock_client.send_message_with_file.assert_called_once()
        uploaded = mock_client.send_message_with_file.call_args.kwargs
        self.assertEqual(uploaded["file_bytes"].decode("utf-8"), long_output)
        self.assertLessEqual(len(uploaded["content"]), 2000)

        # Verify chunked text fallback if file upload fails
        fallback_client = MagicMock()
        fallback_client.send_message_with_file.side_effect = RuntimeError("upload failed")
        fallback_client.send_message.return_value = {"id": "1582450543828499996"}
        fb_res = send_prompt_channel_file(fallback_client, "1582450543828410599", "[T1] Done", "T1_response.txt", long_output)
        self.assertTrue(fb_res["sent"])
        self.assertFalse(fb_res["file_sent"])
        self.assertGreaterEqual(fb_res["chunks"], 2)
        for call in fallback_client.send_message.call_args_list:
            self.assertLessEqual(len(call.kwargs.get("content", "")), 2000)

    def test_daemon_passes_real_channel_and_message_id(self):
        """Regression: control_center.cmd_run_daemon forwards actual channel and message_id."""
        import argparse
        import control_center

        args = argparse.Namespace(interval=1, max_cycles=1, dry_run=False)
        fake_poll = {
            "new_prompts": [
                {"channel": "coding-prompt", "author_id": "695959814735659076", "content": "Fix bug", "message_id": "1582456983477297888"}
            ],
            "polls": [],
            "rejected": [],
        }
        with patch("control_center.load_config", return_value={"DISCORD_BOT_TOKEN": "tok", "DISCORD_GUILD_ID": "1177515182759628800"}), \
             patch("control_center.prompt_router.poll_prompt_channels", return_value=fake_poll), \
             patch("control_center.prompt_router.route_prompt") as mock_route, \
             patch("control_center.logger.DiscordLogger") as mock_logger, \
             patch("control_center.dashboard.run_dashboards", return_value={"updated": [], "skipped": []}), \
             patch("control_center.time.sleep"):
            mock_logger.return_value.flush_offline_queue.return_value = {"sent": 0, "failed": 0, "remaining": 0}
            rc = control_center.cmd_run_daemon(args)

        self.assertEqual(rc, 0)
        mock_route.assert_called_once_with(
            channel="coding-prompt",
            user_id="695959814735659076",
            prompt="Fix bug",
            dry_run=False,
            message_id="1582456983477297888",
        )

    def test_extract_prompt_from_discord_file_attachments(self):
        """Supports file-only prompts, text+file prompts, skips binary, blocks non-Discord hosts."""
        import io
        from prompt_router import extract_prompt_from_message, _download_discord_attachment

        class FakeResp(io.BytesIO):
            def __enter__(self):
                return self
            def __exit__(self, *args):
                return False

        msg_file_only = {
            "content": "",
            "attachments": [
                {
                    "filename": "task_prompt.md",
                    "url": "https://cdn.discordapp.com/attachments/1/2/task_prompt.md",
                    "content_type": "text/markdown; charset=utf-8",
                    "size": 42,
                },
                {
                    "filename": "screenshot.png",
                    "url": "https://cdn.discordapp.com/attachments/1/2/screenshot.png",
                    "content_type": "image/png",
                    "size": 1024,
                },
            ],
        }
        with patch("prompt_router.urllib.request.urlopen", return_value=FakeResp(b"Inspect ATLAS folder.")):
            prompt, meta = extract_prompt_from_message(msg_file_only)
        self.assertIn("[Attached file: task_prompt.md]", prompt)
        self.assertIn("Inspect ATLAS folder.", prompt)
        self.assertEqual(meta[0]["status"], "read")
        self.assertEqual(meta[1]["status"], "skipped_non_text")

        msg_text_and_file = {
            "content": "Follow this spec:",
            "attachments": [
                {
                    "filename": "spec.txt",
                    "url": "https://media.discordapp.net/attachments/1/2/spec.txt",
                    "content_type": "text/plain",
                    "size": 20,
                }
            ],
        }
        with patch("prompt_router.urllib.request.urlopen", return_value=FakeResp(b"Do not edit files.")):
            prompt2, meta2 = extract_prompt_from_message(msg_text_and_file)
        self.assertTrue(prompt2.startswith("Follow this spec:"))
        self.assertIn("Do not edit files.", prompt2)
        self.assertEqual(meta2[0]["status"], "read")

        # SSRF guard: reject non-Discord CDN URLs
        with self.assertRaises(ValueError):
            _download_discord_attachment("https://evil.example.com/secret.txt")


class TestDashboardHashDetection(unittest.TestCase):
    """Test timestamp-independent SHA-256 hash change detection for dashboards."""

    def setUp(self):
        from collectors import collect_project_overview
        from dashboard import build_dashboard_embeds, compute_content_hash

        self.compute_content_hash = compute_content_hash
        self.build_dashboard_embeds = build_dashboard_embeds
        self.collect_project_overview = collect_project_overview

    def test_hash_changes_on_data_change(self):
        """Hash changes when embed content changes."""
        embed1 = {"title": "Test", "description": "Version 1", "color": 123}
        embed2 = {"title": "Test", "description": "Version 2", "color": 123}
        self.assertNotEqual(self.compute_content_hash([embed1]), self.compute_content_hash([embed2]))

    def test_hash_ignores_timestamp_only_change(self):
        """Hash stays identical when only volatile timestamp changes."""
        embed1 = {"title": "Test", "description": "Same", "timestamp": "2026-12-16T01:00:00Z"}
        embed2 = {"title": "Test", "description": "Same", "timestamp": "2026-12-16T02:00:00Z"}
        self.assertEqual(self.compute_content_hash([embed1]), self.compute_content_hash([embed2]))

    def test_full_build(self):
        """Build all 5 dashboard embeds from real/structured data."""
        project = self.collect_project_overview(None)
        data = {
            "project_overview": project,
            "task_board": {"tasks_by_status": {"active": [], "completed": [], "failed": []}},
            "agent_status": {"hermes_gateway": {}, "opencode": {}, "models": []},
            "qa_dashboard": {"test_results": {}, "bug_reports": 0, "review_phase": "unknown", "systems_qa_status": {}},
            "git_dashboard": {"status": {}, "history": []},
        }
        embeds = self.build_dashboard_embeds(data)
        for ch in ("project-overview", "task-board", "agent-status", "qa-dashboard", "git-dashboard"):
            self.assertIn(ch, embeds)

    def test_git_dashboard_count_based_status(self):
        """Regression: count-based Git status ints must not raise TypeError."""
        from dashboard import format_git_dashboard

        data = {
            "status": {
                "repo": "ATLAS",
                "branch": "master",
                "status": "dirty",
                "staged": 1,
                "modified": 4,
                "added": 2,
                "deleted": 1,
                "untracked": 3,
            },
            "history": [
                {"hash": "2a70ac1f70c60f5f", "message": "Test commit", "author": "Dev"},
            ],
            "collected_at": "2026-12-16T00:00:00Z",
        }
        embed = format_git_dashboard(data)
        fields = {f["name"]: f["value"] for f in embed["fields"]}
        self.assertEqual(fields["Branch"], "master")
        self.assertEqual(fields["Changes"], "11")
        self.assertIn("Modified: 4", fields["Status"])
        self.assertIn("Added: 2", fields["Status"])
        self.assertIn("Deleted: 1", fields["Status"])
        self.assertIn("Untracked: 3", fields["Status"])
        self.assertIn("Staged: 1", fields["Status"])
        self.assertIn("2a70ac1f", fields["Recent Commits"])

    def test_git_dashboard_list_based_status(self):
        """List-based Git status renders file previews and +N more overflow."""
        from dashboard import format_git_dashboard

        data = {
            "status": {
                "branch": "feature/test",
                "status": "dirty",
                "modified": ["a.py", "b.py", "c.py", "d.py", "e.py", "f.py"],
                "added": ["new.py"],
                "deleted": ["old.py"],
                "untracked": ["tmp.txt"],
                "total": 9,
            },
            "history": [
                {"sha": "abcdef1234567890", "message": "Line 1\nLine 2", "author": "Alice"},
            ],
            "collected_at": "2026-12-16T00:00:00Z",
        }
        embed = format_git_dashboard(data)
        fields = {f["name"]: f["value"] for f in embed["fields"]}
        self.assertEqual(fields["Branch"], "feature/test")
        self.assertEqual(fields["Changes"], "9")
        self.assertIn("Modified (6): a.py, b.py, c.py, d.py, e.py (+1 more)", fields["Status"])
        self.assertIn("Added (1): new.py", fields["Status"])
        self.assertIn("Deleted (1): old.py", fields["Status"])
        self.assertIn("Untracked (1): tmp.txt", fields["Status"])
        self.assertIn("abcdef12 Line 1 (Alice)", fields["Recent Commits"])

    def test_git_dashboard_ps1_pascal_case_and_clean(self):
        """PascalCase Get-AtlasGitStatus.ps1 schema and clean repo render accurately."""
        from dashboard import format_git_dashboard

        ps1_data = {
            "status": {
                "Branch": "master",
                "WorkingTreeStatus": "Dirty",
                "UncommittedChangeCount": 2,
                "ModifiedFiles": ["scripts/dashboard.py"],
                "UntrackedFiles": ["notes.txt"],
            },
            "history": [],
        }
        embed = format_git_dashboard(ps1_data)
        fields = {f["name"]: f["value"] for f in embed["fields"]}
        self.assertEqual(fields["Branch"], "master")
        self.assertEqual(fields["Changes"], "2")
        self.assertIn("Modified (1): scripts/dashboard.py", fields["Status"])
        self.assertIn("Untracked (1): notes.txt", fields["Status"])

        clean_embed = format_git_dashboard({"status": {"branch": "master", "total": 0}, "history": []})
        clean_fields = {f["name"]: f["value"] for f in clean_embed["fields"]}
        self.assertEqual(clean_fields["Status"], "Clean")
        self.assertEqual(clean_fields["Changes"], "0")

    def test_git_collector_to_formatter_end_to_end_dry_run(self):
        """Real collect_git_dashboard output formats cleanly with zero Discord calls."""
        from collectors import collect_git_dashboard
        from dashboard import format_git_dashboard

        collected = collect_git_dashboard(None)
        embed = format_git_dashboard(collected)
        fields = {f["name"]: f["value"] for f in embed["fields"]}
        self.assertNotEqual(fields["Branch"], "N/A")
        self.assertIn("fields", embed)
        self.assertIn("status", collected)
        self.assertIsInstance(collected["status"].get("modified"), list)
        self.assertIsInstance(collected["status"].get("untracked"), list)
        self.assertIsInstance(collected["status"].get("total"), int)

    def test_task_board_oversized_recent_tasks_within_discord_limit(self):
        """Regression: 5 long markdown previews (>1024 chars raw) stay <=1024 chars."""
        from dashboard import format_task_board

        long_preview = (
            "# ATLAS-DISC-20261215-001\n\n"
            "## Context\n- **Channel**: general-prompt\n- **Author**: <@user123>\n"
            "- **Route Type**: general\n- **Created At**: 2026-12-15T17:15:07Z\n\n"
            "## Prompt\n" + ("Implement feature with detailed requirements " * 15) + "\n\n## Status\n-"
        )
        data = {
            "tasks_by_status": {"active": ["a"], "completed": ["b"], "failed": []},
            "registry": {"ATLAS-DISC-20261215-001": {}},
            "recent_tasks": [
                {"filename": f"ATLAS-DISC-20261215-00{i}.md", "preview": long_preview}
                for i in range(1, 6)
            ],
            "collected_at": "2026-12-16T00:00:00Z",
        }
        embed = format_task_board(data)
        fields = {f["name"]: f["value"] for f in embed["fields"]}
        self.assertLessEqual(len(fields["Recent Tasks"]), 1024)
        self.assertIn("ATLAS-DISC-20261215-005", fields["Recent Tasks"])
        self.assertIn("Implement feature", fields["Recent Tasks"])

    def test_sanitize_embed_enforces_discord_v10_limits(self):
        """sanitize_embed enforces field count, field length, empty value, and 6000-char total cap."""
        from dashboard import sanitize_embed

        huge = {
            "title": "T" * 400,
            "description": "D" * 5000,
            "fields": [
                {"name": "", "value": "", "inline": False},
                *[{"name": f"F{i}", "value": "X" * 1500, "inline": False} for i in range(30)],
            ],
            "footer": {"text": "F" * 3000},
            "timestamp": "",
        }
        clean = sanitize_embed(huge)
        self.assertLessEqual(len(clean["title"]), 256)
        self.assertLessEqual(len(clean["description"]), 4096)
        self.assertLessEqual(len(clean["footer"]["text"]), 2048)
        self.assertLessEqual(len(clean["fields"]), 25)
        self.assertNotIn("timestamp", clean)
        for fld in clean["fields"]:
            self.assertTrue(1 <= len(fld["name"]) <= 256)
            self.assertTrue(1 <= len(fld["value"]) <= 1024)
        total = (
            len(clean["title"]) + len(clean["description"]) + len(clean["footer"]["text"])
            + sum(len(f["name"]) + len(f["value"]) for f in clean["fields"])
        )
        self.assertLessEqual(total, 6000)


class TestStructuredLogging(unittest.TestCase):
    """Test structured logger routing, JSONL persistence, and offline queue."""

    def setUp(self):
        from logger import DiscordLogger, format_timestamp

        self.DiscordLogger = DiscordLogger
        self.format_timestamp = format_timestamp

    def test_timestamp_format(self):
        """Timestamp is ISO format with Z suffix."""
        ts = self.format_timestamp()
        self.assertTrue(ts.endswith("Z"))
        self.assertIn("T", ts)

    def test_local_jsonl_writes(self):
        """Log writes to local JSONL file without making Discord API calls."""
        with tempfile.TemporaryDirectory() as tmpdir:
            log_dir = os.path.join(tmpdir, "logs")
            with patch("logger.get_state_dir", return_value=tmpdir), \
                 patch("logger.get_log_dir", return_value=log_dir), \
                 patch("discord_api.load_config", return_value={"DISCORD_BOT_TOKEN": None}):
                logger = self.DiscordLogger()
                logger.log(
                    event_type="task",
                    task_id="TEST-001",
                    actor="test",
                    status="pending",
                    summary="Test log",
                    dry_run=False,
                )
                jsonl_path = os.path.join(log_dir, "task.jsonl")
                self.assertTrue(os.path.exists(jsonl_path))
                with open(jsonl_path, "r", encoding="utf-8") as f:
                    record = json.loads(f.readline())
                self.assertEqual(record["event_type"], "task")
                self.assertEqual(record["task_id"], "TEST-001")
                self.assertEqual(record["summary"], "Test log")

    def test_offline_queue_flush(self):
        """Offline queue stores undelivered logs and flushes cleanly without Discord calls."""
        with tempfile.TemporaryDirectory() as tmpdir:
            log_dir = os.path.join(tmpdir, "logs")
            with patch("logger.get_state_dir", return_value=tmpdir), \
                 patch("logger.get_log_dir", return_value=log_dir), \
                 patch("discord_api.load_config", return_value={"DISCORD_BOT_TOKEN": "test_token"}):
                logger = self.DiscordLogger()
                logger.log(
                    event_type="error",
                    task_id="ERR-001",
                    actor="system",
                    status="failed",
                    summary="Offline error",
                    dry_run=False,
                )
                queue_path = os.path.join(tmpdir, "offline_queue.jsonl")
                self.assertTrue(os.path.exists(queue_path))
                result = logger.flush_offline_queue()
                self.assertIn("sent", result)
                self.assertIn("failed", result)
                self.assertIn("remaining", result)


class TestRealCollectorsSmoke(unittest.TestCase):
    r"""Real collectors smoke test against D:\ATLAS."""

    def setUp(self):
        from collectors import (
            collect_agent_status,
            collect_git_dashboard,
            collect_project_overview,
            collect_qa_dashboard,
            collect_task_board,
        )

        self.collectors = {
            "project": collect_project_overview,
            "task": collect_task_board,
            "agent": collect_agent_status,
            "qa": collect_qa_dashboard,
            "git": collect_git_dashboard,
        }

    def test_project_collector(self):
        """Project collector reads real ATLAS structure."""
        result = self.collectors["project"](None)
        self.assertIn("atlas_root", result)
        self.assertIn("active_tasks", result)
        self.assertIn("total_tasks", result)
        self.assertIn("system_inventory", result)

    def test_qa_collector(self):
        """QA collector reads test results."""
        result = self.collectors["qa"](None)
        self.assertIn("test_results", result)
        self.assertIn("bug_reports", result)
        self.assertIn("review_phase", result)

    def test_git_collector(self):
        """Git collector reads status and commit history."""
        result = self.collectors["git"](None)
        self.assertIn("status", result)
        self.assertIn("history", result)


if __name__ == "__main__":
    unittest.main(verbosity=2)
