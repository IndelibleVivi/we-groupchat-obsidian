#!/usr/bin/env python3
"""Local read-only WeChat snapshot queries for shells and agents."""
import argparse
from contextlib import redirect_stderr, redirect_stdout
import json
import os
from pathlib import Path
import signal
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


def positive(value):
    number = int(value)
    if not 1 <= number <= sys.maxsize:
        raise argparse.ArgumentTypeError("请输入正整数")
    return number


def arguments(argv):
    parser = argparse.ArgumentParser(
        prog="wgo",
        description="只读查询本机微信加密快照。每行一条 JSON，时间包含时区。空结果输出零行。",
        epilog="在菜单栏 App 的「设置」中开启「自动更新 CLI 加密快照」。",
    )
    commands = parser.add_subparsers(dest="command", required=True, metavar="命令")
    sessions = commands.add_parser("sessions", help="最近会话，含群/私、时间、名称和摘要")
    sessions.add_argument("--limit", type=positive, default=20, metavar="N", help="最近 N 个会话，默认 20")
    groups = commands.add_parser("groups", help="列出群聊，可按名称模糊筛选")
    groups.add_argument("--query", default="", metavar="Q", help="群名包含 Q，忽略大小写")
    read = commands.add_parser("read", help="按群名、联系人名或 ID 读取消息，按时间正序")
    read.add_argument("chat_name", help="名称、备注或 ID，优先精确匹配，其次唯一的部分匹配")
    read.add_argument("--limit", type=positive, default=100, metavar="N", help="最近 N 条，默认 100")
    read.add_argument("--hours", type=positive, metavar="H", help="仅最近 H 小时，默认不限时间")
    search = commands.add_parser("search", help="跨群搜索，优先 FTS，含相邻上下文")
    search.add_argument("keywords", nargs="+", help="空格分隔关键词，按相邻消息窗口做 AND 匹配")
    search.add_argument("--chats", metavar="A,B", help="逗号分隔的会话名或 ID，默认所有群聊")
    search.add_argument("--days", type=positive, default=30, metavar="D", help="最近 D 天，默认 30")
    commands.add_parser("status", help="检查快照来源、文件数、发布时间和上次检查时间")
    return parser.parse_args(argv)


def _error(code):
    hints = {
        "snapshot_missing": "请在菜单栏 App 的设置中开启自动更新 CLI 加密快照。",
        "key_unavailable": "请在菜单栏 App 中刷新数据源。",
        "ambiguous_chat": "有多个同名会话，请用 sessions 或 groups 输出的 ID。",
        "chat_not_found": "找不到指定会话，请检查名称或 ID。",
        "empty_chat": "会话名称不能为空。",
        "empty_keywords": "关键词不能为空。",
    }
    print(json.dumps({"error": code, "message": hints.get(
        code, "请检查加密快照、读取权限和临时空间。")}, ensure_ascii=False), file=sys.stderr)
    return 1


def main(argv=None):
    args = arguments(argv)
    from core.query_snapshot import SnapshotError, open_snapshot
    from core.key_extractor import KeyCacheError
    from core.source_adapter import SourceUnavailableError, normalize_source_error

    # Library progress can include chat names. Only emit the requested records,
    # after the entire read succeeded and the lock and plaintext are gone.
    try:
        with open(os.devnull, "w") as quiet, redirect_stdout(quiet), redirect_stderr(quiet):
            if args.command == "status":
                with open_snapshot() as (_, status):
                    rows = [status]
            else:
                from core.chat_query import query_database, query_rows
                with query_database() as (db, status):
                    rows = list(query_rows(db, args))
    except SnapshotError as exc:
        return _error(str(exc))
    except KeyCacheError:
        return _error("key_unavailable")
    except FileNotFoundError:
        return _error("snapshot_missing")
    except SourceUnavailableError as exc:
        return _error(normalize_source_error(exc))
    except Exception:
        return _error("query_failed")

    if args.command != "status" and status["stale"]:
        print(json.dumps({"warning": "snapshot_stale", **status}), file=sys.stderr)
    for row in rows:
        print(json.dumps(row, ensure_ascii=False))
    return 0


def terminate(signum, frame):
    raise SystemExit(128 + signum)


if __name__ == "__main__":
    os.umask(0o077)
    signal.signal(signal.SIGTERM, terminate)
    signal.signal(signal.SIGHUP, terminate)
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        raise SystemExit(130)
    except BrokenPipeError:
        raise SystemExit(0)
