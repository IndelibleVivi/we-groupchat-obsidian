"""Private encrypted query snapshots published by the long-lived macOS app."""
from contextlib import contextmanager
import ctypes
from datetime import datetime, timezone
import fcntl
import json
import os
from pathlib import Path
import re
import stat
import struct
import subprocess
import tempfile
import time

from .config import DATA_DIR
from .source_device_binding import SourceDeviceBindingError, check_binding, validate_runtime_identity
from .source_inventory import SourceInventoryStore, source_namespaces_for_root
from .state_storage import StateStorage

INTERVAL = 300
MANIFEST = ".wgo-query.json"
STATUS = "db_snapshot_status.json"
CHECK_STATES = {"updated", "unchanged", "source_missing", "source_changed", "source_busy",
                "source_incomplete", "source_plaintext", "clone_failed", "unsafe_path",
                "snapshot_changed", "publish_failed", "invalid_metadata", "snapshot_failed"}
FOLDERS = ("contact", "session", "message")
SHARD = re.compile(r"message/(?:biz_)?message_[0-9]+\.db")
LIBC = ctypes.CDLL(None, use_errno=True)
RENAME_SWAP, RENAME_EXCL = 0x2, 0x4
# Darwin attrlist, ATTR_CMNEXT_CLONEID in the fork bitmap.
CLONE_ATTRS = struct.pack("=H18xI", 5, 0x100)
FSOPT_ATTR_CMN_EXTENDED = 0x20


class SnapshotError(RuntimeError):
    """Only fixed, content-free codes may cross the CLI or app log boundary."""


def _private(path, *, directory=False):
    info = path.lstat()
    kind = stat.S_ISDIR if directory else stat.S_ISREG
    if not kind(info.st_mode) or info.st_uid != os.getuid() or info.st_mode & 0o077:
        raise SnapshotError("unsafe_path")
    return info


@contextmanager
def _locked(data, mode):
    # Stable even when the entire snapshot directory is exchanged. A read
    # never creates a lock file and can run with a read-only data directory.
    if data.resolve().is_relative_to(Path.home() / "Library/Containers/com.tencent.xinWeChat"):
        raise SnapshotError("unsafe_path")
    _private(data, directory=True)
    fd = os.open(data, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        fcntl.flock(fd, mode)
        yield
    finally:
        os.close(fd)


def _files(root, *, private):
    """Inventory only query DBs and WALs. Reject unexpected managed contents."""
    rows = {}
    if private:
        _private(root, directory=True)
        if set(os.listdir(root)) - {*FOLDERS, MANIFEST}:
            raise SnapshotError("unsafe_path")
    for folder in FOLDERS:
        directory = root / folder
        if private:
            _private(directory, directory=True)
        elif not stat.S_ISDIR(directory.lstat().st_mode):
            raise SnapshotError("unsafe_path")
        for path in directory.iterdir():
            rel = f"{folder}/{path.name}"
            db = rel.removesuffix("-wal")
            if (db not in {"contact/contact.db", "session/session.db"}
                    and not re.fullmatch(r"message/(?:biz_)?message_[^/]+\.db", db)):
                if private:
                    raise SnapshotError("unsafe_path")
                continue
            info = _private(path) if private else path.lstat()
            if not stat.S_ISREG(info.st_mode):
                raise SnapshotError("unsafe_path")
            if rel == db:
                if info.st_size < 4096:
                    raise SnapshotError("source_incomplete")
                fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
                try:
                    if os.read(fd, 16).startswith(b"SQLite format 3"):
                        raise SnapshotError("source_plaintext")
                finally:
                    os.close(fd)
            rows[rel] = [info.st_ino, info.st_mtime_ns, info.st_size]
    if (not {"contact/contact.db", "session/session.db"} <= rows.keys()
            or not any(SHARD.fullmatch(name) for name in rows)
            or any(name.removesuffix("-wal") not in rows for name in rows)):
        raise SnapshotError("source_incomplete")
    return rows


def _clone_id(path):
    result = ctypes.create_string_buffer(12)
    if LIBC.getattrlist(os.fsencode(path), CLONE_ATTRS, result, len(result),
                        FSOPT_ATTR_CMN_EXTENDED):
        raise SnapshotError("clone_failed")
    length, identifier = struct.unpack("=IQ", result)
    if length != len(result) or not identifier:
        raise SnapshotError("clone_failed")
    return identifier


def _clone(source, stage, files):
    for folder in FOLDERS:
        destination = stage / folder
        destination.mkdir(mode=0o700)
        paths = [source / name for name in files if name.startswith(folder + "/")]
        # cp -c can otherwise fall back to writing bytes. Set the zero file
        # size limit only in the child, never in the multi-threaded menu app.
        subprocess.run(
            ["/bin/sh", "-c", 'ulimit -f 0 && exec /bin/cp -c "$@"', "wgo",
             *paths, destination],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        for path in paths:
            clone = destination / path.name
            if not stat.S_ISREG(clone.lstat().st_mode):
                raise SnapshotError("clone_failed")
            clone.chmod(0o600)


def _metadata(path):
    try:
        _private(path)
    except FileNotFoundError:
        return None
    obj = json.loads(path.read_bytes())
    if not isinstance(obj, dict) or obj.get("schema") != 1:
        raise SnapshotError("invalid_metadata")
    return obj


def _publish(data, source, namespace, known, previous):
    target = data / "db_snapshot"
    retired = {row["relative_path"] for row in known.shards if row["state"] == "explicitly_retired"}
    expected = {row["relative_path"] for row in known.shards} - retired
    if previous:
        if previous.get("namespace") != namespace:
            raise SnapshotError("source_changed")
        prior = previous["files"]
        expected.update(name for name in prior if SHARD.fullmatch(name) and name not in retired)
        if _files(target, private=True) != prior:
            raise SnapshotError("snapshot_changed")

    for _ in range(2):
        current = _files(source, private=False)
        if not expected <= current.keys():
            raise SnapshotError("source_incomplete")
        if previous and current == previous["source"]:
            return "unchanged"
        with tempfile.TemporaryDirectory(prefix=".query-", dir=data) as tmp:
            stage = Path(tmp)
            _clone(source, stage, current)
            if _files(source, private=False) != current:
                continue
            copies = _files(stage, private=True)
            for name, (_, modified, size) in current.items():
                if (copies[name][1:] != [modified, size]
                        or size and _clone_id(stage / name) != _clone_id(source / name)):
                    raise SnapshotError("clone_failed")
            manifest = {"schema": 1, "namespace": namespace, "published": time.time(),
                        "source": current, "files": copies}
            StateStorage(str(stage / MANIFEST)).write_bytes(json.dumps(manifest).encode())
            flag = RENAME_SWAP if previous else RENAME_EXCL
            if LIBC.renamex_np(os.fsencode(stage), os.fsencode(target), flag):
                raise SnapshotError("publish_failed")
            # The staging path now holds only the previous WGO-owned generation.
            return "updated"
    raise SnapshotError("source_busy")


def _synchronize(config, data, previous):
    if not config.get("db_dir"):
        raise SnapshotError("source_missing")
    source = Path(config["db_dir"]).expanduser().resolve(strict=True)
    if data.is_relative_to(source) or source.is_relative_to(data):
        raise SnapshotError("unsafe_path")
    if source.stat().st_dev != data.stat().st_dev:
        raise SnapshotError("clone_failed")
    identity = config.get("wechat_source_identity")
    if identity is not None:
        identity = validate_runtime_identity(identity, config["db_dir"])
        check_binding(source, identity["binding"])
        namespace = identity["source_namespace"]
    else:
        _, namespace = source_namespaces_for_root(source)
    known = SourceInventoryStore(data / "source_inventory.json").inspect(namespace)
    return _publish(data, source, namespace, known, previous)


def refresh_snapshot(config, data_dir=DATA_DIR):
    """App worker only. Keep the last good generation if publication fails."""
    if config.get("query_snapshot_enabled") is not True:
        return {"state": "disabled"}
    data = Path(data_dir)
    with _locked(data, fcntl.LOCK_EX):
        # Check ownership before consulting the source. A failed source probe
        # must never leave a managed receipt alongside an external snapshot.
        target = data / "db_snapshot"
        previous = None
        if os.path.lexists(target):
            _private(target, directory=True)
            previous = _metadata(target / MANIFEST)
            if previous is None:
                return {"state": "external"}
        try:
            state = _synchronize(config, data.resolve(), previous)
        except SourceDeviceBindingError:
            state = "source_changed"
        except SnapshotError as exc:
            state = str(exc)
        except subprocess.CalledProcessError:
            state = "clone_failed"
        except (OSError, TypeError, ValueError, KeyError, RuntimeError):
            state = "snapshot_failed"
        report = {"schema": 1, "state": state, "checked": time.time()}
        if state != "unsafe_path":
            StateStorage(str(data / STATUS)).write_bytes(json.dumps(report).encode())
        return report


def _timestamp(value):
    return datetime.fromtimestamp(value, timezone.utc).isoformat(timespec="seconds")


@contextmanager
def open_snapshot(data_dir=DATA_DIR):
    """Pin one encrypted generation without consulting config or live WeChat."""
    data = Path(data_dir)
    with _locked(data, fcntl.LOCK_SH):
        target = data / "db_snapshot"
        report = _metadata(data / STATUS)
        if report and report.get("state") not in CHECK_STATES:
            raise SnapshotError("invalid_metadata")
        if report and report["state"] == "source_changed":
            raise SnapshotError("source_changed")
        if report and report["state"] not in {"updated", "unchanged"} and not target.exists():
            raise SnapshotError(report["state"])
        _private(target, directory=True)
        files = _files(target, private=True)
        manifest = _metadata(target / MANIFEST)
        details = {"files": len(files),
                   "latest_file_at": _timestamp(max(row[1] for row in files.values()) / 1e9)}
        if manifest is None:
            if report:
                raise SnapshotError("invalid_metadata")
            yield target, {**details, "state": "external", "checked_at": None,
                           "published_at": None, "stale": None}
            return
        if manifest["files"] != files:
            raise SnapshotError("snapshot_changed")
        published = manifest["published"]
        checked = report["checked"] if report else published
        state = report["state"] if report else "unknown"
        if checked < published:
            checked, state = published, "unknown"
        age = time.time() - checked
        yield target, {**details, "state": state, "checked_at": _timestamp(checked),
                       "published_at": _timestamp(published),
                       "stale": state not in {"updated", "unchanged"} or not 0 <= age <= 3 * INTERVAL}
