---
title: "公测首日，DeepSeek Harness 的桌面版来了"
layout: splash
excerpt: "2026-08-14"
date: 2026-08-14
source_url: "https://mp.weixin.qq.com/s/rKJHJnyr5NmGDEqi3D-CjA"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

## 一、缘起：来自 DSH 内测的一次「顺手」

8 月 13 日晚，DeepSeek 正式发布并开源了开源社区期待已久的首款 Agent 产品 **DeepSeek Harness（DSH）**的开发者预览版，并提出「一切皆插件」的设计哲学。

就在 DeepSeek 官方公众号推文 **《DeepSeek Harness 开发者预览版：一切皆插件》**末尾「内测用户制作的部分插件」那一屏截图里，密密麻麻的衍生项目合集中，有一个窗口格外眼熟——俱乐部骨干成员 **泽文（ZEVORN）**在参加 DeepSeek 官方 DSH 内测期间，亲手写出的 DSH 桌面端产品 **Oh-DSH**的界面。

![DeepSeek Harness 官方推文截图，“内测用户制作的部分插件”合集中红框标出 Oh-DSH 界面](/assets/images/20260814_deepseek_harness_desktop_beta/img-01.webp)

![Oh-DSH 桌面端设置界面，展示桌面皮肤选项](/assets/images/20260814_deepseek_harness_desktop_beta/img-02.webp)

它最初只是内测时「觉得单纯 WebUI 不够用、想要一个客户端」的产物，如今，成长为了 DSH 生态活力的一个缩影。

## 二、它是什么：一个可安装、可扩展的 DSH 客户端

我们不是要做一个大而全的下游产品，而是提供一个从桌面端到 Web UI 再到 TUI 统一交互形式，致力于解决社区插件的兼容性和稳定性问题，从而提高用户的使用体验的 DSH 发行版。

我们的定位其实比较朴素，不是为了把所有插件和内容都自己做一遍，而是去做好对最常用、最好用插件的集成和支持。

**Oh-DSH**不需要额外安装 Web Terminal 或 shell 插件，而是把**DSH runtime + Node.js + Electron + 本地能力**一起打包进了一个应用——正如同已经牢牢占据开发者日常工作流中关键位置的 **ChatGPT App**、**OpenCode Desktop**，只不过这一回的Agent内核，是以扩展性为核心特性的 **DSH**。

> **DSH 万物皆插件，则万物亦为 Oh-DSH 所用。**

**核心能力一览：**

| 能力 | 说明 |
| --- | --- |
| 自包含App | 多平台发行安装包，开箱即用 |
| 多标签 PTY 终端 | 原生终端体验，⌘J 随时唤起 |
| 逐提交 / 逐行 Review | 在App中完成代码评审，一键汇总评论进入消息框、交给 Agent |
| Pinned Summary + Side Panel | 会话摘要、展开侧栏、原生窗口 |
| 带隔离预览的插件市场 | 安装前在隔离 Profile 预览变更，可放弃 / 应用 / 恢复 |
| 多语言 + 多皮肤 | 界面丰富易用，设置即时生效 |

## 三、从个人作品到俱乐部项目

DSH 正式公测当晚，仓库随之解禁，并转移至华科开放原子开源俱乐部组织（`hust-open-atom-club`）名下，由俱乐部接手后续维护。

而它的第一作者 **泽文（ZEVORN）**本就是华科开放原子开源俱乐部的骨干成员，同时是 **GTOC 格维开源社区**的主理人——既是原始作者，也将继续以 **maintainer**身份参与维护。

## 四、如何参与

项目完全开源，欢迎 Star、试用与贡献 👏

| 方式 | 说明 |
| --- | --- |
| 仓库地址 | https://github.com/hust-open-atom-club/oh-dsh |
| 下载体验 | Releases 提供 Oh-DSH-Desktop-0.1.2-arm64.dmg/ .zip（Apple Silicon，macOS 12+） |
| Issue/PR | 欢迎反馈，尤其是多平台适配、插件市场与交互体验 |
| 联系我们 | opensource@openatom.club |

> 注：当前 macOS 平台的测试包尚未签名公证（其他平台无需签名），首次启动需在 Finder 中右键应用选择「打开」，或用 `xattr -d com.apple.quarantine`移除 DMG 隔离属性。

## 五、写在最后

DeepSeek 用「一切皆插件」打开了 Agent 的想象空间，而我们只是众多内测爱好者中，把这份想象搬上桌面的一个。Oh-DSH 还很年轻：**当生态足够开放，创新就不必等待。**

欢迎 Star、试用、提 Issue/PR，和我们一起把它打磨得更臻完美！

项目地址：[https://github.com/hust-open-atom-club/oh-dsh](https://github.com/hust-open-atom-club/oh-dsh)

如果大家有实现得比较好用的插件，欢迎给我们的仓库提交 Issue。我们在评估通过后，会及时把它内置到我们的发行版中。

如果你对现有的 DeepSeek Harness 中的各种 Plugin 挑得眼花缭乱，如果你觉得自己去集成一个比较好用、稳定性高、更接近产品交互体验的 Harness，手动做起来觉得比较麻烦，那欢迎使用我们的发行版——**Oh-DSH！**
