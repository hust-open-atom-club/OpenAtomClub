# DSH 插件索引数据

本目录放俱乐部维护的 DeepSeek Harness（DSH）插件索引：

| 文件 | 作用 |
|---|---|
| `plugins.jsonl` | 唯一数据源：第一行是索引头，之后每行一个插件。 |
| `index.json` | 由 `plugins.jsonl` 生成的 DSH 索引（format 1），供「发现」页添加索引源。 |
| `README.md` | 本说明。 |

站点页面：<https://hust.openatom.club/plugins/dsh/>（源码 `pages/_pages/dsh-plugins.md`）。

索引源地址（可直接粘进 DSH 插件页的「发现 → 添加索引源」）：

```text
https://hust.openatom.club/assets/dsh-plugins/index.json
```

## 新增或更新插件

1. 在 `plugins.jsonl` 里加一行（或改已有行）。空行和以 `#` 开头的行会被忽略，可以拿来写注释。
2. 运行 `node scripts/build-dsh-index.mjs` 重新生成 `index.json`。
3. 两个文件一起提交，走 PR。CI 会跑 `node scripts/build-dsh-index.mjs --check`，JSONL 与 JSON 不一致会失败。

## plugins.jsonl 字段

第一行是索引头，统一声明分类、标签和排序键，后面的插件只能引用这里声明过的 id：

```json
{"index":{"format":1,"title":{"zh":"...","en":"..."},"description":{"zh":"...","en":"..."},"metadata":{"categories":{"club":{"title":{"zh":"俱乐部自研","en":"Club built"}}},"labels":{"ui":{"title":{"zh":"界面增强","en":"UI"}}},"sortKeys":{"github_stars":{"title":{"zh":"GitHub Stars","en":"GitHub stars"},"order":"desc"}}}}}
```

之后每行一个插件，字段与 DSH 索引格式一致：

| 字段 | 必填 | 说明 |
|---|---|---|
| `name` | 是 | npm 包名，索引内唯一。 |
| `title`、`description` | 否 | 字符串或 `{"zh":"…","en":"…"}`；`en` 必须有。 |
| `author`、`homepage` | 否 | `homepage` 必须是 http(s) 绝对地址。 |
| `repository` | 否 | `{"url":"https://…","directory":"可选子目录"}`，仅用于展示。 |
| `icon` | 否 | `data:` 内联图标、绝对 URL，或相对本目录的路径（如 `icons/foo.svg`）。 |
| `metadata.category` | 否 | 索引头 `metadata.categories` 里声明的 id。 |
| `metadata.labels` | 否 | 索引头 `metadata.labels` 里声明的 id 数组。 |
| `metadata.keywords` | 否 | 字符串数组，参与搜索匹配。 |
| `metadata.sortKeys` | 否 | 索引头声明的排序键到有限数值（或 `null`）的映射。 |
| `versions` | 是 | 至少一个版本，顺序不要求，生成时会按 SemVer 降序排列。 |

每个版本：

| 字段 | 必填 | 说明 |
|---|---|---|
| `version` | 是 | 精确 SemVer，同一插件内唯一。 |
| `publishTimestamp` | 是 | 发布时间，Unix 秒。 |
| `source` | 是 | `{"type":"npm","registry":"可选"}` 或 `{"type":"git","url":"https://…","commit":"40 位小写 SHA","path":"可选子目录"}`。 |
| `engines.dsh` | 否 | 该版本支持的 DSH 版本范围，应与包自身的 `engines.dsh` 一致。 |

示例（npm 插件）：

```json
{"name":"@hust-open-atom-club/dsh-plugin-atomgit-cli","title":{"zh":"AtomGit CLI","en":"AtomGit CLI"},"description":{"zh":"在 DSH 里操作 AtomGit。","en":"Drive AtomGit from DSH."},"author":"HUST OpenAtom Club","homepage":"https://github.com/hust-open-atom-club/dsh-plugin-atomgit-cli#readme","repository":{"url":"https://github.com/hust-open-atom-club/dsh-plugin-atomgit-cli"},"metadata":{"category":"club","labels":["cli"],"keywords":["atomgit"]},"versions":[{"version":"0.1.2","publishTimestamp":1796043794,"source":{"type":"npm"}}]}
```

## 自动刷新（每天）

[`.github/workflows/dsh-plugin-index-refresh.yml`](../../.github/workflows/dsh-plugin-index-refresh.yml) 每天 01:17 UTC（北京时间 09:17）自动运行（避开整点，减少 GitHub 定时任务排队延迟），也可以在 Actions 页面手动触发：

1. `node scripts/refresh-dsh-plugins.mjs` 比对 `dist-tags.latest`：只处理「恰好一个版本、来源是 npm」的插件，有新版就更新版本号、发布时间和 `engines.dsh`；条目自带 `source.registry` 时向该 registry 请求（需要认证的跳过），Git 来源或多版本的插件也跳过，仍按下面的步骤人工维护。
2. `node scripts/build-dsh-index.mjs` 重新生成 `index.json`。
3. 有改动就推分支并开 PR（标题 `chore: 刷新 DSH 插件索引版本`），PR 正文里列出本次更新了哪些插件。已经有一个未合并的刷新 PR 时不会再开新的。

本地只想看会改什么，可以跑 `node scripts/refresh-dsh-plugins.mjs --dry-run`。脚本在任何一个包读取失败时不会写文件，直接以非 0 退出，避免出现半更新的清单。

## 图标

图标放在 `icons/` 下，条目里用相对路径引用（如 `"icon": "icons/atomgit-cli.svg"`），DSH 会相对索引 URL 解析成绝对地址；插件页面也按 JSONL 里的路径显示。

| 插件 | 图标来源 | 许可 |
|---|---|---|
| dsh-plugin-atomgit-cli | 包内 `icon.svg`（0.1.2） | MulanPSL-2.0 |
| dsh-plugin-pwnhustcollege | 包内 `icon.svg`（0.2.0） | GPL-3.0-only |
| dsh-plugin-ima-skills | 包内 `icon.svg`（0.2.1） | MIT |
| dsh-plugin-pinned-sessions | 包内 `icon.svg`（0.1.1 起随包发布，与仓库 commit 33f8046 一致） | MulanPSL-2.0 |
| dsh-context | 包内 `icon.svg`（0.95.0） | Apache-2.0 |
| dsh-delete-session | 上游仓库没有图标，暂用字母占位 | — |
| dsh-live-token-stats | 上游仓库没有图标，暂用字母占位 | — |
| dsh-wsl-workspace | 上游仓库没有图标，暂用字母占位 | — |
| dsh-tui | 包内 `assets/plugin-icon.svg`（0.21.3） | MIT |
| dshmarket | 包内 `assets/logo.svg`（1.88.8） | MIT |
| dsh-better-sidebar | 包内 `icon.svg`（0.35.1） | MIT |

图标素材的版权归各自作者，这里随索引一起托管在 `hust.openatom.club`，避免依赖 jsDelivr / raw.githubusercontent 的连通性。上游更新图标时替换同名文件即可；内联 `data:` 图标和绝对 https 地址也支持。

## 怎么取版本信息

```sh
# 发布时间（Unix 秒）、版本列表
npm view <包名> time --json
npm view <包名> versions --json

# 包是否声明了 dsh.bundle、engines.dsh
npm view <包名>@<版本> dsh engines --json
```

只有声明了 `dsh.bundle` 的包才能作为 DSH 组合包安装。从 Git 安装时，`commit` 必须是完整 40 位 SHA，DSH 会按该提交固定版本。

## 注意

- 索引里的 `name`、版本和来源都是索引的声明，DSH 不校验它们与实际安装的包是否一致；收录前请自己核对。
- 站点只做静态托管，页面渲染不出来时可以直接看 `plugins.jsonl`。
