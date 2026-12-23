# we-groupchat-obsidian

Local-first WeChat knowledge, stories, resources, and reading in Obsidian.

Status: source-distributed macOS application with a semantic-rebuild candidate.
Existing installations keep their legacy monitor until an explicit migration activates a generation. It has a menu-bar app,
an optional legacy read-only MCP compatibility server, operator CLIs, durable
local state, recovery/backup workers and a full regression suite; review the data-flow and account-safety notes before
using it on real chat data. A bundled Python runtime or signed installer is not
currently distributed. The current package metadata identifies the
`v0.1.0-alpha.1` prerelease line; a source checkout, local alias build,
installed copy, and live runtime remain separate acceptance states.

Windows port status: **shared storage and protected credential foundation**. Native macOS/Windows
locks and path providers now support private storage and atomic publication for
configuration, monitor checkpoints, and source inventory. Their schemas and
revision rules are unchanged. Windows privacy uses NTFS permissions rather than
POSIX mode bits; path support remains local-NTFS-only with reparse points rejected.
API/OAuth credentials now use the platform secret interface (Mac Keychain or
Windows Credential Manager); Ollama needs no credential-store access.
This is source portability, not a Windows application: WeChat discovery, source keys,
database reads, monitoring, backup, tray UI, autostart and packaging remain
unsupported. The current Mac source seam and bounded reading rules are shared
for the next adapter. See the [port map](docs/WINDOWS-PORT-MAP.md) and
[Windows contributor handoff](docs/WINDOWS-DEVELOPMENT.md).

A local-first macOS tool for reading your own WeChat desktop database, summarizing group chats, searching messages, and keeping evolving group-chat knowledge and life stories in an Obsidian-friendly Markdown knowledge base.

This is not official WeChat/Tencent software, not a WeChat bot, not employee-monitoring software, and not fully offline when you enable cloud AI. It does not use a WeChat API, does not run a remote service, and does not send your chat history to this project. The app reads local database files on your Mac and calls the AI provider you configure. Built-in remote link preview is disabled and makes zero network requests. Optional MCP read tools separately expose selected local chat-derived data to the MCP client you configure.

Project lineage: this standalone derivative builds on [Qizhan7/mac-wechat-summary](https://github.com/Qizhan7/mac-wechat-summary), which established the local macOS menu-bar summary and MCP foundation. This repository is not connected through GitHub's fork network and is not maintained as an upstream pull-request branch; it continues as a separate local-first Obsidian workflow project. See [NOTICE.md](NOTICE.md).

[完整中文版 README](README.zh-CN.md) · [Documentation and history](docs/README.md)

## Semantic knowledge candidate

The new runtime keeps immutable source versions, extracts zero or more
Observations, and maintains stable Items across chats and days. Life stories,
quotations, practical experience and technical updates share the same pipeline;
there is no interest-score gate for retaining source knowledge. Interest settings
shape reading and brief selection. Claims retain their time, case and conditions;
late replies, corrections and promised resources can reopen the relevant Episode.

Read and control it in Obsidian: Item pages, views, `检索.md`, `管理.md`, editable
follow/mute/wait/query properties, and one revisable daily brief. Generated bodies
preserve detail and evidence; manual edits produce a visible conflict with exact
backup bytes. Captured member names remain available for attribution, with stable
source identities kept separate from display names and people being discussed.
Bodies can use comparison tables, ordered steps, lists and attributed quotations
where the material calls for them. New details can update the original generated
paragraph naturally; unaffected paragraphs, required original wording and manual
edits retain their existing protections. Each paragraph's source callout opens
by default and embeds the exact original evidence blocks in the same note,
with one timestamp range above the captured speakers and their messages; it can
be collapsed while reading. Linked source pages use the same compact layout and
remain in the same vault. The optional [local Obsidian plugin](integrations/obsidian/README.md)
records only a verified visible open and keeps machine properties and duplicate
filename headings out of reading mode, while retaining user properties and the
original editable Markdown. Without it, use explicit read/known actions.
The plugin is source-only and is not installed or enabled automatically.

`WGO/首页.md` connects ready Items, topic views, today's latest successful brief,
search, management and reading status. Recent, new, updated and followed/waiting
lists show the current content version, observed visible-open version and explicit
known version separately. Each list shows up to 20 entries plus its total; no
plugin or extra model call is needed to build the home page. Ordinary user renames
follow identity. A filename that cannot be represented safely as an Obsidian link
is shown without a link, and an overlong title/wait label is replaced with a short
notice rather than truncating a potentially sensitive URL.

Daily reader turns also grow topic navigation without another rebuild. A turn
considers at most 16 Item scopes, reuses durable model decisions, and makes no
new call for unchanged or unchanged deferred work. Views can overlap. Existing
memberships are retained; induction adds useful links rather than removing old
members automatically. In `主题管理.md`, edit a View's `主题说明`, then confirm its
registered action; existing members can be pinned or excluded in the same way.
Definition and member changes commit atomically with their action receipts.
User definitions, pins and exclusions remain authoritative. Complete View context
has a 60 KB admission limit; oversized context stops with an explicit status.

`变化.md` and per-Item change pages compare the current revision with your
explicit known revision: added/removed content, claim withdrawals or changed
conditions, and relation changes remain inspectable with source links. A visible
open never chooses that baseline. Never-known Items show current retained content;
bounded previews disclose omitted detail and link to the complete current Item.
Changes use canonical snapshots and require no additional model calls.

Source-free maintenance handles reading controls first and repairs projections
independently of indexing. Local page failures retain their work while other
independent pages continue; provider stops, unknown outcomes and manual conflicts
keep their existing protections. Reading status reports the separate facets,
and strict rebuild completion checks Item, View, control and home receipts.

New Item pages start with a readable title as their filename, adding a short ID
only for a collision. Existing UUID filenames, saved paths and user renames stay
in place; a later generated title change does not move the page.

The body can combine an exchange into a coherent explanation and select its
key quotations; complete original excerpts remain on linked source pages.
Multiple remaining source links are grouped in a collapsible source callout.
Fresh extraction treats units as retained knowledge and connected scenes, not a
message directory or provenance audit; older page jobs keep their frozen policy
and results.

Known modern extraction output limits preserve the failed page and continue through
smaller exact-coverage jobs. Unknown provider outcomes still block; a separate,
explicit operator authorization may permit one new attempt for a finite set of
exact extraction pages, retaining the original unknown evidence and accepting
possible duplicate model usage. See [rebuild recovery](docs/semantic-rebuild.md).

SQLite remains the canonical store. Embeddings can use an explicitly configured
loopback model service or Cloudflare BGE-M3; derived retrieval can use the local
cosine index or Cloudflare Vectorize. Text generation and typed decisions have
separate routes. A fully local pipeline requires local services for all model
roles and the local index; choosing a local index alone does not make a cloud
embedding route local. Cloudflare usage has reservations, explicit budget
evidence and unknown-outcome recovery.
An operator-managed SSH tunnel can connect the loopback embedding adapter to an
authorized self-hosted server; text then leaves the Mac, while the local index
stays on it. See the [provider data boundary](docs/semantic-providers.md).
The local cosine index uses a private temporary disk cache rebuilt from SQLite
receipts, with bounded vector reads and top-k query memory. Allow local disk
space for that cache; it does not load the full vector collection into RAM.
The app does not create a Cloudflare account, provision an index or grant spending.

Existing installations use the [first-migration runbook](docs/semantic-rebuild.md).
The source-first plan rebuilds semantic knowledge only from captured raw
messages. Old summaries, pages, queue transitions and resources are preserved
as separate, losslessly verified history and exposed through `Legacy/` pages;
they do not become new Items or model tasks. Older plans without the policy
field keep their original legacy-semantic import contract. The migration verifies
two complete source observations and a finite cutover horizon, then switches one
generation pin and checks the restored runtime. Large journals keep immutable evidence outside
small mutable state. `scripts/rebuild_knowledge.py compact-journal RUN_ID` upgrades
an interrupted inline journal, preserving original bytes without starting source
or model processing. `scripts/rebuild_knowledge.py renew-plan RUN_ID` previews
renewing an expired plan for the same candidate before any source capture or
model work; apply requires `--apply --allow-runtime-changes`, preserves the old
plan as immutable evidence, and grants no source/model access.
`scripts/rebuild_knowledge.py relocate RUN_ID
--destination-root /PATH/TO/NEW/ROOT` plans moving an unpinned, pre-activation run
to another already-mounted private local root; mutation needs `--apply
--allow-runtime-changes`, preserves the run/generation and evidence, and never
fabricates a missing root. A source checkout does not migrate or
activate data. All rebuild subcommands use the configured `semantic_runtime_root`
when `--runtime-root` is omitted; an unconfigured installation uses
`DATA_DIR/semantic`. Start with the [reading guide](docs/semantic-workflow.md),
[provider contract](docs/semantic-providers.md), and [candidate status](docs/current-state.md).
Consumer-specific archive producers now belong to external adapters; generic
resource capture, explicit context capture, CAS and mounted backup remain here.

The [development programme](docs/development-programme.md) connects this candidate
to the mature reading workflow: reliable delivery, evolving topic navigation,
evidence-based questions and explicit reading feedback. It distinguishes current
capabilities from further development and real-use acceptance.

## Obsidian output preview

These screenshots document the retained **pre-migration topic/event output**.
They are not screenshots of the semantic candidate described above.

These screens use temporary redacted copies of real exporter Markdown, laid
out as an Obsidian light reading view. To keep the note content crisp and
readable in the README, only the note body is shown—without the sidebar,
ribbon, tab bar, or status bar. Chat names, people, private projects, and local
paths are replaced, while public company names and news topics such as
Cloudflare, DeepSeek, and GitHub remain. The schema, wiki links, title markers,
and note sections retain the real workflow format.

![Daily Digest with linked notes, resource opportunities, and risk items](docs/assets/readme/obsidian-daily-digest.png)

**Daily Digest** — One daily page for notes worth revisiting, resource
opportunities, and risk items. Linked titles open the underlying knowledge
note. Digests for the current month live directly under `Daily Digest/`; older
months are archived under `Daily Digest/YYYY-MM/`.

![Global date index linking the complete knowledge-note history](docs/assets/readme/obsidian-date-index.png)

**Browse by date** — Global and per-chat `00-按日期.md` pages organize the full
note history as lightweight wiki-link maps without duplicating note bodies or
creating a second monthly archive.

### Different knowledge-note types

![Ordinary topic or news knowledge note](docs/assets/readme/obsidian-note-plain.png)

**Ordinary / news topic** — Keeps a structured summary, key facts, related
topics, and a source window for later search, linking, and reorganization.
Public companies and news subjects are intentionally left readable.

![Link-specialized knowledge note](docs/assets/readme/obsidian-note-link.png)

**`[链接]` note** — Adds public URLs and link resource metadata to the summary
and source trail, making it easy to move from the discussion back to the
original material.

![File-specialized knowledge note](docs/assets/readme/obsidian-note-file.png)

**`[文件]` note** — Records the filename, message time, sender clue, and archive
resolution state. When the opt-in local archive resolves unique bytes, the note
links to that private content-addressed object; otherwise it can still provide
the matching WeChat month-folder hint. Attachment bytes are not copied into the
vault itself. Each file or attachment mention (and its time/sender, archive
state, object link, and month hint) renders as a single compact bullet.

## One real DeepSeek API usage sample

<table>
  <tr>
    <td width="50%"><img src="docs/assets/readme/deepseek-usage-overview-2026-08-10.png" alt="DeepSeek API spend, request, and token overview"></td>
    <td width="50%"><img src="docs/assets/readme/deepseek-v4-flash-usage-2026-08-10.png" alt="deepseek-v4-flash request and token distribution"></td>
  </tr>
</table>

The screenshots show one real monitor deployment from `2026-07-12` through
`2026-08-10`: `2,980` `deepseek-v4-flash` API requests, `23,167,525` tokens, and
`¥19.78 CNY` shown by the account dashboard. The uneven spikes include a
historical catch-up run; they are not a steady daily baseline or a fixed-cost
promise for another installation.

DeepSeek bills actual token usage and distinguishes cached input, uncached
input, and output tokens. Cost also varies with the model, prompt and output
length, cache hits, and current official rates. This historical monitor did not maintain
a billing ledger; the figures above come from DeepSeek Platform. The semantic
provider ledger now records local usage and reservations, but it does not replace
an account bill:

- [View your actual account usage](https://platform.deepseek.com/usage) (sign-in required)
- [View current official pricing](https://api-docs.deepseek.com/quick_start/pricing/)
- [Learn how token usage is measured](https://api-docs.deepseek.com/quick_start/token_usage/)

For a per-API-key breakdown, follow the
[official FAQ](https://api-docs.deepseek.com/faq/): select a month on the Usage
page and choose `Export`; the downloaded `amount` CSV groups usage by key. This
README links to the live pricing page instead of copying a price table that can
become stale.

## Architecture

![Conversations into continuing knowledge, reading and resources](docs/assets/architecture/semantic-functional.en.svg)

The functional map shows the reader's path: selected conversations and preserved
legacy knowledge become continuing Items, readable Markdown, search, briefings,
follow-up and reading controls. Links, attachment consent and resource backup
keep their independent lane. This describes the semantic source candidate;
a completed migration and activation are required before using it.

The active generation selects one canonical pipeline. Raw capture commits before
its captured cursor; accepted semantic work commits before its applied cursor.
Known deferred input can wait while later knowledge is processed. It replans
when Item/View evidence changes; applied progress still waits at the unresolved
gap, and unchanged polling does not spend another model call.
Indexes, Obsidian files and notifications follow durable outboxes and receipts.
The same engine serves migration and live increments. Source inventory, key
recovery, process-lifetime access and selected-resource backup keep their existing
owners. The migration journal lives outside the candidate generation so a partial
cutover cannot disappear with a failed candidate.

Editable source: [functional map](docs/architecture/semantic-functional.en.excalidraw).
Implementation details: [module and authority map](docs/assets/architecture/semantic-core.en.svg)
and the [implementation walkthrough, with expandable full Mermaid and source anchors](docs/architecture/semantic-implementation.md).
Detailed contracts: [store](docs/semantic-store-contract.md),
[engine](docs/semantic-engine.md), [v3 progress](docs/monitor-state-v3.md),
[reading](docs/semantic-reading.md), and [migration](docs/semantic-rebuild.md).

An explicitly configured semantic runtime root must remain available. If its
external volume is missing, the app and legacy commands fail closed with
`semantic_runtime_root_unavailable`; restore the same root before continuing.

<details>
<summary>Pre-migration architecture and retained source/resource foundation</summary>


![we-groupchat-obsidian architecture](docs/assets/architecture/we-groupchat-obsidian-architecture.en.svg)

The diagram follows the main path from the encrypted local WeChat database,
through source normalization, incremental monitoring, and replaceable AI
interpretation, into the project's durable knowledge and attention surfaces.
Its most important boundaries are:

- The WeChat database remains the raw source authority. The project reads local
  files and maintains its own decrypted cache; it does not write back to WeChat.
- `monitor_knowledge.db` owns derived knowledge state (`topics`, `events`,
  `relations`, FTS, and the attachment catalog). Attachment mentions commit in
  the same transaction as their Knowledge event; byte resolution and copying
  run later, so an archive failure never rolls back the event or rewinds its
  monitor checkpoint. Markdown notes, date indexes, and Daily Digests are
  rebuildable projections: commit first, project second.
- The optional source guard is a separate control-plane component, not part of
  `TopicMonitor`. Its timer runs inside the long-lived menu-bar app so protected
  WeChat access keeps one process identity instead of repeatedly prompting on
  short-lived wakes. It can request a normal background WeChat launch after
  grace, budget, and backoff checks, but never kills or re-signs WeChat, drives
  its UI, performs login, or treats an unknown process lookup as absence.
- A durable, path-free source inventory tracks the expected logical message-DB
  shards separately from their current generations. Missing files/keys,
  cache-only copies, and unreadable shards remain explicit incomplete states;
  they are never converted into “no new messages.” Monitor/catch-up stop before
  advancing, while selected-resource and Direct Drive scans may process present
  shards only with a `source_degraded` result.
- File attachment bytes can be preserved in a private local SHA-256
  content-addressed archive. The declared month's cache supports exact names
  and duplicate suffixes with or without a space before `(N)`; declared
  metadata and differing-byte ambiguity checks still apply. An optional backup
  copies immutable objects to an ordinary filesystem target; verification proves the target bytes only, not a
  sync provider's cloud-upload state.
- The default selected-resource backup lane needs no OAuth: it intersects
  actively monitored chats with an independent explicit selection, captures
  exact link and file metadata occurrences, optionally resolves explicitly
  enabled files into the shared CAS, and
  delegates immutable objects plus privacy-bounded catalogs and Markdown views
  to an existing mounted folder such as Google Drive for Desktop. A
  `sync_delegated` receipt proves target bytes, not provider-side upload.
  Each run also maintains a conspicuous `00-打开微信资源备份.md` portal at the
  mounted backup root. Parallel `文件备份`, `待补齐附件`, and `资源索引` views
  separate delivered bytes from every unresolved/attention state. Delivered
  month pages list one row per digest plus occurrence counts and link to the one
  shared CAS copy; pending pages never expose a target link.
  Repeated runs preserve unchanged index pages and ownership manifests without
  rewriting them; missing generated pages are still rebuilt.
  Scan, backfill, projection, and handoff hold canonical selection under the
  capture lock; real-output-root and target locks serialize aliases and
  cross-database writers. Busy, unknown, or nested failure states fail closed
  instead of being inferred as successful.
- Direct Google Drive file sync is a separate, optional advanced path. It scans
  only user-selected chats with per-chat x message-shard cursors so a partial
  shard read cannot skip files. File messages need no Knowledge hit and enter
  the archive-owned provider-neutral CAS catalog. Each digest uploads once,
  transfers larger than 5 MiB resume from server-confirmed offsets, and
  human-readable chat/month shortcuts provide the visible projection. Google
  Drive file IDs, not visible names or paths, own remote identity.
- Remote AI calls cross the Mac-local boundary. Ollama can keep text
  interpretation local; embedding and index routes have separate data boundaries. Built-in remote URL preview is disabled; URL
  credentials are redacted before links enter AI prompts or human-readable
  projections while exact URL identity stays in the private local ledger.
- Saving knowledge, interrupting with a notification, and creating later action
  in Review Queue are separate decisions. MCP is an optional legacy read-only
  compatibility surface; its former WeChat UI sending path is retired.

The boxes are logical responsibilities inside one local application, not
independently deployed microservices. Editable sources:
[English-first Excalidraw](docs/architecture/we-groupchat-obsidian-architecture.en.excalidraw) ·
[Chinese-first Excalidraw](docs/architecture/we-groupchat-obsidian-architecture.zh-CN.excalidraw).

</details>

## Features

The semantic generation adds the workflow above after migration. The following
menu summaries, source and resource capabilities remain available; topic/event
notes, the old Review Queue and old digest layout apply only before migration.

- Menu bar summaries for new messages, custom ranges, and day-based reviews.
- Group chat organization and batch summaries.
- Cross-chat keyword search with optional AI summarization.
- [Read-only `wgo` CLI](#read-only-wgo-cli) for shell scripts and local agents, backed by an optional encrypted APFS snapshot.
- Topic monitor for links, tutorials, product ideas, experiments, fixes, gossip, or any custom interest, with an independent background-notification toggle that does not stop monitoring or Obsidian writes.
- Local SQLite knowledge store plus Obsidian export, with distinct markers and resource metadata for ordinary, `[链接]`, `[文件]`, and `[链接+文件]` notes.
- Daily Digest with links back to single notes, plus an actionable review queue for concrete follow-up, import, reference, and risk-review work.
- Global and per-chat link-only `00-按日期.md` maps for browsing the complete note history without duplicating note bodies.
- Resource-lead detection for "can share privately / will share later / not public yet" situations where the artifact is not attached yet.
- Opt-in attachment cataloging plus a private local content-addressed archive that deduplicates identical bytes; file and image kinds are selected explicitly.
- Optional WeChat source guard inside the long-lived menu-bar runtime, with grace, pause, restart budget, exponential backoff, and content-free receipts.
- Provider-neutral filesystem snapshots for the attachment archive, including plan, run, verify, and read-only restore planning.
- Default no-OAuth selected-resource backup through an existing mounted filesystem such as Google Drive for Desktop, with exact link occurrences, shared-CAS files, lightweight Obsidian indexes, catalog snapshots, and honest `sync_delegated` receipts.
- Machine snapshots seal independently of Obsidian and mounted-view rendering.
  A complete catalog remains usable when either projection fails; run results
  report each projection separately, and the CLI still exits with attention
  required when the overall update is incomplete.
- Optional advanced selected-chat file sync through the Google Drive API, with a separate selection/control plane, durable queue, chat/month shortcuts, retry/reconcile, and no automatic deletion.
- Exact URL extraction with credential-safe display/export redaction; built-in remote link preview is disabled and performs zero network requests.
- CLI and `.command` maintenance entrypoints for users whose menu bar icon is hidden.
- Optional legacy read-only MCP compatibility server for chat lookup, search, summaries, images, and existing group/bookmark inspection. It is an explicit opt-in install (`requirements-mcp.txt`); the menu-bar app does not embed or manage it. It cannot send messages or mutate local metadata.

## Privacy and Safety

- The selected embedding route receives redacted retrieval text: a configured
  loopback service or Cloudflare. Vectorize receives derived vectors and bounded
  identity metadata when selected. The local adapter rejects external endpoints
  and redirects; the operator must also configure the service to use local models.
  See [provider boundaries](docs/semantic-providers.md).
- Runtime data is local by default: `~/.we-groupchat-obsidian/`.
- API keys use the native protected credential service (macOS Keychain in the current app); config files are not an API-key fallback.
- WeChat database keys, logs, SQLite files, Markdown exports, and `.venv/` should never be committed.
- The attachment catalog, local archive, source-guard state/receipts, and backup
  snapshot manifests/catalogs are private runtime data. Archive objects contain the original
  attachment bytes; do not commit or publish them.
- A configured backup target is just a filesystem path. If that path sits in a
  Google Drive, Dropbox, iCloud Drive, or other sync folder, that provider may
  receive the archived bytes and manifests under its own privacy rules. The
  filesystem snapshot backend still has no provider API and cannot verify
  provider-side upload.
- Direct Google Drive sync is a different opt-in backend. It requests only the
  `drive.file` OAuth scope. The refresh token stays in macOS Keychain; access
  tokens stay in memory; the user's Installed desktop app OAuth client JSON is
  copied to private runtime storage with mode `0600` and must never be
  committed. For selected chats, the configured stable alias, file name, and
  file bytes are sent to the user's Drive. Raw `@chatroom` usernames, message
  bodies/XML, `source_message_id`, `wxid`, and WeChat cache paths are not Drive
  metadata. The project does not delete Drive files, WeChat cache, or local CAS
  objects.
- Extracting database keys may require re-signing `WeChat.app`. The regular double-click flow does not silently do this; commands that perform it are explicit. Re-signing binds one canonical bundle path and, when running, its exact PID/launch/executable identity through privilege acquisition, graceful termination, signing, independent verification, and exact-path reopen. Ambiguity or identity change stops the operation. Signing uses a persistent per-machine self-signed identity (`WGO WeChat Stable Identity`) created on first use in `~/Library/Keychains/wgo-wechat-identity.keychain-db` with a mode-0600 password sidecar; macOS retains consent granted to that stable identity across restarts, while a bare ad-hoc signature is re-prompted repeatedly. A WeChat update restores the official signature, so the explicit re-sign step must be run again after each update.
- macOS may ask once per menu-app process for access to WeChat App Data. The
  project does not schedule short-lived source/resource workers that would make
  that process-lifetime consent recur; attachment-byte resolution is a separate
  in-memory session opt-in that resets on every app restart and is never
  restored from config. Turning it off also cancels the in-flight resolver
  before its next attachment-byte operation. Link-only backfill never reads the
  attachment cache.
- Cloud AI providers receive the text you ask them to summarize. Semantic
  extraction can include bounded, already captured context from the same chat
  and source namespace alongside new material; it goes to the selected Text
  provider as context and does not advance source progress again. Ollama can
  keep text generation local; the embedding and index routes follow their
  separately selected local or remote boundaries.
- Built-in remote link preview is retired from normal runtime and performs zero network requests. A legacy saved `monitor_fetch_links: true` value is accepted only for compatibility and is forced off; there is no menu or CLI path that re-enables it. Exact observed URLs remain in the private local ledger for deterministic identity. Human-readable projections, snapshots/exports, Review Queue, Daily Digest, AI prompts, and error text use one canonical display form that redacts credential-bearing query and fragment fields, including common AWS, GCS, and Azure signed-URL parameters. This repository does not claim to provide a hardened crawler.
- MCP read tools expose local chat-derived data to the configured MCP client and may pass it to the configured AI provider for summaries. MCP is read-only: it does not advance bookmarks or mutate group metadata.
- MCP message sending is retired, not merely disabled. The legacy `prepare_send_message`, `confirm_send_message`, and `send_message` tool names return the stable content-free code `mcp_send_retired` and never touch WeChat UI. Legacy send config keys remain loadable but are inert.

Before making a fork public, run a local scan:

```bash
git status --short
rg -n "sk-|api[_-]?key|secret|token|password|BEGIN .*PRIVATE|wxid_|chatroom|\\.we-groupchat-obsidian|\\.wechat-summary|all_keys|enc_key|image_aes_key" .
```

When sharing the project, send the [public repository](https://github.com/IndelibleVivi/we-groupchat-obsidian)
or the [Chinese README](https://github.com/IndelibleVivi/we-groupchat-obsidian/blob/main/README.zh-CN.md).
Do not re-zip a checkout that you have already run; it may contain `.venv`,
local runtime state, caches, logs, or private debugging material.

The public repository is the canonical distribution and update path. The zip
builder is retained only as a historical offline fallback for environments
without Git/network access, or when an exact-commit archival artifact is
required; it is not the normal way to share this project. If that fallback is
needed, build only from an exact committed Git tree. The package contains a v2,
hash-bound `share-manifest.json`; payload files, the generated
`群友使用说明.md`, and its source template
`docs/share-package-guide.zh-CN.md` are exact-commit/hash/secret-scan bound.
`source_commit` must be a 40- or 64-hex immutable object ID. A copied tree
without `.git` can build only from that manifest allowlist and guide control,
and fails closed if a bound member is missing, modified, secret-bearing,
symlinked, or non-regular:

```bash
.venv/bin/python scripts/build_share_package.py
```

The fallback zip includes a compatibility-named `群友使用说明.md` offline
quick-start file and omits internal handoff docs such as
`docs/working-continuity.md` and `docs/superpowers/`.

## Requirements

- macOS 12+
- Python 3.10+
- WeChat for macOS, logged in
- Xcode Command Line Tools
- One AI provider API key, or local Ollama
- Obsidian is optional

Supported AI providers: Qwen, DeepSeek, Claude, OpenAI, Ollama.

The Qwen provider accepts `ai_base_url` for a regional Model Studio
OpenAI-compatible endpoint. Structured monitor calls use
`monitor_ai_timeout_seconds` (90 seconds by default) and default to Qwen's native
`enable_thinking=false`. Operators can opt in with `monitor_ai_thinking: true`;
historical configs without this field retain the default. Custom
OpenAI-compatible providers inherit the same monitor timeout. For a known
compatible custom endpoint, explicitly set
`custom_thinking_parameter` to `thinking` (DeepSeek dialect) or `enable_thinking`
(Qwen dialect) to forward the monitor's `monitor_ai_thinking` setting. Its default
is empty, preserving ordinary custom requests. Forwarding the flag does not prove
that an intervening gateway or upstream model honors it.

For a custom endpoint that supports server-sent events, explicitly set
`custom_streaming: true` to collect streamed text. WGO returns a result only
after the provider reports `finish_reason="stop"`; interrupted streams never
become partial successful output. This option is absent by default and does
not change historical config fingerprints. It changes transport, not the
provider route, retry policy or unknown-job reconciliation rules.
Both streaming and non-streaming responses with `finish_reason="length"` or
MiMo's documented `repetition_truncation` fail as known truncated output;
their partial text is never accepted. This classification does not reconcile
historical unknown outcomes.

When DeepSeek is selected without an explicit `ai_model`, the current default
is `deepseek-v4-flash`; a different compatible model can still be configured.

## Quick Start

Ordinary startup preserves the existing monitor. To adopt semantic Items and
briefs, complete the separate [migration procedure](docs/semantic-rebuild.md);
opening the app or installing the optional plugin does not activate a generation.

```bash
git clone https://github.com/IndelibleVivi/we-groupchat-obsidian.git
cd we-groupchat-obsidian
./启动.command
```

On the first run, or after `requirements.txt` changes, `启动.command` asks before
creating/updating `.venv` and installing dependencies. It proceeds only after an
explicit `y`; declining exits without installing anything. A successful first
setup also builds and ad-hoc signs the machine-local alias bundle at
`dist/WeGroupchatObsidian.app`. Ordinary starts and newly installed LaunchAgents
reuse that stable bundle identity; the launcher no longer falls back to
`python app.py`. The alias bundle still depends on this checkout and its
`.venv`, so this remains a source-distributed macOS menu-bar app with no signed
installer, `.dmg`, or bundled Python runtime.

The ordinary install stays on `requirements.txt` and never imports the MCP SDK.
If you also want to run the optional legacy read-only MCP server, install its
SDK into the checkout's virtual environment after the app works. Quick Start
starts a `.command` launcher and does not activate the shell virtual
environment, so use the explicit interpreter path:

```bash
./.venv/bin/python -m pip install -r requirements-mcp.txt
```

The launcher installs only `requirements.txt`; it never adds or removes the
optional package in an existing environment.

macOS may request access when each long-lived menu-app process first reads
WeChat App Data. The ordinary monitor, source guard, and resource timers stay
inside that process instead of spawning a Python process per interval. Default
health inspection does not `stat` the protected WeChat container. A separate
short-lived maintenance process may read the source only when
`--allow-transient-wechat-source-read` is explicit, and macOS may show that
one-shot process its own consent prompt.

If WeChat was updated or key extraction needs a fresh authorization:

```bash
./启动.command --allow-wechat-resign
```

If more than one WeChat installation exists, bind the intended bundle instead
of relying on LaunchServices discovery:

```bash
./启动.command --allow-wechat-resign --wechat-app=/Applications/WeChat.app
```

WGO source admits protected binary cipher-context key recovery for macOS WeChat
`4.1.11 (269136)` and `4.1.15 (270102)` on arm64. The dated maintainer native
canary remains limited to 4.1.11; see [recovery evidence](docs/recovery-acceptance.md).
Protected-key profiles are bound to an exact WeChat
build, and every candidate must pass page-one HMAC verification against its
encrypted database before entering the private key cache. An unknown future
build fails closed and preserves the previously verified cache.

The scanner executable is admitted only from an immutable build directory
whose receipt binds the C source digest, compiler binary/version/target,
explicit target architecture, flags, and produced binary digest. A single
atomic `scanner-current.json` pointer selects the complete build; an old fixed
binary or a partially published build is never executed.

First monitor enablement still starts from now. After per-shard cursors exist,
a replacement generation or newly discovered logical shard is blocked before
any page read or AI call with `source_generation_admission_required`. The
returned content-free plan binds the exact inventory and old/new generations;
ordinary monitoring never borrows a global timestamp to skip older unseen
rows. An explicit continuity proof or bounded replay/reconciliation remains an
operator migration step.

Daily Digest Markdown uses durable atomic publication. Canonical event commits
also enqueue a SQLite invalidation in the same transaction; the menu timer and
event path rebuild existing affected Digests before acknowledging that journal.
If an event committed before its monitor cursor, retry adopts the stable
`source_batch_id`, repairs projections, and advances the batch without calling
the AI provider again.

### AI error messages

An explicit credit or balance exhaustion response is reported as exhausted
quota, including when a proxy wraps it in an authentication error. A `429`
request-limit response, including a per-minute "quota exceeded" message, asks
you to wait; it does not by itself mean that you need to add credit or replace
your API key.

### Documentation map

Use the [documentation and history index](docs/README.md) to distinguish current
contracts, retained compatibility paths and dated acceptance evidence.

- [Source reliability](docs/source-reliability.md) / [中文版](docs/source-reliability.zh-CN.md):
  detailed source, archive, mounted backup, Direct Drive and rollout procedures.
- [Resource specification](docs/resource-capture-and-mounted-backup-spec.md):
  occurrence, selection, projection, handoff, coverage and failure semantics.
- [Recovery acceptance](docs/recovery-acceptance.md) and
  [reliability closure](docs/reliability-closure.md): maintained recovery/failure
  contracts, with historical canaries and authoring limits explicitly scoped.
- [Semantic workflow](docs/semantic-workflow.md), [rebuild](docs/semantic-rebuild.md)
  and [current status](docs/current-state.md): reading, migration and candidate boundaries.
- [CONTRIBUTING](CONTRIBUTING.md) and [AGENTS](AGENTS.md): contribution and source
  ownership; [Windows development](docs/WINDOWS-DEVELOPMENT.md) owns sequencing,
  while the [port map](docs/WINDOWS-PORT-MAP.md) owns module status.
- [Offline-guide template](docs/share-package-guide.zh-CN.md): the exact-commit
  builder's sole source for `群友使用说明.md`.

### Monitor decision acceptance and pending work

This section describes the retained legacy monitor. Active semantic generations
use [accepted jobs and whole-batch dispositions](docs/semantic-engine.md) and
[separate captured/applied vectors](docs/monitor-state-v3.md).

Monitor responses require an explicit boolean `match` and integer `score` in
0–100; retained candidates also need a non-empty body. Invalid, empty or
truncated JSON is `ai_invalid_response`, never a successful negative decision.
Bounded short retries and durable backoff preserve the source position.

Before a production cursor batch reaches AI, the existing private checkpoint
stores a content-free `pending_source_batch`: exact message IDs, cursor boundary,
content fingerprint and policy binding. Restart re-reads that exact bounded
batch even if new messages arrive or the run limit changes. A committed event is
reused before context/provider work. Source or policy drift stops explicitly;
no reset or new interpretation is chosen silently. No raw message bodies are
added to checkpoint storage. A separate per-state execution lock prevents two
workers from replaying one pending request concurrently. Health reports pending
batch and invalid-response counts without exposing identities or bodies.

See [recovery acceptance](docs/recovery-acceptance.md#monitor-acceptance-and-frozen-batches)
for recovery limits, policy changes and verification. This does not change
resource permissions, attachment consent, notification selection or deployment.

## Read-only wgo CLI

After the [first launch](#quick-start), open **设置 → 自动更新 CLI 加密快照（每 5 分钟）**
in the menu app. This opt-in setting starts a check immediately and every five
minutes while the app runs. The source and WGO data directory must share an APFS
volume. Pausing updates leaves the last snapshot readable.

Run `./scripts/wgo --help` from the checkout. For a short command in any directory,
link the launcher once and put its directory on your shell's search path.

```bash
mkdir -p "$HOME/.local/bin"
ln -s "$PWD/scripts/wgo" "$HOME/.local/bin/wgo"
export PATH="$HOME/.local/bin:$PATH"
wgo status
wgo sessions --limit 3
wgo groups --query "Book"
wgo read "Book club" --hours 24 --limit 50
wgo search reading list --chats "Book club,Study group" --days 7
```

Each result is one JSON line. A successful empty query prints zero lines.
`sessions` returns the 20 most recent chats by default. Its `type` field
uses `群` for groups and `私` for private chats. Use the `id` from
`sessions` or `groups` if a name matches more than one chat. `read` returns
the last 100 messages by default, oldest first. `search` defaults to all groups
over 30 days. Keywords must all occur within a three-message window, and results
include context. Timestamps include a UTC offset. Failures exit nonzero with
diagnostics on stderr.

`wgo status` reports publication time, last check and latest file modification.
A failed check or a gap over 15 minutes marks a managed snapshot stale. Queries
warn on stderr when using that snapshot. A compatible externally managed
`db_snapshot/` reports `external` with unknown check time and freshness.
The app leaves its publication to the existing writer.

The CLI uses the checkout's Python environment, the private encrypted snapshot
and the existing local key cache. It runs locally without an MCP server or AI
provider. Access requires the same macOS user's permissions and a writable
temporary directory. A caller with both files and keys can read chat history.
Only give that access to trusted clients. Temporary plaintext is removed on
normal exit. See [snapshot behavior and recovery](docs/source-reliability.md#encrypted-cli-snapshots).

## Useful Commands

After semantic activation, legacy configure/backfill/catch-up/digest/review and
reorganization commands stop before opening old writers. Use the menu app and
Obsidian controls for current work, `scripts/rebuild_knowledge.py status RUN_ID` for
migration state, and `scripts/health_check.py --semantic-json` for content-free
health. The following legacy commands remain available before migration or after
an explicit rollback; source, resource, health and autostart commands retain their
own scopes.

The canonical Finder helpers live in `launchers/` and can be double-clicked or
run from Terminal. The root `启动.command` remains as the single compatibility
entrypoint for existing source installs and LaunchAgents.

| Command | Purpose |
| --- | --- |
| `./启动.command` | Start the menu bar app |
| `./launchers/配置关注推送.command` | Configure topic monitoring without using the menu bar UI |
| `./launchers/健康检查.command` | Redacted durable-state health check; it does not probe the protected WeChat container |
| `./launchers/刷新数据源.command` | Handle any exact-target re-sign, open the stable app, then use `🔄 刷新数据源` in its menu |
| `./launchers/历史总结到Obsidian.command` | Backfill historical summaries into Markdown |
| `./launchers/整理Obsidian输出.command` | Re-export and organize Markdown notes |
| `./launchers/安装自动启动.command` | Install LaunchAgent autostart |
| `./launchers/卸载自动启动.command` | Remove LaunchAgent autostart |
| `./launchers/补跑遗漏笔记.command` | Audit or apply bounded monitor catch-up |

Equivalent CLI flags:

```bash
./启动.command --setup-only
./启动.command --configure-monitor
./启动.command --health-check
./启动.command --refresh-data-source
./启动.command --backfill-history
./启动.command --organize-obsidian
./启动.command --install-autostart
./启动.command --uninstall-autostart
```

The default health output is content-free and path-free. It now separates the
operational facts that were previously easy to collapse:

| Health line | What it proves |
| --- | --- |
| `Monitor state` | Per-chat state files are valid, missing, corrupt, or the last runtime result observed a revision conflict. Corrupt state blocks progress; it is never reset to now. |
| `Monitor operational status` | Distinguishes enabled, healthy, blocked, stale and unknown; reports recorded attempt/success times separately from the source-message watermark. A verified EOF check stays healthy even with no new messages. |
| `Monitor raw cursor progress` | Counts of checkpointed chats and generation-bound shard cursors; no chat or cursor value is printed. |
| `Source inventory` | Complete versus degraded/uninitialized inventory plus present, missing, cache-only, key-missing, and unreadable counts. “Complete” requires a complete expected-shard inventory, stable current generations, and successful reads. |
| `Mounted resource handoff` | Existing destination binding and latest snapshot handoff evidence. `provider_side_sync=unknown` and `remote_verified=False` remain explicit even after `sync_delegated`; Obsidian and target projections are `not_probed` by this read-only check. |
| `Google Drive API remote verification` | Count of objects verified through the optional Direct Drive API ledger. It is separate from source completeness and mounted-folder delivery. |
| `Link preview` / `MCP compatibility` / `Windows` | Preview is disabled with zero requests; MCP is legacy read-only and send-retired; the storage/credential foundation is source-level support; Windows product support remains unclaimed. |

`--sensitive` may show local paths, chat names, topic titles, source-relative
paths, and opaque shard IDs for deliberate on-device debugging. Default output
never prints those values, message text, API endpoints, or token material.

An explicit stopped-app `scripts/recover_source_device.py` can prove old-shard continuity
after macOS device renumbering and save a config binding without resetting checkpoints
or bypassing actual source changes. See [device recovery](docs/source-reliability.md#menu-app-device-renumber-recovery)
for source consent, exact LaunchAgent restoration and acceptance steps.

The menu shows the enabled switch, operational state, bounded blocked reasons, last recorded
attempt/success and message watermark. Freshness uses three configured intervals, with a
15-minute floor. Health reads existing config and durable namespace evidence without source
metadata, discovery or initialization; ambiguous legacy identities remain explicit. Config
corruption/non-regular files fail closed. These observations do not replace cursor authority.

Encrypted source rebuilds decrypt a coherent private DB/WAL copy so ordinary live writes during
slow decryption do not repeatedly discard the work. Capture-time changes and real generation
changes still fail closed. Rebuilds temporarily require disk space for the encrypted pair in
addition to the decrypted cache; see [source-read boundaries](docs/source-reliability.md#bounded-source-read-load).

Monitor maintenance helpers:

```bash
.venv/bin/python scripts/daily_digest.py
.venv/bin/python scripts/review_queue.py list
.venv/bin/python scripts/review_queue.py audit
.venv/bin/python scripts/review_queue.py cleanup
.venv/bin/python scripts/review_queue.py cleanup --apply
.venv/bin/python scripts/review_queue.py show <item-id>
.venv/bin/python scripts/review_queue.py mark <item-id> reviewed
.venv/bin/python scripts/organize_obsidian.py --taxonomy-dry-run
.venv/bin/python scripts/organize_obsidian.py --taxonomy-review-brief
.venv/bin/python scripts/organize_obsidian.py --dry-run
.venv/bin/python scripts/organize_obsidian.py --knowledge-audit
.venv/bin/python scripts/organize_obsidian.py --knowledge-audit --knowledge-audit-output "<path-to-report.md>"
.venv/bin/python scripts/repair_relations.py audit
.venv/bin/python scripts/repair_relations.py audit --db "<path-to-knowledge.db>"
.venv/bin/python scripts/repair_relations.py apply-known-invalid --backup "<new-backup.db>" --expect-count "<fresh-exact-count>" --confirm DELETE_EXACT_KNOWN_INVALID_RELATIONS
.venv/bin/python scripts/organize_obsidian.py --date-indexes-only
.venv/bin/python scripts/health_check.py --sensitive
.venv/bin/python scripts/health_check.py --delete-sensitive-key-log
```

Source reliability helpers:

```bash
# Optional source guard: disabled by default; the long-lived menu app owns its timer.
.venv/bin/python scripts/wechat_source_guard.py status
.venv/bin/python scripts/wechat_source_guard.py enable
.venv/bin/python scripts/wechat_source_guard.py pause --hours 8
.venv/bin/python scripts/wechat_source_guard.py pause --indefinite
.venv/bin/python scripts/wechat_source_guard.py resume
.venv/bin/python scripts/wechat_source_guard.py check
# Removes an obsolete short-lived agent if upgrading an older installation.
.venv/bin/python scripts/wechat_source_guard.py uninstall-agent

# Attachment archive: disabled by default; historical backfill is read-only unless --apply is explicit.
.venv/bin/python scripts/attachment_archive.py status
.venv/bin/python scripts/attachment_archive.py run
.venv/bin/python scripts/attachment_archive.py retry --mention-id <id> --run
.venv/bin/python scripts/attachment_archive.py backfill
.venv/bin/python scripts/attachment_archive.py backfill --apply

# Default selected-resource mounted backup: no OAuth or Drive API.
.venv/bin/python scripts/resource_backup.py list-chats
.venv/bin/python scripts/resource_backup.py set-selected-chats 1
.venv/bin/python scripts/resource_backup.py clear-selected-chats
.venv/bin/python scripts/resource_backup.py set-target "<existing-mounted-directory>"
.venv/bin/python scripts/resource_backup.py set-link-export-mode redacted
.venv/bin/python scripts/resource_backup.py init
.venv/bin/python scripts/resource_backup.py enable
.venv/bin/python scripts/resource_backup.py disable
.venv/bin/python scripts/resource_backup.py backfill-links --all
.venv/bin/python scripts/resource_backup.py backfill-links --all --apply --run-id <run-id-from-plan>
.venv/bin/python scripts/resource_backup.py backfill-links --from YYYY-MM-DD
.venv/bin/python scripts/resource_backup.py backfill-links --from YYYY-MM-DD --apply --run-id <run-id-from-plan>
.venv/bin/python scripts/resource_backup.py backfill --all
.venv/bin/python scripts/resource_backup.py backfill --all --apply --run-id <run-id-from-plan>
.venv/bin/python scripts/resource_backup.py backfill --from YYYY-MM-DD
.venv/bin/python scripts/resource_backup.py backfill --from YYYY-MM-DD --apply --run-id <run-id-from-plan>
.venv/bin/python scripts/resource_backup.py status
.venv/bin/python scripts/resource_backup.py plan
.venv/bin/python scripts/resource_backup.py run
.venv/bin/python scripts/resource_backup.py run --resolve-files --resolve-limit 10
.venv/bin/python scripts/resource_backup.py verify
# Legacy-agent inspection/removal only; new installation is refused.
.venv/bin/python scripts/resource_backup.py agent-status
.venv/bin/python scripts/resource_backup.py uninstall-agent

# Optional advanced direct Google Drive API lane; OAuth and selection are separate from mounted backup.
.venv/bin/python scripts/google_drive_file_sync.py auth --client-secrets "<installed-desktop-client.json>"
.venv/bin/python scripts/google_drive_file_sync.py auth-status
.venv/bin/python scripts/google_drive_file_sync.py status
.venv/bin/python scripts/google_drive_file_sync.py enable
.venv/bin/python scripts/google_drive_file_sync.py disable
.venv/bin/python scripts/google_drive_file_sync.py pause
.venv/bin/python scripts/google_drive_file_sync.py resume
.venv/bin/python scripts/google_drive_file_sync.py scan
.venv/bin/python scripts/google_drive_file_sync.py run
.venv/bin/python scripts/google_drive_file_sync.py reconcile
.venv/bin/python scripts/google_drive_file_sync.py backfill --from YYYY-MM-DD
.venv/bin/python scripts/google_drive_file_sync.py backfill --from YYYY-MM-DD --apply
.venv/bin/python scripts/google_drive_file_sync.py disconnect

# Optional filesystem backup target. The target may be inside a sync folder.
.venv/bin/python scripts/attachment_backup.py set-target "<filesystem-target>"
.venv/bin/python scripts/attachment_backup.py plan
.venv/bin/python scripts/attachment_backup.py run
.venv/bin/python scripts/attachment_backup.py verify
.venv/bin/python scripts/attachment_backup.py restore-plan
.venv/bin/python scripts/attachment_backup.py clear-target
```

Source-guard and mounted-resource scheduling live inside the long-running menu
app. Their old `install-agent` commands reject new short-lived jobs; the
`uninstall-agent` commands remain for upgrading users. `backfill-links` is a
links-only staged plan/apply entry: it never reads attachment bytes, and no
canonical occurrence is written if a known shard is incomplete. Planning uses
bounded 500-2,000-row keyset pages and does not create or advance live cursors.
Apply requires the exact unexpired `run_id` returned by that plan and consumes
only its staged rows; it reopens the source and requires the exact
`inventory_digest` recorded by the plan, but never rescans message rows after
confirmation. Mounted `COMPLETE` snapshots bind the durable catalog separately
from their path-free `source_observation.complete` evidence. Ordinary
resource `run` skips attachment-byte resolution. `--resolve-files` authorizes
only that explicit CLI run, while menu consent lasts only for the current app
process and is rechecked before every attachment-byte operation. Each mounted
target receives a private random destination marker bound to the local archive;
path reuse, target replacement, or a different archive fails closed instead of
reusing receipts or managed projection ownership. Drive
`enable` does not authenticate, select chats, backfill, or run an upload. Backup `verify` checks bytes visible at the configured filesystem target
and deliberately makes no claim about provider-side upload. See the
[source reliability guide](docs/source-reliability.md) for mounted handoff,
optional Drive API, states, resolver rules, storage layout, and failure boundaries.

Each run also maintains a discoverable Obsidian entrypoint at
`<monitor_obsidian_subdir>/00-资源索引.md`. It links to each selected chat's own
`00-资源索引.md` and monthly pages. Monthly pages are deliberately light: day,
time, and a clickable link/file only. An observed WeChat link title is used when
available; otherwise the canonical credential-redacted URL is the visible label.
Sender, hashes, source-message identity, and handoff details remain in private catalogs instead
of the reading surface. These are generated, app-owned Markdown files
even when their names do not contain `.generated`; that suffix is used only when
the preferred filename already belongs to the user and must not be overwritten.
Projection writers hold canonical selected-chat authority for the complete
render/handoff operation, then take a private root-identity lock keyed by the
real output path. This serializes app and CLI writers even when different
capture databases or path aliases point at the same root. Existing symlink or
non-directory descendants fail closed before generated files or target bytes
are written.

The mounted target has a separate human-facing entrypoint at
`<target>/wgo-resource-backup/00-打开微信资源备份.md`; the menu-bar command
`📂 在 Finder 打开文件备份` reveals it directly. Its `文件备份` pages contain
only delivered files, grouped by selected chat and month; each digest appears
once with its occurrence count and links to the existing CAS object. A separate
`待补齐附件` family groups queued, cache-unavailable, retry, local-space,
attention, awaiting-handoff, and unknown records without clickable target
links. The portal reports unique delivered objects, delivered occurrences, and
the pending-state breakdown. “Delivered” still proves only mounted filesystem
handoff—not provider-side cloud synchronization. These are portable relative
Markdown links; this provider-neutral lane does not claim native Google Drive
web rendering or Drive shortcuts.

App and CLI output use that same coverage classifier. The compatibility
`completed` flag and CLI exit code remain strict; additive
`operational_success`, `coverage_complete`, and `coverage` fields distinguish a
healthy index/handoff cycle with a normal attachment backlog from a real source,
projection, or target failure. Ordinary receipt-backed status reads metadata
only; explicit `verify` remains the full target-byte audit.

### Guarded exact relation Markdown cleanup

This retained repair is bound to one historical incident's verified backup and
exact provenance profile. It is not an ordinary maintenance step and does not
accept an arbitrary backup. Its applicability, preview/apply/rollback commands
and recovery boundaries are preserved in the
[historical relation repair guide](docs/legacy-relation-repair.md).

### Notifications and autostart

Use `关注推送 -> 后台通知：开/关` to mute or enable automatic banners. Turning
them off does not stop monitoring, knowledge writes, or Daily Digest generation;
manual action feedback and the explicit notification test remain available.

If system notifications do not appear, check the `Notification identity` line
in `./launchers/健康检查.command`. Ordinary startup now builds and reuses
`dist/WeGroupchatObsidian.app`, whose bundle ID is
`io.github.indeliblevivi.we-groupchat-obsidian` and whose icon comes from
`resources/app_icon.icns`. If health still reports
`Python / org.python.python`, an old source-mode process is still running; exit
that menu process and reopen WGO through the ordinary launcher.

New autostart installs bind to the same local app bundle. To write the plist and
load it immediately:

```bash
./launchers/安装自动启动.command --load-now
```

The `--alias` app points back to this source checkout and its `.venv`; it is
useful for local autostart notification identity, not as a standalone
distributable build. Source-guard and mounted-resource timers run in that same
long-lived menu app. The former short-lived modes now return
`long_lived_app_required` without touching protected data, and their uninstall
commands remove old scheduled plists.

## Runtime Data Migration

New installs use `~/.we-groupchat-obsidian/` for config, logs, key caches, monitor SQLite state, review queue data, and default Markdown output. Older local installs may still have `~/.wechat-summary/`; the loader can read the old config when the new config is absent and rebases project-owned default paths to the new directory.

For an existing local machine, migrate the actual files before restarting the LaunchAgent: move the old directory to `~/.we-groupchat-obsidian/` or keep `~/.wechat-summary` as a symlink to the new directory during the compatibility window. API keys saved under the old Keychain service name remain readable as a fallback, while new saves use `we-groupchat-obsidian`. An inaccessible current item does not fall back to an old key; explicit credential deletion removes both readable service identities.

## LaunchAgent Compatibility

New autostart installs use the neutral LaunchAgent label `io.github.indeliblevivi.we-groupchat-obsidian`.
If an older local install already has a project-managed plist with a different label, the app preserves it by default so a running monitor is not interrupted. Health checks and uninstall commands discover managed plists by their project path, including same-named runtime copies, not by a hard-coded personal label.

The current project/repository name is `we-groupchat-obsidian`. Older local machines may still have an autostart runtime directory or LaunchAgent label containing `mac-wechat-summary` or `wechat-summary`; treat those as legacy compatibility names for that machine, not as the current project identity.

To opt in to a label migration after reviewing the impact:

```bash
./launchers/安装自动启动.command --migrate-label
```

## Monitor, Digest, and Obsidian Workflow

The rest of this section documents the retained **pre-migration** workflow.
For active semantic generations use [the reading guide](docs/semantic-workflow.md).

The topic monitor is designed to preserve useful signal without turning every interesting message into an alert.

If WeChat or the provider was unavailable and the monitor has a checkpointed backlog, use the guarded catch-up entry instead of advancing state by hand:

```bash
./launchers/补跑遗漏笔记.command --allow-transient-wechat-source-read
./launchers/补跑遗漏笔记.command --allow-transient-wechat-source-read --apply
```

Even the read-only pending audit reads the protected WeChat source, so
`--allow-transient-wechat-source-read` is required for audit and apply. The flag
authorizes only that maintenance process; macOS may still show it one App Data
consent prompt. Without the flag, the command exits before opening or `stat`ing
the source. Write mode additionally requires the explicit `--apply` flag. It refuses chats without recoverable state and uses the normal paginated `TopicMonitor` path. Monitor state is a locked, revisioned atomic file: only a truly absent file initializes to now; corrupt JSON, symlinks, and non-regular files fail closed. Canonical progress is `source_cursors` per chat and logical-shard generation, using opaque raw-row tokens; `last_checked_ts` remains only a derived compatibility/diagnostic value. Each bounded batch reads every shard under one complete inventory, merges raw envelopes by `create_time` then `source_message_id`, and advances only rows actually consumed. Here “complete source” means the expected logical-shard inventory is complete, every generation remains the one bound to the batch, and all required reads succeed. Filtered/system rows advance the source cursor but never enter the AI prompt; `source_advanced_no_visible` is therefore progress, while `no_messages` means verified raw EOF. AI failure, source-generation change, or stale state revision commits no cursor. A retryable provider failure CAS-writes only a content-free failure count/code/timestamp and bounded backoff deadline against the revision that was read; source cursors, inventory bindings and checkpoints remain unchanged, and an interval inside that backoff makes no provider call. If a Knowledge event commits before a state CAS conflict, the retry reuses its source-batch identity instead of inserting a duplicate canonical event; if its managed topic Markdown is missing, the same reuse repairs that projection and the date indexes without changing event identity. Catch-up stops the managed LaunchAgent, then must acquire the same menu-app singleton lock before any backup, state, database, or projection write. `menu_app_active` means a manually started app still owns that lock, so catch-up writes no canonical data. With ownership established, it stores a private partial-recovery backup under `~/.we-groupchat-obsidian/backups/monitor-catch-up/`, drains to verified raw EOF under an unchanged complete inventory, rebuilds affected source-date indexes and historical Daily Digests, validates SQLite/FTS/hash parity, and durably writes a provisional reconciliation receipt while still holding the lock. It then releases ownership, restores a previously loaded LaunchAgent, and atomically finalizes the same `run_id` receipt with the observed restore result.

The catch-up backup currently contains only canonical SQLite plus per-chat checkpoints. It is useful for recovery evidence, but it is not a complete rollback bundle: Review Queue JSONL and Obsidian Markdown/index/Digest projections are not copied. A failed run may therefore retain successfully committed pages before the LaunchAgent resumes. Do not describe this backup as full rollback until a separate recovery policy covers every managed surface.

Catch-up uses a page-level partial-commit contract. Every `--apply` invocation writes a private, content-free JSON receipt under `~/.we-groupchat-obsidian/catch_up_receipts/`:

- `complete / drained`: every selected chat reached `no_messages` with `source_eof=true` under an unchanged complete inventory, projections and canonical validation passed, and the final receipt proves that a previously loaded LaunchAgent was restored after lock release (or that none was loaded).
- `partial / drain_complete_restore_pending`: canonical drain and validation completed, but the durable receipt is still provisional and does not yet prove LaunchAgent restoration. This can remain after interruption between lock release and finalization; it is never terminal success.
- `partial / launch_agent_restore_failed` or `failed / launch_agent_restore_failed`: restoration was attempted and failed; the state depends on the canonical work completed. The final receipt records that failure and the command exits nonzero; inspect or repair the runtime before treating catch-up as closed.
- `partial / resume_required`: at least one page or managed projection committed, but a chat was blocked or a later operation failed. When `resume_supported` is `true`, rerun the same command with both `--allow-transient-wechat-source-read` and `--apply`; each chat continues from its committed checkpoint.
- `failed / no_progress`: no monitor page committed. Inspect the receipt's error type/status and runtime state before retrying.
- `failed / menu_app_active`: another menu app still owns the singleton lock. No backup, monitor, database, or projection write occurred; close that instance deliberately before retrying maintenance.
- `complete / no_op`: the audit found zero pending messages, so no backup, write, or LaunchAgent switch occurred.

Receipts contain anonymous monitor-state IDs, checkpoints before/after, page/status counts, canonical event IDs, affected dates, projection counts, validation, backup scope, and content-free LaunchAgent inspection/restoration state. File publication uses file and parent-directory `fsync` around atomic replacement. Receipts do not copy chat bodies, AI titles, summaries, note paths, raw provider errors, or Review Queue content. Non-complete runs return a nonzero exit status. The finalized receipt, not an attempted automatic rollback or a provisional pre-restore receipt, is the reconciliation authority.

- High-signal digest-only hits create knowledge notes and Daily Digest entries without becoming pending queue work.
- Actionable hits enter Review Queue only when there is a concrete next step: `follow_up_resource`, `import_resource`, `evaluate_reference`, or `review_risk`.
- Current-month Daily Digests default to `<monitor_obsidian_root>/<monitor_obsidian_subdir>/Daily Digest/YYYY-MM-DD Daily Digest.md`; older months are archived under `Daily Digest/YYYY-MM/YYYY-MM-DD Daily Digest.md`. Topic rows use Obsidian wiki links so the digest can jump directly to the underlying note.
- Review Queue audit is a dry-run maintenance surface for stale resource leads, legacy read-note items, and accumulated queue cleanup.
- Review Queue cleanup is dry-run by default. `scripts/review_queue.py cleanup` reports legacy digest-only queue debt; `--apply` marks only those non-actionable legacy items reviewed and leaves actionable resource/risk items pending.
- Taxonomy migration dry-run previews controlled folder folding for chats explicitly assigned to that taxonomy without writing SQLite rows or moving Markdown files.
- Taxonomy review brief prints a path/title/counts-only Markdown checklist with the full old-folder to new-folder mapping, unresolved `待归类` items, and metadata-only backfills.
- The write-side Obsidian organizer uses the same taxonomy mapping as the dry-run. Review `scripts/organize_obsidian.py --taxonomy-dry-run` and `--dry-run` before running the organizer without flags, because the no-flag command updates SQLite paths and rewrites Markdown.
- Knowledge audit prints a read-only Markdown report of topic relations, duplicate candidates, taxonomy review pressure, and path cleanup candidates so the note graph can be shared with Obsidian or other vault workflows without mutating the vault.
- Relation audit is read-only by default: `scripts/repair_relations.py audit` reports exact known-failure counts, cross-chat edges, self-loops, and relation dominance through a read-only SQLite connection, and redacts topic titles unless `--sensitive` is explicitly supplied.
- The sole write mode is the deliberately narrow `apply-known-invalid` repair. Stop the monitor first, supply a new backup path, a freshly audited exact row count, and the literal confirmation token shown above. It deletes only `updates` rows whose reason exactly matches the historical missing-method failure fingerprint; it refuses count drift, a pre-existing backup, integrity failures, FTS/topic mismatch, or orphan rows. It does not rebuild relations or touch topics, events, FTS rows, queue files, or Obsidian notes.
- Chats explicitly assigned to `human_ai_intimacy_v1` use the version 2 fixed folder taxonomy; `工具与模型` has been split into `模型与平台` and `工具与方法`, and free-form overlap belongs in `semantic_tags`, not new subfolders.
- Review queue files live under `~/.we-groupchat-obsidian/review_queue/`; they store derived titles, summaries, resource hints, links, and note paths, but do not copy raw chat bodies.

Default Obsidian note layout:

```text
微信群聊/关注推送/<chat-folder>/<category>/<note>.md
微信群聊/关注推送/00-按日期.md
微信群聊/关注推送/<chat-folder>/00-按日期.md
```

Single knowledge notes use resource-aware title markers: no prefix for ordinary
topics, `[链接]` for links, `[文件]` for files, and `[链接+文件]` when both are
present. The Markdown retains the summary, key facts, resources, related
topics, and source window. File entries always retain metadata and may include a
WeChat month-directory hint. When the separately opt-in local archive
successfully preserves an occurrence, the note may also link to the private CAS
object. Attachment bytes are never copied into the vault itself.

The `00-按日期.md` files are lightweight link-only date maps. They live at the root of each monitored scope and do not create monthly archive folders. Managed date index files are rewritten only when they carry a `we-groupchat-obsidian:managed-date-index` marker; older generated files with `wechat-summary:managed-date-index` are still recognized for compatibility. User-owned conflicting files fall back to `*.generated.md`.

## MCP Server

The MCP server is an **optional legacy read-only compatibility surface**. The
macOS menu-bar app neither embeds nor manages it: an ordinary install uses
`requirements.txt` alone and never imports the MCP SDK. Install the optional
dependency explicitly in this checkout's virtual environment when you want it:

```bash
./.venv/bin/python -m pip install -r requirements-mcp.txt
```

Then register `mcp_server.py` in a client that supports local MCP stdio servers. The portable part is
the stdio command and args: point `command` at that same virtual-environment
interpreter and `args` at this file's absolute path. The JSON block below is
only one example wrapper; use whatever configuration format your client
provides.

```json
{
  "mcpServers": {
    "we-groupchat-obsidian": {
      "command": "/absolute/path/to/we-groupchat-obsidian/.venv/bin/python",
      "args": ["/absolute/path/to/we-groupchat-obsidian/mcp_server.py"]
    }
  }
}
```

The read and summary tools expose local chat-derived data to the MCP client you
configure and, for AI summaries, to the AI provider configured by the user.
Summary calls do not advance bookmarks. `manage_chat_groups` permits only
`list`; its former create/delete/add/remove actions return
`mcp_mutation_retired`.

MCP message sending is retired. The legacy `prepare_send_message`,
`confirm_send_message`, and `send_message` tool names remain registered for one
compatibility release, but every call returns `mcp_send_retired` without
reading send configuration, importing a UI sender, or touching WeChat. Existing
`mcp_enable_send_message`, `mcp_send_mode`, and `mcp_send_allowlist` config keys
remain loadable so old config files continue to parse; their values are inert.

## Repository Layout

```text
app.py                   # macOS menu-bar application entrypoint
mcp_server.py            # FastMCP server entrypoint
setup.py                 # py2app packaging entrypoint
ai/                      # replaceable AI provider adapters
core/                    # source, state, privacy and reliability contracts
core/semantic/           # active-generation store, engine, reading and rebuild
integrations/obsidian/   # optional visible-open plugin source
ui/                      # reusable UI components
scripts/                 # thin operator entrypoints and legacy-agent cleanup
launchers/               # canonical Finder-friendly .command entrypoints
tests/                   # importable unittest package
c_src/                   # macOS WeChat key scanner
resources/               # app and menu-bar assets
docs/                    # user, operator, architecture and formal-contract documentation
启动.command             # root compatibility stub for existing installs/LaunchAgents
```

The three root-level Python files are deliberate application/build entrypoints,
not loose domain modules. New reusable behavior belongs in `core/`, `ai/`, or
`ui/`; operator orchestration belongs in `scripts/`; tests belong in `tests/`.
Finder helpers belong in `launchers/`; only the root start stub remains for the
evidenced deployed compatibility path. This keeps the current import, py2app and
LaunchAgent contract stable without maintaining duplicate implementations.

```mermaid
flowchart LR
  subgraph Root["Stable repository surfaces"]
    APP["app.py<br/>menu bar + py2app target"]
    MCP["mcp_server.py<br/>FastMCP stdio"]
    SETUP["setup.py<br/>alias-app build"]
  end
  subgraph Packages["Reusable implementation"]
    AI["ai/<br/>providers"]
    CORE["core/<br/>state + domain contracts"]
    UI["ui/<br/>reusable UI"]
  end
  SCRIPTS["scripts/<br/>operator CLIs"]
  LAUNCHERS["launchers/<br/>Finder entrypoints"]
  ROOTSTART["启动.command<br/>compatibility stub"]
  TESTS["tests/<br/>unittest package"]
  AGENTS["Autostart LaunchAgent<br/>one long-lived menu app"]
  BUNDLE["Alias app bundle<br/>checkout + .venv"]
  CLIENTS["MCP clients<br/>absolute mcp_server.py"]

  APP --> AI
  APP --> CORE
  APP --> UI
  MCP --> AI
  MCP --> CORE
  SCRIPTS --> CORE
  ROOTSTART --> LAUNCHERS
  LAUNCHERS --> APP
  LAUNCHERS --> SCRIPTS
  SETUP --> BUNDLE
  AGENTS --> BUNDLE
  CLIENTS --> MCP
  TESTS -. "validates" .-> Root
  TESTS -. "validates" .-> Packages
```

The source checkout is currently part of the deployment ABI: the alias bundle,
MCP configuration and autostart runtime resolve absolute checkout paths. A
future `src/we_groupchat_obsidian/` migration becomes worthwhile when these
surfaces target installed executables and a standalone bundle instead.

## Development

The complete regression suite needs both `requirements.txt` and the optional
`requirements-mcp.txt`. A base-only run can skip MCP protocol tests and is not
complete compatibility verification. See [AGENTS](AGENTS.md#verification-and-deployment)
for the platform-specific gates; installing the optional test dependency does
not enable or start the MCP server.

```bash
.venv/bin/python -m unittest discover -s tests -t . -p 'test_*.py'
.venv/bin/python -m unittest -v tests.test_resource_backup
.venv/bin/python -m compileall -q app.py mcp_server.py setup.py ai core ui scripts tests
for launcher in 启动.command launchers/*.command; do bash -n "$launcher"; done
```

## What Changed in This Fork

This fork started from the same core idea as the upstream project: read the user's own local WeChat database on macOS and turn group chat history into useful AI summaries. The changes here are mostly practical adaptations from running the tool every day, especially when the menu bar app is hidden, WeChat updates break keys, or monitor output needs to become a durable local knowledge workflow.

- Local operations are more explicit: setup-only, health check, monitor configuration, data-source refresh, historical backfill, Obsidian re-export, and autostart install/uninstall all have CLI or `launchers/*.command` entrypoints.
- WeChat update recovery is documented and scriptable through `./launchers/健康检查.command` and `./launchers/刷新数据源.command`, instead of depending on the menu bar UI being reachable.
- LaunchAgent handling is public-safe and compatible: new installs use a neutral label, while older project-managed plists are discovered by path and preserved unless migration is explicitly requested.
- Topic monitoring has been tuned toward high-signal, value-first summaries, with support for multiple chats, provider/model configuration, credential-redacted URL references, forwarded-record parsing, local wake-from-sleep catch-up, and `P1/P2/P3` notification gating. Built-in remote link preview remains disabled.
- Resource-lead handling keeps "can private-share / will share later / repo not public yet" opportunities visible even before a file or link appears.
- Obsidian output is treated as a first-class local knowledge base: notes are organized by chat/category, include safer resource sections, generate root-level link-only date maps, and can be re-exported without re-calling the AI provider.
- Daily digest and actionable review queue support were added so high-signal notes stay browsable in Obsidian while only concrete follow-up, import, reference-evaluation, or risk-review work becomes pending queue work.
- Source reliability no longer guesses through ambiguous process state: plaintext snapshots use SQLite Online Backup, source/message identities are namespaced by source root, and the optional long-lived source guard uses grace, budgets, backoff, and content-free receipts.
- Attachment durability is split into a catalog, session-local byte consent, private CAS, and filesystem snapshots. Identical bytes deduplicate; images are a separate opt-in; archive failure does not roll back a knowledge event or monitor checkpoint.
- The default no-OAuth selected-resource lane preserves exact link/file occurrences and hands ready-local CAS objects, a privacy-bounded catalog, and resource indexes to a mounted filesystem. Selection mutation, archive claims, projection roots, handoff targets, and manifest archive identity have explicit cross-process ownership/CAS boundaries.
- Direct Google Drive API sync is a separate opt-in advanced backend with its own selection, OAuth, durable queue, server-confirmed resumable upload, chat/month shortcuts, and reconciliation semantics.
- The public repository removes personal runtime defaults and carries regression coverage for config, source snapshots/guard, attachment archive/backup, resource capture/projection/handoff, Drive, monitor, review queue, daily digest, notifications, MCP read-only retirement, and exact-commit publication contracts.

## Upstream

The upstream project is [Qizhan7/mac-wechat-summary](https://github.com/Qizhan7/mac-wechat-summary). If you want the original project history and baseline feature set, start there. This repository is a standalone derivative focused on reliability, maintenance, Obsidian workflows, and privacy-aware public sharing, with upstream attribution preserved in [NOTICE.md](NOTICE.md).

## License

[AGPL-3.0](LICENSE)
