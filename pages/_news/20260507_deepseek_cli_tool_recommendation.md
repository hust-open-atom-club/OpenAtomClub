---
title: "开源软件推荐 ｜ DeepSeek 版“Claude Code”，终端里的编程神器"
layout: splash
excerpt: "2026-05-07"
date: 2026-05-07
source_url: "https://mp.weixin.qq.com/s/JlL2aCLyht0r0aOEeFI2aw"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

## 这款 Rust 编写的开源神器让 AI 编程门槛再次降低。

在 AI 编程工具的赛道上，变化总是日新月异。就在 DeepSeek V4 发布不久，一款名为 **DeepSeek-TUI** 的开源项目在 GitHub 上横空出世，引发了开发者的狂欢。

截至发稿前（2026年5月7日），该项目的 Star 数已突破 **12.8k**，且仍在以肉眼可见的速度增长。它被开发者亲切地称为“DeepSeek 版的 Claude Code”，不仅因为它拥有类似的强大能力，更因为它用开源和低成本，打破了商业闭源工具的壁垒。

今天，就让我们一起来揭秘这款由“鲸鱼兄弟”（Hunter Bown）打造的终端神器。

## 🐳 何为 DeepSeek-TUI？

简单来说，**DeepSeek-TUI** 是一个完全运行在本地终端里的 AI 编程智能体（Coding Agent）。

它由南卫理公会大学的学生 Hunter Bown 用 Rust 语言开发，专门为 DeepSeek（尤其是 DeepSeek V4 大模型）打造。它不仅仅是一个简单的 API 封装，而是一个拥有完整工具链的智能体，能让你在终端里完成从聊天、编辑文件、运行 Shell 命令到管理 Git 的全套工作。

## 🚀 为什么它能火？三大核心体验

### 1\. 看得见的“脑回路”：思考模式流式输出

与普通聊天机器人不同，DeepSeek-TUI 深度集成了 DeepSeek 的推理功能。当你下达复杂命令时，它会进入“思考模式”，将思维链（Chain of Thought）实时流式输出到终端。

你可以清晰地看到模型是如何分析代码库、规划解决路径，甚至中途自我纠错的。这种**推理过程的可视化**，让开发者对 AI 的行为完全透明，不再是一个“黑盒”。

### 2\. 终极上下文：满血 100 万 Token

得益于 DeepSeek V4 带来的 100 万 Token 超大上下文窗口，DeepSeek-TUI 默认直接拉满。配合其内置的上下文压缩机制，即使在处理大型项目重构时，AI 也不会出现“记忆断档”，能始终如一地理解你的整个代码库。

### 3\. 用魔法打败魔法：RLM 并行模式

这是一个极具创意的功能。DeepSeek-TUI 支持 **RLM（Recursive Language Model）模式**，利用 DeepSeek 便宜的特性进行并发调度。它能同时驱动最多 16 个子任务（如使用 V4 Flash 模型）进行批量分析。

由于 Flash 模型的输出价格仅为 Pro 模型的约三分之一，这种“人海战术”能显著降低处理复杂编程任务的整体 API 费用，实现高效率、低成本的开发体验。

## ⚙️ 三种模式，掌控你的代码

DeepSeek-TUI 提供了三种交互模式，让你根据信任程度灵活切换：

| 模式 | 交互方式 | 适用场景 |
| --- | --- | --- |
| Plan (计划) | 🔍 只读探索 | 仅输出任务拆解计划，梳理思路，不修改代码。 |
| Agent (智能体) | 🤖 默认交互 | 拥有完整工具链权限，但关键操作需手动确认。 |
| YOLO (全自动化) | ⚡ 信任模式 | 关闭所有审批弹窗，AI 拥有完全自主权（需谨慎）。 |

## 🛠️ 如何快速上手？

这款工具的安装非常便捷，支持多种主流包管理器。以下是基于 GitHub 官方文档整理的安装指南：

**1\. 通过 npm 安装（推荐）**如果你熟悉 Node.js 环境，这是最简单的方式：

```
npm install -g deepseek-tui
```

**2\. 通过 Cargo 安装**如果你是 Rust 开发者：

```
cargo install deepseek-tui-cli --locked
cargo install deepseek-tui --locked
```

**3\. 通过 Homebrew 安装**macOS 用户的首选：

```
brew tap Hmbown/deepseek-tui
brew install deepseek-tui
```

**💡 国内用户小贴士：**如果在安装过程中遇到网络问题，可以使用 Cargo 镜像源（如清华源）来加速下载。

**开始使用：**安装完成后，首次运行会提示你输入 DeepSeek API Key。配置好后，直接在终端输入 `deepseek` 即可启动。

## 🌏 写在最后

DeepSeek-TUI 的爆火，不仅是技术的胜利，更是开源精神的体现。它的开发者 Hunter Bown 甚至半路出家学习编程，却用 AI 辅助编程打造出了这款“工作流完美闭环”的工具。

正如他在推文中所说：“感谢鲸鱼兄弟们（DeepSeek 用户）”。这款工具让我们看到，在 AI 时代，一个极客也能通过开源，创造出比肩甚至超越商业巨头的产品。

**你已经在用 DeepSeek-TUI 了吗？欢迎在评论区分享你的使用体验！**
