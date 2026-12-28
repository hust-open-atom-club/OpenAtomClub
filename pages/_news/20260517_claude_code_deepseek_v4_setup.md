---
title: "Claude Code配置Deepseek-V4教程"
layout: splash
excerpt: "2026-05-17"
date: 2026-05-17
source_url: "https://mp.weixin.qq.com/s/tosdAEoDiVgFChLALqK7xQ"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

## 前言

Claude Code 是当前公认最强的 AI 编程工具之一，但对于重度依赖 Vibe Coding 的开发者来说，Claude 的账单始终是个绕不开的问题。最近，国产模型 DeepSeek-V4 问世，凭借极高的缓存命中率和极低的成本，迅速赢得广泛青睐。本文将手把手教你如何在 Claude Code 中使用 DeepSeek-V4。

## 第一步：安装 Claude Code

Claude Code 官网推荐的安装方式是使用官方脚本。你可以在终端中执行以下命令来完成安装：

> ❝
> 
> 提示：由于网络环境的差异，这种方式在国内大概率无法成功。

macOS、Linux、WSL：

```
curl -fsSL https://claude.ai/install.sh | bash
```

Windows PowerShell：

```
irm https://claude.ai/install.ps1 | iex
```

在国内，受特殊网络环境的影响，使用 npm 安装更为稳妥。请打开终端，执行以下命令：

```
npm install -g @anthropic-ai/claude-code
```

> ❝
> 
> 注意：不要漏掉 `@anthropic-ai/`。

安装完成后，验证是否安装成功：

```
claude --version
```

如果正常输出了版本号，说明安装已完成。

---

## 第二步：获取 API Key

前往 [DeepSeek 开放平台](https://platform.deepseek.com/usage) 注册并登录账号，进入控制台，点击“API keys”。

![DeepSeek 开放平台控制台的「用量信息」页面，红色箭头指向左侧导航中的「API keys」](/assets/images/20260517_claude_code_deepseek_v4_setup/img-01.webp)

点击“创建 API Key”，任意输入一个名称：

![DeepSeek 平台「API keys」页面弹出「创建 API key」对话框，名称填为「HUST Open Atom Club」，红色箭头标出创建入口与确认按钮](/assets/images/20260517_claude_code_deepseek_v4_setup/img-02.webp)

你将看到如下页面，请点击“复制”：

![「API key 已创建」弹窗显示以 sk- 开头的新密钥与「复制」按钮](/assets/images/20260517_claude_code_deepseek_v4_setup/img-03.webp)

> ❝
> 
> 注意：不要将这个页面直接截图给他人，也不要分享你的 API Key。

---

## 第三步：配置 Claude Code

获取 API Key 之后，我们需要将其配置到 Claude Code 中。

Claude Code 支持通过环境变量自定义 API 端点，这让我们可以无缝切换至 DeepSeek-V4。

Linux / Mac 用户，直接在终端中执行：

```
export ANTHROPIC_BASE_URL=https://api.deepseek.com/anthropic
export ANTHROPIC_AUTH_TOKEN=<你的 DeepSeek API Key>
export ANTHROPIC_MODEL=deepseek-v4-pro[1m]
export ANTHROPIC_DEFAULT_OPUS_MODEL=deepseek-v4-pro[1m]
export ANTHROPIC_DEFAULT_SONNET_MODEL=deepseek-v4-pro[1m]
export ANTHROPIC_DEFAULT_HAIKU_MODEL=deepseek-v4-flash
export CLAUDE_CODE_SUBAGENT_MODEL=deepseek-v4-flash
export CLAUDE_CODE_EFFORT_LEVEL=max
```

Windows 用户，在 PowerShell 中执行：

```
$env:ANTHROPIC_BASE_URL="https://api.deepseek.com/anthropic"
$env:ANTHROPIC_AUTH_TOKEN="<你的 DeepSeek API Key>"
$env:ANTHROPIC_MODEL="deepseek-v4-pro[1m]"
$env:ANTHROPIC_DEFAULT_OPUS_MODEL="deepseek-v4-pro[1m]"
$env:ANTHROPIC_DEFAULT_SONNET_MODEL="deepseek-v4-pro[1m]"
$env:ANTHROPIC_DEFAULT_HAIKU_MODEL="deepseek-v4-flash"
$env:CLAUDE_CODE_SUBAGENT_MODEL="deepseek-v4-flash"
$env:CLAUDE_CODE_EFFORT_LEVEL="max"
```

请将 `<你的 DeepSeek API Key>` 替换为你在上一步中获取到的实际 Key。

配置完成后，**重启电脑**，然后执行：

```
cd 你的项目目录
claude
```

---

## 第四步：验证切换是否生效

启动 Claude Code 后，随便问一个问题，比如“你是什么模型？”。随后，打开[用量信息](https://platform.deepseek.com/usage)页面，如果其中出现了消耗记录，则说明配置已生效。

至此，本文就结束了。你已成功在 Claude Code 中配置了上下文长度 1M 的 `deepseek-v4` 模型。选择 `OPUS` 和 `SONNET` 模型时，实际由 `deepseek-v4-pro` 来回应；选择 `Haiku` 模型时，则由 `deepseek-v4-flash` 来回应。

---

## 聊点别的

实际使用下来，DeepSeek-V4 在代码生成与补全场景下表现非常出色。配合超高的缓存命中率，重复性的代码改动几乎不产生额外费用。对于 Vibe Coding 的重度用户而言，每月成本可能从几百美元降至几十元人民币——这个差距是实实在在的。

当然，在部分复杂的逻辑推理场景中，DeepSeek-V4 与 Claude 仍有一些差距。深度求索公司在[《DeepSeek-V4 预览版：迈入百万上下文普惠时代》](https://mp.weixin.qq.com/s?__biz=Mzk0OTYwNzc3NQ==&mid=2247485745&idx=1&sn=ef3bc11042fc329e89bc66a8938e8b2c&poc_token=HN1yBGqjyb1iYZp05WnzU52EOk2Gw-ycP4EpF459&scene=21#wechat_redirect)中提到：

```
据评测反馈使用体验优于 Sonnet 4.5，交付质量接近 Opus 4.6 非思考模式，但仍与 Opus 4.6 思考模式存在一定差距。
```

但根据我个人的使用体验，对于日常开发中的大多数需求来说，DeepSeek-V4 Pro 已完全够用。
