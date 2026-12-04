---
title: "规范 AI 代码贡献：Linux 内核新增 AI 助手及开发者合规指南，支持工具自动解析"
layout: splash
excerpt: "2025-12-24"
date: 2025-12-24
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247488392&idx=2&sn=cb1f196b21368871af8816988f19bde7&chksm=c013ed6c9614bc048d220a5882ef949effc484815b9d562d4601c9c2f3b2aaaacd498522c02e&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

\> ”
\> 
\> 内核维护人员 Sasha Levin 提交了一个 PR：依据 2025 年内核维护者峰会达成的共识，新增面向使用 AI 工具参与内核代码贡献的 AI 助手开发者、及所有使用 AI 辅助工具的内核开发者的指导规范。通过该举措，代码辅助类 AI 工具可便捷解析上述合规要求，使相关使用行为均能遵循社区制定的准则。

以下是补丁“\[PATCH v2\] docs: add AI Coding Assistants documentation” 的中文翻译：

## AI 编码助手

本文档旨在为在 Linux 内核开发过程中使用 AI 辅助工具的开发者及相关 AI 工具提供指导。

在协助 Linux 内核开发时，AI 工具应遵循现有的内核标准开发流程，包括但不限于：

- Documentation/process/development-process.rst
- Documentation/process/coding-style.rst
- Documentation/process/submitting-patches.rst

### 许可与法律要求

所有代码贡献必须符合 Linux 内核的许可政策，具体包括：

- 所有代码必须与 GPL-2.0-only 许可协议兼容
- 必须使用正确且合规的 SPDX 许可证标识符
- 详细规则请参见 Documentation/process/license-rules.rst

### Signed-off-by 与开发者来源证明 (DCO)

AI 代理 **不得** 添加 Signed-off-by 标签。开发者来源证明 (DCO) 只能由人类提交者在 法律意义上进行确认。

人类提交者需对 AI 辅助生成的代码承担以下责任：

- 对所有 AI 生成或辅助生成的代码进行充分审查
- 确保代码及其来源符合内核的许可要求
- 添加本人 Signed-off-by 标签以确认 DCO
- 对该代码贡献承担完全责任

### 署名说明

在内核开发过程中使用 AI 工具时，建议通过适当的署名方式明确 AI 在开发中的辅助角色， 以便于后续追踪和审计。

提交内容应包含如下格式的 Assisted-by 标签：

Assisted-by: AGENT\_NAME:MODEL\_VERSION \[TOOL1\] \[TOOL2\]

其中：

- `AGENT_NAME` 表示所使用的 AI 工具或框架名称
- `MODEL_VERSION` 表示对应的具体模型版本
- `[TOOL1] [TOOL2]` 为可选的专用分析或检查工具 (例如： coccinelle、sparse、smatch、clang-tidy)

常规开发工具（如 git、gcc、make 及各类编辑器）不应在此列出。

示例：

Assisted-by: Claude:claude-3-opus coccinelle sparse
