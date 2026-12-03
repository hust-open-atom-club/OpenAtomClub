---
title: "开源实习 ｜ 用 TrustedAgentHub 审核和分发 Agent 能力包"
layout: splash
excerpt: "2026-10-27"
date: 2026-10-27
source_url: "https://mp.weixin.qq.com/s/03BMkp_2m_-KTOolBMkcxg"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

TrustedAgentHub 是华中科技大学开放原子开源俱乐部的开源实习项目，面向 Agent Skills、MCP Server 等能力包，提供提交、扫描、审核、发布和安装管理。使用分为两部分：在 Web 平台查看来源、风险证据和审核结果，再通过 CLI 完成安装与本地内容校验。

项目由董子阳、曾麒兆在慕冬亮老师指导下完成，课题名称为“可信 Agent Skills 与 MCP Hub 平台设计与实现”。

![TrustedAgentHub 平台首页](/assets/images/20261027_intern_trustedagenthub_agent_package_distribution/img-01.webp)

TrustedAgentHub 平台首页

*TrustedAgentHub 首页展示已发布能力包，并提供低风险推荐、热门安装和最近更新列表。*

## Web 平台：查看能力包的来源与风险

一个 Skill 或 MCP Server 可能读取文件、访问网络、执行命令，也可能通过自然语言指令影响 Agent 的行为。安装前，使用者需要了解这些能力的用途、权限范围，以及当前版本经过了哪些检查。

打开 TrustedAgentHub 平台，可以搜索能力包，并在详情页查看：

- 来源仓库、源码 Commit、包版本和安装说明。
- 作者声明的权限，以及分析中观察到的实际能力。
- 安全等级、风险发现和对应的源码证据。
- 证据质量、扫描覆盖情况及审核记录。

平台统一描述 Skill、MCP Server、Plugin、Subagent、Command 和 Prompt 六类对象。不同类型使用共同的来源、版本和权限信息，安装时仍需检查目标客户端是否兼容。

![humanizer-zh 能力包详情页](/assets/images/20261027_intern_trustedagenthub_agent_package_distribution/img-02.webp)

humanizer-zh 能力包详情页

*以 humanizer-zh 为例，详情页展示版本、许可证、兼容客户端、能力说明和公开扫描结论，并提供安装入口。*

## 提交与审核：固定版本后再检查

具有提交权限的用户可以在 Web 平台登记 GitHub 能力包。系统固定源码 Commit 和包所在目录，保存受限源码快照，再开展扫描。后续报告与审核记录对应这份具体内容，避免远程仓库更新后混淆审核对象。

自动扫描包含 20 个规则家族、21 个检测器，结合文本规则、代码结构分析、Shell 分析和依赖检查，识别提示注入、危险命令、凭据访问等风险。报告保留文件位置和相关证据，供审核员复查。

审核员查看报告并提交结论，管理员检查发布条件后执行发布。当前完整的提交与采集流程以 GitHub 为主；npm、PyPI、Docker 等来源的统一描述和安装方式，不能等同于已经具备相同的提交审核入口。

![TrustedAgentHub 技术选型与整体架构](/assets/images/20261027_intern_trustedagenthub_agent_package_distribution/img-03.webp)

TrustedAgentHub 技术选型与整体架构

*平台架构展示源码获取、风险扫描、LLM 复核、评分及报告产物之间的关系；人工审核与发布流程见上文。*

## CLI：搜索、安装与本地校验

CLI 使用平台提供的版本、权限和安全评估结果，在下载和写入前检查安装条件，并提供更新、校验和卸载命令。

### 安装与连接平台

需要 Node.js 18 或更高版本及 npm。以下示例固定使用已发布的 `0.1.4` 版本：

```
# 安装 CLI
npm install -g trusted-agent-hub@0.1.4

# 按关键词搜索能力包
tah search skill

# 安装到指定客户端
tah install PACKAGE_NAME --client cursor

# 核对已安装内容
tah verify PACKAGE_NAME --client cursor

# 更新或卸载
tah update PACKAGE_NAME --client cursor
tah uninstall PACKAGE_NAME --client cursor
```

npm 包名是 `trusted-agent-hub`，安装后的命令名是 `tah`。也可以通过 `npx trusted-agent-hub@0.1.4 --help` 查看命令说明。

Skill 与 MCP Server 支持 Claude Code、Cursor 和 Codex；Plugin 使用 Claude Code 插件目标；Subagent、Command 和 Prompt 当前面向 Claude Code。使用其他客户端时，应先确认包类型与客户端的兼容关系，再调整 `--client` 参数。

![CLI 将 humanizer-zh 安装到 Cursor](/assets/images/20261027_intern_trustedagenthub_agent_package_distribution/img-04.webp)

CLI 将 humanizer-zh 安装到 Cursor

*图中演示将 A 级能力包 humanizer-zh 安装到 Cursor，终端显示安装成功、SHA-256 摘要及本地安装记录位置。*

### 安装等级如何处理

| 安全等级 | CLI 安装处理 |
| --- | --- |
| A / B | 通常允许安装；B 级提示风险与权限，具体风险项要求显式确认时仍需确认 |
| C | 需要显式确认，支持 --yes，也接受 --force |
| D | 需要同时提供 --force 与 --accept-high-risk |
| E 或无法确定等级 | 阻断安装，确认参数不能绕过 |

确认参数用于表达用户已了解风险，不会消除报告中的问题。目录复制型安装还会进行摘要校验和解压路径检查，通过暂存目录、备份恢复处理写入失败；npm、pip、Docker 等方式按各自的安装流程执行。

`verify` 用于核对本地内容与安装记录是否一致。校验通过说明内容符合对应的校验记录，不能单独证明代码安全，也不提供运行时行为拦截。

## 项目实践与交付

项目的主要成果如下：

| 项目 | 记录 |
| --- | --- |
| 代码协作 | 主分支可达提交 362 次，含合并提交；112 个 PR 中 108 个合并、4 个关闭未合并；52 个 Issue 全部关闭 |
| 示例能力包 | 仓库内有 29 份示例 manifest，覆盖六类对象，其中 14 份来自真实开源项目 |
| 固定离线基准 | 59 个案例通过所设质量门禁；规则执行 1,239 次，异常 0 |
| 评分测试 | 独立评分测试 86 项通过 |

![TrustedAgentHub 仓库 Pull Request 列表](/assets/images/20261027_intern_trustedagenthub_agent_package_distribution/img-05.webp)

TrustedAgentHub 仓库 Pull Request 列表

*仓库列表显示 112 个已关闭的 PR，并列出部分合并记录；其中 108 个已合并，4 个关闭未合并。*

项目源码与使用说明见 TrustedAgentHub 仓库，平台入口为 tah.openatom.club。欢迎通过仓库 Issue 反馈使用问题，或提交 Pull Request 改进代码与文档。

## 收获与感悟

在整个实习周期中，俱乐部给我的不只是一个题目。是一个真实的仓库和真实的上游节奏，不是教学 demo；这次实习也让我更重视失败场景和协作记录：BUG复现与恢复、检查缺口如何表达、修改原因怎样让其他人理解，都需要在实现和文档中说明。同时也需要感谢**慕冬亮老师**的指导，以及俱乐部成员在测试中提供的反馈。俱乐部面向全国高校开放实习，也让很多热爱开源的非华科的同学也有机会参与项目开发和开源协作。

我也真切的感受到，俱乐部持续搭建开源实践与交流的平台，让更多同学有机会接触开源、学习协作并参与项目，为开源社区培养和汇聚新的参与者。这样的投入为开源生态建设带来了切实而长远的支持。欢迎对开源感兴趣的同学加入华中科技大学开放原子开源俱乐部，和我们一起参与项目、交流成长，为开源社区贡献一份力量。
