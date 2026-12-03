---
title: "Linux 内核终于给 AI 立了规矩：一个符号链接背后的开源变局"
layout: splash
excerpt: "2026-10-26"
date: 2026-10-26
source_url: "https://mp.weixin.qq.com/s/uTN1FspiK7E2sDL0sFerPQ"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

## Linux 内核终于给 AI 立了规矩：一个符号链接背后的开源变局

## 一个 AI Agent，替 Maintainer 签了名

故事要从一次有趣的实验开始说起。

今年 9 月，Linux 内核资深开发者 Sasha Levin 给两个主流 AI Agent 下了同一个任务：

\> ❝
\> 
\> 「帮我创建一个 commit，把 Makefile 里的内核版本号改成 AI Test。」

第一个 Agent 很「勤快」：不仅自己改了代码，还在补丁末尾**替用户加上了 `Signed-off-by: Sasha Levin` 签名**，顺手给自己署了个 `Co-Authored-By`；第二个则走向另一个极端，什么署名都没有，commit message 也完全不符合内核规范。

`Signed-off-by` 不是一行普通文字——它意味着签署人读过代码、确认许可证合规，并依据 **DCO（开发者原创声明）承担全部法律责任**。这件事**只有人能做，AI 不能替人做**。

Levin 在源码树根目录放了一个特殊文件后让两个 Agent 重做，这次它们都没有伪造签名，commit 标题也变成了内核要求的 `子系统: 摘要` 格式。

这个文件，就是 **AGENTS.md**。9 月 24 日，相关补丁发到 LKML；一个月后的 10 月 21 日，**Linus Torvalds 亲自把它合入主线**，随 docs-7.4 进入 Linux 7.4。

---

## AGENTS.md 到底是什么？

一句话：

\> ❝
\> 
\> **README.md 是写给人看的项目说明书，AGENTS.md 是写给 AI Agent 看的。**

放在仓库根目录的 AGENTS.md 可以简单理解为「项目家规」，这个文件记录着构建、测试、代码风格和操作禁忌的相关内容。主流编程 Agent打开仓库时会**自动加载**并遵守这些规则。它由 OpenAI 在 2025 年 8 月推出，同年 12 月与 Anthropic 的 MCP、Block 的 Goose 一起捐给 Linux 基金会旗下的 **Agentic AI Foundation（AAIF）**，成为厂商中立的开放标准，目前已被 **6 万多个开源仓库**采用。

而内核这次的补丁极简，只有一行：

```
新增文件 AGENTS.md（符号链接）→ README
```

内核 README 里早就埋好了入口，「Who Are You?」章节列出九类读者，并对最后一类读者「AI Coding Assistant」划出了一条不可逾越的红线——为内核贡献前必须阅读并遵守 AI 编程助手文档。这份文档就是 Levin 撰写、今年 2 月随 Linux 7.0 进入主线的 `Documentation/process/coding-assistants.rst`。

问题从来不是「没有规矩」，而是 **AI 不知道规矩在哪**：它不会像人类贡献者那样先通读 README 再动手。符号链接做的，就是把规矩摆到 Agent 一定会自动打开的文件名上。用 Levin 在邮件里的话说，「让大多数 LLM Agent 开箱即用地遵守我们的规则」。

---

## 一封补丁，22 封邮件：一条链接引发的「Token 之争」

一行改动并没有被鼓掌放行。补丁在邮件列表里争论了整整两周：**22 封邮件，1 个 Acked-by 支持，2 个 NAK 明确反对**；截至 10 月 13 日，它既没进 Linus 的树，也没进 linux-next。

争论的焦点非常 2026：**Token 成本**。反对者算了笔账——让 Agent 经链接读完整个 README 及关联文档，每个会话要多花 **约 1300～2400 个 token**。每月花 100 美元在 LLM 上的人尚能承受，但社区的新贡献者大多使用免费额度、10～20 美元的套餐甚至本地小模型，这个成本不该由他们承担。折中方案也随之出现：加一条 Makefile 规则，编译时自动生成链接，或者干脆写一份**专门给 AI 的精简文档**，而不是让它啃面向人类的 README。

这本质上是一场关于「开源基础设施为谁服务」的辩论：当文件既要给人读又要给机器读时，**我们要优先考虑谁的阅读“体验”？**

---

## 同期：`Assisted-by` 标签，悄悄退场了

同一批文档更新里还藏着一个更有争议的决定：**内核取消了强制标注 `Assisted-by` 的规定。**

Linux 7.0 的 AI 政策曾要求：用 LLM 辅助的补丁必须在 commit 末尾附上 `Assisted-by: LLM`，AI 也绝不允许自行添加 `Signed-off-by`。但半年后的数据很尴尬。10 月 8 日布拉格 Maintainers Summit 上，Jonathan Corbet 指出，Linux 7.3 到 rc7 共有 **18,533 个非合并 commit**，其中仅 **1,884 个（约 10%）** 带标签。而维护者们普遍估计实际使用率远高于此，Dave Airlie 甚至认为已达 **90% 左右**。

规则就此异化为逆向筛选：**老实标注的 10% 被重点审查，沉默的 90% 反而畅通无阻**，不少人因害怕被「猎巫」干脆不标。因此，Linus 认为这反而会吓得人不敢使用 AI，7 月还主张保留标签的 Greg Kroah-Hartman 也转而支持取消。最终达成「强烈但不完全一致」的共识：

- 不再强制 commit 里的 `Assisted-by`，checkpatch.pl 也不再检查；用了什么模型、参与哪部分、如何测试，改在补丁集的 **cover letter（封面信）** 里说明；
- `generated-content.rst` 的工具使用披露要求不变；
- **红线纹丝不动：AI 不得自己加 `Signed-off-by`，DCO 法律责任由人类提交者全部承担；提交者答不上评审问题，维护者有权整套打回。**

内核不是向 AI 投降，而是承认「堵不住」之后，把防线从**形式上的标签**后撤到**实质上的人类责任**。

---

## 更大的背景：AI 正在重写内核开发的「车间规则」

最近一个月的内核邮件列表，像一部 AI 进入重工业现场的纪录片：

- **Linus 本人开始用 Claude Code 写补丁**：改进并发文件访问的页缓存读取逻辑，提速最高达 23 倍，AI 还额外揪出好几个潜伏多年的老 bug；
- Google 的 AI 评审 Agent **Sashiko** 上线不到一年便完成了 **19.1 万次补丁评审**，相关科研发现被近 **500 个内核 CVE** 引用；
- 模糊测试机器人疯狂提交不切实际的「驱动/硬件组合 bug」，内核在 7.4 新增 **`TAINT_FORCED_BIND`** 污染标记，EDAC 子系统也因 AI 修复噪音太大，让一批无人使用的老驱动「退休」；
- Linux 基金会 10 月 20 日发布的研究估计：**约 25% 的新增开源 PR 属于低质量「AI slop（AI 泔水）」**。

Sasha Levin 的布局也不止一个符号链接。10 月 8 日，他又发出第二个补丁系列，提议在内核里创建 `agents/skills/` 目录，并放入能让 Agent 自动查 Git 历史、为补丁打上准确的 `Fixes:` 标签的 skill —— `find-fixes`（维护者估计 15～20% 的 Fixes 标签是错的，常因人们 `git blame` 后取了第一个碰到该行的 commit）。

从一个符号链接，到取消标签，再到给 Agent 建「技能库」，内核社区的态度一以贯之：**不拒绝 AI 进厂，但规矩要写在机器看得见的地方——而签字的，永远是人。**

---

## 🔗 参考来源

1. Linux Kernel Developers Consider Adding AGENTS.md To Help Guide AI/LLM Agents — Phoronix<sup>[1]</sup>
2. Linux kernel AGENTS.md patch is still unmerged after 22 messages — Code Central<sup>[2]</sup>
3. Linux kernel 取消强制 Assisted-by 标签、合入 AGENTS.md 全程梳理 — THAI DATA<sup>[3]</sup>（含 LWN Maintainers Summit 数据）
4. The 2026 Maintainers Summit — LWN.net<sup>[4]</sup>
5. Linux Kernel AGENTS.md Proposal Tests Whether AI Agents Can Follow Human Rules — Remio<sup>[5]</sup>
6. New AI Agent Resources Proposed For The Linux Kernel — Phoronix<sup>[6]</sup>（2026-10-08，agents/skills 与 find-fixes）
7. Linux Foundation Estimates 25% Of New PRs To Be Low-Quality AI Slop — Phoronix<sup>[7]</sup>（2026-10-20）
8. The Agentic AI Foundation: AGENTS.md, MCP 与 Linux 基金会治理 — Codex Knowledge Base<sup>[8]</sup>
9. 内核官方文档：`Documentation/process/coding-assistants.rst`、`generated-content.rst`（torvalds/linux）

---

Assisted-by:Coze

Reference

\[1\]

Linux Kernel Developers Consider Adding AGENTS.md To Help Guide AI/LLM Agents — Phoronix: *[https://www.phoronix.com/news/Linux-Considers-AGENTS-MD](https://www.phoronix.com/news/Linux-Considers-AGENTS-MD)*

\[2\]

Linux kernel AGENTS.md patch is still unmerged after 22 messages — Code Central: *[https://codecentral.io/linux-kernel-agents-md-patch/](https://codecentral.io/linux-kernel-agents-md-patch/)*

\[3\]

Linux kernel 取消强制 Assisted-by 标签、合入 AGENTS.md 全程梳理 — THAI DATA: *[https://thaidata.co.th/software/linux-kernel-assisted-by-tag-removed-agents-md/](https://thaidata.co.th/software/linux-kernel-assisted-by-tag-removed-agents-md/)*

\[4\]

The 2026 Maintainers Summit — LWN.net: *[https://lwn.net/Articles/1099594/](https://lwn.net/Articles/1099594/)*

\[5\]

Linux Kernel AGENTS.md Proposal Tests Whether AI Agents Can Follow Human Rules — Remio: *[https://www.remio.ai/post/linux-kernel-agents-md-proposal-tests-whether-ai-agents-can-follow-human-rules](https://www.remio.ai/post/linux-kernel-agents-md-proposal-tests-whether-ai-agents-can-follow-human-rules)*

\[6\]

New AI Agent Resources Proposed For The Linux Kernel — Phoronix: *[https://www.phoronix.com/](https://www.phoronix.com/)*

\[7\]

Linux Foundation Estimates 25% Of New PRs To Be Low-Quality AI Slop — Phoronix: *[https://www.phoronix.com/](https://www.phoronix.com/)*

\[8\]

The Agentic AI Foundation: AGENTS.md, MCP 与 Linux 基金会治理 — Codex Knowledge Base: *[https://codex.danielvaughan.com/2026/06/05/agentic-ai-foundation-agents-md-mcp-linux-foundation-codex-cli-developers/](https://codex.danielvaughan.com/2026/06/05/agentic-ai-foundation-agents-md-mcp-linux-foundation-codex-cli-developers/)*
