---
title: "工具推荐 ｜ 俱乐部的 DSH 插件索引源，把插件清单加进「发现」页"
layout: splash
excerpt: "2026-12-02"
date: 2026-12-02
source_url: "https://mp.weixin.qq.com/s/As_n6If43wWxROFF8z1IwA"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---
最近，俱乐部在站点上加了一份 DSH 插件索引源：把俱乐部开发的插件和同学日常用得上的社区插件收在一处，统一生成符合 DSH 索引格式的 `index.json`。把它加进 DSH 的「发现」页，之后就能直接浏览这些插件并安装，不用再挨个翻 README 找包名。

DSH（DeepSeek Harness）是一个智能体客户端，插件可以给它加上命令、技能和界面增强。「自定义插件索引」允许你填写一个索引源地址，DSH 会按这份清单在「发现」里展示可安装的插件和版本。

索引源地址只有一行：

```
https://hust.openatom.club/assets/dsh-plugins/index.json
```

## 为什么自己维护一份

DSH 的插件生态还很新，插件分散在 npm 和各种仓库里。想介绍「俱乐部有哪些插件」，或者回答同学「这个包叫什么、最新版是哪个」，挨个翻项目 README 效率不高。

把清单收在一处之后，这些信息只需要维护一遍：站点页面、索引源、安装命令都读同一份数据。索引和站点在同一个仓库里，改一行数据、跑一次构建脚本、提一个 PR 就能上线，不依赖任何人的发版节奏。

## 三步加进 DSH

1. 打开 **插件** 页面，在 **实验性插件** 下开启 **自定义插件索引**。
2. 切到 **发现** 标签。第一次添加时，页面上会有一张索引源卡片；之前加过索引源的话，点开索引源下拉，选 **管理索引源…**。
3. 把上面的地址粘进输入框，点 **添加**。

![在插件页开启自定义插件索引](/assets/images/20261202_club_dsh_plugin_index_source/img-01.webp)

在插件页开启自定义插件索引

*第一步：插件页的「实验性插件」里，打开「自定义插件索引」。*

![在发现页添加索引源](/assets/images/20261202_club_dsh_plugin_index_source/img-02.webp)

在发现页添加索引源

*第二步：索引源弹窗。地址加一次就够了，之后从「发现」里装插件。*

添加完成后，「发现」里会出现这份清单，可以按分类筛选，也可以按插件名称、描述和关键词搜索。

不想开页面的同学也可以走命令行，直接用包名和版本安装：

```
dsh plugin add @hust-open-atom-club/dsh-plugin-ima-skills@0.2.1
```

## 索引里现在有什么

目前共 6 个插件，分「俱乐部自研」和「社区常用」两类。

俱乐部自研的三个：

- **AtomGit CLI**：在 DSH 里通过 `ag-cli` 操作 AtomGit 的仓库、Issue、PR、Release 与 Actions，带写操作审批闸门。
- **pwn.hust.college 挑战**：通过平台 API 启动已授权挑战、经 SSH 分析题目并提交 flag。
- **IMA 笔记与知识库**：注册 IMA 官方技能，提供带凭据解析的 `ima` 工具，插件页里还有保存和检查凭据的卡片。

社区常用的三个：

- **上下文面板**：看清上下文由什么组成、如何演变。
- **删除会话**：在侧边栏菜单里把会话移入回收站。
- **输入历史**：用上下方向键翻看最近发过的消息。

条目上还标了分类和标签，比如「界面增强」「命令行」「技能」「安全」「上下文」「会话」，方便按用途找。

![发现页里的插件清单](/assets/images/20261202_club_dsh_plugin_index_source/img-03.webp)

发现页里的插件清单

*加好之后，「发现」里就是这份清单，按分类筛一筛就能找到要装的插件。*

## 索引是怎么维护的

唯一数据源是仓库里的 `assets/dsh-plugins/plugins.jsonl`：第一行是索引头，声明标题、分类、标签和排序键；之后每行一个插件，空行和以 `#` 开头的行会被忽略。每个版本要写准版本号、发布时间和安装来源，来源可以是 npm，也可以是某个 Git 提交。

生成 `index.json` 用构建脚本：

```
node scripts/build-dsh-index.mjs
```

两个文件一起提交，CI 会跑 `--check`，JSONL 与 JSON 不一致就失败，避免手改出来的索引和清单对不上。

npm 上的新版本由每天 01:00 UTC（北京时间 09:00）的 workflow 自动检查：比对 `dist-tags.latest`，有新版就更新版本号、发布时间和 `engines.dsh`，然后开一个 PR。已经有一个没合并的刷新 PR 时不会再开新的。Git 来源和多版本的插件不在自动刷新范围内，仍按上面的步骤手动维护。只想看看会改什么，可以加 `--dry-run` 先跑一遍。

![站点上的插件索引页](/assets/images/20261202_club_dsh_plugin_index_source/img-04.webp)

站点上的插件索引页

*站点上的同一份清单，不开 DSH 也能先看；地址在那里可以直接复制。*

## 一点提醒

索引只是一份清单。DSH 会校验格式，但不会核实里面的声明；安装前请看清弹窗里显示的来源和版本。被收录也不代表背书，插件具体做了什么、安全边界在哪，以包本身的代码和文档为准。

## 想把自己的插件加进来

在 `plugins.jsonl` 里加一行就可以：`name` 用 npm 包名，`versions` 至少写一个，把版本号、发布时间和来源写准，再补上标题、描述和分类标签。跑一次构建脚本，两个文件一起提 PR。

如果发现某个社区插件确实好用，也欢迎同样提 PR 加进来，顺手写一句它解决了什么问题，比只放一个链接有用得多。

字段说明和维护流程在仓库的 `assets/dsh-plugins/README.md` 里，遇到问题可以直接在 PR 里问。

**索引页面：** [https://hust.openatom.club/plugins/dsh/](https://hust.openatom.club/plugins/dsh/)

**索引源地址：** [https://hust.openatom.club/assets/dsh-plugins/index.json](https://hust.openatom.club/assets/dsh-plugins/index.json)
