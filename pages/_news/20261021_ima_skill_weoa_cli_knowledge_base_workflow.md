---
title: "工具推荐 ｜ 用 IMA Skill 和 weoa-cli 维护俱乐部公众号知识库"
layout: splash
excerpt: "2026-10-21"
date: 2026-10-21
source_url: "https://mp.weixin.qq.com/s/UcLEJe44VsgC4NCN-ZePNA"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

俱乐部将「开源内核安全修炼」公众号文章集中收录到 IMA 的「华科开放原子开源俱乐部公开知识库」，存放在「俱乐部公众号推文」文件夹。维护分两步：用俱乐部开发的 `weoa-cli` 获取已发表文章索引，再由 AI 助手调用已安装的 IMA Skill 查重、导入缺失链接并验证结果。

![俱乐部 IMA 公开知识库目录](/assets/images/20261021_ima_skill_weoa_cli_knowledge_base_workflow/img-01.webp)

俱乐部 IMA 公开知识库目录

*俱乐部公开知识库按公众号推文、成员论文、SIG 等分类归档。*

## 安装 IMA Skill：让 AI 助手操作知识库

IMA Skill 由 IMA 官方提供。俱乐部安装并配置该 Skill，用于知识库维护，支持：

- 上传 PDF、Word、Excel、PPT 等文件。
- 收藏网页和微信公众号文章链接。
- 搜索知识库、浏览文件夹、获取条目的来源链接。
- 创建笔记、读取笔记、向已有笔记追加内容。

### 安装、配置与使用

从 IMA 官方页面 获取安装指引，在支持本地 Skill 的 AI 助手中安装 `ima-skill`。保留主技能、`knowledge-base` 和 `notes` 子模块及配套脚本，安装目录按所用助手的约定设置。

![IMA Skill 安装与配置页面](/assets/images/20261021_ima_skill_weoa_cli_knowledge_base_workflow/img-02.webp)

IMA Skill 安装与配置页面

*IMA Skill 官方页面提供安装入口和 API Key 配置入口。*

打开 IMA OpenAPI 页面，获取 Client ID 和 API Key。可将两项凭证分别保存到：

```
~/.config/ima/client_id
~/.config/ima/api_key
```

也可通过环境变量 `IMA_OPENAPI_CLIENTID` 和 `IMA_OPENAPI_APIKEY` 配置。不要把密钥粘贴到对话或提交到 Git 仓库。

随后直接向助手描述操作和目标位置：

```
使用 IMA Skill，把这个微信文章链接添加到
「华科开放原子开源俱乐部公开知识库」的「俱乐部公众号推文」文件夹。
先核对来源链接，已存在就跳过。
```

```
使用 IMA Skill，在俱乐部公开知识库中搜索「内核安全」，
列出匹配条目的标题和来源链接。
```

## 俱乐部开发的 weoa-cli：获取和管理公众号文章索引

`weoa-cli` 是俱乐部开发并开源的微信公众号命令行工具，支持扫码登录、查看账号信息、同步已发表文章索引，以及本地查询和导出。它使用公众号后台内部接口，需要有权限的微信账号扫码登录。

![weoa-cli 项目功能与命令说明](/assets/images/20261021_ima_skill_weoa_cli_knowledge_base_workflow/img-03.webp)

weoa-cli 项目功能与命令说明

*weoa-cli 项目 README：扫码登录、账号查询、文章同步和导出命令。*

### 安装与首次同步

需要 Go 环境。首次登录时会自动安装所需的 Playwright 浏览器。

```
git clone https://github.com/hust-open-atom-club/wechat-office-account-cli.git
cd wechat-office-account-cli
go build -o weoa-cli .

# 微信扫码登录
./weoa-cli auth login

# 确认公众号名称和微信号
./weoa-cli whoami

# 首次全量同步，后续增量同步
./weoa-cli publish sync
```

### 日常维护命令

在工具目录执行：

```
# 刷新文章索引
./weoa-cli publish sync

# 查看最近 10 篇、本地全部文章、按关键词查询
./weoa-cli publish list -n 10
./weoa-cli publish list --all
./weoa-cli publish list --search 内核

# 从微信后台实时查询
./weoa-cli publish list --remote -n 10

# 导出文章索引
./weoa-cli publish export json > articles.json
./weoa-cli publish export csv > articles.csv
./weoa-cli publish export markdown > articles.md
```

本地索引位于 `~/.config/weoa-cli/cache.db`，登录会话位于同目录的 `session.json`。本地查询和导出读取缓存，需要先同步；导出内容包含标题、链接、发布时间等信息，不是文章正文备份。

`publish` 命令组管理的是已发表文章索引，目前没有撰稿、群发或发布新文章的命令。

## 将新增推文同步到 IMA

`weoa-cli publish sync` 只更新本地缓存。向 IMA 导入链接由 IMA Skill 完成；本地维护流程 `weoa-manage-club-ima` 负责串联 weoa-cli 与已安装的 IMA Skill，并保存增量同步检查点。使用前需要分别准备 weoa-cli、IMA Skill 和这套维护流程。

日常维护时，可向已配置这些 Skill 的助手发送：

```
使用 weoa-manage-club-ima 和 IMA Skill，增量更新俱乐部公众号知识库。
核实公众号身份，刷新本地索引，从上次成功检查点筛选文章；
按来源链接查重，只导入目标文件夹中缺失的文章。
逐条验证来源链接，全部成功后再更新检查点，并汇报结果。
```

![IMA 中已收录的俱乐部公众号文章](/assets/images/20261021_ima_skill_weoa_cli_knowledge_base_workflow/img-04.webp)

IMA 中已收录的俱乐部公众号文章

*同步后的推文集中保存在「俱乐部公众号推文」文件夹，可继续检索和问答。*

维护流程有四个关键规则：

1. **按链接确认身份。** 同名推文可能是不同文章；不同短链接不能仅凭标题合并。本地索引用 `appmsgid + URL` 去重，避免漏掉同一次发布中的多篇文章。
2. **按发布时间增量筛选。** 检查点使用文章发布时间，并保留同一时间点已处理的 URL；发布时间为 `0` 的文章留待全量核对，不用当前时间代替。
3. **导入后逐条验证。** 每批最多导入 10 个链接，同时检查接口整体结果和每个链接的结果，再读取条目来源 URL 确认。标题暂时显示为 URL 通常是元数据仍在解析，不要重复导入。
4. **失败不推进检查点。** 所有候选文章确认存在后，才更新 `~/.config/weoa-manage-club-ima/state.json`，便于下次重试。

第一次使用没有检查点时，先做全量链接核对。需要补查未知发布时间或历史遗漏时，可明确要求：

```
全量核对俱乐部公众号文章与 IMA「俱乐部公众号推文」文件夹，
包括发布时间未知的文章；按来源链接补入确认缺失的条目，
分别报告缺失、重复和无法确认的项目，不删除已有内容。
```

## 常见问题

| 现象 | 处理方式 |
| --- | --- |
| 微信返回 invalid session | 重新执行 ./weoa-cli auth login，再用 whoami 核实账号 |
| IMA 返回 skill auth failed | 检查或重新生成 IMA 凭证，更新本机配置后重试 |
| 文件上传遇到重名 | 选择保留两份或取消，不把同名当成可以直接覆盖 |
| IMA 条目标题仍是网址 | 先检查来源 URL，已收录则等待解析 |
| 两端文章总数不同 | 按来源链接核对；总数不能证明完整性 |
