---
title: "新项目上线 ｜ OSD 俱乐部开源贡献数据看板"
layout: splash
excerpt: "2026-09-06"
date: 2026-09-06
source_url: "https://mp.weixin.qq.com/s/hKDGZabMwZTjn9GuDm02yw"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

\> 想知道俱乐部最近在 GitHub 上忙些什么，打开 Open Source Dashboard 就能看到各个 SIG 的更新和新贡献者的参与记录。

平时查看 GitHub，我们很容易注意到某个仓库刚合并的 PR，却不容易了解整个俱乐部一段时间内的协作情况。为此，俱乐部开发并开源了 Open Source Dashboard，将组织内各项目的公开数据集中展示。

## 看板统计了什么

看板收集 PR、Issue、Commit、代码增删和活跃贡献者等数据，并按仓库、SIG、组织三个层级汇总。目前覆盖俱乐部 GitHub 组织中的 136 个仓库，其中 120 个仓库纳入 9 个 SIG 的统计。既可以查看组织整体变化，也可以单独了解某个 SIG 或仓库的进展。

仓库属于哪个 SIG，不需要在看板里另外维护。我们把归属直接记录在 GitHub 仓库的 Custom Property `osd_sig` 中，看板会按这个属性自动同步。标记为 `untracked` 的仓库不参与汇总。统计范围因此可以在 GitHub 上直接查看，调整归属也只需修改一处。

![开源贡献数据看板首页与最近 30 天概览](/assets/images/20260906_osd_contribution_dashboard_released/img-01.webp)

开源贡献数据看板首页与最近 30 天概览

## 不只看累计数字

累计数量能说明完成了多少工作，但看不出变化发生在什么时候。看板支持按日、周、月查看多个时间范围内的趋势。版本发布带来的集中提交、持续数周的协作，以及新贡献者开始参与的时间，都能在图表中找到。

以最近 30 天为例，从 2026 年 8 月 7 日到 9 月 6 日，看板记录了 258 个新建 PR、248 个已合并 PR、1,304 次 Commit 和 94 位活跃贡献者。结合仓库和 SIG 数据，还可以继续查看这些贡献主要来自哪些项目，哪些方向近期更活跃。

![PR、Issue、Commit 日趋势及多 SIG 对比](/assets/images/20260906_osd_contribution_dashboard_released/img-02.webp)

PR、Issue、Commit 日趋势及多 SIG 对比

## 看项目，也看参与的人

不同 SIG 的项目规模和开发阶段并不相同，只看组织总量会漏掉不少细节。按 SIG 和仓库查看后，维护者可以更准确地回顾各项目的开发节奏。不同项目的数据需要结合各自情况理解，简单排行没有太大意义。

看板也整理了贡献者排行榜、活跃天数、新贡献者和个人贡献详情。同一位贡献者分散在多个仓库里的 PR、Issue 和 Commit，可以放在一起查看。无论是修复一个小问题，还是发起一次讨论，都会成为这份记录的一部分。

![最近 30 天贡献者统计与排行榜](/assets/images/20260906_osd_contribution_dashboard_released/img-03.webp)

最近 30 天贡献者统计与排行榜

## 这些数据可以怎么用

项目维护者可以用它回顾开发节奏，SIG 负责人可以据此整理阶段进展。刚接触俱乐部的同学，也能通过近期活跃的仓库和贡献记录找到感兴趣的方向。

这些数字不用于评价个人，也代替不了维护者对项目情况的判断。它们只是把已经公开的协作记录整理得更清楚，让讨论有更具体的依据。

如果你想了解俱乐部最近的开源进展，欢迎打开看板看看。也欢迎从一个 Issue、一次讨论或一个 PR 开始参与。

项目地址：[https://github.com/hust-open-atom-club/Open-Source-Dashboard](https://github.com/hust-open-atom-club/Open-Source-Dashboard)

俱乐部 GitHub 组织：[https://github.com/hust-open-atom-club](https://github.com/hust-open-atom-club)

看板地址：[https://osd.openatom.club/](https://osd.openatom.club/)

---

Assisted-by: Codex + ChatGPT
