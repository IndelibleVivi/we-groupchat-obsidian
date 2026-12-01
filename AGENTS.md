# We Groupchat Obsidian — Repo Contract

## Truth Owners & Layout

- **Repository root:** Only `app.py` (macOS py2app menu-bar shell), `mcp_server.py` (optional FastMCP stdio entrypoint), and `setup.py` belong at root. Keep domain behavior in `core/`, providers in `ai/`, reusable UI in `ui/`, C memory scanner in `c_src/`, operator CLIs in `scripts/`, and Finder bundles in `launchers/` (`启动.command` at root is a compatibility stub only).
- **Authoritative docs:** `README.md` / `README.zh-CN.md` (capability & setup), `docs/README.md` (doc index), `docs/current-state.md` (active source/candidate/live state), `docs/semantic-engine.md` & `docs/semantic-rebuild.md` (v3 semantic pipeline & rebuild), `docs/monitor-state-v3.md`, `docs/WINDOWS-PORT-MAP.md` & `docs/WINDOWS-DEVELOPMENT.md` (Windows port module map & phases), `docs/reliability-closure.md` & `docs/recovery-acceptance.md`.
- **Canonical vs derived:** SQLite/CAS ledgers (`MonitorStateStore`, `SourceInventoryStore`, `ConfigStore`, semantic store) own durable state. Generated Obsidian Markdown, indexes, digests, and rendered SVGs (`docs/architecture/*.excalidraw` & `docs/architecture/semantic-implementation.zh-CN.mmd` -> `docs/assets/architecture/`) are rebuildable projections; update sources and regenerate exports together.

## Hard Architectural & Platform Contracts

- **macOS TCC & process lifetime:** Source-guard and mounted-resource timers run inside the long-lived py2app menu-bar process (`AppInstanceLock` singleton). Never reintroduce short-lived LaunchAgent interval workers.
- **Persistent WeChat signing identity:** `core/wechat_resign.py` and `core/wechat_signing_identity.py` must sign with the per-machine persistent self-signed keychain identity (`~/Library/Keychains/wgo-wechat-identity.keychain-db`); **never fall back to bare ad-hoc `codesign --sign -`**, which breaks macOS TCC consent. Never reintroduce process-name kills or post-mutation default-app discovery.
- **Protected WeChat source access:** Transient CLIs that touch the protected WeChat source (`refresh_data_source.py`, `catch_up_monitor.py`) must fail closed unless `--allow-transient-wechat-source-read` is explicitly passed. `scripts/health_check.py` must stay path-free and content-free by default (`--sensitive` explicit-only) and never call the key scanner or `stat` the protected container.
- **Active semantic cutover:** `core/semantic/rebuild.py::GenerationRegistry` selects the sole active knowledge generation. Once pinned or configured with an explicit runtime root, fail closed (`semantic_runtime_root_unavailable` if an external volume is absent) — **never silently fall back to legacy**.
- **Single-writer & redaction boundaries:** `ConfigStore` and `MonitorStateStore` serialize writes via revision CAS and atomic replacement (Windows uses `core/state_storage.py` with verified NTFS DACLs). `core/url_safety.py` is the sole URL redaction authority; remote in-process link preview remains retired and inert (`link_preview_disabled`).
- **Optional read-only MCP:** `mcp_server.py` / `requirements-mcp.txt` are optional; ordinary app install/startup must not require the MCP SDK or probe MCP processes. Send-side tools stay inert `mcp_send_retired` stubs.
- **Platform isolation (`docs/WINDOWS-PORT-MAP.md`):** Keep every Python module classified; only `windows-import-safe` modules enter the Windows import gate. Never pass Windows native paths through POSIX shell unescaping.

## Privacy & Git Hygiene

- Never commit WeChat keys/caches, raw chat identities or message bodies, SQLite databases, logs, Obsidian outputs, OAuth tokens, local absolute paths, or private continuity.
- `scripts/build_share_package.py` packages exact Git commits only; keep `docs/share-package-guide.zh-CN.md` as the sole tracked guide template (never recreate competing root `.txt` guides).

## Verification

- **macOS (full regression authority):**
  ```bash
  .venv/bin/python -m unittest discover -s tests -t . -p 'test_*.py'
  .venv/bin/python -m compileall -q app.py mcp_server.py setup.py ai core ui scripts tests
  for launcher in 启动.command launchers/*.command; do bash -n "$launcher"; done
  ```
  Note: running without optional `requirements-mcp.txt` skips MCP protocol tests and is not full compatibility verification.
- **Windows shared foundation:** Run `.venv\Scripts\python.exe -m unittest tests.windows tests.test_repository_layout tests.test_state_storage ...` (see `docs/WINDOWS-DEVELOPMENT.md` for exact module list) + `compileall`; Windows checks never waive macOS portability/native gates.

## Documentation Triggers

- Update `README.md` & `README.zh-CN.md` for entrypoints, capabilities, privacy boundaries, or layout changes; update `docs/current-state.md` for candidate/live status; update `docs/WINDOWS-PORT-MAP.md` when adding or reclassifying Python modules; update `CONTRIBUTING.md` & `.github/` templates together if review/claim schemas change.
