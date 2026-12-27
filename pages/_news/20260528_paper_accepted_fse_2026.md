---
title: "论文发表 ｜ 俱乐部师生论文获 CCF-A 类软件工程顶会 FSE 2026 录用"
layout: splash
excerpt: "2026-05-28"
date: 2026-05-28
source_url: "https://mp.weixin.qq.com/s/CKUEVAzwELPksCS6bYUUgg"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

**会议介绍**

ACM International Conference on the Foundations of Software Engineering（FSE）是软件工程领域的重要国际会议，长期关注软件工程中的前沿理论、方法、工具与实践问题。FSE 2026 将于 2026 年 7 月 5 日至 9 日在加拿大蒙特利尔举行；在中国计算机学会推荐目录中，FSE 被列为“软件工程/系统软件/程序设计语言”方向 A类国际学术会议。公开投稿系统显示，FSE 2026 共 799 篇投稿，录用 211 篇，录用率约 26.4%。

近日，由华中科技大学网络空间安全学院联合加拿大滑铁卢大学、美国西北大学、中关村实验室等单位合作完成的学术论文《pPatch: Automated Vulnerability Unpatching》被 FSE 2026 Research Papers 正式录用。论文由华科大开源俱乐部指导老师慕冬亮老师指导，俱乐部景天一同学、丁鹏宇同学为共同第一作者，胡崟昊同学亦为论文作者。

![论文《pPatch: Automated Vulnerability Unpatching》标题与作者信息](/assets/images/20260528_paper_accepted_fse_2026/img-01.webp)

**论文简介**

**把漏洞“放回去”，为什么也是一个问题？**

安全研究里有一个很现实的难题：我们需要可靠的漏洞基准，来评测 fuzzer、静态分析器、自动程序修复工具等安全工具到底能发现多少真实问题。但好的漏洞基准并不好做。手工构造太费人力，合成漏洞又常常不像真实世界里出现过的 bug。

pPatch 关注的正是这个问题：能不能把历史上真实出现过、后来已经被修复的安全漏洞，自动、可控地重新引入到较新的软件版本中？论文将这一过程称为 Vulnerability Unpatching，也就是“撤回安全补丁，使历史漏洞在新版本中重新暴露”。这样得到的漏洞不是凭空编出来的，而是曾经真实存在于同一代码库中的问题，更适合作为安全工具的“考场”。

**这不是简单的 git revert**

听起来，Unpatching 好像只是把修复补丁反向应用一下。但在大型软件，尤其是 Linux 内核里，事情远没有这么简单。

补丁被合入以后，代码还会继续演化：函数可能改名，文件可能移动，变量定义可能被拆到别处，原来的上下文也可能已经不在了。论文统计发现，在测试的 Linux kernel 安全补丁中，有 61.25% 无法在较新版本中被直接回退。即使勉强回退成功，也可能遇到编译错误，或者漏洞虽然“看起来被放回去了”，原来的 PoC 却已经触发不了了。

更麻烦的是，已有的 backporting 工具并不能直接拿来做这件事。Backporting 的目标是把新版本里的修复迁移到旧版本，让旧版本更安全；而 pPatch 要做的方向刚好相反：在新版本里恢复历史漏洞，同时尽量不破坏其他功能。目标不同，工具的判断逻辑也就不同。

![pPatch 总体工作流，包括补丁回退和基准生成两个阶段](/assets/images/20260528_paper_accepted_fse_2026/img-02.webp)

△ 图一 pPatch 总体工作流。pPatch 分为补丁回退和基准生成两个阶段：前者通过检索 Git 历史中的冲突 hunk 解决上下文不匹配，并结合编译反馈修复语义错误；后者通过可达性分析、PoC 测试、定制化 fuzzing 以及 LTP/KLAUS 测试验证漏洞是否被重新触发，最终生成可用于安全工具评测的漏洞基准。其中，H1′ 和 H1″ 分别用于修复 H1 的上下文冲突和编译错误。

**pPatch 做了什么？**

pPatch 的设计思路比较克制：它并不追求“大改代码”，而是尽量用最小改动把目标漏洞重新暴露出来，同时避免引入无关副作用。整个系统可以理解为两部分：先为单个漏洞生成可工作的 unpatch，再把多个经过验证的漏洞合并成可用的基准数据集，如图一所示。

在单个漏洞层面，pPatch 主要做两件事。第一是 Syntax Reconciliation：当原始补丁的某些 hunk 无法直接回退时，pPatch 会沿着 Git 历史查找中间版本里与失败 hunk 相关的冲突提交，把必要的上下文变化补回来，让补丁能够重新应用。第二是 Semantic Error Repair：如果回退后编译失败，pPatch 会从编译器报错中提取缺失的符号，再回到相关提交中寻找定义或声明所在的 hunk，补齐这些语义依赖。

生成 unpatch 之后，pPatch 并不会马上认为任务完成。为了确认漏洞真的能被触发，它会结合可达性分析、原始 PoC 测试、定制化 Syzkaller fuzzing，以及 LTP/KLAUS 等测试来筛选结果。只有在确认漏洞可触发、并且没有观察到明显无关副作用后，才会进入后续基准构建流程。

在多漏洞合并层面，pPatch Partner 会把已经验证过的 unpatch 作为候选补丁，用冲突图和贪心策略选择一组尽量不互相冲突、覆盖尽量多内核子系统的漏洞，最终生成可用于评测的内核漏洞基准。

**实验结果**

整体来看，pPatch 的实验评估不仅验证了单个漏洞 unpatch 的有效性，也进一步展示了它作为内核漏洞基准生成工具的实用价值。论文从 Linux 内核、用户态程序、基准构建以及下游安全工具评测四个层面展开实验，覆盖了从“能不能生成漏洞”到“生成之后能不能用于评测”的完整流程。

论文首先基于 Syzbot 报告筛选出 614 个历史 Linux 内核漏洞，并在 Linux v6.6.70 和 v6.12.16 两个长期支持版本上进行实验。如图二所示，在 Reverse、Compile、LTPTest和 Manual 四个阶段，pPatch在两个内核版本上的结果均明显高于gnuPatch、gnuPatch-F3、TSBPORT和 FixMorph。以最终人工确认结果为例，pPatch 在 v6.6.70 上成功生成 371 个 unpatch，在 v6.12.16 上成功生成 353 个；相比最激进的 gnuPatch-F3 配置，分别多出约 16.6 和 16.9 个百分点。这个结果说明，pPatch 的优势并不只是“能把补丁反向应用上”，更体现在经过编译、LTP 测试和人工检查后，仍能稳定保留较高的有效结果。

![pPatch 与基线工具在两个 Linux 内核版本上的各阶段结果对比表](/assets/images/20260528_paper_accepted_fse_2026/img-03.webp)

△图二 pPatch与基线工具在Linux内核unpatching任务上的效果对比

为了验证方法的通用性，论文还将 pPatch 用于 MAGMA 中的用户态程序实验。在 138 个用户态漏洞上，pPatch 最终有 72 个结果通过人工确认，而 gnuPatch-F3 为 50 个。这意味着 pPatch 能自动生成 MAGMA 中超过一半的 ground-truth unpatch，并比 gnuPatch 多完成 15.9% 的人工确认结果。

在基准构建方面，pPatch 进一步生成了 KVulnBench：一个面向 Linux kernel 的、由真实历史漏洞自动构建并验证的漏洞基准。论文基于 187 个已验证漏洞构建数据集，并将其中 157 个漏洞合并到同一个 Linux v6.6.70 内核镜像中，覆盖 78 个内核子系统和 7 类 CWE；此外，作者还构建了一个包含 78 个 UAF 漏洞的专项基准。

为了展示 KVulnBench 的实际价值，论文进一步用它评测了多类内核安全工具。结果显示，Syzkaller-unSeeded 在 100 个代表性漏洞中发现 37 个，Syzkaller-Seeded 发现 35 个，Healer 发现 12 个；SyzDirect 在 30 个定向目标中发现 14 个。静态分析工具整体表现更保守：Smatch 发现 1 个，Coccinelle 未发现，面向内核的 CodeQL 查询发现 9 个。

总体来看，这组实验给出的结论比较完整：pPatch 不只是一个单点 unpatch 工具，它可以把真实历史漏洞较系统地迁移到新版本，并形成可重复、可扩展、可验证的基准。更重要的是，KVulnBench 的后续评测也说明，该基准能够区分不同安全工具的能力边界，为后续内核 fuzzing、静态分析和自动修复等研究提供更接近真实场景的测试平台。

**这项工作的意义**

pPatch 的价值不只是“自动撤回补丁”。更重要的是，它给 Linux 内核这类快速演化的大型系统提供了一种更可扩展的漏洞基准构建方式。过去，真实漏洞基准往往依赖大量人工分析；而 pPatch 试图把历史漏洞、现代代码版本、PoC 验证和多漏洞合并串成自动化流水线，让安全工具评测更接近真实场景。论文也指出，KVulnBench 可用于评估 fuzzing、静态分析、自动程序修复、热补丁、安全缓解机制、sanitizer 等多类工具。

简单来说，pPatch 让研究者可以更系统地回答一个问题：面对真实出现过的内核漏洞，我们的安全工具到底能发现多少、多久能发现、在哪些类型上容易失手？

**论文信息**

**论文题目** pPatch：Automated Vulnerability Unpatching

**会议** ACM International Conference on the Foundations of Software Engineering，FSE 2026

**作者** Tianyi Jing, Pengyu Ding, Meng Xu, Yinhao Hu, Zheng Yu, Dongliang Mu

**论文** [https://mudongliang.github.io/files/papers/PPATCH\_FSE\_final.pdf](https://mudongliang.github.io/files/papers/PPATCH_FSE_final.pdf)

**代码与数据 相关工作已经开源在**

[https://github.com/OS3Lab/pPatch](https://github.com/OS3Lab/pPatch)

[https://github.com/OS3Lab/pPatch\_partner](https://github.com/OS3Lab/pPatch_partner)

更多论文细节，欢迎阅读原文
