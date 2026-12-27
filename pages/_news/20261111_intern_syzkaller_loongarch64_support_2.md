---
title: "开源实习｜为 Syzkaller 添加 LoongArch64 架构支持"
layout: splash
excerpt: "2026-11-11"
date: 2026-11-11
source_url: "https://mp.weixin.qq.com/s/oyvRx04Y3646lX5ggbJprQ"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

**Syzkaller 是一个开源的操作系统内核自动化测试工具，能够持续生成测试程序、观察系统运行情况，并保留值得进一步检查的结果。本次实习为它补充了 LoongArch64（龙架构）的 Linux/QEMU 支持，以及基础 KVM/SYZOS 虚拟化测试支持，让龙架构开发者能够沿用 Syzkaller 的工作流程开展系统测试。**

项目由姚礼兴在慕冬亮老师指导下完成，课题名称为“为 Syzkaller 添加 LoongArch64 架构支持”。两项主要贡献均已合并至 Google 维护的 Syzkaller 官方仓库。

## 项目背景：让成熟的测试工具支持龙架构

操作系统需要面对大量不同的使用方式。同一个接口，可能接收到不同的参数，也可能与其他操作按不同顺序组合。仅靠人工编写固定用例，很难持续覆盖这些情况。Syzkaller 会自动组织和调整测试程序，帮助开发者检查内核在各种操作组合下的表现。

要把这套工具用在龙架构上，需要接通一条完整的工作流程：

![Syzkaller 龙架构测试总体流程图，含普通 Linux 接口测试与 KVM 虚拟化接口测试两条路径](/assets/images/20261111_intern_syzkaller_loongarch64_support_2/img-01.webp)

总体流程：准备测试环境、生成并执行测试程序、收集运行反馈，再安排后续测试。普通系统测试和 KVM 测试复用 Syzkaller 的管理与执行框架。

## Linux/QEMU 支持：龙架构的自动化测试链路

本项目沿用 Syzkaller 的整体框架，围绕程序生成、目标机执行和结果反馈，补齐龙架构的自动化测试链路。

在架构基础层，我补充了龙架构定义和编译配置，接通系统调用常量生成，使测试程序能够使用对应的 Linux 接口信息。我还需要补充异常上下文和程序位置等架构适配，让测试程序能够在龙架构上执行，并提供异常定位所需的信息。结果反馈层，我补充了覆盖率解析、指令识别和报告支持，让工具识别测试经过的代码路径，并据此调整后续测试。  
同时也贡献了一整个龙芯架构的测试环境和相关文档。

![Syzkaller PR #7566“linux/loong64: add Linux/QEMU support”已合并的页面截图](/assets/images/20261111_intern_syzkaller_loongarch64_support_2/img-02.webp)

相关代码已通过 PR #7566：linux/loong64: add Linux/QEMU support 合入上游。

## KVM/SYZOS 支持：把测试范围扩展到虚拟化接口

Linux 除了管理普通程序，也通过 KVM 提供创建和运行虚拟机的能力。操作系统开发者同样需要检查这些接口是否按预期工作，例如虚拟 CPU 能否正确启动、运行状态是否符合预期，以及暂停后能否继续执行。

第二部分成果为 Syzkaller 增加了初始 LoongArch64 KVM/SYZOS 支持。这里的测试对象是 Linux 内核的 KVM 虚拟化功能。Syzkaller 通过 KVM 创建一个小型测试虚拟机，让它运行特定任务，再观察返回结果。SYZOS 是在这个测试虚拟机中运行的轻量测试程序，负责配合完成测试任务和结果交接。

![Syzkaller PR #7813“executor, sys/linux: add initial loong64 KVM and SYZOS support”已合并的页面截图](/assets/images/20261111_intern_syzkaller_loongarch64_support_2/img-03.webp)

相关代码已通过 PR #7813：executor, sys/linux: add initial loong64 KVM and SYZOS support 合入上游。这次贡献建立了龙架构 KVM 测试的基础路径，后续可以在此之上增加更多测试场景。

## 项目实践与交付  

两项贡献分别覆盖普通 Linux 测试和基础虚拟化测试，合计包含 16 个提交，均已进入 `google/syzkaller` 官方仓库。

| 成果 | 交付内容 | 上游记录 |
| --- | --- | --- |
| 普通 Linux/QEMU 支持 | 龙架构目标配置、执行器、虚拟机启动、覆盖率与报告、常量生成、镜像构建和文档 | PR #7566，8 个提交 |
| 初始 KVM/SYZOS 支持 | 虚拟机与虚拟 CPU 初始化、运行状态检查、退出测试、SYZOS 返回与恢复执行 | PR #7813，8 个提交 |

![Syzkaller 管理页面展示的覆盖率、syscall 统计与崩溃列表](/assets/images/20261111_intern_syzkaller_loongarch64_support_2/img-04.webp)

## 收获与感悟

这次实习让我完整经历了一个功能从课题要求进入上游仓库的过程。我了解了每个环节之间的关系：测试程序如何送到目标系统，运行结果怎样回到工具，出现问题时又该从哪里检查。上游协作带来的另一项收获，是学会如何和上游沟通协作，更加了解了如何规范的去做开源贡献。

感谢慕冬亮老师在课题推进和问题分析中的指导，感谢 Syzkaller 维护者对两项贡献的审阅，也感谢华中科技大学开放原子开源俱乐部提供参与真实开源项目的机会。后续，我希望继续完善龙架构的测试支持和使用资料，也欢迎对操作系统、龙架构和开源协作感兴趣的同学关注 Syzkaller，参与俱乐部的开源实践。
