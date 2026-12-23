"""Content-shard search on synthetic WeChat FTS snapshots."""
import io
import sqlite3
import tempfile
import unittest
from contextlib import redirect_stdout
from datetime import datetime
from pathlib import Path
from unittest.mock import patch

from core.source_adapter import SourceUnavailableError
from core.wechat_db import WeChatDB


FIRST = "first@chatroom"
SECOND = "second@chatroom"
UNKNOWN = "missing@chatroom"


class WeChatFTSSearchTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "fixture #1.db"
        self.conn = sqlite3.connect(self.path)
        self.addCleanup(self.conn.close)
        self.conn.execute("CREATE TABLE name2id (username TEXT)")
        self.conn.executemany("INSERT INTO name2id VALUES (?)", [(FIRST,), (SECOND,), ("sender",)])
        self.conn.commit()
        self.db = WeChatDB.__new__(WeChatDB)
        self.db._contacts = {FIRST: "First", "sender": "Member"}
        self.db._get_fts_db = lambda: self.path
        self.db.locked_snapshot = True

    def shard(self, number, rows, session_type=""):
        table = f"message_fts_v4_{number}_content"
        self.conn.execute(
            f"CREATE TABLE [{table}] (id INTEGER PRIMARY KEY, c0, c4 {session_type}, c5, c6)"
        )
        self.conn.executemany(f"INSERT INTO [{table}] VALUES (?, ?, ?, ?, ?)", rows)
        self.conn.commit()

    def search(self, names, keywords=(), limit=2000):
        with redirect_stdout(io.StringIO()):
            return self.db.search_messages(keywords, names, 100.9, 103.1, limit)

    def test_context_order_and_coverage_across_nonconsecutive_shards(self):
        self.shard(0, [
            (9, "outside", 1, 3, 99),
            (8, "after", 1, 3, 103),
            (7, "middle", 1, 3, 101),
            (6, "ALPHA", 1, 3, 100),
            (5, "beta", 2, 99, 103),
            (4, "Alpha", 2, 99, 103),
        ])
        self.shard(2, [(1, "Beta", 1, 3, 101), (2, "outside", 2, 3, 104)])
        names = [SECOND, UNKNOWN, FIRST, SECOND]
        result = self.search(names, ["alpha", "BETA"])
        self.assertEqual(list(result), [SECOND, FIRST])
        self.assertEqual([m["text"] for m in result[FIRST]], ["ALPHA", "middle", "Beta"])
        self.assertEqual([m["text"] for m in result[SECOND]], ["Alpha", "beta"])
        self.assertEqual(result[FIRST][0], {
            "sender": "Member", "text": "ALPHA", "timestamp": 100,
            "time_str": datetime.fromtimestamp(100).strftime("%Y-%m-%d %H:%M"),
            "group_name": "First",
        })
        self.assertEqual(result[SECOND][0]["sender"], "99")
        self.assertEqual(result[SECOND][0]["group_name"], SECOND)
        for name in (FIRST, SECOND):
            self.assertEqual(self.search([name], ["alpha", "BETA"]), {name: result[name]})
        coverage = self.db.get_fts_coverage(names)
        self.assertEqual(list(coverage), [SECOND, FIRST])
        self.assertEqual(coverage, {
            FIRST: {"earliest": 99, "latest": 103, "count": 5},
            SECOND: {"earliest": 103, "latest": 104, "count": 3},
        })

    def test_limit_applies_before_filtering_per_shard_and_after_merging_per_chat(self):
        self.shard(0, [
            (1, "", 1, 3, 100), (2, "one", 1, 3, 100), (3, "excluded", 1, 3, 100),
            (4, "other", 2, 3, 100),
        ])
        self.shard(3, [(1, "two", 1, 3, 101), (2, "three", 1, 3, 102)])
        names = [FIRST, SECOND]
        result = self.search(names, limit=2)
        self.assertEqual([m["text"] for m in result[FIRST]], ["one", "two"])
        self.assertEqual([m["text"] for m in result[SECOND]], ["other"])
        self.assertEqual(result[FIRST], self.search([FIRST], limit=2)[FIRST])
        self.assertEqual(self.search(names, ["three"], limit=2), {})
        self.assertEqual(self.search(names, limit=0), {})
        self.assertEqual(self.search([UNKNOWN]), {})
        self.assertEqual(self.search([]), {})

    def test_session_key_matches_bound_parameter_for_typed_and_untyped_shards(self):
        self.shard(0, [(1, "integer", 1, 3, 100), (2, "untyped string", "1", 3, 100)])
        self.shard(1, [(1, "text", "1", 3, 101), (2, "padded", "01", 3, 101)], "TEXT")
        single = self.search([FIRST])
        self.assertEqual([m["text"] for m in single[FIRST]], ["integer", "text"])
        self.assertEqual(self.search([FIRST, SECOND]), single)
        self.assertEqual(self.db.get_fts_coverage([FIRST, SECOND])[FIRST]["count"], 2)

    def test_locked_snapshot_propagates_broken_shard_but_allows_no_matches(self):
        self.shard(1, [(1, "one", 1, 3, 100)])
        names = [FIRST, SECOND, UNKNOWN]
        self.assertEqual(self.search(names, ["absent"]), {})
        self.conn.execute("CREATE TABLE message_fts_v4_2_content (c0)")
        for read in (self.search, self.db.get_fts_coverage):
            for scope in ([FIRST], names):
                with self.subTest(read=read.__name__, scope=scope):
                    with self.assertRaisesRegex(SourceUnavailableError, "^source_unreadable$"):
                        read(scope)
        self.db.locked_snapshot = False
        self.assertEqual(list(self.search(names)), [FIRST])
        self.assertEqual(list(self.db.get_fts_coverage(names)), [FIRST])

    def test_locked_snapshot_rejects_missing_shards_or_name_map_and_never_creates_source(self):
        with self.assertRaisesRegex(SourceUnavailableError, "^source_shards_unavailable$"):
            self.search([FIRST])
        self.conn.execute("DROP TABLE name2id")
        with self.assertRaisesRegex(SourceUnavailableError, "^source_unreadable$"):
            self.search([FIRST])
        self.path = self.path.with_name("absent.db")
        with self.assertRaisesRegex(SourceUnavailableError, "^source_unreadable$"):
            self.search([FIRST])
        self.assertFalse(self.path.exists())

    def test_more_chats_do_not_multiply_full_history_scans(self):
        names = [f"room-{sid}@chatroom" for sid in range(10, 42)]
        self.conn.executemany(
            "INSERT INTO name2id (rowid, username) VALUES (?, ?)", enumerate(names, 10)
        )
        for shard in range(4):
            rows = [(sid, "in range", sid, 3, 101) for sid in range(10, 42)]
            rows.extend((rid, "older", 1, 3, 10) for rid in range(100, 4100))
            self.shard(shard, rows, "INTEGER")
        original = self.path.read_bytes()
        connect = self.db._connect_source_readonly

        def measure(read, scope):
            ticks = 0

            def progress():
                nonlocal ticks
                ticks += 1
                return 0

            conn = connect(self.path)
            conn.set_progress_handler(progress, 100)
            with patch.object(self.db, "_connect_source_readonly", return_value=conn):
                self.assertEqual(list(read(scope)), scope)
            return ticks

        for read in (self.search, self.db.get_fts_coverage):
            with self.subTest(read=read.__name__):
                single = measure(read, names[:1])
                many = measure(read, names)
                self.assertGreater(single, 0)
                self.assertLess(many, 3 * single)
        self.assertEqual(self.path.read_bytes(), original)
