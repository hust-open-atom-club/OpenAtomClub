---
title: "喜报｜俱乐部师生论文获CCF-A类安全顶会 IEEES&P录用"
layout: splash
excerpt: "2026-05-22"
date: 2026-05-22
source_url: "https://mp.weixin.qq.com/s/oG_Vi5n26k4ay2ByULf9OQ"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

本周，2026 年 IEEE Symposium on Security and Privacy（IEEE S&P）在美国旧金山召开。作为计算机安全与数据隐私领域的顶级会议之一，IEEE S&P 已连续举办 46 届，被誉为安全领域“四大顶会”之一，同时也是中国计算机学会推荐的 A 类国际学术会议（CCF-A）。本届会议共收到 1995 篇投稿，最终录用 253 篇，录用率仅为 13%，展示了全球信息安全研究的最新成果。

本期介绍华中科技大学网络空间安全学院联合美国宾夕法尼亚州立大学、佐治亚大学团队的 IEEE S&P 2026论文《Stop Starving or Stuffing Me: Boosting Firmware Fuzzing Efficiency with On-demand Input Delivery》论文由华科大开源俱乐部指导老师**周威老师**指导，俱乐部**申珊靛**同学为第一作者，**赵柯名**同学为学生第二作者。

![论文《Stop Starving or Stuffing Me》标题与作者信息](/assets/images/20260522_paper_accepted_ieee_sp_2026/img-01.webp)

**固件模糊测试中被忽略的输入问题**

嵌入式设备广泛应用于关键基础设施，但其固件中大量使用开源组件，容易产生安全漏洞。模糊测试（Fuzzing）是当前主流的自动化漏洞检测方法。然而，与普通软件不同，嵌入式固件的输入往往通过**外设中断异步接收**，导致固件接受输入时机和长度不确定。

然而，现有固件模糊测试通常忽略输入的时机与长度问题，周期性或随机地向固件传入数据，可能出现两种情况：

1. 输入过多：短时间接收大量数据，固件处理不完，造成数据浪费。
2. 输入过少：无法触发处理逻辑，影响漏洞检测效率。

举例来说，对同一固件在不同输入时机（t1,t2,t3,t4）下传入相同 1000 字节数据，如下图所示，结果会显著不同：

- 方案 1：两个时间点各输入 500 字节，部分输入点未被触发，覆盖率低。
- 方案 2：分三次输入 500、300、200 字节，覆盖率有所提高，但仍有输入点未命中。
- 方案 3：三次输入 100、500、400 字节，覆盖所有输入点，代码覆盖率和漏洞触发概率均提升。

![三种输入时机与长度方案在不同时刻的数据量及覆盖率对比](/assets/images/20260522_paper_accepted_ieee_sp_2026/img-02.webp)

可见，输入时机和长度直接影响模糊测试效果。若采用简单的周期性或随机输入方案，很可能无法发挥模糊测试的最大效益。

### 核心发现

通过对大量物联网固件分析，作者团队发现固件输入处理具有以下特征：

1. 中断服务，输入暂存：外设数据通过中断服务程序（ISR）存入固定长度环形 buffer，若未及时处理，新数据会覆盖旧数据。
2. 外设重置，输入清理：固件初始化或重置时，会丢弃中断缓冲中的数据。
3. 输入可用性与最小长度检查：主任务函数会检查 buffer 中数据是否可用及是否满足最小长度要求。
4. 可变输入处理需求：固件对不同时间、不同上下文的输入有不同处理逻辑。

基于此，理想输入策略包括：

- 正确时机：在固件进行可用性检查且 buffer 未被重置时输入，避免固件无可用数据（P4）或者数据浪费（P2）
- 合适长度：下限满足最小长度要求，避免固件长时间等待输入（P3），上限不超过 buffer 容量，避免覆盖未处理数据（P1）。

作者对现有的SOTA工具进行了调研，发现其均无法全部解决这些问题：

![现有模糊测试工具的输入时机、长度及问题对比表](/assets/images/20260522_paper_accepted_ieee_sp_2026/img-03.webp)

## FIDO：按需输入框架设计

为实现高效的固件模糊测试，团队设计了 **FIDO**（Fuzzing Input Delivery Optimizer），如下图所示，作为模糊测试前后端的增强扩展，通过感知固件“输入使用意图”实现按需输入（On-demand Input Delivery）。

![FIDO 总体架构及 S1—S3 组件与输入分发流程](/assets/images/20260522_paper_accepted_ieee_sp_2026/img-04.webp)

核心组件主要包括：

### S1：CRP 输入处理流程映射

根据固件输入处理流程，关键操作定义如下：

- 可用性检查(CA). 固件会在主任务函数中检查 中断buffer 是否有未处理的数据，并可能进行最小长度检查（CL）。
- 输入读取(R). 固件在ISR 低层读取外设数据（RP）存入 buffer，在主任务读取 buffer 数据（RB）。
- 输入处理 (P). 固件主逻辑处理数据，影响分支跳转和代码覆盖。

从而，固件中不同的输入处理流对应不同的关联CRP操作的子控制与数据流图。FIDO根据CRP操作之间的控制和数据依赖关系，如下图所示，快速定位固件中所有输入通道的可用性检查点作为**理想输入时机点（DP）**。

![CRP 操作间的控制与数据依赖，可用性检查被标为理想输入时机点](/assets/images/20260522_paper_accepted_ieee_sp_2026/img-05.webp)

### S2 长度推断

FIDO 通过动态不断增长输入长度，持续监控固件执行情况来确定输入长度的上下限，如下图所示。

![输入长度上下限推断过程：下限 8、上限 127](/assets/images/20260522_paper_accepted_ieee_sp_2026/img-06.webp)

1. 输入下限：当输入长度可确保触发输入处理逻辑（P），而非停留在可用性检查（C）。
2. 输入上限：当固件从buffer读取数据长度（RB）首次小于外设读取输入长度（RP）。

### S3 输入数据分发

FIDO 根据多流输入的数量和频率，预留每个通道基础数据长度，再动态分配剩余数据，确保每个输入通道在执行时都有可用数据，否则可能如下图（左）所示，导致部分输入流（DP）无法分配到数据。

![数据调度前后各 DP 节点分配的数据量对比](/assets/images/20260522_paper_accepted_ieee_sp_2026/img-07.webp)

## 实验评估

在 20 多个真实设备固件上测试，FIDO 显著提升了模糊测试能力：

- 覆盖率提升：相比原生模糊测试，FIDO 对 Fuzzware 提升 +115%，MULTIFUZZ +54%，Semu +19%。部分模糊测试覆盖率对比图如下：

    ![FIDO 与基线工具在多个固件上的基本块覆盖率曲线](/assets/images/20260522_paper_accepted_ieee_sp_2026/img-08.webp)
- 漏洞挖掘能力提升：通过更精确的输入时机和长度分配，发现 Zephyr、Mbed OS 等物联网设备固件广泛使用的开源系统中的 5 个漏洞，同时大幅缩短漏洞触发时间，提高漏洞触发频率。

    ![FIDO 相比各模糊测试器的崩溃数量、发现速度及漏洞数对比](/assets/images/20260522_paper_accepted_ieee_sp_2026/img-09.webp)
- 消融实验验证：验证了 S1、S2、S3 三个模块的有效性。

实验结果表明，FIDO 能显著提升固件模糊测试效率，具有明确实用价值。

## 论文和开源仓库信息

> Shandian Shen, Wei Zhou, Keming Zhao, Peng Liu, Chung Hwan Kim, and Le Guan. Stop Starving or Stuffing Me: Boosting Firmware Fuzzing Efficiency with On-demand Input Delivery. In Proceedings of the 47rd IEEE Symposium on Security and Privacy, 2026.

论文: [https://www.computer.org/csdl/proceedings-article/sp/2026/606500c695/2geEWr9XMXu](https://www.computer.org/csdl/proceedings-article/sp/2026/606500c695/2geEWr9XMXu)

工具开源仓库: [https://github.com/IoTS-P/FIDO](https://github.com/IoTS-P/FIDO)
