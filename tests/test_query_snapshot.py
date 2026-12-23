import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import unittest
from unittest.mock import Mock, patch

from core import query_snapshot as snapshots
from core.config import _sanitize_config
from core.source_inventory import SourceInventoryStore, source_namespaces_for_root


@unittest.skipUnless(sys.platform == "darwin", "APFS clone and swap")
class QuerySnapshotTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.data = Path(temp.name).resolve() / "data"
        self.data.mkdir(mode=0o700)
        self.source = self.data.parent / "source"
        self.target = self.data / "db_snapshot"
        self.config = {"db_dir": str(self.source), "query_snapshot_enabled": True}
        for name in ("contact/contact.db", "session/session.db", "message/message_0.db",
                     "message/biz_message_0.db", "message/message_fts.db"):
            path = self.source / name
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_bytes(os.urandom(4096))
        self.wal = self.source / "message/message_0.db-wal"
        self.wal.write_bytes(b"first")
        (self.source / "message/other.db").touch()

    def sync(self):
        return snapshots.refresh_snapshot(self.config, self.data)

    def test_publish_skip_then_wal_rotation_and_shard_addition(self):
        self.assertEqual(self.sync()["state"], "updated")
        with snapshots.open_snapshot(self.data) as (path, status):
            self.assertEqual(path, self.target)
            self.assertEqual(status["files"], 6)
            self.assertFalse(status["stale"])
            self.assertFalse((path / "message/other.db").exists())
        before = {p: p.stat() for p in self.target.rglob("*")}
        with patch.object(subprocess, "run", side_effect=AssertionError("unexpected copy")):
            self.assertEqual(self.sync()["state"], "unchanged")
        self.assertEqual(before, {p: p.stat() for p in self.target.rglob("*")})
        self.wal.write_bytes(b"later")
        self.assertEqual(self.sync()["state"], "updated")
        self.assertEqual((self.target / "message/message_0.db-wal").read_bytes(), b"later")
        self.wal.unlink()
        (self.source / "message/message_1.db").write_bytes(os.urandom(4096))
        self.assertEqual(self.sync()["state"], "updated")
        self.assertTrue((self.target / "message/message_1.db").is_file())
        self.assertFalse((self.target / "message/message_0.db-wal").exists())

    def test_failed_copy_preserves_previous_generation_and_reports_staleness(self):
        self.sync()
        before = self.target.stat().st_ino
        self.wal.write_bytes(b"new")
        with patch.object(subprocess, "run", side_effect=subprocess.CalledProcessError(1, "cp")) as run:
            self.assertEqual(self.sync()["state"], "clone_failed")
        self.assertEqual(run.call_count, 1)
        self.assertEqual(self.target.stat().st_ino, before)
        with snapshots.open_snapshot(self.data) as (_, status):
            self.assertTrue(status["stale"])
            self.assertEqual(status["state"], "clone_failed")
        self.assertEqual(self.sync()["state"], "updated")

    def test_first_publication_respects_the_existing_source_inventory(self):
        _, namespace = source_namespaces_for_root(self.source)
        ledger = self.data / "source_inventory.json"
        SourceInventoryStore(ledger).reconcile(namespace, [{
            "relative_path": "message/message_1.db",
            "generation_id": "earlier",
            "state": "present",
        }])
        original = ledger.read_bytes()
        self.assertEqual(self.sync()["state"], "source_incomplete")
        self.assertFalse(self.target.exists())
        (self.source / "message/message_1.db").write_bytes(os.urandom(4096))
        self.assertEqual(self.sync()["state"], "updated")
        self.assertEqual(ledger.read_bytes(), original)

    def test_incomplete_plain_or_unsafe_inputs_cannot_replace_good_generation(self):
        self.sync()
        before = self.target.stat().st_ino
        shard = self.source / "message/biz_message_0.db"
        shard.unlink()
        self.assertEqual(self.sync()["state"], "source_incomplete")
        shard.write_bytes(b"SQLite format 3\x00" + bytes(4080))
        self.assertEqual(self.sync()["state"], "source_plaintext")
        shard.unlink()
        shard.symlink_to(self.source / "message/message_0.db")
        self.assertEqual(self.sync()["state"], "unsafe_path")
        self.assertEqual(self.target.stat().st_ino, before)

    def test_external_snapshot_can_be_read_but_is_never_replaced(self):
        self.sync()
        (self.target / snapshots.MANIFEST).unlink()
        (self.data / snapshots.STATUS).unlink()
        self.config["db_dir"] = str(self.data.parent / "offline")
        with patch.object(snapshots, "_synchronize", side_effect=AssertionError("source access")):
            self.assertEqual(self.sync()["state"], "external")
        self.assertFalse((self.data / snapshots.STATUS).exists())
        with snapshots.open_snapshot(self.data) as (path, status):
            self.assertEqual(status["state"], "external")
            self.assertIsNone(status["checked_at"])
            self.assertEqual((path / "message/message_0.db-wal").read_bytes(), b"first")

    def test_changed_binding_blocks_results_until_original_source_is_back(self):
        self.sync()
        self.config["db_dir"] = str(self.data.parent / "new")
        Path(self.config["db_dir"]).mkdir()
        self.assertEqual(self.sync()["state"], "source_changed")
        with self.assertRaisesRegex(snapshots.SnapshotError, "source_changed"):
            with snapshots.open_snapshot(self.data):
                self.fail("wrong source")
        self.config["db_dir"] = str(self.source)
        self.assertEqual(self.sync()["state"], "unchanged")
        with snapshots.open_snapshot(self.data) as (_, status):
            self.assertFalse(status["stale"])

    def test_disabled_skips_before_access(self):
        self.assertEqual(snapshots.refresh_snapshot({}, self.data)["state"], "disabled")
        self.assertEqual(list(self.data.iterdir()), [])

    def test_byte_copy_or_unstable_capture_cannot_publish(self):
        import shutil
        def copy_bytes(command, **kwargs):
            for path in command[4:-1]:
                shutil.copy2(path, command[-1])

        with patch.object(subprocess, "run", side_effect=copy_bytes):
            self.assertEqual(self.sync()["state"], "clone_failed")
        self.assertFalse(self.target.exists())
        clone = snapshots._clone

        def change_during_clone(*args):
            clone(*args)
            with self.wal.open("ab") as stream:
                stream.write(b"x")

        with patch.object(snapshots, "_clone", side_effect=change_during_clone):
            self.assertEqual(self.sync()["state"], "source_busy")
        self.assertFalse(self.target.exists())
        self.assertFalse(list(self.data.glob(".query-*")))

    def test_refuse_tampering_and_unrelated_files(self):
        self.sync()
        other = self.target / "notes"
        other.write_bytes(b"unrelated")
        self.wal.write_bytes(b"new")
        self.assertEqual(self.sync()["state"], "unsafe_path")
        self.assertEqual(other.read_bytes(), b"unrelated")
        other.unlink()
        (self.target / "contact/contact.db").write_bytes(os.urandom(8192))
        with self.assertRaisesRegex(snapshots.SnapshotError, "snapshot_changed"):
            with snapshots.open_snapshot(self.data):
                self.fail("changed snapshot was readable")

    def test_freshness_uses_check_time_not_last_publication(self):
        self.sync()
        with snapshots.open_snapshot(self.data) as (_, first):
            self.assertFalse(first["stale"])
        with patch("core.query_snapshot.time.time", return_value=2100000000):
            with snapshots.open_snapshot(self.data) as (_, old):
                self.assertTrue(old["stale"])
            self.assertEqual(self.sync()["state"], "unchanged")
            with snapshots.open_snapshot(self.data) as (_, current):
                self.assertFalse(current["stale"])
                self.assertEqual(current["published_at"], first["published_at"])
                self.assertNotEqual(current["checked_at"], first["checked_at"])


class SnapshotTimerTests(unittest.TestCase):
    def test_default_off_immediate_enable_timer_and_stop(self):
        from app import WeGroupchatObsidianApp

        app = WeGroupchatObsidianApp.__new__(WeGroupchatObsidianApp)
        app._query_snapshot_lock = threading.Lock()
        app._query_snapshot_timer = None
        app._run_on_main = Mock()
        app.config = _sanitize_config({"query_snapshot_enabled": "true"})
        self.assertFalse(app.config["query_snapshot_enabled"])
        checked = threading.Event()

        def observe(config):
            self.assertTrue(threading.current_thread().daemon)
            checked.set()
            return {"state": "unchanged"}

        with (patch("app.rumps.Timer") as timer, patch("app.ConfigStore") as store,
              patch.object(snapshots, "refresh_snapshot", side_effect=observe) as refresh):
            app._configure_query_snapshot_timer()
            timer.assert_not_called()
            app.config = _sanitize_config({"query_snapshot_enabled": True})
            store.return_value.read.return_value = app.config
            app._configure_query_snapshot_timer()
            self.assertTrue(checked.wait(3))
            timer.assert_called_once_with(app._start_query_snapshot, 300)
            timer.return_value.start.assert_called_once_with()
            with app._query_snapshot_lock:
                app._run_query_snapshot(False)
            app.config = _sanitize_config({})
            app._configure_query_snapshot_timer()
            timer.return_value.stop.assert_called_once_with()
            app._start_query_snapshot(timer.return_value)
            refresh.assert_called_once()
