# we-groupchat-obsidian

本地优先的微信群聊知识、故事、资源与 Obsidian 阅读工具。

当前状态：source-distributed macOS app，正在集成语义重建候选。
已有安装在明确迁移并激活 generation 之前继续运行旧 monitor。它已经拥有菜单栏 app、可选的 legacy read-only MCP compatibility Server、
operator CLI、持久化本地状态、recovery/backup workers 和完整 regression suite；请先读完
数据流和账号安全边界，再在真实聊天数据上使用。当前不分发 bundled Python runtime
或已签名 installer。当前 package metadata 对应 `v0.1.0-alpha.1` prerelease line；
source checkout、本地 alias build、installed copy 与 live runtime 仍是彼此独立的验收状态。

Windows 迁移当前处于 **共享存储与受保护凭据基础阶段**。原生 macOS/Windows
锁与路径适配已接入 config、monitor checkpoint 和 source inventory 的私有存储与
原子发布，原有 schema 和 revision 规则保持不变。Windows 私有权限使用 NTFS ACL，
不把 POSIX mode bits 当作权限证明；路径仍限本地 NTFS，并拒绝 reparse point。
API/OAuth 凭据已接入平台 secret 接口（Mac Keychain / Windows Credential Manager）；
Ollama 不再访问凭据存储。这仍是源码可移植性，不是 Windows app：微信发现、来源密钥、数据库读取、monitor、backup、
托盘、自启和打包尚不支持。当前 Mac source 的共享契约和有界读取规则已整理。分阶段契约见
[port map](docs/WINDOWS-PORT-MAP.md)，参与适配请从
[Windows 开发接手说明](docs/WINDOWS-DEVELOPMENT.md) 开始。

一个本地优先的 macOS 微信群聊知识工具。它读取你电脑上的微信本地数据库，支持群聊摘要与搜索，并继续发展让知识、经验与生活故事在 Obsidian 中跨群、跨天延续的语义工作流。

它不是微信/Tencent 官方软件，不是微信机器人，不是员工监控工具；启用云端 AI 时，它也不是完全离线工具。它不接入微信官方/非官方接口，也不会替你把聊天记录上传到项目作者的服务器。所有运行状态、数据库 key、知识库和导出文件默认都保存在你自己的 Mac 上；内置远程链接预览已停用并保持零网络请求；可选 MCP read tools 会另外把你选择读取的本机 chat-derived data 暴露给你配置的 MCP client。

项目来源说明：本项目是基于 [Qizhan7/mac-wechat-summary](https://github.com/Qizhan7/mac-wechat-summary) 的 standalone derivative。原项目打下了 macOS 菜单栏总结、本地微信数据库读取和 MCP 访问的基础；这个仓库没有挂在 GitHub fork network 里，也不作为 upstream PR 分支维护，而是继续发展成一个独立的 local-first Obsidian workflow 项目。见 [NOTICE.md](NOTICE.md)。

[文档与开发历史入口](docs/README.md) · [English README](README.md)

## 新的语义知识工作流（候选）

新 runtime 保存不可变的 source versions，从一条来源提取零到多个 Observation，
再把跨群、跨天的材料整理成稳定 Item。生活、接梗、故事、经验和技术更新走同一条链，
不再按兴趣分数决定是否保留知识。兴趣设置影响阅读和简报选材；claims 保留时间、案例与条件，
晚到回复、更正和终于补上的资源可以重新打开对应 Episode。

阅读与控制都在 Obsidian：Item 正文、主题视图、`检索.md`、`管理.md`、可编辑的关注／静音／等待／查询属性，
以及每天一版、可以修订的简报。生成正文保留细节和证据；手改冲突会保留原样备份并显式提示。
捕获时的成员名字用于清楚归属，稳定来源身份、显示名与被谈论的人物分别处理；同名不能推定同人。
正文按材料选用条件对照表、步骤列表、要点和带归属的原话引用，不要求每篇套用同一格式。
新细节可以自然融入原来的自动段落；未受影响的段落、必须保留的原话与手写内容继续受保护。
正文可以综合一段讨论、选用关键原话；每段下方的“本段原话”默认展开，在同一篇笔记里
嵌入对应原文块：顶部一行时间范围，下面显示捕获的发言者和消息。阅读时可以收起；
关联来源页也采用这个简洁布局，仍在同一 Vault 中保留。
新抽取把 unit 当作值得留下的知识和完整场景，而不是消息目录或取证清单；旧 page job
继续使用其冻结的 policy 与结果，不会因新版本被重新解释。
可选的[本地 Obsidian 插件](integrations/obsidian/README.md)只为确实可见的页面记录打开事件，
并在阅读模式收起机器属性与重复的文件名标题，保留用户属性和原始可编辑 Markdown；
未装插件时使用手动读过／已知动作。仓库提供插件源码，不自动安装或启用。

`WGO/首页.md` 连接已就绪的条目、主题视图、当日最近成功简报、检索、管理与阅读状态。
最近、新内容、更新、关注与等待列表分别显示当前内容版本、实际可见打开版本与明确已知版本；
每类最多显示 20 条并给出总数。首页不依赖插件或新增模型请求，普通改名按 identity 接续。
无法安全表示为 Obsidian 链接的文件名只显示提示；过长标题或等待标签整体显示简短说明，
避免在 URL 脱敏前截断出敏感片段。

日常 reader 也会继续归纳主题目录，无需再次 rebuild。每轮最多处理 16 个 Item 的 scope，
复用已保存的模型决定；依赖未变或已知 defer 未变时不重复请求。View 可以重叠，归纳只补充
归属，不自动撤除旧成员。在 `主题管理.md` 中，可以先在目录页填写「主题说明」，再勾选登记
动作确认；也可以固定或排除现有成员。说明、成员设置与动作消费在同一事务里提交，用户定义、
pin 和 exclusion 继续有效。完整 View 上下文有 60 KB 上限，超限明确停止，不用不完整候选猜归类。

`变化.md` 和每个 Item 的变化页，以明确已知版本为基线，列出新增、移除、claim 撤回或条件
改变、关系变化，并保留可核对的来源链接；实际打开不替代已知确认。尚未确认已知时，页面展示
当前保留内容。有界预览会说明未展示的细节，并链接完整当前条目。这些比较使用 canonical
snapshots，不新增模型请求。

来源无关的日常维护先处理阅读控制，再独立恢复正文与索引。局部页面失败保留原工作，
其它独立页面继续发布；provider 停止、unknown 与手写冲突仍保留既有保护。
阅读状态分别显示这些维护结果；严格重建按 Item、View、控制页与首页的实际回执判断完成。

新 Item 页初始使用可读标题作为文件名，冲突时增加短 ID。已有 UUID 文件名、保存的位置与用户改名
继续保留，后续自动标题变化不会移动页面。

SQLite 仍是知识真源。Embedding 可以选显式配置的本机模型服务或 Cloudflare BGE-M3，
派生索引可以选本地 cosine 或 Cloudflare Vectorize。完整本地路线要求文本、判断和 embedding
都使用本地服务，并配本地索引；只选本地索引不会改变其他模型的数据边界。
也可由操作员用 SSH tunnel 将 loopback embedding adapter 接到已授权的自托管服务器；
此时文本会离开 Mac，索引仍可留在 Mac，详见 [provider 数据边界](docs/semantic-providers.md)。
本地 cosine 使用可从 SQLite receipts 重建的私有临时磁盘缓存，分批读取向量，
查询只保留 top-k；需要预留本机磁盘空间，不将全部向量常驻 Python 内存。
文本生成、结构化判断与 embedding 分开配置。Provider ledger 保存 usage、reservation、明确预算证据和
未知结果；程序不会自行建账户、建索引或获得消费授权。

已有安装按[首次迁移 runbook](docs/semantic-rebuild.md)执行：新的 source-first plan
只从捕获的原始消息重建语义知识；旧摘要、旧页面、Review Queue 变化与资料作为独立历史
逐 pass 无损保全，并显示在 `Legacy/` 导航中，不变成新 Item 或模型任务。没有 policy
字段的旧 plan 保留原来的 legacy-semantic import contract。迁移会两次完整观察来源、
验证有限 cutover horizon，再切换唯一 generation pin 并检查恢复后的增量 runtime。
拉取代码本身不会迁移或激活数据。大体积迁移 journal 将不可变证据与小型阶段状态分开保存；
中断的旧内联 journal 可通过 `scripts/rebuild_knowledge.py compact-journal RUN_ID` 升级，
原件保留，升级本身不读取微信或调用模型。`scripts/rebuild_knowledge.py relocate RUN_ID
--destination-root /PATH/TO/NEW/ROOT` 规划把未 pin、激活前的 run 迁到另一个已挂载的
私有本地 root；改动需 `--apply --allow-runtime-changes`，保留同一 run/generation 与证据，
且绝不代替创建缺失的 root。所有 rebuild 子命令省略 `--runtime-root` 时都使用配置中的
`semantic_runtime_root`；未配置才使用 `DATA_DIR/semantic`。日常操作见[语义阅读指南](docs/semantic-workflow.md)，
数据流见[provider contract](docs/semantic-providers.md)，准确阶段见[候选状态](docs/current-state.md)。
专用 archive producer、profile 与菜单已移至外部 adapter；公共 WGO 保留通用 source/capture、
显式 context capture、CAS 和 mounted backup。

[连续建设 programme](docs/development-programme.md) 把当前候选接向成熟的阅读工作流：
可靠交付、持续生长的主题目录、有依据的问题入口与明确的阅读反馈；其中区分了现有能力、
后续建设目标和真实使用验收。

当前版本的已知抽取输出超限会保留失败页，通过更小的精确 coverage jobs 继续。未知 provider
结果仍阻断；独立、明确的人工授权可以为有限的一组精确抽取页各开放一次新 attempt，
保留原 unknown 证据，并接受可能重复的模型用量。见[迁移恢复规则](docs/semantic-rebuild.md)。

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![macOS](https://img.shields.io/badge/macOS-only-lightgrey)
![License](https://img.shields.io/badge/License-AGPL--3.0-blue)

## Obsidian 输出预览

以下截图记录保留的**迁移前 topic/event 输出**，不是上述语义候选界面的截图。

下面的画面由真实 exporter Markdown 的临时脱敏副本，按 Obsidian light reading view
的排版生成。为了让 README 里的正文清楚可读，画面只保留 note body，不包含侧栏、
ribbon、tab bar 或 status bar。群名、成员名、私有项目和本机路径已替换，
Cloudflare、DeepSeek、GitHub 等公开公司名和新闻主题保留；schema、wiki links、
标题标记和正文 section 仍与实际工作流一致。

![Daily Digest：集中回看知识笔记、资源机会和风险项](docs/assets/readme/obsidian-daily-digest.png)

**Daily Digest**：每天把值得回看的知识笔记、资源机会和风险项汇总到一页；
标题是可点击的 Obsidian wiki link，可以直接回到对应的单篇笔记。当前月份的
Digest 直接放在 `Daily Digest/`，更早月份归档到 `Daily Digest/YYYY-MM/`。

![00-按日期：按日期和时间浏览完整知识笔记历史](docs/assets/readme/obsidian-date-index.png)

**按日期浏览**：总目录和每个群聊目录各有一份 link-only `00-按日期.md`，按日期
和时间串起完整笔记历史。它不复制正文，也不创建第二套月度 archive。

### 不同类型的知识笔记

![普通主题或新闻类知识笔记](docs/assets/readme/obsidian-note-plain.png)

**普通 / 新闻主题**：保留结构化摘要、关键事实、相关主题和来源窗口，适合之后
继续搜索、链接和重组。公开公司名或新闻对象不会为了脱敏而被抹掉。

![链接类型知识笔记](docs/assets/readme/obsidian-note-link.png)

**`[链接]` 笔记**：除了摘要与来源，还会保存公开 URL 和 link resource metadata，
便于从群聊讨论回到原始资料。

![文件类型知识笔记](docs/assets/readme/obsidian-note-file.png)

**`[文件]` 笔记**：记录文件名、消息时间、发送者线索和 archive resolution state。
显式开启的本地 archive 成功定位唯一 bytes 后，笔记会链接到私有 content-addressed object；
否则仍可提供对应微信月份目录的 hint。附件 bytes 不会复制进 vault 本身。每个文件或
附件提及（含时间/发送者、归档状态、object 链接与月份 hint）都渲染为单条紧凑 bullet。

## 一次实际 DeepSeek API 用量参考

<table>
  <tr>
    <td width="50%"><img src="docs/assets/readme/deepseek-usage-overview-2026-08-10.png" alt="DeepSeek API 消费、请求次数和 token 总览"></td>
    <td width="50%"><img src="docs/assets/readme/deepseek-v4-flash-usage-2026-08-10.png" alt="deepseek-v4-flash 请求与 token 分布"></td>
  </tr>
</table>

上图是一个实际 monitor 在 `2026-07-12` 至 `2026-08-10` 的账号后台样本：使用
`deepseek-v4-flash` 共发出 `2,980` 次 API 请求，处理 `23,167,525` tokens，后台
显示消费 `¥19.78 CNY`。图里的非均匀尖峰包含历史消息补跑，因此不是稳定的每日
请求量，也不是对其他安装的固定成本承诺。

DeepSeek 按实际 token 用量计费，输入缓存命中、输入缓存未命中和输出 token 的
单价不同；实际费用还会随模型、prompt、输出长度、cache hit 和官方调价变化。
本项目目前不自行保存一份 cost ledger，图中数字来自 DeepSeek Platform：

- [查看本账号的实际用量](https://platform.deepseek.com/usage)（需登录）
- [查看 DeepSeek 当前官方价格](https://api-docs.deepseek.com/zh-cn/quick_start/pricing/)
- [了解 token 用量口径](https://api-docs.deepseek.com/quick_start/token_usage/)

如需按 API Key 查看明细，可按[官方 FAQ](https://api-docs.deepseek.com/faq/)
所述，在 Usage 页面选择月份并点击 `Export`；下载包中的 `amount` CSV 会按 Key
拆分用量。README 不复制固定价目表，以免官方价格调整后留下过期数字。

## 架构

![从群聊到持续更新的知识、阅读与资料](docs/assets/architecture/semantic-functional.zh-CN.svg)

功能图按使用路径展开：选中群聊与保留的旧知识，接成持续更新的 Item、Markdown
正文、检索、简报、跟进和阅读控制。链接、附件许可与资料备份保留独立链路。
图中是 semantic 源码候选能力，完成真实重建与激活后才可使用。

active generation 选择唯一知识链：raw capture 落库后才提交 captured vector，
整批语义完成后才提交 applied vector；索引、Obsidian 和通知消费持久 outbox／receipt。
暂时无法判断的内容可以等待，后续资料仍可先形成知识；Item/View 依据改变后再重判。
applied 进度不越过待定缺口，普通空轮询不重复调用模型。
全量迁移和增量处理复用同一 engine，source inventory、密钥恢复、长驻进程授权和资源备份保持既有 owner。
迁移 journal 留在 generation 外，半切换失败仍有独立恢复证据。

可编辑源：[功能图](docs/architecture/semantic-functional.zh-CN.excalidraw)。
技术细节：[模块与状态归属图](docs/assets/architecture/semantic-core.zh-CN.svg)、
[实现走读（含可展开的完整 Mermaid 与源码索引）](docs/architecture/semantic-implementation.md)。
详细契约：[store](docs/semantic-store-contract.md)、[engine](docs/semantic-engine.md)、
[v3 进度](docs/monitor-state-v3.md)、[阅读](docs/semantic-reading.md)、[迁移](docs/semantic-rebuild.md)。

显式配置的 semantic runtime root 必须持续可用。外部卷未挂载时，app 与旧命令
以 `semantic_runtime_root_unavailable` 停止；恢复同一 root 后再继续。

<details>
<summary>迁移前架构与继续复用的 source/resource 基础</summary>


![we-groupchat-obsidian 架构图](docs/assets/architecture/we-groupchat-obsidian-architecture.zh-CN.svg)

这张图沿着主数据路径展开：从微信本地加密数据库出发，经过来源规范化、增量监控和可替换的 AI
解释层，进入项目持久化的知识与注意力表面。最重要的边界是：

- 微信数据库始终是 raw source authority。项目只读取本地文件并维护自己的解密缓存，不回写微信数据库。
- `monitor_knowledge.db` 持有派生知识状态，包括 `topics`、`events`、`relations`、FTS 和附件 catalog。
  Attachment mention 与 Knowledge event 在同一个 transaction 里提交；定位和复制 bytes 发生在 commit 之后，
  所以归档失败不会回滚 event，也不会倒退 monitor checkpoint。Markdown 主题笔记、日期索引与 Daily Digest
  都是可重建 projection，遵循“先提交 SQLite，再投影”。
- 可选 source guard 是独立 control plane，不属于 `TopicMonitor`。它的 timer 位于长驻菜单栏 app 内，
  让受保护的微信访问维持同一个 process identity，而不是被短命 wake 反复索要授权。它只会在 grace、
  restart budget 和 backoff 判定通过后，请求 macOS 正常后台打开微信；不会 kill / re-sign 微信，
  不操作 UI 或登录，也不会把 `process lookup unknown` 当成“微信不存在”。
- Durable、path-free 的 source inventory 会把 expected logical message-DB shards 与各自当前 generation
  分开记录。Missing file/key、cache-only 与 unreadable 都是明确的 incomplete state，绝不会被折叠成
  “没有新消息”。Monitor/catch-up 会在推进前停止；selected-resource 与 Direct Drive scan 只能继续处理
  present shards，并保持 `source_degraded`。
- 文件附件可以进入本机私有的 SHA-256 content-addressed archive，同一份 bytes 只保留一个 object。
  声明月份的缓存支持原名，以及括号前带空格或不带空格的 `(N)` 重名后缀；declared metadata
  与不同 bytes 的歧义检查仍适用。
  可选 backup 只把 immutable objects 复制到普通 filesystem target；验证的是目标目录 bytes，
  不是 sync provider 的云端上传状态。
- 默认 selected-resource backup lane 不需要 OAuth：它取 active monitor chats 与独立显式 selection 的交集，
  捕获 exact link / file metadata occurrences；只有显式开启时才把文件解析进共享 CAS，再把 immutable objects、privacy-bounded catalog
  与 Markdown views 交给 Google Drive for Desktop 等现有 mounted folder。`sync_delegated` 只证明 target bytes，
  不证明 provider-side upload。Scan、backfill、projection 与 handoff 会在 capture lock 下持有 canonical selection；
  real-output-root 与 target lock 会串行化 path aliases 和 cross-database writers。Busy、unknown 或 nested failure
  都会 fail closed，不会被推断成 success。每轮还会在 mounted backup 根部维护醒目的
  `00-打开微信资源备份.md`。平行的 `文件备份`、`待补齐附件` 与 `资源索引` views 会把已交付
  bytes 和所有未完成/需处理状态真正分开；已备份月页每个 digest 只列一行并显示 occurrence 次数，
  待补齐页绝不提供 target link。
  重复运行不会重写内容未变的索引页和 ownership manifest；缺失的生成页面仍会自动补齐。
- Direct Google Drive 文件同步是另一条可选 advanced lane：只扫描用户选定群聊，以 per-chat ×
  message-shard cursor 防止 partial shard read 推进遗漏。File message 不需要 Knowledge hit 就会进入
  durable queue 和 archive-owned provider-neutral CAS catalog；每个 digest 只上传一次，>5 MiB upload 按
  server-confirmed offset resumable，再按群聊/月份创建可读 shortcut。Remote identity 由 Drive file ID
  持有，不由可见名称或路径持有。
- 远程 AI 调用会跨出 Mac 本地边界；Ollama 可以让旧文本解释留在本机；语义 embedding 有独立外联边界。内置远程 URL preview
  已停用；链接进入 AI prompt 或人类可读 projection 前会脱敏 credential，exact URL identity
  只留在 private local ledger。
- 保存知识、立刻发通知、进入 Review Queue 供以后行动，是三个独立判断。MCP 只保留可选的
  legacy read-only compatibility surface；原微信 UI 发送路径已经退休。

图中的方框表示同一个本地应用内的逻辑责任边界，不是独立部署的 microservices。可编辑源文件：
[中文主版 Excalidraw](docs/architecture/we-groupchat-obsidian-architecture.zh-CN.excalidraw) ·
[English-first Excalidraw](docs/architecture/we-groupchat-obsidian-architecture.en.excalidraw)。

</details>

## 现在能做什么

迁移后新增上述语义工作流。下面的菜单总结、来源与资源能力继续保留；旧 topic/event 笔记、Review Queue
和 Digest 版式只适用于迁移前。

- 菜单栏总结：按群聊总结新消息、自定义最近 N 条/分钟、按天回顾、复制和打开历史总结。
- 群聊管理：读取最近活跃群聊，给群聊分组，批量总结多个群聊。
- 关键词搜索：跨群按关键词和日期搜索，可让 AI 归纳搜索结果。
- [只读命令行 wgo](#只读命令行-wgo) 供终端脚本和本机 Agent 查询，使用可选的 APFS 加密快照。
- 关注推送：后台监控指定群聊里“值得看”的新功能、链接、教程、实验结论、产品想法或其他自定义主题；可独立关闭自动 banner，不影响监控和 Obsidian 写入。
- Obsidian 知识库：命中内容写入本地 SQLite，并导出为 Markdown；普通主题、`[链接]`、`[文件]` 和 `[链接+文件]` 使用不同的标题标记与 resource metadata。
- Daily Digest 和 Review Queue：高信号内容默认进入知识库和每日摘要；Digest 可以跳回单篇笔记，只把有明确下一步动作的条目放进待审阅队列。
- 按日期浏览：全局和每个群聊各有一份 link-only `00-按日期.md`，串起完整笔记历史而不复制正文。
- Resource Lead：识别“可以私发 / 晚点发 / repo 还没公开 / 求一份”这类资源还没出现但值得追问的窗口。
- 附件 catalog 与本地 content-addressed archive：archive 默认关闭；启用后相同 bytes 自动 dedup，图片仍需单独 opt-in。
- 可选、运行在长驻菜单栏 runtime 内的微信 source guard：grace、pause、restart budget、exponential backoff 与 content-free receipts。
- Provider-neutral filesystem snapshot：支持 attachment archive 的 plan、run、verify 和只读 restore plan。
- 默认 no-OAuth selected-resource mounted backup：把 exact links 与共享 CAS files 交给现有 Google Drive for Desktop 等挂载目录，同时生成轻量 Obsidian index、catalog snapshot 和诚实的 `sync_delegated` receipt。
- 机器快照独立封存，不以 Obsidian 或挂载目录索引渲染成功为前提。任一投影失败时，完整 catalog 仍可被消费；本轮结果分别报告两个投影状态，CLI 对尚需处理的整体更新仍返回未完成。
- 可选 advanced Google Drive API lane：拥有独立 selection/control plane、durable queue、群聊/月 shortcut 与 retry/reconcile，不自动删除。
- 链接和转发展开：保留 exact URL extraction，并对 display/export 做 credential-safe redaction；内置远程链接预览已停用且零网络请求。本地微信 XML 里可见的转发聊天记录会尽量解析。
- MCP Server：面向支持本地 MCP stdio server 的 client 的可选 legacy read-only compatibility surface；需要额外显式安装（`requirements-mcp.txt`），菜单栏 app 既不内嵌也不管理它。可查询、搜索、总结、查看图片与已有 metadata，但不能发送消息或修改本地状态。
- 运维命令：即使菜单栏图标被隐藏，也可以用 `.command` 文件配置关注推送、健康检查、刷新数据源、历史回填和安装自启动。

## 隐私和风险边界

所选 embedding 服务接收脱敏检索文本：可以是明确配置的 loopback 服务，也可以是 Cloudflare。
选用 Vectorize 时，远端接收派生向量及有限身份 metadata。本地 adapter 拒绝外网 endpoint 和重定向，
服务本身仍须配置为使用本地模型。详见[provider 数据流](docs/semantic-providers.md)。

这个项目适合个人本地使用。它涉及微信本地数据库和进程内 key 提取，所以公开使用前请先理解这些边界：

- 程序读取本机微信数据库副本，不修改微信聊天数据库。
- 首次提取数据库 key，或微信更新后重新提取 key，可能需要对 `WeChat.app` 重签。脚本不会在普通双击启动时偷偷执行这一步，必须显式运行带 `--allow-wechat-resign` 的命令。重签会把一次操作绑定到 canonical bundle path，以及运行时的 exact PID、launch 与 executable identity；只在 bundle 不可写时才用 sudo 把该 exact target chown 回当前用户，随后正常退出该 target、对同一 bundle 签名、独立验签并按 exact path reopen。歧义、超时或 identity 变化都会停止。签名使用首次运行时自动创建的本机持久自签身份 `WGO WeChat Stable Identity`（keychain 位于 `~/Library/Keychains/wgo-wechat-identity.keychain-db`，密码 sidecar `wgo-wechat-identity.pw` 权限 0600）；macOS 会跨重启记住授予这只稳定身份的授权，而裸 ad-hoc 签名会被系统反复索要授权。微信更新会恢复官方签名，每次更新后需要重新显式执行重签。
- macOS 可能在每次菜单 app 进程启动时询问一次 WeChat App Data 权限。项目不会再调度短命 source/resource
  worker 反复消耗这个 process-lifetime consent；附件 bytes 解析是仅存在于内存、本次 app 会话有效的
  显式授权，重启后必定归零，也不会从 config 恢复；关闭后，in-flight resolver 会在下一次读取附件
  bytes 之前取消。Links-only backfill 不读取附件 cache。
- 聊天内容会发送给你自己配置的 AI provider。语义抽取可能把同一会话、同一来源命名空间内的
  有界已捕获前文作为语境，与新材料一起交给所选 Text provider；前文不会因此再次推进来源进度。
  Ollama 可让旧文本总结留在本机；语义 embedding 与 Vectorize 的数据流单独配置，不能由文本模型的位置推断。
- API Key 使用系统受保护凭据服务（当前 Mac app 使用 Keychain）；config 不作为 API key 的 fallback。
- 本地配置、书签、monitor state、数据库 key、日志、SQLite DB 和 Markdown 导出默认在 `~/.we-groupchat-obsidian/` 或你的 Obsidian vault 中，不应该提交到 git。旧 `~/.wechat-summary/` 只作为本机 migration/compatibility 路径保留。
- Attachment catalog、本地 archive、source-guard state/receipts 和 backup snapshot manifest/catalog 都是私有 runtime data。
  Archive object 含原始附件 bytes，绝不能提交或公开。
- Backup target 只是一个 filesystem path。如果它位于 Google Drive、Dropbox、iCloud Drive 等同步目录，
  对应 provider 可能按自己的隐私规则接收附件 bytes 和 manifest。Filesystem snapshot backend 仍然没有
  provider API，也不能验证 provider-side upload 是否完成。
- Direct Google Drive sync 是不同的 opt-in backend，只请求 `drive.file` OAuth scope。Refresh token 只在
  macOS Keychain，access token 只在内存；用户自己的 Installed desktop app OAuth client JSON 会复制到
  `0600` private runtime storage，绝不能提交。被选群聊的 configured stable alias、文件名与文件 bytes 会
  上传到用户自己的 Drive；raw `@chatroom` username、消息 body/XML、`source_message_id`、`wxid` 与
  WeChat cache path 不进入 Drive metadata。程序不删除 Drive 文件、微信 cache 或本地 CAS object。
- 内置远程链接预览已经从 normal runtime 退休并保持零网络请求。旧配置中的 `monitor_fetch_links: true` 只为兼容读取，加载后也会强制关闭；菜单与 CLI 都没有重新开启入口。Exact observed URL 仍留在 private local ledger，用于 deterministic identity。所有人类可读 projection、snapshot/export、Review Queue、Daily Digest、AI prompt 与 error text 都使用同一套 canonical display redaction，对 query 与 fragment 里的 credential fields 脱敏，包括常见 AWS、GCS 与 Azure signed-URL 参数。本仓库不声称提供 hardened crawler。
- MCP read tools 会把本地 chat-derived data 暴露给已配置的 MCP client；AI summary 还会把相应内容交给用户配置的 AI provider。MCP 不推进 bookmark，也不修改群聊分组 metadata。
- MCP 发送微信消息已经退休，不是“默认关闭”。旧 `prepare_send_message`、`confirm_send_message` 与 `send_message` tool name 只返回稳定、content-free 的 `mcp_send_retired`，绝不触碰微信 UI；旧 send config keys 仍可读取，但完全 inert。

公开 fork 前建议跑：

```bash
git status --short
rg -n "sk-|api[_-]?key|secret|token|password|BEGIN .*PRIVATE|wxid_|chatroom|\\.we-groupchat-obsidian|\\.wechat-summary|all_keys|enc_key|image_aes_key" .
```

向其他人分享时，直接发送[公开 repo](https://github.com/IndelibleVivi/we-groupchat-obsidian)
或[中文版 README](https://github.com/IndelibleVivi/we-groupchat-obsidian/blob/main/README.zh-CN.md)。
不要重新压缩自己正在运行的 checkout；其中可能已经出现 `.venv`、本机 runtime、
cache、日志或私有调试材料。

公开 repo 是正式分发与更新入口。zip builder 只作为没有 Git/网络条件，或必须保留
exact-commit archival artifact 时的历史 offline fallback；它不是给群友分享项目的正常路径。
如果确实需要这个 fallback，只能从 exact committed Git tree 构建：

```bash
.venv/bin/python scripts/build_share_package.py
```

生成的 zip 严格取当前 commit 的 Git tree，并附带 hash-bound v2 `share-manifest.json`。Payload 来自
exact commit tree；compatibility name 仍为 `群友使用说明.md` 的离线说明来自同一 commit 的
`docs/share-package-guide.zh-CN.md`，其 mode 与 SHA-256 记录在 `controls.guide`，`source_commit` 必须是
40/64 位 hex immutable object ID。没有 `.git` 的复制目录
只能按该 manifest allowlist 与 guide control 构建；bound member 缺失、被修改、命中 secret scan、是
symlink 或 non-regular file 时都会 fail closed。包仍会排除本机 runtime、`.venv`、build/cache 产物和
internal continuity docs。

## 安装

### 前置条件

- macOS 12+
- Python 3.10+
- 微信桌面版，并已登录
- 至少一个 AI provider API Key，或本地 Ollama
- Xcode Command Line Tools，用于编译 key scanner
- Obsidian 可选；只想生成 Markdown 文件时不需要安装

支持的 AI provider：

- 通义千问
- DeepSeek
- Claude
- OpenAI
- Ollama 本地模型

通义千问 provider 可通过 `ai_base_url` 指向 Model Studio 对应地域的
OpenAI-compatible endpoint。结构化 monitor 调用使用
`monitor_ai_timeout_seconds`（默认 90 秒），默认发送 Qwen 原生的
`enable_thinking=false`。操作员可通过 `monitor_ai_thinking: true` 显式开启；
历史 config 缺少该字段时保留默认行为。自定义 OpenAI-compatible provider
继承同一 monitor timeout。确认自定义 endpoint 兼容后，可显式设置 `custom_thinking_parameter` 为
`thinking`（DeepSeek dialect）或 `enable_thinking`（Qwen dialect），转发 monitor 的
`monitor_ai_thinking` 设置；默认空值保留普通 custom request。参数已转发不代表中间
gateway 或上游 model 已执行它。

对于支持 server-sent events 的 custom endpoint，可显式设置
`custom_streaming: true` 来收集流式文本。只有 provider 返回
`finish_reason="stop"` 后才交付完整结果；中断的流不会变成部分成功输出。
该字段默认不存在，加载历史 config 不改变其 fingerprint；它只改变传输方式，
不改变 provider route、重试策略或 unknown job 的 reconciliation 规则。
流式与非流式响应中的 `finish_reason="length"` 或 MiMo 文档规定的
`repetition_truncation` 都归为已知输出截断，部分文本不会被接受。
这项分类不会追溯终结历史 unknown outcome。

选择 DeepSeek 且没有显式填写 `ai_model` 时，当前默认使用
`deepseek-v4-flash`；仍可在配置中指定其他兼容 model。

### 快速开始

普通启动保留既有 monitor。使用语义 Item 与简报须单独完成[迁移](docs/semantic-rebuild.md)；
打开 app 或安装插件不会自行激活 generation。

```bash
git clone https://github.com/IndelibleVivi/we-groupchat-obsidian.git
cd we-groupchat-obsidian
./启动.command
```

第一次运行或 `requirements.txt` 更新时，`启动.command` 会先询问是否创建/更新 `.venv` 并安装 dependencies；只有明确输入 `y` 才会继续，不同意则直接退出。首次成功 setup 还会构建并 ad-hoc sign `dist/WeGroupchatObsidian.app` 这只本机 alias bundle，之后普通启动与新安装的 LaunchAgent 都复用它的稳定 bundle identity；启动器不会再回退成 `python app.py`。Alias bundle 仍依赖当前源码目录与 `.venv`，所以项目依然是 source-distributed macOS menu-bar app，目前不提供已签名 installer、`.dmg` 或 bundled Python runtime。若 macOS 阻止打开 `.command` 文件，右键它，选择“打开”，再确认打开。

普通安装只使用 `requirements.txt`，不会 import MCP SDK。若还需要运行可选 legacy
read-only MCP server，请在 app 正常可用后把 SDK 装进本 checkout 的 virtual
environment。Quick Start 启动的是 `.command` launcher，不会激活 shell 里的
virtual environment，所以要显式使用解释器路径：

```bash
./.venv/bin/python -m pip install -r requirements-mcp.txt
```

启动器只安装 `requirements.txt`，不会在既有环境里额外安装或卸载可选包。

macOS 可能在每只长驻 menu-app process 第一次读取 WeChat App Data 时请求授权。普通 monitor、source guard 与 resource timer 都留在同一只 app 内，不会每个 interval 启动新 Python。默认 health 也不会 `stat` 受保护的 WeChat container。只有显式运行带 `--allow-transient-wechat-source-read` 的 maintenance CLI，才允许另一只短命进程读取 source；这类单次操作仍可能产生自己的一次系统授权窗。

如果提示微信需要重新授权，请阅读终端说明后手动运行：

```bash
./启动.command --allow-wechat-resign
```

若本机并存多个 WeChat 安装副本，请显式绑定目标：

```bash
./启动.command --allow-wechat-resign --wechat-app=/Applications/WeChat.app
```

这一步可能会退出微信，并要求输入 Mac 登录密码。输入密码时终端不显示字符是正常的。

WGO 源码支持 macOS 微信 `4.1.11 (269136)` 与 `4.1.15 (270102)` arm64 的
protected binary cipher-context key 读取。维护者已记录的原生 canary 仍仅覆盖
4.1.11，见[恢复证据](docs/recovery-acceptance.md)。Protected-key profile 与精确微信 build 绑定，每个
candidate 都必须通过相应 encrypted DB 的 page-one HMAC 验证才会写入私有
key cache；未识别的后续 build 会 fail closed 并保留已验证 cache。

实际执行的 scanner 必须来自 immutable build directory；receipt 精确绑定 C source
digest、compiler binary/version/target、显式 target architecture、flags 与产物 digest，
再由单个 atomic `scanner-current.json` pointer 选择完整 build。历史 fixed binary 或只发布
了一半的 build 都不会被执行。

Monitor 第一次 enable 仍采用 from-now。已有 per-shard cursor 后，如果 physical generation
被替换，或 inventory 新增 logical shard，系统会在任何 page read / AI call 之前返回
`source_generation_admission_required`；content-free plan 绑定 exact inventory、旧/新
generation 与 bounded reconciliation 上限。普通 monitor 不会再借用全局 timestamp 跳过
较旧但未消费的 row；continuity proof 或 bounded replay/reconciliation 仍是显式 operator
migration。

Daily Digest Markdown 通过 durable atomic replace 发布；canonical event 与 Digest
invalidation 在同一 SQLite transaction 提交，event path 与 menu timer 重建现有 affected
Digest 后才 ACK journal。如果 event 已 commit、monitor cursor 尚未 commit，retry 会按稳定
`source_batch_id` 直接复用 canonical event、修 projection 并推进原 batch，不再次调用 AI。

### AI 错误提示

明确的 credits / balance 不足会提示额度已用完，即使代理把它包装在认证错误里。
`429` 请求频率限制（包括每分钟 `quota exceeded`）会提示稍后再试；这类响应本身
不表示需要充值或重新配置 API Key。

### 文档地图

[文档与开发历史入口](docs/README.md) 区分现行 contract、保留的 compatibility
路径与有明确日期的验收证据，适合重新接手时从这里读起。

- [Source reliability](docs/source-reliability.zh-CN.md) / [English](docs/source-reliability.md)：
  source、archive、mounted backup、Direct Drive 与 rollout 的详细操作说明。
- [Resource specification](docs/resource-capture-and-mounted-backup-spec.md)：
  occurrence、selection、projection、handoff、coverage 与 failure semantics。
- [恢复验收](docs/recovery-acceptance.md)与[可靠性收口](docs/reliability-closure.md)：
  持续维护的恢复/失败 contract；历史 canary 与最初 authoring 限制单独标明范围。
- [语义阅读](docs/semantic-workflow.md)、[重建迁移](docs/semantic-rebuild.md)与
  [当前候选状态](docs/current-state.md)：日常控制、迁移与激活边界。
- [CONTRIBUTING](CONTRIBUTING.md) 与 [AGENTS](AGENTS.md)：贡献与 source ownership；
  [Windows 开发说明](docs/WINDOWS-DEVELOPMENT.md)负责阶段顺序，
  [port map](docs/WINDOWS-PORT-MAP.md)负责模块状态。
- [离线说明模板](docs/share-package-guide.zh-CN.md)：exact-commit builder 生成
  `群友使用说明.md` 的唯一来源。

### 监控响应接受与待处理批次

本节描述迁移前的兼容 monitor。语义 generation 使用[accepted jobs 与整批 disposition](docs/semantic-engine.md)，
并分别维护[captured/applied vectors](docs/monitor-state-v3.md)。

监控响应必须有真正的布尔 `match` 和 0–100 的整数 `score`；命中候选还必须有非空正文。
无效、空白或截断 JSON 返回 `ai_invalid_response`，不会被当成正常“不保留”。
有限短重试和耐久 backoff 保留原消息进度，合法负例仍然正常推进。

生产游标批次调用 AI 前，会在现有私有 checkpoint 中冻结 `pending_source_batch`：
记录精确消息 ID、游标边界、内容指纹和关注策略绑定，不写入原消息正文。
即使中断后有新消息、单轮上限改变，重启也只重新读取这份有界批次；已提交事件在
context/provider 工作前直接认领。来源或策略变化时明确暂停，不自动清空或重置进度。
同一进度文件的执行锁阻止两个 worker 并发重放待处理请求。默认 health 只报告待处理
批次和无效响应的数量，不暴露群聊身份、消息 ID 或正文。

恢复限制、策略修改与验证见[恢复验收](docs/recovery-acceptance.md#monitor-acceptance-and-frozen-batches)。
本项不改变资源权限、附件授权、通知筛选或部署状态。

## 只读命令行 wgo

[首次启动](#快速开始)后，在菜单栏 App 的 **设置 → 自动更新 CLI 加密快照（每 5 分钟）**
打开开关。此功能默认关闭。开启时立即检查一次，之后在 App 运行期间每五分钟检查一次。
微信数据库和 WGO 数据目录需位于同一 APFS 卷。暂停更新后仍能读取上一次快照。

在仓库根目录运行 `./scripts/wgo --help`。要在任意目录使用短命令，可将入口链接到个人
命令目录。下面的 `export` 对当前终端生效。

```bash
mkdir -p "$HOME/.local/bin"
ln -s "$PWD/scripts/wgo" "$HOME/.local/bin/wgo"
export PATH="$HOME/.local/bin:$PATH"
wgo status
wgo sessions --limit 3
wgo groups --query "读书"
wgo read "读书会" --hours 24 --limit 50
wgo search 读书 书单 --chats "读书会,学习小组" --days 7
```

每行输出一条 JSON，查询成功且无结果时输出零行。`sessions` 默认列出最近 20 个会话，
`type` 为 `群` 或 `私`。重名时用 `sessions` 或 `groups` 返回的 `id` 指定会话。
`read` 默认取最近 100 条，按时间正序显示。`search` 默认搜索所有群最近 30 天的消息，
在相邻三条消息内匹配全部关键词，结果包含上下文。时间戳带时区。出错时返回非零退出码，
诊断写入 stderr。

`wgo status` 显示快照发布时间、最近检查时间和最新文件修改时间。检查失败或超过 15 分钟
未检查时，WGO 管理的快照会标为过期，继续查询时在 stderr 提示。已有兼容的外部
`db_snapshot/` 会标为 `external`，检查时间和新鲜度未知，仍由原同步程序维护。

CLI 复用仓库的 Python 环境，在本机读取私有加密快照和既有密钥缓存，无需 MCP 或 AI 服务。
调用方需要当前 macOS 用户的文件访问权限及可写临时目录。能同时访问快照和密钥的客户端
可以读取聊天记录，请只授权给可信客户端。正常退出时会清理本次临时明文。
详见[快照更新与故障处理](docs/source-reliability.zh-CN.md#cli-加密快照)。

## 常用命令

语义 generation 激活后，旧 configure/backfill/catch-up/digest/review/整理命令会在创建旧 writer 前停止。
日常使用菜单 app 与 Obsidian controls，迁移状态用 `scripts/rebuild_knowledge.py status RUN_ID`，
内容无关健康状态用 `scripts/health_check.py --semantic-json`。下列旧知识命令用于迁移前或明确 rollback 后；
source、resource、health 和 autostart 命令继续按各自范围工作。

Canonical Finder helper 统一放在 `launchers/`，都可以双击运行或在 Terminal
执行。根目录只保留一个极薄的 `启动.command` compatibility entrypoint，供已有
source install 与 LaunchAgent 继续使用。

| 命令 | 用途 |
| --- | --- |
| `./启动.command` | 启动菜单栏应用 |
| `./启动.command --setup-only` | 只检查环境和依赖，不启动 app |
| `./launchers/配置关注推送.command` | 不依赖菜单栏，配置监控群聊、关注描述、AI Key 和 Obsidian 输出 |
| `./launchers/健康检查.command` | 打印 redacted-by-default durable 状态；不会探测受保护的 WeChat container |
| `./launchers/刷新数据源.command` | 微信更新后处理 exact-target 重签并打开稳定 app；随后在菜单点 `🔄 刷新数据源` |
| `./launchers/历史总结到Obsidian.command` | 把历史消息按天总结并导出到 Obsidian |
| `./launchers/整理Obsidian输出.command` | 只整理/重导出知识库 Markdown，不调用 AI |
| `./launchers/安装自动启动.command` | 安装 macOS LaunchAgent 登录自启 |
| `./launchers/卸载自动启动.command` | 卸载登录自启 |
| `./launchers/补跑遗漏笔记.command` | 审计或显式执行 bounded monitor catch-up |

等价 CLI 参数：

```bash
./启动.command --configure-monitor
./启动.command --health-check
./启动.command --refresh-data-source
./启动.command --backfill-history
./启动.command --organize-obsidian
./启动.command --install-autostart
./启动.command --uninstall-autostart
```

默认 health output 保持 content-free、path-free，并把过去容易混成一团的状态拆开：

| Health line | 它能证明什么 |
| --- | --- |
| `Monitor state` | 每个 selected chat 的 state 是 healthy、missing、corrupt，或最近 runtime 观察到 revision conflict。Corrupt state 会阻断推进，绝不会自动 reset to now。 |
| `Monitor operational status` | 把 enabled 开关与 healthy、blocked、stale、unknown 分开；检查/成功时间与消息 watermark 分别报告。已验证 EOF 的安静检查仍是成功，不因消息时间旧而判停滞。 |
| `Monitor raw cursor progress` | 只输出 checkpointed chat 数和 generation-bound shard cursor 数，不输出 chat/cursor value。 |
| `Source inventory` | 区分 complete、degraded 与 uninitialized，并分别统计 present、missing、cache-only、key-missing、unreadable。只有 expected inventory 完整、current generations 稳定且 required reads 全部成功，才能叫 source complete。 |
| `Mounted resource handoff` | 只读检查现有 destination binding 与 latest snapshot handoff；即使是 `sync_delegated`，也明确保留 `provider_side_sync=unknown`、`remote_verified=False`。Obsidian 与 target 投影均为 `not_probed`，不据此宣称可读页面已更新。 |
| `Google Drive API remote verification` | 可选 Direct Drive API ledger 中经过 remote verification 的 object 数；它与 source completeness、mounted delivery 都是不同事实。 |
| `Link preview` / `MCP compatibility` / `Windows` | Preview 停用且零请求；MCP 为 legacy read-only、send retired；存储/凭据中间层已接入源码，Windows 产品支持仍未声明。 |

只有显式 `--sensitive` 才可能显示本机 paths、chat names、topic titles、source-relative
paths 与 opaque shard IDs。默认输出不打印这些值，也不打印 message text、API endpoint 或 token material。

macOS 设备号变化导致旧 cursor 接不上时，可使用显式、stopped-app 的
`scripts/recover_source_device.py` 先证明旧 shard 连续性，再保存 config binding；
不会重置 checkpoint 或跳过真实来源变化。前提、source flag、恢复原 LaunchAgent
与验收步骤见[设备号恢复](docs/source-reliability.zh-CN.md#菜单-app-的设备号恢复)。

菜单同时显示开关、运行状态、bounded 阻断原因、最近记录的检查/成功与消息进度。
Freshness 阈值是三个配置 interval，最低 15 分钟。Health 只读既有 config 与 durable namespace
证据，不探测 source metadata、不 discovery、不初始化；legacy identity 不明确时显式报告。
Config 损坏或非普通文件会 fail closed。上述诊断不替代 cursor authority。

Encrypted source rebuild 改为解密一致的私有 DB/WAL 副本，避免慢解密期间的正常 live write
让整轮反复作废；capture 期间变化和真正的 generation 变化仍 fail closed。Rebuild 暂时需要
额外容纳 encrypted pair 的磁盘空间；详见[读取边界](docs/source-reliability.zh-CN.md#有界-source-read-负载)。

面向 monitor 的维护脚本：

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
.venv/bin/python scripts/organize_obsidian.py --date-indexes-only
.venv/bin/python scripts/health_check.py --sensitive
.venv/bin/python scripts/health_check.py --delete-sensitive-key-log
```

Source reliability 运维脚本：

```bash
# Source guard 默认关闭；长驻菜单 app 负责 timer。
.venv/bin/python scripts/wechat_source_guard.py status
.venv/bin/python scripts/wechat_source_guard.py enable
.venv/bin/python scripts/wechat_source_guard.py pause --hours 8
.venv/bin/python scripts/wechat_source_guard.py pause --indefinite
.venv/bin/python scripts/wechat_source_guard.py resume
.venv/bin/python scripts/wechat_source_guard.py check
# 仅用于移除旧版本留下的短命 agent。
.venv/bin/python scripts/wechat_source_guard.py uninstall-agent

# Attachment archive 默认关闭；历史 backfill 没有 --apply 时只输出 plan。
.venv/bin/python scripts/attachment_archive.py status
.venv/bin/python scripts/attachment_archive.py run
.venv/bin/python scripts/attachment_archive.py retry --mention-id <id> --run
.venv/bin/python scripts/attachment_archive.py backfill
.venv/bin/python scripts/attachment_archive.py backfill --apply

# 默认 selected-resource mounted backup：不需要 OAuth，也不调用 Drive API。
.venv/bin/python scripts/resource_backup.py list-chats
.venv/bin/python scripts/resource_backup.py set-selected-chats 1
.venv/bin/python scripts/resource_backup.py clear-selected-chats
.venv/bin/python scripts/resource_backup.py set-target "<已经存在的挂载目录>"
.venv/bin/python scripts/resource_backup.py set-link-export-mode redacted
.venv/bin/python scripts/resource_backup.py init
.venv/bin/python scripts/resource_backup.py enable
.venv/bin/python scripts/resource_backup.py disable
.venv/bin/python scripts/resource_backup.py backfill-links --all
.venv/bin/python scripts/resource_backup.py backfill-links --all --apply --run-id <plan 返回的 run-id>
.venv/bin/python scripts/resource_backup.py backfill-links --from YYYY-MM-DD
.venv/bin/python scripts/resource_backup.py backfill-links --from YYYY-MM-DD --apply --run-id <plan 返回的 run-id>
.venv/bin/python scripts/resource_backup.py backfill --all
.venv/bin/python scripts/resource_backup.py backfill --all --apply --run-id <plan 返回的 run-id>
.venv/bin/python scripts/resource_backup.py backfill --from YYYY-MM-DD
.venv/bin/python scripts/resource_backup.py backfill --from YYYY-MM-DD --apply --run-id <plan 返回的 run-id>
.venv/bin/python scripts/resource_backup.py status
.venv/bin/python scripts/resource_backup.py plan
.venv/bin/python scripts/resource_backup.py run
.venv/bin/python scripts/resource_backup.py run --resolve-files --resolve-limit 10
.venv/bin/python scripts/resource_backup.py verify
# 以下两个命令只负责检查/移除旧 agent；不会再安装新 agent。
.venv/bin/python scripts/resource_backup.py agent-status
.venv/bin/python scripts/resource_backup.py uninstall-agent

# 可选 advanced Google Drive API lane；OAuth 与选群都和 mounted backup 独立。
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

# 可选 filesystem backup target，也可以指向某个同步目录。
.venv/bin/python scripts/attachment_backup.py set-target "<filesystem-target>"
.venv/bin/python scripts/attachment_backup.py plan
.venv/bin/python scripts/attachment_backup.py run
.venv/bin/python scripts/attachment_backup.py verify
.venv/bin/python scripts/attachment_backup.py restore-plan
.venv/bin/python scripts/attachment_backup.py clear-target
```

Source guard 与 mounted-resource scheduling 都位于长驻菜单 app。旧 `install-agent` 命令会拒绝创建新的
短命 job；`uninstall-agent` 只为升级用户清理旧 plist。`backfill-links` 是 links-only staged plan/apply
入口：不读附件 bytes；任一 known shard 不完整时 canonical occurrence 写入数必须为 0。Plan 以
500-2,000 rows 的 bounded keyset page 写入 staging，不创建或推进 live cursor；apply 必须同时给出
`--apply` 与 plan 返回的未过期 `--run-id`，只消费那一份 staged rows，不会确认后再扫描 source。
Apply 会重新打开 source，并要求当下 `inventory_digest` 与 plan 完全一致，但不会重新扫描 message rows。
Mounted `COMPLETE` snapshot 只绑定 durable catalog；path-free 的 `source_observation.complete` 单独说明
expected source 是否完整观察。
普通 resource `run` 默认不解析附件；`--resolve-files` 只授权该次显式 CLI run，菜单授权仅持续当前
app process，并在每次附件 byte operation 前重新检查。每个 mounted target 都会得到一个绑定本地
archive 的随机 destination marker；相同路径被新 target 替换、或另一 archive 误用同一目录时会
fail closed，不复用 receipt 或 managed projection ownership。Drive `enable` 不会顺手 auth、选群、backfill 或 upload。Backup `verify`
只验证 configured filesystem target 上看得到的 bytes，绝不宣称 provider-side upload 已完成。Drive
mounted handoff、可选 Drive API、完整状态、resolver 规则、存储结构和失败边界见
[来源可靠性指南](docs/source-reliability.zh-CN.md)。

每轮 resource backup 还会维护一个容易发现的 Obsidian 总入口：
`<monitor_obsidian_subdir>/00-资源索引.md`。它链接到每个显式选中群聊自己的
`00-资源索引.md` 与月度页面。月度页面刻意保持轻量，只显示日期、时间和可点击的链接/文件：
WeChat 有 observed title 时使用 title；没有 title 时使用经过 canonical credential redaction 的 URL 作为可见 label。
sender、hash、source-message identity 和 handoff 详情继续留在私有 catalog，不挤进阅读层。
这些文件即使名字里没有 `.generated`，也仍然是
app-owned generated Markdown；只有首选文件名已被用户手写内容占用、程序必须避免覆盖时，
才会退到 `00-资源索引.generated.md` 或月份 `.generated.md`。Projection writer 会在整个
render/handoff 期间持有 canonical selected-chat authority，再按 output root 的 real path 取得私有
root-identity lock；因此不同 capture DB 或不同 path alias 指向同一 root 时也会串行化。若 managed
descendant 已是 symlink 或非目录，会在写 generated file 或 target bytes 前 fail closed。

Mounted target 另有一个真正给人打开的入口：
`<target>/wgo-resource-backup/00-打开微信资源备份.md`；菜单栏的
`📂 在 Finder 打开文件备份` 会直接在 Finder 中 reveal 它。入口下的 `文件备份` 页面只列文件，
按显式选中的群聊与月份分组，但只收录真正 delivered 的文件；同一 digest 只出现一行，并显示它在
群聊记录中的 occurrence 次数。独立的 `待补齐附件` family 会按尚未尝试、cache unavailable、retry、
本地空间、需处理、awaiting handoff 与 unknown 分组，且不生成可点击 target link。Portal 同时报告
去重 object 数、delivered occurrence 数与 backlog 分解。这个 view 不复制第二份 payload bytes，
“已备份”仍只证明 mounted filesystem handoff，不证明 provider-side cloud sync 已完成。这些是 mounted
filesystem 上的 portable relative Markdown links，本 lane 不冒充 Google Drive 网页端的原生
rendering 或 Drive shortcut。

App 与 CLI 共用这套 coverage classifier。为兼容现有 automation，`completed` 与 CLI exit code 仍保持
严格；新增的 `operational_success`、`coverage_complete` 与 `coverage` 会把“本轮健康更新了索引，但仍有
正常附件 backlog”和真实 source/projection/target failure 分开。普通 receipt-backed status 只读 metadata，
显式 `verify` 才做完整 target-byte audit。

### 历史 relation Markdown 精确修复

这个保留的工具绑定一次历史事故的 verified backup 与固定 provenance profile，
不是日常维护步骤，也不接受任意备份。适用条件、preview/apply/rollback 命令及恢复
边界见[历史 relation 修复说明](docs/legacy-relation-repair.md)。

### 通知与自启动

菜单栏的 `关注推送 -> 后台通知：开/关` 是自动 banner 总开关。关闭后，
后台监控、知识库写入和 Daily Digest 仍会继续运行，只是不再显示自动命中、
心跳、后台错误和 Digest 通知；手动操作反馈与“测试系统通知”仍会显示。

如果系统级通知一直不出现，先看 `./launchers/健康检查.command` 里的
`Notification identity`。当前普通 `启动.command` 会构建并复用
`dist/WeGroupchatObsidian.app`，其 bundle ID 是
`io.github.indeliblevivi.we-groupchat-obsidian`，并使用仓库里的
`resources/app_icon.icns`；如果 health 仍显示 `Python / org.python.python`，
说明正在运行旧 source-mode process，应先从旧菜单退出，再通过普通启动器打开稳定 app。

新安装的登录自启同样会绑定这只本地 `.app`。若要写入 plist 并立即加载：

```bash
./launchers/安装自动启动.command --load-now
```

这里的 `--alias` app 依赖当前源码目录和 `.venv`，适合本机 LaunchAgent /
系统通知 identity，不是 standalone distributable build。Source-guard 与 mounted-resource timer
都运行在同一个长驻菜单 app 内。旧短命 mode 现在只返回 `long_lived_app_required`，不会触碰 protected
data；对应 uninstall 命令负责移除历史 scheduled plist。

## Runtime Data Migration

新安装默认使用 `~/.we-groupchat-obsidian/` 保存 config、logs、key cache、monitor SQLite state、Review Queue 和默认 Markdown 输出。旧本机环境可能还存在 `~/.wechat-summary/`；如果新 config 不存在，程序会读取旧 config，并把项目默认路径 rebased 到新目录。

已有机器迁移时，应在重启 LaunchAgent 前迁移实际文件：把旧目录移动到 `~/.we-groupchat-obsidian/`，或在兼容期内保留 `~/.wechat-summary` -> `~/.we-groupchat-obsidian` 的 symlink。旧 Keychain service name 下的 API Key 仍会作为 fallback 读取，新保存的 key 会写到 `we-groupchat-obsidian`。当前凭据不可访问时不会退回旧 key；显式删除凭据会移除两个可读 service identity。

## LaunchAgent 兼容策略

新安装的登录自启默认使用 neutral label：

```text
io.github.indeliblevivi.we-groupchat-obsidian
```

如果旧版本已经安装过当前项目的 LaunchAgent，脚本会按 plist 里的 `ProgramArguments` / `WorkingDirectory` 自动识别，并默认保留旧 label，避免把正在运行的 monitor 迁到另一个 job。健康检查和卸载也按“是否指向当前项目或同名 runtime copy”识别，不依赖硬编码个人 label。

当前项目 / repo 名是 `we-groupchat-obsidian`。旧本机环境里如果还看到 runtime 目录或 LaunchAgent label 带 `mac-wechat-summary` / `wechat-summary`，应视为这台机器上的 legacy compatibility name，不代表当前项目身份。

如果你确认要把旧 label 迁移到 neutral label，可以显式运行：

```bash
./launchers/安装自动启动.command --migrate-label
```

## 关注推送工作流

本节及后面的旧 Obsidian 输出描述保留的**迁移前工作流**。已激活的语义 generation 使用[阅读指南](docs/semantic-workflow.md)。

关注推送适合盯“不是每条都重要，但错过会可惜”的群聊信息。

1. 运行 `./launchers/配置关注推送.command`。
2. 从最近活跃群聊中选择一个或多个群聊。
3. 写下关注描述，例如：

```text
提醒我群里出现值得进一步了解的新功能、AI/产品新想法、链接、教程、实验结果、修复方案或可执行做法。普通闲聊、只有情绪没有对象和信息量的内容不要通知。
```

4. 选择 AI provider，配置 API Key。
5. 配置 Obsidian vault 或使用默认输出目录。

后台检查不是“每隔 N 分钟必写一篇 note”。`monitor_interval_minutes` 只是轮询间隔；只有真的命中关注主题，并通过 AI 判断值得保存时，才会写入知识库和 Markdown。

命中后的处理逻辑：

- 高信号但无下一步动作的内容会保存在知识库和 Daily Digest，但不进入 Review Queue；单条通知仍按 `P1/P2/P3` gating 判断。
- Review Queue 只放真正有动作的条目：`follow_up_resource`、`import_resource`、`evaluate_reference`、`review_risk`。
- Daily Digest 当前月份默认写到 `<monitor_obsidian_root>/<monitor_obsidian_subdir>/Daily Digest/YYYY-MM-DD Daily Digest.md`；更早月份归档到 `Daily Digest/YYYY-MM/YYYY-MM-DD Daily Digest.md`。里面的主题使用 Obsidian wiki link，可直接跳转到对应笔记。
- Review Queue audit 是维护视角，只做 dry-run 报告，用来检查 stale resource leads、旧 `read_note` 队列项和积压清理建议，不是 daily digest 的正文。
- Review Queue cleanup 默认也是 dry-run：`scripts/review_queue.py cleanup` 只报告 legacy digest-only 队列债务；只有加 `--apply` 才会把这些非行动项标成 reviewed，并保留真正 actionable 的资源/风险条目。
- Taxonomy migration dry-run 会预览已显式绑定到该 taxonomy 的群聊 folder 收缩，不写 SQLite，也不移动 Markdown 文件。
- Taxonomy review brief 会输出 path/title/counts-only 的 Markdown 检查清单，包含完整 old-folder 到 new-folder mapping、未解决的 `待归类` 条目和 metadata-only backfill。
- 写入侧的 Obsidian organizer 和 dry-run 使用同一套 taxonomy mapping。运行无参数 organizer 前，先看 `scripts/organize_obsidian.py --taxonomy-dry-run` 和 `--dry-run`；无参数命令会更新 SQLite path 并重写 Markdown。
- Knowledge audit 会输出只读 Markdown 报告，汇总 topic relations、duplicate candidates、taxonomy review pressure 和 path cleanup candidates，方便把笔记关系共享给 Obsidian 或其他 vault 工作流，不会改 vault。
- 显式绑定到 `human_ai_intimacy_v1` 的群聊会使用 version 2 固定 folder taxonomy；`工具与模型` 已拆成 `模型与平台` 和 `工具与方法`，交叉语义放进 `semantic_tags`，不再生成新的 subfolders。

Review Queue 文件保存在 `~/.we-groupchat-obsidian/review_queue/`；里面只存派生标题、摘要、资源线索、链接和笔记路径，不复制 raw chat bodies。

如果 Mac 睡眠导致普通菜单栏 timer 错过检查，程序会在醒来后做轻量补跑。默认只在命中、写入或报错时通知；如果想确认后台仍然活着，可以在菜单栏里打开“心跳通知”。

如果 WeChat 或 provider 不可用后积累了 checkpointed backlog，用 guarded catch-up，
不要手改 state：

```bash
./launchers/补跑遗漏笔记.command --allow-transient-wechat-source-read
./launchers/补跑遗漏笔记.command --allow-transient-wechat-source-read --apply
```

即使是 read-only pending audit 也会读取受保护的 WeChat source，因此必须显式给出
`--allow-transient-wechat-source-read`。Flag 只授权这一只 maintenance process；
macOS 仍可能为它显示一次 App Data 权限窗。没有 flag 时命令会在 load config 后、
打开/`stat` source 之前退出。

Monitor state 现在由 locked、revisioned、atomic store 持有。只有 state 文件真的不存在时
才会初始化到 now；corrupt JSON、symlink 或 non-regular file 一律 fail closed。Canonical
progress 是 per-chat × logical-shard generation 的 `source_cursors`，持有 opaque raw-row token；
`last_checked_ts` 只保留为 derived compatibility/diagnostic 值。每批在同一份 complete inventory
下有界读取所有 shard，按 `create_time`、`source_message_id` 合并，只推进真正消费的 raw row。
filtered/system row 会推进 cursor 但不进入 AI prompt，因此 `source_advanced_no_visible` 是有效进度，
只有 unchanged complete inventory 下的 raw EOF 才能返回 `no_messages`。AI 失败、generation 变化或
stale writer 返回 `monitor_state_conflict` 时都不提交 cursor。Retryable provider failure 只会针对
刚读取的 revision CAS 写入 content-free failure count/code/timestamp 与有上限的 backoff deadline；
`source_cursors`、inventory binding 和 checkpoint 保持不变，backoff 尚未到期的 interval 不会调用
provider。若 Knowledge event 已写而 state CAS 冲突，retry 会复用 source-batch identity，不再插入
第二条 canonical event；如果该 event 的 managed topic Markdown 缺失，同一次 reuse 会补写 projection
和 date indexes，但不会改变 event identity。`--apply` 会先停 managed
LaunchAgent，再获取 menu app 使用的同一把 singleton lock。若手动启动的 menu app 仍占锁，
结果是 `failed / menu_app_active`，不会执行 backup、monitor、SQLite 或 projection 写入。
取得 ownership 后，锁会覆盖 backup、drain、projection rebuild、canonical validation 与
durable provisional reconciliation receipt 写入；随后先 release lock，再恢复原本 loaded 的
LaunchAgent，并以同一个 `run_id` atomic finalize receipt。只有恢复成功（或原本未 loaded）才可写成
`complete / drained`；中断留下 `partial / drain_complete_restore_pending`，恢复失败则写成
`partial` 或 `failed`（取决于 canonical work 完成情况），原因是 `launch_agent_restore_failed`，并让命令以 nonzero 退出。Catch-up backup 仍只是 SQLite + per-chat checkpoint 的
partial-recovery evidence，不是完整 rollback bundle。

## Obsidian 输出

默认知识库数据库：

```text
~/.we-groupchat-obsidian/monitor_knowledge.db
```

默认 Markdown vault：

```text
~/.we-groupchat-obsidian/obsidian_knowledge/
```

如果你配置了自己的 Obsidian vault，程序只会写入配置的子目录，默认是：

```text
微信群聊/关注推送/
```

笔记路径示例：

```text
微信群聊/关注推送/示例群聊/工具更新/[链接] Claude Code 封窗解决方案.md
```

单篇知识笔记会按资源形态使用不同的标题标记：普通主题不加前缀，链接使用
`[链接]`，文件使用 `[文件]`，同一主题同时包含两者时使用 `[链接+文件]`。
Markdown 正文会保留摘要、关键事实、资源、相关主题和来源窗口。文件条目始终保留
文件名、消息时间、发送者线索，并可提供本机微信月份目录 hint。独立 opt-in 的本地
archive 成功归档 occurrence 后，note 还可以链接到私有 CAS object；
attachment bytes 仍不会复制进 vault 本身。

每个群聊文件夹也会生成一个 `00-按日期.md`，总目录会生成 `微信群聊/关注推送/00-按日期.md`。这些日期视图只保存 wiki links，不复制笔记正文；目前完整历史会保留在这两个 root-level link map 中，不再创建 `按日期/YYYY-MM.md` 月度 archive 文件夹。旧版 managed archive 文件夹只会作为清理对象处理。

日期索引只会覆盖带有 `we-groupchat-obsidian:managed-date-index` 标记的文件；旧版生成过的 `wechat-summary:managed-date-index` 文件仍会被识别为 managed，以便原地升级。如果同名文件已经被你手写占用，程序会保留它，并改写到 `00-按日期.generated.md`。

如果微信群聊改名，但你想让 vault 文件夹保持稳定，可以在本地配置里设置 `monitor_chat_aliases`：

```json
{
  "monitor_chat_aliases": {
    "<chat-username>": "稳定群聊文件夹名"
  }
}
```

## MCP Server

MCP Server 是一个**可选 legacy read-only compatibility surface**。macOS 菜单栏
app 既不内嵌也不管理它：普通安装只使用 `requirements.txt`，永远不会 import MCP
SDK。需要时，在这个 checkout 的 virtual environment 里显式安装可选依赖：

```bash
./.venv/bin/python -m pip install -r requirements-mcp.txt
```

然后在支持本地 MCP stdio server 的 client 里注册 `mcp_server.py`。真正跨 client 通用的是
stdio command + args：把 `command` 指向同一个 virtual-environment 解释器，
把 `args` 指向这个文件的绝对路径。下面的 JSON 只是一个示例 wrapper；请按
你所用 client 的配置格式填写。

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

Read 与 summary tools 会把本机 chat-derived data 暴露给你配置的 MCP client；
AI summary 还会交给用户配置的 AI provider。Summary 不推进 bookmark。
`manage_chat_groups` 只允许 `list`，旧 create/delete/add/remove actions 返回
`mcp_mutation_retired`。

MCP message sending 已退休。旧 `prepare_send_message`、
`confirm_send_message` 与 `send_message` tool name 暂留一个 compatibility
release，但每次调用只返回 `mcp_send_retired`：不读 send config、不 import UI
sender、不触碰微信。旧 `mcp_enable_send_message`、`mcp_send_mode` 与
`mcp_send_allowlist` keys 仍可加载，避免旧 config 解析失败；其值完全 inert。

## 微信更新后的维护

微信自动更新后，常见情况是签名恢复、数据库新增或 key 失效。先运行：

```bash
./launchers/健康检查.command
```

如果看到：

```text
[WARN] WeChat re-sign: 需要重新授权或无法检测
[WARN] New encrypted DBs missing keys: N 个
```

运行：

```bash
./launchers/刷新数据源.command
```

完成后再次运行：

```bash
./launchers/健康检查.command
```

目标是 missing keys 变成 0。

## 项目结构

```text
app.py                   # macOS 菜单栏应用入口
mcp_server.py            # FastMCP Server 入口
setup.py                 # py2app 打包入口
ai/                      # 可替换 AI provider 适配层
core/
  config.py / app_runtime.py     # main-config 与 menu-process ownership
  wechat_db.py             # 当前 Mac reader、snapshot、shard/message identity
  query_snapshot.py / chat_query.py  # 加密快照发布和只读查询
  source_adapter.py        # 共享读取契约、分页与 inventory binding
  source_contract.py       # 生成 Markdown 的 provenance
  monitor.py / monitor_state.py / knowledge.py # 关注推送 CAS state、durable ledger 与 Markdown projection
  attachment_archive.py         # attachment occurrence、resolver 与私有 CAS
  attachment_backup.py          # archive filesystem snapshot / verify / restore plan
  resource_capture.py           # selected-chat exact occurrence capture/backfill
  resource_backup.py            # mounted target projection、handoff 与 receipts
  semantic/                     # generation、store、engine、阅读与迁移
  provider_usage.py               # provider reservation / usage / budget evidence
  wechat_source_guard.py        # 长驻 app 内的 optional source guard
  google_drive_*.py             # 独立 advanced Drive API queue/OAuth/projection
ui/                      # 可复用 macOS UI 组件
scripts/
  wgo / wgo.py             # 本机只读 JSONL 查询入口
  configure_monitor.py / health_check.py / refresh_data_source.py
  backfill_history.py / catch_up_monitor.py / organize_obsidian.py
  attachment_archive.py / attachment_backup.py / resource_backup.py
  google_drive_file_sync.py / wechat_source_guard.py
  daily_digest.py / review_queue.py / repair_relations.py
  autostart.py / build_share_package.py / rebuild_knowledge.py
integrations/obsidian/   # 可选 visible-open 插件源码
launchers/               # canonical Finder 双击 .command entrypoints
tests/                   # 可 import 的 unittest package
c_src/                   # key scanner C 代码
resources/               # 图标资源
docs/                    # 用户、运维、架构与 formal contract 文档
启动.command             # 已有 source install / LaunchAgent 的 root compatibility stub
```

Repo root 只保留 `app.py`、`mcp_server.py` 与 `setup.py` 三个明确的应用/打包 entrypoint，
不再堆放 domain module 或测试。新的可复用行为应进入 `core/`、`ai/` 或 `ui/`；operator
orchestration 进入 `scripts/`；Finder helper 进入 `launchers/`；测试统一进入 `tests/`。
根目录只剩一个有真实 deployed caller 的 start stub，不保留九套重复实现。

```mermaid
flowchart LR
  subgraph Root["稳定 repo 表面"]
    APP["app.py<br/>菜单栏 + py2app target"]
    MCP["mcp_server.py<br/>FastMCP stdio"]
    SETUP["setup.py<br/>alias-app build"]
  end
  subgraph Packages["可复用实现"]
    AI["ai/<br/>provider 适配"]
    CORE["core/<br/>状态 + domain contract"]
    UI["ui/<br/>可复用 UI"]
  end
  SCRIPTS["scripts/<br/>operator CLI"]
  LAUNCHERS["launchers/<br/>Finder entrypoints"]
  ROOTSTART["启动.command<br/>compatibility stub"]
  TESTS["tests/<br/>unittest package"]
  AGENTS["Autostart LaunchAgent<br/>单一长驻菜单 app"]
  BUNDLE["Alias app bundle<br/>checkout + .venv"]
  CLIENTS["MCP clients<br/>绝对 mcp_server.py path"]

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
  TESTS -. "验证" .-> Root
  TESTS -. "验证" .-> Packages
```

当前 source checkout 本身就是 deployment ABI 的一部分：alias bundle、MCP config 与 autostart
runtime 都使用绝对 checkout path。只有当这些表面改为 installed executable，并且 app 可以成为
不依赖 source tree 的 standalone bundle 时，全面迁移到 `src/we_groupchat_obsidian/` 才真正值得。

## 开发与测试

完整 regression suite 需要同时安装 `requirements.txt` 和可选的
`requirements-mcp.txt`。仅 base dependencies 的运行可能跳过 MCP protocol tests，
不能称为完整兼容验证。平台 gate 见 [AGENTS](AGENTS.md#verification-and-deployment)；
安装可选测试依赖不会启用或启动 MCP server。

```bash
.venv/bin/python -m unittest discover -s tests -t . -p 'test_*.py'
.venv/bin/python -m unittest -v tests.test_resource_backup
.venv/bin/python -m compileall -q app.py mcp_server.py setup.py ai core ui scripts tests
for launcher in 启动.command launchers/*.command; do bash -n "$launcher"; done
```

部分测试会 import macOS/AppKit 或加密相关依赖；如果本地环境卡在 import 阶段，先用上面的窄测试确认核心逻辑，再单独排查依赖。

## 常见问题

### 菜单栏图标看不到怎么办？

macOS 菜单栏图标太多、刘海区域或菜单栏管理工具都可能把图标挤掉。配置和维护可以直接走 `.command` 文件：

```bash
./launchers/配置关注推送.command
./launchers/健康检查.command
./launchers/刷新数据源.command
```

### 微信更新后读不到新消息怎么办？

先跑 `./launchers/健康检查.command`。如果提示 re-sign 或 missing keys，跑
`./launchers/刷新数据源.command`。

### 输入管理员密码时终端没有反应？

正常。macOS 的 sudo 密码输入不会显示字符或星号，输入 Mac 登录密码后回车即可。

### 数据保存在哪里？

主要运行数据在：

```text
~/.we-groupchat-obsidian/
```

旧版本的 `~/.wechat-summary/` 只作为 migration/compatibility 路径保留。

项目虚拟环境在：

```text
项目目录/.venv/
```

## 公开仓库状态

这个 repo 不应该包含个人聊天数据库、导出 Markdown、API Key、Keychain 内容、日志、`.venv`、`~/.we-groupchat-obsidian/`、legacy `~/.wechat-summary/` 或任何微信账号标识。`.gitignore` 已覆盖常见运行文件，但公开前仍建议手动检查 `git status --short` 和 secret pattern scan。

## 和原仓库相比改了什么

这个 fork 没有改变原项目的核心方向：仍然是在用户自己的 Mac 上读取本地微信数据库，用用户自己配置的 AI provider 做群聊总结。这里的大部分改动来自实际使用反馈：菜单栏图标找不到怎么办，微信更新后 key 失效怎么办，LaunchAgent 显示 loaded 但没真的运行怎么办，关注推送如何避免变成噪音，Obsidian 输出怎样才能长期检索和迁移。

- 更完整的本地运维入口：`setup-only`、健康检查、关注推送配置、刷新数据源、历史回填、整理 Obsidian 输出、安装/卸载自启动，都有 CLI 或 `.command` 入口。
- 微信更新恢复路径更明确：通过 `./launchers/健康检查.command` 判断 re-sign、missing keys、monitor、Obsidian、LaunchAgent 状态，再用 `./launchers/刷新数据源.command` 修复，不依赖菜单栏图标一定可见。
- LaunchAgent 做了 public-safe 兼容：新安装使用 neutral label，旧的项目 plist 会按 `ProgramArguments` / `WorkingDirectory` 自动识别并默认保留，只有显式 `--migrate-label` 才迁移。
- 关注推送从“有命中就吵人”调成了更 value-first 的工作流：支持多群、provider/model 配置、credential-redacted URL references、转发聊天记录解析、睡眠唤醒补跑、`P1/P2/P3` 通知分层，以及更稳定的摘要 prompt；内置远程链接预览保持停用。
- 资源线索不会因为暂时没有文件/链接而丢掉：`resource_lead` 会把“可以私发 / 晚点发 / repo 还没公开 / 求一份”这类机会作为 `follow_up_resource` 留进 Review Queue。
- Obsidian 输出被当作本地知识库来维护：按群聊/分类组织笔记，文件名和 frontmatter 更稳定，资源区更安全，生成 root-level link-only 日期 overview，也支持不重新调用 AI 的重导出整理。
- 新增 Daily Digest 和派生 Review Queue：只有 `follow_up_resource`、`import_resource`、`evaluate_reference`、`review_risk` 这类有明确动作的条目才进入 Review Queue；队列文件保存派生标题、摘要、资源线索、链接和笔记路径，不复制 raw chat bodies；高信号但无下一步动作的内容会保存在知识库和 Daily Digest，但不进入 Review Queue，单条通知仍按 `P1/P2/P3` gating 判断。
- Source reliability 不再依赖猜测进程状态：plaintext snapshot 使用 SQLite Online Backup，source/message identity 按 source root namespace；可选 source guard 由长驻 app 持有 consent 与 timer，并以 grace、budget、backoff、receipt fail closed。
- Attachment durability 被拆成 catalog、session-local byte consent、private CAS 与 filesystem snapshot。相同 bytes dedup；image 独立 opt-in；archive 失败不回滚 knowledge event 或 monitor checkpoint。
- 默认 no-OAuth selected-resource lane 保存 exact link/file occurrence，并把 ready-local CAS object、privacy-bounded catalog 与 resource indexes 交给 mounted filesystem；selection mutation、archive occurrence、projection root、handoff target 和 manifest archive identity 都有跨进程 ownership/CAS 边界。
- Direct Google Drive API 是另一个独立 opt-in advanced backend：拥有自己的 selection、OAuth、durable queue、server-confirmed resumable upload、per-chat/month shortcut 和 reconcile，不与 mounted backup 混用成功语义。
- 为公开使用做了清理和完整 regression coverage：移除个人 runtime defaults，并覆盖 config、source snapshot/guard、attachment archive/backup、resource capture/projection/handoff、Drive、monitor、Review Queue、Daily Digest、notification、MCP read-only retirement 与 exact-commit publication contracts。

## 致谢

- 上游项目：[Qizhan7/mac-wechat-summary](https://github.com/Qizhan7/mac-wechat-summary)。本项目是在原项目的本地 macOS 菜单栏总结和 MCP 基础上，继续向长期本地使用、Obsidian workflow、可靠运维和 privacy-aware public sharing 方向推进；不是 GitHub fork network 内的仓库，也不作为 upstream PR 分支维护。更多来源说明见 [NOTICE.md](NOTICE.md)。
- [ylytdeng/wechat-decrypt](https://github.com/ylytdeng/wechat-decrypt) - 微信数据库解密方案参考
- [Obsidian](https://obsidian.md/) - 本地 Markdown vault 与知识图谱工作流灵感来源

## License

本项目使用 [AGPL-3.0](LICENSE) 协议。
