"""Read-only, machine-readable chat queries against one locked snapshot."""
from contextlib import contextmanager
from datetime import datetime
import os
from pathlib import Path
import sys
import tempfile
import time

from .config import DATA_DIR
from .key_extractor import is_required_database, read_keys_file
from .query_snapshot import FOLDERS, open_snapshot, SnapshotError
from .url_safety import redact_urls_in_text
from .wechat_db import WeChatDB


@contextmanager
def query_database(data_dir=DATA_DIR):
    """Use the existing key cache and an invocation-private plaintext directory."""
    with open_snapshot(data_dir) as (root, status):
        cached = read_keys_file(os.path.join(data_dir, "all_keys.json"))
        keys = {name.replace("\\", "/"): entry for name, entry in cached.items()}
        selected = {}
        for folder in FOLDERS:
            for name in os.listdir(root / folder):
                rel = f"{folder}/{name}"
                if is_required_database(rel):
                    if rel not in keys:
                        raise SnapshotError("key_unavailable")
                    selected[rel] = keys[rel]
        cache_root = Path(WeChatDB.CACHE_DIR)
        cache_root.mkdir(mode=0o700, exist_ok=True)
        info = cache_root.lstat()
        if cache_root.is_symlink() or info.st_uid != os.getuid() or info.st_mode & 0o077:
            raise SnapshotError("unsafe_path")
        with tempfile.TemporaryDirectory(prefix="wgo-query-", dir=cache_root) as cache:
            # A private in-memory inventory keeps query reads out of the
            # monitor's live ledger, including on cold start.
            db = WeChatDB(str(root), selected, cache_root=cache, locked_snapshot=True)
            with db.source_snapshot():
                yield db, status


def _timestamp(row):
    return datetime.fromtimestamp(row["timestamp"]).astimezone().isoformat(timespec="seconds")


def _resolve(name, aliases):
    name = name.strip()
    if not name:
        raise SnapshotError("empty_chat")
    if name in aliases:
        return name
    query = name.casefold()
    exact = [uid for uid, names in aliases.items() if query in names]
    matches = exact or [uid for uid, names in aliases.items()
                        if any(query in candidate for candidate in names)]
    if not matches:
        raise SnapshotError("chat_not_found")
    if len(matches) != 1:
        raise SnapshotError("ambiguous_chat")
    return matches[0]


def _message(row, uid, name):
    return {"time": _timestamp(row), "id": uid, "chat": redact_urls_in_text(name),
            "sender": redact_urls_in_text(row["sender"]), "text": redact_urls_in_text(row["text"])}


def query_rows(db, args):
    # Use contact order for unnamed groups across all commands. Session order
    # changes with every new message and cannot supply stable display numbers.
    groups = {row["username"]: row["name"] for row in db.get_groups(include_unnamed=True)}
    if args.command == "sessions":
        for row in db.get_recent_sessions(limit=args.limit):
            uid = row["username"]
            yield {"time": _timestamp(row), "type": "群" if row["is_group"] else "私",
                   "name": redact_urls_in_text(groups.get(uid, row["name"])), "id": uid,
                   "summary": redact_urls_in_text(row["summary"])}
        return
    if args.command == "groups":
        fragment = args.query.strip().casefold()
        for uid, name in groups.items():
            if fragment in name.casefold():
                yield {"name": redact_urls_in_text(name), "id": uid}
        return

    names = dict(groups)
    if args.command == "read" or args.chats is not None:
        contacts = db.get_contacts()
        for row in contacts:
            uid = row["username"]
            names.setdefault(uid, row["remark"] or row["nick_name"] or uid)
        for row in db.get_recent_sessions(limit=-1):
            names.setdefault(row["username"], row["name"])
        aliases = {uid: {name.casefold()} for uid, name in names.items()}
        for row in contacts:
            if row["nick_name"]:
                aliases[row["username"]].add(row["nick_name"].casefold())

    now = int(time.time())
    if args.command == "read":
        uid = _resolve(args.chat_name, aliases)
        since = max(0, now - args.hours * 3600) if args.hours else 0
        for row in db.get_messages(uid, since_ts=since, limit=args.limit):
            yield _message(row, uid, names[uid])
        return

    keywords = " ".join(args.keywords).split()
    if not keywords:
        raise SnapshotError("empty_keywords")
    targets = list(groups) if args.chats is None else list(dict.fromkeys(
        _resolve(name, aliases) for name in args.chats.split(",")
    ))
    if targets:
        hits = db.search_messages(keywords, targets, max(0, now - args.days * 86400),
                                  now, limit_per_group=sys.maxsize)
        for uid, rows in hits.items():
            for row in rows:
                yield _message(row, uid, names[uid])
