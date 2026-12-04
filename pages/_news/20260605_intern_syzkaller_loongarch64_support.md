---
title: "开源实习招募｜为 Syzkaller 添加 loongarch64 架构支持"
layout: splash
excerpt: "2026-06-05"
date: 2026-06-05
source_url: "https://mp.weixin.qq.com/s/Q1nGYH8bq4bFbbiLKjSDgQ"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

Syzkaller 是业界主流的、基于代码覆盖率引导的无监督操作系统内核模糊测试工具，已经广泛用于 Linux、Android、BSD 等内核的漏洞挖掘与稳定性测试。

随着 LoongArch（龙架构）生态不断发展，面向该架构的 Linux 内核安全测试需求也在增加。 但要让 Syzkaller 真正跑在一个新架构上，并不只是“改一个编译选项”这么简单，需要补齐架构定义、系统调用描述、执行器适配、虚拟机环境、覆盖率收集和上游社区协作等一整套基础设施。

你是否了解 Linux 内核 Fuzzing？ 是否好奇 Syzkaller 这样的内核漏洞挖掘工具，如何在不同 CPU 架构上自动生成系统调用、驱动虚拟机运行测试，并根据代码覆盖率不断探索新的内核执行路径？

华科开放原子开源俱乐部现发布开源实习课题，招募 **Go / C / C++ 方向实习生**，共同为 **Syzkaller 添加 loongarch64 架构支持**，让这一主流内核 Fuzzing 工具能够在 LoongArch 环境下原生开展系统调用模糊测试。

## 🧩 项目深度解析：补齐 LoongArch 内核 Fuzzing 的关键拼图

你将围绕 Syzkaller 的架构支持链路，完成 loongarch64 目标从“无法原生支持”到“能够启动、执行、收集覆盖率并生成 Crash Repro”的完整适配。

核心目标是：**让 Syzkaller 能够在 qemu-system-loongarch64 环境中，对 LoongArch Linux 内核开展可复现、可覆盖率引导的系统调用 Fuzzing。**

- **架构定义与系统调用描述**
- **Executor 底层执行器适配**
- **QEMU 虚拟化环境支持**
- **KCOV 覆盖率收集**
- **上游 PR 与社区协作**

## 🧑‍💻 我们寻找这样的系统软件同学

如果你符合以下条件中的一个或多个，欢迎申请：

- 熟悉 Go 语言，能够阅读和修改 Syzkaller 主控制流相关代码
- 熟悉 C/C++，愿意深入 `syz-executor` 等底层执行器代码
- 了解 Linux 内核机制、系统调用原理、ABI、调用约定或计算机体系结构
- 熟悉 QEMU 虚拟化、Linux 内核编译、rootfs 构建和调试流程
- 熟练使用 Git，了解开源项目的 Pull Request、代码 Review 和社区协作流程
- 对内核安全、系统软件、Fuzzing、漏洞挖掘或国产 CPU 架构生态感兴趣

加分项：

- 有 Linux 内核开发、驱动开发或内核调试经验
- 了解 Syzkaller、KCOV、KASAN、QEMU 或内核 Fuzzing 工作流
- 有 Go / C / C++ 混合项目开发经验
- 有向大型开源项目提交 PR 的经历
- 对 LoongArch、RISC-V、ARM64 等体系结构有实际使用或适配经验

## 🚀 你的硬核成长

### 深入理解主流内核 Fuzzing 工具链

你将不只是运行一次 Syzkaller，而是深入它的架构支持机制： 从系统调用描述、目标架构注册、程序生成，到 executor 执行、虚拟机调度和覆盖率反馈。

这会帮助你理解一个工业级内核 Fuzzing 系统如何组织和运行。

### 接触真实的体系结构适配问题

LoongArch 支持不是简单移植。 你需要处理 ABI 差异、寄存器约定、系统调用号、内核配置、QEMU 启动参数、KCOV 覆盖率采集等底层问题。

### 完成一次有上游价值的开源贡献

本课题的强制目标之一，是将完整 loongarch64 支持代码以 Pull Request 形式提交到 `google/syzkaller` 官方开源仓库。

这意味着你的工作不只是课程 Demo，而是有机会进入真实开源社区的讨论、Review 和演进流程。

### 形成可展示的系统级项目成果

本课题预计周期为 **8 周 / 120 小时**。 最终你将完成一套可运行、可展示、可复现的 LoongArch Syzkaller Fuzzing 流程。

最终成果应包括：

- loongarch64 架构支持代码
- 可运行的 QEMU LoongArch Fuzzing 环境
- KCOV 覆盖率收集验证
- 成功触发 Crash 并生成 C Repro 的演示
- 提交至 `google/syzkaller` 的 Pull Request
- 中英文用户使用手册
- 开发设计文档
- 技术博客与课题总结 PPT

## 📝 如何加入

如果你对 Linux 内核、系统软件、Fuzzing、LoongArch 生态或大型开源项目贡献感兴趣，欢迎申请本课题。

请将你的 **个人简历**（必须）和 **任何能够展示你工程能力的材料**（可选）发送至招募邮箱。

📧 **邮箱地址**：dzm91@hust.edu.cn

邮件标题请注明：

`【开源实习申请】Syzkaller loongarch64 架构支持 + 姓名`
