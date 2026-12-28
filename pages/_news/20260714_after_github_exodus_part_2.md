---
title: "从 GitHub 出走之后：开源项目何去何从？（下篇）"
layout: splash
excerpt: "2026-07-14"
date: 2026-07-14
source_url: "https://mp.weixin.qq.com/s/ULUFI_W3hmOhgUoUkro7BA"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

> 上篇回顾：我们讨论了 GitHub 如何从代码托管平台演变为全球开源基础设施，微软收购后引发的治理平衡问题，AI 时代代码资产主权的新挑战，以及开源项目降低 GitHub 依赖的四种模式（彻底迁移、主仓迁移+双轨运营、多平台同步、自建基础设施）。本篇将回到地面，用 39 个真实项目的迁移记录，呈现开源社区如何用行动回应这些挑战。

---

## 出走全景：2017–2026 的 39 个迁移案例

## 2017 年：去中心化理念的萌芽

## 1\. postmarketOS

时间：2017年

策略：类型2（主仓迁移+双轨运营）

迁至：GitLab.com

项目早期为获得更好的 CI/CD 集成、避免平台锁定，将主仓库从 GitHub 迁至 GitLab。

---

## 2018 年：大型基金会率先行动

## 2\. GNOME 基金会及下属项目

时间：2018年完成

策略：类型2

迁至：自建 GitLab（gitlab.gnome.org）

认为自托管 GitLab 更符合社区控制、自由软件价值观，可深度整合 CI 与项目管理。GIMP、GTK、GLib 等项目随基金会一起迁出。

## 3\. PeerTube / Mobilizon（Framasoft 系列）

时间：2018–2019年

策略：类型4（自建基础设施）

迁至：自建 GitLab 实例 Framagit

法国非营利组织 Framasoft 发起\"去 GitHub 化\"运动，公开抗议微软对开源基础设施的垄断，要求完全掌握开发工具链。

## 4\. Mastodon

时间：2018年起主仓库移出

策略：类型2

迁至：自建 GitLab（git.joinmastodon.org）

联邦宇宙旗舰项目，出于去中心化理念和平台独立性，将主开发仓库迁至自建平台，GitHub 仅保留镜像。

---

## 2019 年：联邦宇宙与独立之声

## 5\. MusicBrainz

时间：2019年3月

策略：类型2

迁至：自建 GitLab（git.musicbrainz.org）

希望完全掌控代码协作数据，不再依赖第三方商业平台。

## 6\. Veloren

时间：2019年7月

策略：类型2

迁至：GitLab.com

开放世界体素游戏为利用 GitLab 更强大的 CI/CD 流水线，将开发主场地迁出 GitHub。

## 7\. Sway / wlroots / aerc（Drew DeVault 系项目）

时间：2019–2020年

策略：类型1（彻底迁移）

迁至：SourceHut（sr.ht）

作者 Drew DeVault 公开反对 GitHub 中心化，将 Sway、wlroots、aerc、scdoc 等全部项目迁至自己打造的 SourceHut，GitHub 仓库转为只读镜像。

## 8\. Pleroma

时间：2019–2020年

策略：类型2

迁至：自建 GitLab（git.pleroma.social）

批评 GitHub 与美国移民及海关执法局（ICE）的商业合同，以及中心化商业道德问题，决定彻底掌控社交网络后端的开发环境。

---

## 2020 年：自主化趋势加速

## 9\. Funkwhale

时间：2020–2021年

策略：类型2

迁至：自建 GitLab（dev.funkwhale.audio）

开源音乐流媒体项目，坚持去中心化理念，不愿受单一商业平台制约，将开发完全自主化。

## 10\. Fedilab

时间：2020年

策略：类型2

迁至：GitLab.com

联邦宇宙 Android 客户端，为获得更好的功能集成，将主仓库迁离 GitHub。

---

## 2021 年：Copilot 争议的前奏

## 11\. Briar

时间：2021年5月

策略：类型2

迁至：自建 GitLab（code.briarproject.org）

去中心化通讯项目，为减少对 GitHub 的中心化依赖，确保韧性和自主性。

## 12\. SearXNG

时间：2021年中

策略：类型4

迁至：自建 Forgejo / Gitea 实例

从 Searx 分叉出的元搜索引擎，因不满微软对 GitHub 的控制，分叉之初就将主库建在自托管实例，仅镜像到 GitHub。

## 13\. OpenBoard

时间：2021年

策略：类型2

迁至：GitLab.com

交互式白板软件因社区维护者变更，整体开发流程迁移至 GitLab。

## 14\. Tenacity

时间：2021–2022年

策略：类型1

迁至：Codeberg

Audacity 被 Muse Group 收购后引入遥测和 CLA 引发社区强烈反对，Tenacity 作为隐私导向的分叉项目直接托管于 Codeberg，GitHub 仅作镜像。

---

## 2022 年：\"Give Up GitHub\" 运动爆发

## 15\. Software Freedom Conservancy（SFC）

时间：2022年

策略：类型1

迁至：Codeberg

开源法律维权组织发起\"Give Up GitHub\"运动，公开谴责 GitHub 用开源代码训练 Copilot 却不遵守许可证规定，带头将全部项目迁出。

## 16\. 0 A.D.

时间：2022年12月

策略：类型4

迁至：自建 Gitea 实例（gitea.wildfiregames.com）

开源历史策略游戏，反对 GitHub 强制 2FA 及审查政策，基于道德和自主考虑离开。

## 17\. GitJournal

时间：2022年

策略：类型4

迁至：自建 Gitea

Git 日记应用，因抗议 GitHub 配合美国制裁封锁伊朗开发者账户，将仓库迁至自建平台。

## 18\. SchildiChat

时间：2022年8月

策略：类型2

迁至：自建 GitLab

Matrix 客户端，明确宣布因 GitHub Copilot 无视授权进行训练的行为，决意离开。

## 19\. Open Food Network

时间：2022年

策略：类型2

迁至：自建 GitLab

可持续食物开源平台，对微软和 GitHub 的商业行为不信任，将主仓库迁至自托管环境。

## 20\. KDE

时间：2022年起逐步推进

策略：类型2

迁至：自建 GitLab（KDE Invent）

KDE 虽长期自建 GitLab，但此前 GitHub 承担镜像和部分 PR/Issue 交互。2022年关闭镜像的交互功能，引导全部贡献回归自有基础设施，减少对商业平台依赖。

## 21\. Leiningen

时间：2022–2024年（逐步迁移）

策略：类型1

迁至：Codeberg

Clojure 生态核心构建工具，明确抗议 GitHub Copilot 未经授权使用项目代码训练 AI，迁移声明中直言\"GitHub 是滥用垄断地位的公司掠夺性分支\"。

## 22\. Strudel

时间：2022年

策略：类型1

迁至：Codeberg

JavaScript 版 TidalCycles 音乐 live coding 平台，作为开源音乐工具，选择 Codeberg 以支持社区驱动的非商业平台。

---

## 2023 年：封禁与驱逐

## 23\. YunoHost

时间：2023年1月

策略：类型4

迁至：自建 Forgejo 实例

官方博客宣布\"告别 GitHub\"，反对封闭生态及 Copilot 对开发者权益的侵害，迁移至自由软件 Forgejo。

## 24\. Nitter

时间：2023年

策略：类型2

迁至：GitLab.com

推特隐私前端的开发者账号被 GitHub 无预警永久封锁，仓库冻结。项目被迫转移至 GitLab 继续维护，实际上被平台驱逐。

## 25\. ReactOS

时间：2023年10月

策略：类型2

迁至：自建 GitLab（git.reactos.org）

与 Windows 兼容的开源操作系统，因微软掌控 GitHub 带来的根本性利益冲突，加上 Copilot 争议，决定彻底迁移至自建平台。

## 26\. Pixelfed

时间：2023年

策略：类型2

迁至：自建 GitLab（git.pixelfed.org）

去中心化图片分享平台，联邦宇宙成员，随社区大趋势将主仓库迁回自建 GitLab。

---

## 2024 年：DMCA 与 AI 版权争议

## 27\. Tachiyomi / Mihon

时间：2024年1月

策略：类型3（多平台同步）

迁至：自建平台 / Codeberg

安卓漫画阅读器 Tachiyomi 因 Kakao 的 DMCA 投诉被 GitHub 直接下架。其继承项目 Mihon 为避开平台审查风险，将主库迁至非 GitHub 的自治环境。

## 28\. Inkscape

时间：2024年

策略：类型2

迁至：自建 GitLab（gitlab.inkscape.org）

知名矢量图形编辑器，因 AI 训练版权争议及平台独立性考量，将主仓库从 GitHub 迁至自建 GitLab，仅保留镜像。

---

## 2025 年：信任崩塌的临界点

## 29\. Zig 编程语言

时间：2025年11月26日

策略：类型1（彻底迁移）

迁至：Codeberg

本项目是本轮迁移潮中影响力最大的案例之一。负责人 Andrew Kelley 直言 GitHub 工程文化\"腐化\"：GitHub Actions 频繁随机故障，平台将 AI 优先于基础代码协作功能。Zig 是热门系统级编译语言，其迁出标志开源社区对 GitHub 信心崩塌到达新高度。

迁移细节：不迁移历史 Issues，从 Codeberg#30000开始新计数，GitHub 仓库设为只读。

## 30\. Gentoo Linux

时间：2025年起分阶段推进

策略：类型1

迁至：部分核心仓库迁至 Codeberg

老牌 Linux 发行版，公开反感 GitHub 强制推广 Copilot 及商业化捆绑，决心分阶段将核心基础设施迁出。

## 31\. GNU Guix

时间：2025年5月

策略：类型1（彻底迁移）

迁至：Codeberg

GNU 项目旗下的函数式包管理系统，于 2025 年 5 月 11 日宣布从 Savannah 迁移至 Codeberg，5 月 25 日完成主仓库迁移。这是 GNU 项目基础设施布局的重大调整，标志着传统自由软件社区对 Codeberg 非营利治理模式的认可。

## 32\. Dillo 浏览器

时间：2025年

策略：类型1

迁至：Codeberg

经典轻量级开源浏览器，随社区迁移趋势离开 GitHub。

## 33\. Naev 太空游戏

时间：2025年

策略：类型1

迁至：自建 / 替代平台

开源太空探索游戏，寻求更纯粹、不受商业利益影响的协作环境。

## 34\. Simon Tatham（PuTTY 作者）

时间：2025年

策略：类型1

迁至：Codeberg

知名个人开发者，PuTTY 等工具的作者，加入迁移行列，将个人项目迁离 GitHub。

---

## 2026 年：基础设施级项目的集体出走

## 35\. Ghostty 终端模拟器

时间：2026年4月28日

策略：类型1（宣布离开，目标待定）

迁至：尚未公布

由 HashiCorp 创始人 Mitchell Hashimoto 推出的热门 GPU 加速终端。核心顾虑是 GitHub 未经开发者许可抓取项目代码投喂 Copilot 训练 AI，以及 GitHub Actions 频繁故障严重影响开发效率。Hashimoto 保持了整整一个月的故障日志，几乎每天都有 outages 阻碍工作。

重要说明：截至 2026 年 7 月，Ghostty 的新托管平台尚未公开宣布。Hashimoto 原话：\"We'll see where it goes after that.\" 任何关于其已迁至 Codeberg 或 Forgejo 的说法均属猜测。

## 36\. Bitcoin 闪电网络 Rust-Lightning

时间：2026年6月

策略：类型1（被迫迁移）

迁至：Forgejo 自建托管（git.rust-bitcoin.org）

比特币闪电网络核心 Rust 实现，因 GitHub无理由永久封禁仓库且无申诉通道，比特币开发团队集体迁出，转向完全自主可控的 Forgejo 自建环境。

事件细节：被误封的贡献者 Luis Schwab 一周内被误封两次；核心开发者 Matt Corallo 通过企业客户经理 escalate 后仍无结果；Poelstra 指出 GitHub 基础功能（PR 追踪）已损坏多日。该事件引发加密货币开源社区广泛震动，Corallo 公开呼吁\"比特币项目应该离开 GitHub\"。

## 37\. Godot 游戏引擎（部分脱离）

时间：2025–2026年持续发酵

策略：类型3（多平台同步，趋势观察）

主仓库目前仍在 GitHub 保留镜像，但核心开发者公开强烈吐槽大量 AI 生成的低质量 PR 极大增加维护负担。项目贡献流程已部分引导至自建系统，存在进一步脱离的可能，在此作为重要隐性迁移案例列出。

## 38\. Genode OS Framework

时间：2026年2–5月（分阶段完成）

策略：类型1（彻底迁移）

迁至：Codeberg

开源操作系统框架（Sculpt OS 的基础）。自 2012 年起使用 GitHub，但微软收购后对 Copilot 用开源代码训练 AI 且无视许可证的做法深感不安。

迁移时间线：

2026 年 2 月 26 日：除主仓库外全部迁移完成（26.02 版本）

2026 年 3 月 31 日：官方宣布 "Midway towards Codeberg.org"

2026 年 5 月 29 日：主仓库迁移完成，5,800+ 技术讨论全部迁移，GitHub 仓库标记为 archived

创始人 Norman Feske 明确表示\"Genode 不是为被 AI 产品吞食而开发的\"。

## 39\. BookStack

时间：2026年4月28日

策略：类型1（彻底迁移）

迁至：Codeberg

知名自托管 Wiki 平台（PHP/Laravel），运营超过 10 年。创始人 Dan Brown 认为 GitHub 已偏离代码管理平台的核心使命，过度推销 AI 工具且 Git-LFS 带宽限制完全不受项目控制。

迁移策略：

2024 年 7 月：先迁移次要仓库

2026 年 4 月 28 日：完成主仓库全部迁移，GitHub 保留只读镜像

同时设置自托管镜像source.bookstackapp.com作为长期备份策略

---

## 趋势判断：多基础设施时代已来

未来开源生态不会进入\"后 GitHub 时代\"，而是进入\"GitHub + 多种社区基础设施\"的共存时代。

![迁移路径示意图：从 GitHub 全球入口经同步镜像层分至社区自治层与非营利托管层](/assets/images/20260714_after_github_exodus_part_2/img-01.webp)

平台接收分布

| 平台 | 性质 | 接收项目数 | 代表项目 |
| --- | --- | --- | --- |
| Codeberg | 德国非营利 | 14 | Zig、Genode、BookStack、Guix、SFC、Tenacity、Leiningen、Strudel、Simon Tatham |
| 自建 GitLab | 社区自治 | 11 | GNOME、KDE、Mastodon、ReactOS、Inkscape、Funkwhale、Briar、Pleroma、Pixelfed |
| GitLab.com | 商业平台 | 4 | postmarketOS、Veloren、Nitter、Fedilab、OpenBoard |
| SourceHut | 极简开源 | 3 | Sway、wlroots、aerc |
| Forgejo/Gitea 自建 | 自由软件 | 4 | SearXNG、0 A.D.、YunoHost、Lightning Network Rust |
| Framagit | Framasoft 自建 | 2 | PeerTube、Mobilizon |

核心洞察

Codeberg 成为最大受益者：接收了 14 个项目，占全部案例的 36%。其德国非营利身份和 Forgejo 开源底座，使其成为\"不想自建但又想脱离商业平台\"项目的首选。

自建基础设施仍是大型社区的首选：GNOME、KDE、Mastodon 等拥有充足运维资源的社区，依然倾向于完全掌控基础设施。

"被迫迁移"与\"主动规划\"并存：Nitter、Lightning Network Rust 属于被平台驱逐的被动迁移；Zig、Genode、BookStack 则是经过长期观察后的主动决策。

Issues 历史成为最大迁移障碍：Zig 选择放弃历史 Issues，BookStack 和 Genode 选择全量迁移，反映了项目对\"社区记忆\"的不同权重判断。

---

## 结语

GitHub 依然是全球最大的代码托管平台，拥有数千万开发者和仓库。但这场持续近十年的实践表明，开源社区正在重新思考一个根本问题：基础设施的集中化是否值得用自主性去交换？

Codeberg、Forgejo、SourceHut 等替代平台的崛起，以及自建 GitLab 的流行，并非要取代 GitHub，而是在构建一个更加多元、抗脆弱的开源生态。当 Zig 这样的系统级语言、Bitcoin 闪电网络这样的金融基础设施、Genode OS 这样的操作系统框架都选择离开时，这已不仅仅是\"小众抗议\"——而是一个时代的信号。

不是离开 GitHub，而是不再只有 GitHub。

---

```
Assisted-by: Kimi K2.6
```

如有遗漏或勘误，欢迎提出。
