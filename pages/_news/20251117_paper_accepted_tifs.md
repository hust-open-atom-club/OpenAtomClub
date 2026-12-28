---
title: "论文发表 ｜ 俱乐部师生论文获TIFS录用"
layout: splash
excerpt: "2025-11-17"
date: 2025-11-17
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247488145&idx=1&sn=5c8c5b7706fb9f32e235c0af73ee9a19&chksm=c0d433eab82472e8ad7dee9eadcd76654d30641469e61e5a227d032f8e41ddaf4e2ddecb6975&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

![IEEE Transactions on Information Forensics and Security 期刊标识](/assets/images/20251117_paper_accepted_tifs/img-01.webp)

“IEEE信息取证与安全汇刊”（IEEE Transactions on Information Forensics and Security, TIFS）是IEEE信号处理学会主办网络与系统安全领域的国际顶级期刊，专注于信息取证、多媒体安全、生物识别、密码学与隐私保护等前沿方向，位列中科院一区与CCF-A类，是信息安全与信号处理交叉领域的权威期刊。

本期，由华中科技大学网络空间安全学院联合北京大学、美国乔治梅森大学、阿里巴巴集团、武汉金银湖实验室等单位合作完成的学术论文《More Granular, Less Trust: Enforcing Intra-Process Isolation with Arm CCA in an Untrusted Management Environment》已被IEEE TIFS正式录用。论文由华科大开源俱乐部指导老师**王杰**、**周威**老师共同指导，**刘士琦**同学为第一作者，俱乐部骨干、R² SIG成员、RustSBI项目负责人**蒋周奇**同学为共同一作。

### 论文简介

随着机密计算（Confidential Computing）的快速发展，越来越多安全敏感的应用被部署在云端虚拟化环境中。然而即使使用诸如Intel TDX、AMD SEV或Arm CCA等机密计算技术，操作系统（OS）在敏感应用内部仍然拥有过高权限，一旦遭到入侵，就可能窃取用户应用中的密钥、隐私数据等敏感信息。因此，如何在不可信的管理环境中实现更细粒度的进程内隔离，成为机密计算领域尚未解决的重要挑战。

因此，本工作提出了CCAegis，这是迄今**首个基于Arm Confidential Compute Architecture（CCA）架构的细粒度进程内隔离系统**，能够在完全不可信的操作系统环境中，仅依托可信的安全固件，实现对应用内部秘密数据的强隔离保护。

CCAegis的核心思想是利用Arm CCA中的Granule Protection Table（GPT）机制，结合静态分析和编译期程序分区技术，将应用中涉及敏感数据的函数自动划分到隔离域中，并在函数边界插入基于Secure Monitor的权限切换指令，实现高效的权限管理和执行隔离。与此同时，CCAegis在不可信操作系统与可信根世界（Root World）之间引入影子页表和安全系统调用封装机制，有效阻断了内存窃读、Iago攻击、恶意DMA等复杂威胁。

具体来说，**本文提出一种结合固件安全机制与静态分析的隔离方案**。整体思路如下:

- 在特权软件完全可能被攻陷的前提下，利用固件提供安全保护。
- 安全机制在固件中实现，可防御 Iago 攻击（即通过操纵系统调用返回值破坏安全的攻击方式）。
- 为进一步防御进程内攻击，本文聚焦于密码学应用,通过静态分析精确识别机密信息的流向（基于人类专家的少数标注），仅允许特定安全代码访问机密数据。对应的项目架构分为两部分：编译期分析与插桩、运行时固件保护。

## 编译时分析与插桩

在已有工作的基础上，本文提出Taint IR ——一种专门面向指向分析与污点分析的中间表示（IR）指令集,用于支持上下文敏感的静态分析。与传统的 Andersen 与 Steensgard 算法相比，Taint IR 在设计中引入字节级索引（Byte Indexing）机制，使污点传播的粒度从变量级细化到字节级，从而显著提高了分析的精确度。基于 Taint IR，本文实现了 CCAegis-Compiler，包括 LLVM IR 到 Taint IR 的转换、基于 Taint IR 的污点分析,以及将分析结果以插桩形式回写到 LLVM IR 的完整流程。

![本文提出的Taint IR指向分析约束公式](/assets/images/20251117_paper_accepted_tifs/img-02.webp)

本文提出的Taint IR指向分析约束公式

Taint IR指令集共定义 9 条指令，其中指向分析子集包含 7 条指令，污点分析子集包含 2 条指令。依托字节索引提供的精细化索引信息，本文改进了Andersen算法的约束生成与污点传播策略，在保持健壮性的前提下降低了误报率，即算法优先保证安全性，将不确定情形统一视为潜在风险。为确保插桩代码的安全性，编译器在插桩阶段强制消除安全代码块向外的控制流跳转。经过对指令级、基本块级和函数级保护方案的对比实验，最终确定采用函数级安全单元作为隔离粒度，以在安全性与性能之间取得平衡。

## 基于固件的运行时保护

本部分基于Arm CCA的GPT机制实现。核心思想是：由固件直接管理并保护应用层代码与数据段的内存访问权限，在假设特权系统软件（如内核、虚拟化软件和Arm专属的安全世界等）可能被完全攻陷的情况下，仍能保持应用的安全性。当用户态程序需要访问受保护的机密区域时，它通过操作系统驱动向安全固件发起请求。固件随后动态重新配置GPT表项，以开启或关闭对应安全内存的访问权限；而非安全内存始终保持可访问状态，以保证系统可用性。

在此基础上，固件保护机制还包括多个关键部分：

- 安全上下文切换，确保在不同安全域之间切换时寄存器与堆栈信息不会泄露；
- 安全 I/O 通道，由固件控制外设访问路径，防止数据在传输过程中被截获或篡改；
- 安全密钥生成与管理，密钥的创建与存储完全在可信固件内完成；
- 多核系统支持，在多处理器环境下保持安全域配置与访问权限的一致性。

![CCAegis 的编译与隔离总架构](/assets/images/20251117_paper_accepted_tifs/img-03.webp)

CCAegis 的编译与隔离总架构

## 实验结果

![不同应用中注释的数量和时间、TCB 大小、调用门、系统调用替换以及 CCAEGIS 的编译时间结果对比](/assets/images/20251117_paper_accepted_tifs/img-04.webp)

不同应用中注释的数量和时间、TCB 大小、调用门、系统调用替换以及 CCAEGIS 的编译时间结果对比

![CCAegis 在 Nginx 上产生的吞吐成本和基线对比](/assets/images/20251117_paper_accepted_tifs/img-05.webp)

CCAegis 在 Nginx 上产生的吞吐成本和基线对比

![CCRYPT、LIBHYDROGEN 和 LIBXCRYPT 的 CCAEGIS 成本与基线对比](/assets/images/20251117_paper_accepted_tifs/img-06.webp)

CCRYPT、LIBHYDROGEN 和 LIBXCRYPT 的 CCAEGIS 成本与基线对比

相关实验表明，在主流密码库上，CCAegis隔离的运行开销仅为1.01×至1.43×，可有效抵御进程内攻击与内核级特权攻击。

该成果为未来机密计算系统的“少信任、高隔离”设计方向提供了重要启发，尤其在云端多租户隐私计算、嵌入式安全固件等领域具有重要应用潜力。

## 论文信息

> **Shiqi Liu, Zhouqi Jiang, Jie Wang, Wei Zhou, Kun Sun, Zhaohui Chen, Yulai Xie (2025). More Granular, Less Trust: Enforcing Intra-Process Isolation with Arm CCA in an Untrusted Management Environment. TIFS ’25.**

### 结语

本次论文成功发表，充分彰显了我校开放原子开源俱乐部师生团队扎实的学术功底与专业素养。我们热切期待，未来能有更多优秀科研项目依托俱乐部平台落地生根、茁壮成长，结出累累硕果。

> **「华科开放原子开源俱乐部」是一个致力于促进开源文化发展、贡献优秀开源软件的活跃社区，我们坚信开源文化的重要性，相信共同的开源目标将会使我们变得更加强大和有影响力。因此，我们积极投入人力物力开展开源操作系统社区贡献，引导学校老师学生参与开源活动，向开源社区做出自己的贡献。**

> **「RustSBI」是针对国产 RISC-V 架构的安全引导程序，性能指标优异、安全性高，可完成安全引导、内核调试和可信环境等多项功能，将获得物联网、人造卫星和服务器等关键安全领域应用。RustSBI 适用于裸机固件、虚拟化软件和模拟器的开发工作，具有大模型 Agent 项目模块，可有效提升系统软件开发者的开发效率。RustSBI已被RISC-V 国际标准收录为 RISC-V SBI 接口的参考实现，其实现编号为 4。**
