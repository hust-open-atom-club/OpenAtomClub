---
title: "RustSBI：安全可靠的引导程序解决方案"
layout: splash
excerpt: "2024-11-28"
date: 2024-11-28
source_url: "https://mp.weixin.qq.com/s/ABfLr9gQzrzQ0Iw0qk6AvQ"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

## RustSBI：100% Rust RISC-V 引导程序环境

**RustSBI开源社区**专注于开发和维护 RustSBI 安全引导程序，旨在为教学、科研和产业界提供性能指标优异、安全性高的引导程序，可完成安全引导、内核调试和可信环境等多项功能。

RustSBI 适用于裸机固件、虚拟化软件和模拟器的开发工作，具有大模型 Agent 项目模块，可有效提升系统软件开发者的开发效率。RustSBI 已被 RISC-V 国际标准收录为 RISC-V SBI 接口的参考实现，其实现编号为 4。

RustSBI 不仅支持多种国产 RISC-V 平台，而且在教育和科研领域得到广泛应用，被纳入以清华大学为首多所高校的教学课程内容，并在全国大学生计算机系统能力竞赛中被广泛采用。RustSBI 积极推动社区建设和国际合作，与多个科研机构和企业建立了合作关系，共同推进开源生态的发展。RustSBI 以其技术创新和广泛应用，为国产软硬件的自主可控和信息安全贡献了重要力量。

## RustSBI 实现与模块组成

RustSBI 社区维护着以 RustSBI 安全引导程序为主的各个开源项目。截至 2024 年 11 月，RustSBI 在 RISC-V 生态系统中扮演着举足轻重的角色，其整体架构图如下所示。

![RustSBI 生态整体架构图，按应用层与基础包层展示各类引导程序、运行环境和芯片支持包](/assets/images/20241128_rustsbi_safe_reliable_bootloader/img-01.webp)

RustSBI 主要的功能模块有：**根基础服务和技术标准模块、国产处理器平台支持模块、国内外操作系统引导支持模块、可信环境和固件调试模块。** 项目以开源形式组织，应用范围涵盖裸机固件、虚拟化软件和操作系统内核。

## 根基础服务和技术标准模块

本模块以信任根级别的安全性要求，实现 SBI 固件需求的抽象功能、运行环境、标准数据结构和算法等功能组件， 以供安全地启动和支持操作系统运行，并参与相关国际标准的制定工作，且基于大模型技术提供引导程序开发的辅助功能，减轻社区成员的工作负担。

**涉及的主要项目：**

- 算法和操作系统支持包（[https://github.com/rustsbi/rustsbi](https://github.com/rustsbi/rustsbi)）
- RustSBI Agent 大模型智能助手（[https://github.com/rustsbi/agent](https://github.com/rustsbi/agent)）

## 国产处理器平台支持模块

模块实现安全的组件化驱动和运行环境等部件，基于国产处理器平台开发，为国内产品级引导程序的安全性提供技术基础。

**涉及的主要项目 ：**

- 博流公司芯片引导程序（[https://github.com/rustsbi/bouffalo-hal](https://github.com/rustsbi/bouffalo-hal)）
- 全志公司芯片引导程序（[https://github.com/rustsbi/allwinner-hal](https://github.com/rustsbi/allwinner-hal)）
- 快速中断功能支持包（[https://github.com/ydrMaster/fast-trap](https://github.com/ydrMaster/fast-trap)）

## 国内外操作系统引导支持模块

模块实现引导程序和内核产品间的衔接兼容功能，实现内核的可信分发并降低分发成本，定制化支持引导国产可控内核，也兼容国际常用的引导程序标准。

**涉及的主要项目 ：**

- Oreboot 引导程序（[https://github.com/oreboot/oreboot](https://github.com/oreboot/oreboot)）
- 国产芯片固件静态分析模板（[https://gitee.com/rustsbi/010-editor-scripts](https://gitee.com/rustsbi/010-editor-scripts)）

## 可信环境和固件调试模块

本模块提供统一、良好的可信环境支持和调试服务，提高固件承载国产系统整体产品的安全性，落地实现研究界前沿的安全固件功能设计，服务于国内科研团队的成果转化工作。

**涉及的主要项目 ：**

- RustSBI 原型设计系统（[https://github.com/rustsbi/prototyper](https://github.com/rustsbi/prototyper)）
- RustSBI QEMU 支持包（[https://github.com/rustsbi/rustsbi-qemu](https://github.com/rustsbi/rustsbi-qemu)）
- RustSBI K210 支持包（[https://github.com/rustsbi/rustsbi-k210](https://github.com/rustsbi/rustsbi-k210)）
- RustSBI D1 支持包（[https://github.com/rustsbi/rustsbi-d1](https://github.com/rustsbi/rustsbi-d1)）

## 社区建设

## 团队组成

截至 2024 年 11 月，RustSBI 团队由两个核心小组构成：**开发小组和维护者**与**咨询团队**。

**开发小组**由 15 位成员，他们被划分为硬件支持组、发行版组和大模型组。这些成员是社区中积极参与RustSBI开源项目和产业合作项目的稳定开发者。

**维护者与咨询团队**则由19位成员组成，他们分别来自国内外的高等学府和知名产业界公司。维护者与咨询团队为RustSBI 的各个开源仓库提供坚实的技术咨询支持，并负责审核社区提交的代码合并请求。

RustSBI 团队的成员背景多元，他们来自华中科技大学、西北工业大学等顶尖高校以及产业界知名企业，为 RustSBI 提供了坚实的技术后盾。

## 社区影响力

RustSBI 社区自创建以来，在学术界、产业界均获得了大量关注，在国内外已经形成了一定规模的影响力。

### 开源项目关注度指数

以下表格列出 RustSBI 项目主要模块的关注度指数。

| 项目模块 | 星标数 | 关注者数 | 互动讨论数 | 项目被分叉数 | 参与贡献者数 | 生态项目依赖 |
| --- | --- | --- | --- | --- | --- | --- |
| RustSBI | 1050 | 18 | 12 | 94 | 21 | 533 |
| Prototyper | 6 | 2 | 26 | 7 | 5 | - |
| RustSBI-QEMU | 129 | 3 | 22 | 31 | 10 | - |
| RustSBI-K210 | 36 | 2 | 10 | 12 | 4 | - |
| RustSBI-HPM | 7 | 5 | 8 | 2 | 3 | - |
| Bouffalo-HAL | 7 | 1 | 7 | 4 | 22 | 1 |
| Allwinner-HAL | 5 | 1 | 17 | 7 | 7 | 2 |
| Sophgo-HAL | 5 | 1 | 6 | 3 | 3 | 0 |
| Agent | 3 | 3 | 6 | 4 | 5 | - |
| 010-editor-scripts | 11 | 2 | 13 | 10 | 11 | - |
| RustSBI Tutorial | 39 | 1 | 1 | 4 | 1 | - |
| serde-device-tree | 21 | 1 | 8 | 2 | 3 | 1 |

\*二进制包不适用生态依赖时， 以“-” 表示。

### 教育、学术、产业界影响力

RustSBI 重视教育、科研领域的国产引导程序固件应用场景。RustSBI 项目已获 6 篇学术论文引用\[1\]\[2\]\[3\]\[4\]\[5\]\[6\]，其中包含1 篇 CCF A 类论文\[1\]和 1 篇 CCF 中文 A 类论文\[2\]。RustSBI 已被纳入清华大学等多家高校本科操作系统实验课程的教学内容。在全国大学生系统能力竞赛操作系统赛中，60%的全国一等奖赛队使用 RustSBI 作为参赛系统的引导程序。除此之外，RustSBI 支持嘉楠勘智、全志、先楫和香山 NEMU 等多款国产 RISC-V 平台，并为有关国产平台裸机 Rust 和嵌入式 Rust 支持包的开发工作贡献力量。RustSBI 社区希望到 2026 年与国内外芯片厂商及调试设备厂商深化合作，推动裸机开发的开放性。

## 社区活动

RustSBI 社区重视与社区及开发者的深入交流，并致力于培养新一代的开源人才。为此，积极发起并参与了多项线上和线下的开源活动，旨在促进技术交流和知识共享。通过这些活动，RustSBI 团队不仅加强了与社区的联系，也为开源领域注入了新鲜血液，推动了开源文化的发展。

### 参与活动

近年来，RustSBI 社区积极参与各种国内外的开源会议，在 全球开源创新大会（GOSIM）发表演讲 1 次，中国 Rust 开发者大会（RustCC）发表演讲 3 次， 并在北京、上海、武汉和深圳等城市参与各个本地化开源社区的交流活动，下面是 RustSBI 社区部分活动记录。

- **RustSBI 社区成员董庆受邀任“2024 年全球开源创新大会（GOSIM） ” 会场主持人**

    ![GOSIM 会场中担任主持人的社区成员坐在“主持人”席位前](/assets/images/20241128_rustsbi_safe_reliable_bootloader/img-02.webp)
- **RustSBI 创始人洛佳受邀担任 2024 Rust China Conf 大会会场主持人**

    ![Rust China Conf 2024 现场，演讲者手持话筒发言](/assets/images/20241128_rustsbi_safe_reliable_bootloader/img-03.webp)
- **下面是 RustSBI 社区成员近年主要发表演讲记录**

| 演讲者 | 演讲标题 | 会议名称 | 地点 | 日期 |
| --- | --- | --- | --- | --- |
| 邢志昂 | RustSBI Prototyper 简介 | 华科开放原子开源社区 | 在线 | 2024年11月 |
| 洛佳、董庆 | 让我们试试 RustSBI! | GOSIM (全球开源创新大会) | 北京 | 2024年10月 |
| 洛佳 | 面向产业需求的 RustSBI引导程序方案 | Rust OSDev Meetup | 北京 | 2024年7月 |
| 董庆 | SyterKit的 Rust移植与RustSBI生态适配 | 华科开放原子开源社区 | 湖北武汉 | 2024年5月 |
| 洛佳 | RustSBI原型设计系统的设计与实现 | 华科开放原子开源社区 | 湖北武汉 | 2024年5月 |
| 洛佳 | 动态设备的生成宏SBI实现 | RustSBI开源社区 | 在线 | 2024年5月 |
| 洛佳 | RustSBI的开源活动与发展 | 武汉Linux用户组(WHLUG)社区 | 湖北武汉 | 2024年3月 |
| 朱俊星 | 开源之旅：从学生到核心贡献者 | LLUG武汉 | 湖北武汉 | 2024年1月 |
| 洛佳 | 组件化驱动、ROM运行环境与RustSBI | 第三届中国Rust开发者大会 | 上海 | 2023年6月 |
| 洛佳 | RustSBI 0.3.0新版本发布会 | rCore开源社区 | 在线 | 2022年11月 |
| 洛佳 | 嵌入式Rust与RustSBI固件设计 | 第二届中国Rust开发者大会 | 在线 | 2022年7月 |
| 洛佳 | 安全孤岛RustSBI固件设计简明指南 | rCore开源社区 | 在线 | 2022年4月 |
| 洛佳 | RISC-V引导程序环境：应用与规范 | 泰晓科技Linux开源社区 | 在线 | 2022年4月 |
| 洛佳 | 非对称多核处理器的RustSBI实现 | 中科院软件所PLCT实验室 | 在线 | 2022年1月 |
| 洛佳 | RustSBI的多核管理和复位模块 | rCore开源社区 | 在线 | 2021年11月 |
| 洛佳 | RustSBI的设计与实现 | 操作系统竞赛研讨会 | 北京 | 2020年12月 |
| 洛佳 | Rust语言与嵌入式开发 | 首届中国Rust开发者大会 | 广东深圳 | 2020年12月 |
| 洛佳 | Rust语言与RISC-V操作系统 | 鹏城实验室 | 广东深圳 | 2020年8月 |

### 活动组织

RustSBI 社区积极投身于组织开源活动，旨在培育新一代开源人才，促进知识交流，并努力消除信息壁垒。通过这些活动，社区不仅推动了开源文化的传播，也为开源生态系统的可持续发展注入了活力。

#### 开源工坊系列活动

RustSBI 社区在华中科技大学网络空间安全学院与华中科技大学开放原子开源俱乐部的支持下，积极推动开源文化的传播与实践。在华中科技大学校园内，社区成功举办了一系列开源工坊活动，致力于培养开源人才和促进技术交流。截至 2024 年 11 月，开源工坊系列活动已连续举办了 22 届，成为了社区交流和人才培养的重要平台。

在开源工坊中，同学们可以面对面地交流学习，并且直接为开源社区项目提交贡献。工坊会特别邀请 RustSBI 社区的项目开发者和贡献者，负责设计任务并提供实时的指导，打造“现场演示、现场实践、现场审核”的完整流程。这一方式帮助新手快速熟悉开源项目的代码库、开发流程和贡献规范，从而在实践中获得宝贵经验并提升技术能力。

![开源工坊活动现场合影，参加者围坐桌旁，背景可见“开源工坊”海报](/assets/images/20241128_rustsbi_safe_reliable_bootloader/img-04.webp)

![开源工坊现场，同学们围桌而坐用笔记本电脑动手实践](/assets/images/20241128_rustsbi_safe_reliable_bootloader/img-05.webp)

\<\<\< 左右滑动见更多 \>\>\>

#### 开源操作系统训练营系列活动

RustSBI 社区与华中科技大学开放原子开源俱乐部及清华大学开源操作系统训练营携手合作，共同举办了丰富多彩的线上线下开源活动。这些活动不仅推动了开源文化的交流与发展，也为培养开源人才提供了平台。以下是活动的详细概况：

活动内容涵盖线上与线下两个维度：

- **线上活动**主要为技术学术讲座，这些讲座吸引了全国各地高校学生和产业界人士的积极参与。截至2024年11月，技术讲座已成功举行五期，嘉宾阵容来自 Asterinas、DragonOS、RROS、eunomia-bpf 等知名开源社区的专家。

![开源操作系统训练营华科线上宣讲第四期海报，嘉宾为邢志昂与姜剑峰](/assets/images/20241128_rustsbi_safe_reliable_bootloader/img-06.webp)

![开源操作系统训练营华科线上宣讲第五期海报，嘉宾为山宇轩](/assets/images/20241128_rustsbi_safe_reliable_bootloader/img-07.webp)

\<\<\< 左右滑动见更多 \>\>\>

- **线下活动**则涵盖了技术沙龙和开源操作系统训练营课程学习。武汉地区的高校学生，如武汉大学和华中科技大学的学生，积极参与课程学习，现场交流开源操作系统训练营的课程内容，助力同学们顺利完成课程。技术沙龙则与其他社区联合举办，例如与 deepin、RWKV社区共同策划的 WHLUG 与 RWKV 校园行活动，进一步促进了开源文化的交流与合作。除此之外，社区成员还会不定期组织同学们参与开源活动，如 Linux 中国开发者大会。

    ![社区成员在 Linux 内核开发者大会展板前的合影](/assets/images/20241128_rustsbi_safe_reliable_bootloader/img-08.webp)

## 社区合作

RustSBI 社区积极拓展与其他社区的沟通与合作，主动提供代码贡献和审核反馈，与合作伙伴携手共建一个安全、稳定的软件生态集群。以下是部分合作记录：

| 合作团队 | 合作成效 | 资料链接 |
| --- | --- | --- |
| 清华大学 rCore团队 | 共同举办 rCore线下活动训练营和线上宣讲活动；RustSBI纳入清华大学“操作系统实验”课程教学内容 | rCore Tutorial Book (rCore操作系统教程)360-alpha版本 [7] |
| 北京邮电大学RROS团队 | 就星地一体化生态共建与人造卫星平台引导方案达成初步合作共识，携手构建完整的Rust可信基，进而打造独立、自主、可控的操作系统 | 北京邮电大学官方新闻稿《[面向下一代卫星平台 北邮人再获突破!](https://mp.weixin.qq.com/s/GsEL8E-n3jk4VAoTzWvkAw)》 |
| 中国科学院软件研究所 | 与软件所就RISC-V生态达成合作，共同培养国内RISC-V开源开发人才 | ["开源之夏"活动](https://summerospp.ac.cn/org/orgdetail/659abd4f-ab65-4e41-9ba1-6824cefc1e0c?lang=zh) |
| 龙芯团队 | 共建龙芯latx架构下的RISC-V二进制翻译固件支持包。 | - |
| 香山Nemu团队 | 与RustSBI项目共同建设RustSBI的Nemu支持包，以促进微架构模拟器Nemu的发展，更好服务于我国国产微架构的开发进程。 | - |

## 展望

RustSBI 一直致力于打造安全可靠的引导程序解决方案。面向未来，RustSBI 社区将持续投身于技术创新和上下游开源生态的构建，向产业、研究和教学界提供完整的引导程序产品。我们计划加强与全球芯片制造商及调试设备供应商合作，促进裸机开发的开放性和透明度，进一步扩大 RustSBI 、Rust 系统软件在全球范围内的影响力。期望到 2026 年，我们能与更多合作伙伴携手，共同推动航空航天、医疗生物和物联网等关键领域 Rust 系统软件开源生态的繁荣发展。

RustSBI 社区将不断举办多元化的开源活动，如技术讲座、开源工坊和训练营等，这些活动旨在培养开源人才、推广开源文化，并鼓励产品思维和技术创新。同时，我们也将积极拓展国际合作，通过参与国际开源会议和技术交流，与世界各地的学术团队和产业界公司积极沟通，将 RustSBI 的技术和服务带给全球更广泛的用户群体。

以开放和合作的姿态，RustSBI 社区将继续推动开源项目向前发展，为全球开发者提供更安全、更高效的 RISC-V 引导程序解决方案，并支持国产软硬件的发展。随着技术的不断进步和社区的持续壮大，RustSBI 的未来充满了无限可能，正如星辰大海般广阔无垠。

## 致谢

- 感谢华中科技大学开放原子开源俱乐部与华中科技大学网络空间安全学院的大力支持
- 感谢清华大学开源操作系统训练营和中国科学院软件所等合作单位的大力支持
- 感谢参与项目的所有贡献者。参与项目的小组长有：硬件支持组组长——华中科技大学朱俊星同学，发行版组组长——西北工业大学邢志昂同学，大模型组组长——华中科技大学马铭芮同学。
- 感谢无数的社区贡献者，尤其是：@andelf、@tkf2001、@dramforever和@cyrevolt（Daniel Maslowski）等社区伙伴们
- 感谢以实际行动支持 RustSBI 项目的公司们，包括深圳矽速科技、南京博流、上海先楫半导体、珠海全志科技和重庆鹿仔科技公司

## 引用

## 获得的学术论文和出版物引用

\[1\] Kuhne, Mark, Stavros Volos, and Shweta Shinde. "Dorami: PrivilegeSeparating Security Monitor on RISC-V TEEs." arXiv preprint arXiv:2410.03653 (2024). （注：USENIX Security 2025 paper， CCF A 类）

\[2\] 杨攀, 董攀, 江哲, & 丁滟. (2023). 基于分层软总线的新型通用操作系统结构模型. 软件学报, 1-18.（注：CCF 中文 A 类期刊）

\[3\] Hämäläinen, Roni, Henri Lunnikivi, and Timo Hämäläinen. "Memory Mapped I/O Register Test Case Generator for Large Systems-on-Chip." 2023 IEEE Nordic Circuits and Systems Conference (NorCAS). IEEE, 2023.

\[4\] Yang, Jinyu, et al. "A RISC-V On-chip Operating System Based on Rust."2023 9th International Conference on Computer and Communications (ICCC). IEEE, 2023.

\[5\] Chen, Weijie, et al. "ReminISCence: Trusted Monitoring Against Privileged Preemption Side-Channel Attacks." European Symposium on Research in Computer Security. Cham: Springer Nature Switzerland, 2024.

\[6\] Liu, Guojun, Jili Huang, and Xiaoyan Liu. "An OS Kernel Based on RISC-V Architecture." International Conference on Computer Science and Educational Informatization. Singapore: Springer Nature Singapore, 2023.

## 参考资料

\[7\][https://rcoreos.cn/rCore-Tutorial-Book-v3/](https://rcoreos.cn/rCore-Tutorial-Book-v3/) "rCore Tutorial Book (rCore操作系统教程)360-alpha版本"
