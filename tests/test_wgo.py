"""Exercise the public CLI against synthetic, isolated snapshots."""
from contextlib import redirect_stderr, redirect_stdout
import hashlib
from io import StringIO
import json
import os
from pathlib import Path
import secrets
import sqlite3
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

from core import chat_query
from core.wechat_db import WeChatDB
from scripts import wgo
from tests.paths import REPO_ROOT


class QueryCommandTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.data = Path(temp.name)
        self.snapshot = self.data / "db_snapshot"
        names = ["contact/contact.db", "session/session.db", "message/message_0.db",
                 "message/message_fts.db"]
        for name in names:
            path = self.snapshot / name
            path.parent.mkdir(parents=True, mode=0o700, exist_ok=True)
            path.write_bytes(os.urandom(4096))
            path.chmod(0o600)
        self.snapshot.chmod(0o700)
        self.keys = self.data / "all_keys.json"
        self.keys.write_text(json.dumps({name: {"enc_key": secrets.token_hex(32)} for name in names}))
        self.keys.chmod(0o600)
        self.now = int(time.time()) - 5
        self.cache_dirs = set()
        self.patches = [
            patch.object(WeChatDB, "CACHE_DIR", str(self.data / "temporary")),
            patch("core.chat_query.query_database", side_effect=self._open),
            patch("core.wechat_db.decrypt_database", side_effect=self._decrypt),
            patch.object(WeChatDB, "_copy_source_snapshot_file", side_effect=AssertionError("recopy")),
            patch("core.config.load_config", side_effect=AssertionError("live config")),
        ]
        self.query_database = chat_query.query_database
        for item in self.patches:
            item.start()
            self.addCleanup(item.stop)

    def _open(self):
        return self.query_database(self.data)

    def _decrypt(self, source, target, _key):
        self.cache_dirs.add(Path(target).parent)
        name = Path(source).name
        conn = sqlite3.connect(target)
        try:
            if name == "contact.db":
                conn.execute("CREATE TABLE contact(username, nick_name, remark)")
                conn.executemany("INSERT INTO contact VALUES(?,?,?)", [
                    ("a@chatroom", "Club A", ""), ("b@chatroom", "Club B", ""),
                    ("pal", "Pine", "Friend"), ("c@chatroom", "", ""),
                ])
            elif name == "session.db":
                conn.execute("CREATE TABLE SessionTable(username, unread_count, summary, last_timestamp)")
                conn.executemany("INSERT INTO SessionTable VALUES(?,0,?,?)", [
                    ("pal", "https://example.org/path?token=private-value", self.now),
                    ("c@chatroom", "hello", self.now - 1),
                ])
            elif name == "message_0.db":
                for uid in ("pal", "a@chatroom"):
                    table = "Msg_" + hashlib.md5(uid.encode()).hexdigest()
                    conn.execute(f"CREATE TABLE {table}(local_type, create_time, message_content,"
                                 "WCDB_CT_message_content, status)")
                    conn.executemany(f"INSERT INTO {table} VALUES(1,?,?,0,0)", [
                        (self.now - 7200, "past"), (self.now, "recent"),
                    ])
            elif name == "message_fts.db":
                conn.execute("CREATE TABLE name2id(username)")
                conn.executemany("INSERT INTO name2id VALUES(?)", [("a@chatroom",), ("b@chatroom",)])
                for i in range(4):
                    conn.execute(f"CREATE TABLE message_fts_v4_{i}_content(c0,c4,c5,c6)")
                conn.executemany("INSERT INTO message_fts_v4_0_content VALUES(?,?,1,?)", [
                    ("red green", 1, self.now), ("red green", 2, self.now),
                    ("red green", 2, self.now - 90000),
                ])
            else:
                self.fail("unrecognized snapshot file")
            conn.commit()
        finally:
            conn.close()
        return 1

    def run_cli(self, *args, error=None):
        stdout, stderr = StringIO(), StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            result = wgo.main(args)
        self.assertFalse(any(path.exists() for path in self.cache_dirs))
        self.assertFalse(list((self.data / "temporary").glob("wgo-query-*")))
        self.assertEqual(result, int(bool(error)), stderr.getvalue())
        if error:
            self.assertEqual(stdout.getvalue(), "")
            self.assertEqual(json.loads(stderr.getvalue())["error"], error)
            return
        self.assertEqual(stderr.getvalue(), "")
        return [json.loads(line) for line in stdout.getvalue().splitlines()]

    def test_sessions_groups_and_round_trip_id(self):
        rows = self.run_cli("sessions", "--limit", "2")
        self.assertEqual([row["type"] for row in rows], ["私", "群"])
        self.assertNotIn("private-value", rows[0]["summary"])
        self.assertEqual(rows[1]["name"], "无名称群1")
        groups = self.run_cli("groups", "--query", "cLuB")
        self.assertEqual(len(groups), 2)
        self.assertEqual(self.run_cli("groups", "--query", "missing"), [])
        self.assertEqual(self.run_cli("read", groups[0]["id"], "--limit", "1")[0]["text"], "recent")
        self.assertEqual([r["text"] for r in self.run_cli("read", "Pine", "--hours", "1")], ["recent"])

    def test_search_date_window_group_scope_and_ambiguous_names(self):
        rows = self.run_cli("search", "red", "green", "--chats", "Club B", "--days", "1")
        self.assertEqual([r["id"] for r in rows], ["b@chatroom"])
        self.assertEqual(len(self.run_cli("search", "red", "green")), 3)
        self.run_cli("read", "club", error="ambiguous_chat")
        self.run_cli("search", "red", "--chats", "Club A,missing", error="chat_not_found")
        self.run_cli("search", "red", "--chats", "", error="empty_chat")

    def test_search_reads_message_shards_when_fts_is_absent(self):
        (self.snapshot / "message/message_fts.db").unlink()
        rows = self.run_cli("search", "recent", "--chats", "Club A")
        self.assertEqual([r["text"] for r in rows], ["past", "recent"])

    def test_missing_snapshot_or_unsafe_cache_does_not_trigger_source_access(self):
        (self.data / "temporary").symlink_to(self.snapshot)
        self.run_cli("sessions", error="unsafe_path")
        self.snapshot.rename(self.data / "hidden")
        self.run_cli("sessions", error="snapshot_missing")
        self.assertEqual(set(os.listdir(self.data)), {"hidden", "all_keys.json", "temporary"})

    def test_key_cache_and_query_failures_are_content_free(self):
        with patch("core.wechat_db.decrypt_database", return_value=0):
            self.run_cli("sessions", error="source_shard_unavailable")
        self.keys.write_text("{")
        self.run_cli("sessions", error="key_unavailable")
        self.keys.unlink()
        self.run_cli("groups", error="key_unavailable")

    @unittest.skipUnless(sys.platform == "darwin", "macOS zsh entry")
    def test_linked_entry_from_another_directory(self):
        checkout = self.data / "source with spaces"
        scripts = checkout / "scripts"
        scripts.mkdir(parents=True)
        python = checkout / ".venv/bin/python"
        python.parent.mkdir(parents=True)
        python.symlink_to(sys.executable)
        wrapper = scripts / "wgo"
        wrapper.write_bytes((REPO_ROOT / "scripts/wgo").read_bytes())
        wrapper.chmod(0o755)
        (scripts / "wgo.py").symlink_to(REPO_ROOT / "scripts/wgo.py")
        link = self.data / "wgo"
        link.symlink_to(wrapper)
        env = dict(os.environ, WE_GROUPCHAT_OBSIDIAN_DATA_DIR=str(self.data))
        result = subprocess.run([link, "status"], env=env, cwd=self.data, check=True,
                                capture_output=True, text=True)
        self.assertEqual(json.loads(result.stdout)["files"], 4)
        self.assertFalse((self.data / "config.json").exists())
        self.assertFalse((self.data / "source_inventory.json").exists())
