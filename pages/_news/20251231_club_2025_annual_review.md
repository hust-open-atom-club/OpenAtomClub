---
title: "回顾 ｜ 我们俱乐部的2025年度总结来了，请查收"
layout: splash
excerpt: "2025-12-31"
date: 2025-12-31
source_url: "https://mp.weixin.qq.com/s/iejg4h6biASD98dR8Vy_yg"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

**20**

**25**

![](/assets/images/20251231_club_2025_annual_review/img-01.webp)

2025 summary

岁月如梭，华章日新

2025 年

公众号粉丝数达1771

为大家带来132条精彩推送

站在岁末年初的交接点

让我们回首过往

开启新篇

**2025**

**俱乐部年度总结一览**

2025 summary

| 01 | 年度开源漏洞贡献 |
| --- | --- |
| 02 | 年度开源项目培育与贡献 |
| 03 | 年度开源竞赛 |
| 04 | 年度开源实习 |

| 05 | 年度开源活动组织 |
| --- | --- |
| 06 | 年度“开源+科研”成果 |
| 07 | 年度开源课程建设 |
| 08 | 结语 |

**2025**

**年度开源漏洞贡献**

2025 summary

本年度俱乐部持续组织同学参与提交开源项目漏洞，**共计获批 57 项**。

华科网安学院在2025年举办的第三届NVDB-CAVD杯汽车信息安全总决赛中**荣获三等奖**，邹亚龙、丁鹏宇和王俊海三名同学**获颁高危级别漏洞的原创漏洞证书**。（[第三届NVDB-CAVD杯年度总决赛](https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247486296&idx=1&sn=d7f5fdeea5a97dfb6a90403737f63efe&scene=21#wechat_redirect)）

![第三届NVDB-CAVD杯汽车信息安全年度总决赛三等奖荣誉证书](/assets/images/20251231_club_2025_annual_review/img-02.webp)

俱乐部下的L3H\_Sec团队在第八届“强网”拟态防御国际精英挑战赛的三个赛道上取得了**1个第一名，2个第三名**的好成绩。（[喜报 \| L3H\_Sec在第八届“强网”拟态防御国际精英挑战赛斩获多项佳绩](https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247488263&idx=1&sn=850dff249b093d8c7d5cb3d6e6a9ec85&scene=21#wechat_redirect)）

![颁奖典礼现场，参赛队员在“一等奖”主题背景板前合影](/assets/images/20251231_club_2025_annual_review/img-03.webp)

由慕冬亮老师指导、俱乐部成员参与的华科战队获“强网杯”全国网络安全挑战赛行业领域专项赛**车联网安全赛道二等奖，奖金五万元，**在所有高校战队中**位列第一**。（[强网论坛议程发布&俱乐部成员所在团队入围强网杯决赛](https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247488178&idx=1&sn=47ad4ebf95d70c124b9096b14b7af2e1&scene=21#wechat_redirect)）。

![强网杯·2025全国网络安全挑战赛现场，成员手持车联网安全赛道二等奖证书合影](/assets/images/20251231_club_2025_annual_review/img-04.webp)

**2025**

**年度开源项目培育与贡献**

2025 summary

**一**

**OpenSift**

OpenSift 项目通过构建科学的关键开源软件筛选体系，为关键信息基础设施软件供应链安全提供技术支撑与数据验证。该项目整体围绕 “筛选” 与 “供应链安全” 两大核心展开，目标是识别具备技术价值、行业代表性与供应链不可替代性的关键开源软件，依托筛选结果建立可信开源代码库，进而助力关键领域精准识别供应链安全风险、提升供应韧性，避免因开源软件安全隐患或供应链断裂导致的基础设施运行风险，同时为后续供应链安全管控（如漏洞追溯、依赖治理）提供基础数据与技术依据。

（项目地址：[https://github.com/hust-open-atom-club/OpenSift](https://github.com/hust-open-atom-club/OpenSift)）

**二**

**PortGPT**

PortGPT 主要针对大型开源项目（如国产操作系统基于的Linux内核）亟需的补丁自动化后向迁移（Patch Backporting），提出了一种基于大模型智能体的端到端自动化补丁后向迁移技术，基于Agentic workflow与相应工具调用，模仿专家行为实现补丁迁移。

(项目地址：[https://github.com/OS3Lab/patch-backporting](https://github.com/OS3Lab/patch-backporting))

**三**

**Robustone**

Robustone 是一个使用Rust 语言编写的反汇编引擎项目，目标是探索如何利用 Rust 的内存安全和现代语言特性，打造一个代码更清晰、可维护性更强的 Capstone 替代品，同时保持与原版 Capstone（cstool）高度兼容的接口和输出行为。

（项目地址：[https://github.com/hust-open-atom-club/Robustone](https://github.com/hust-open-atom-club/Robustone)）

**四**

**hustsync.rs**

hustsync.rs 是以 Rust 技术栈重写 tunasync 的软件镜像源和二进制镜像同步系统，在保留（兼容）原有的 tunasync 特性上实现高性能低资源部署。并利用 Rust 生态跨平台特性，使其不再局限于 x86 Linux 运行环境，为基建设施在不同 CPU 架构和不同操作系统环境选择提供新的可能。

（项目地址：[https://github.com/hust-open-atom-club/hustsync.rs](https://github.com/hust-open-atom-club/hustsync.rs)）

**五**

**RustSBI Prototyper**

RustSBI Prototyper 作为一款安全稳定的RISC-V M-mode裸机固件，已实现对十余款主流发行版与操作系统内核的标准化支持，兼容QEMU、NEMU等多款模拟器及U-Boot引导的裸机平台，并与OpenSBI动态固件协议达成二进制级兼容。此次合并有效降低多仓库协作的维护成本，用户与开发者现可通过主仓库统一获取经过充分验证的成熟方案、定制化参考实现及持续技术支持。

（项目地址：[https://github.com/rustsbi/prototyper](https://github.com/rustsbi/prototyper)）

**六**

**Vex**

Vex 是一款基于 Rust 语言构建的 QEMU 辅助管理工具，其核心设计目标是通过引入类似 Docker 的便捷操作来显著简化 QEMU 虚拟机的配置、启动及日常管理工作流。

（项目地址：[https://github.com/hust-open-atom-club/Vex](https://github.com/hust-open-atom-club/Vex)）

**七**

**Open Source Dashboard**

Open-Source-Dashboard是一个用于监控与可视化 GitHub Organization 活跃度的数据平台。系统通过GitHub GraphQL API采集数据，并以“仓库→SIG→组织”三级模型进行聚合分析，支持贡献者追踪与排行榜。前端基于 React + Vite，配合 ECharts 展示总览卡片、趋势图、多 SIG 对比等视图；后端采用 Node.js/Express，使用 PostgreSQL 存储、Redis 缓存与定时任务自动更新，并支持 CSV/Excel/PDF 等格式导出。

（项目地址：[https://github.com/hust-open-atom-club/Open-Source-Dashboard](https://github.com/hust-open-atom-club/Open-Source-Dashboard)）

**八**

**riscv-asm-analyzer**

riscv-asm-analyzer 主要针对 RISC-V 汇编代码分析的效率瓶颈，提出了一种基于静态分析与可视化交互的自动化分析辅助工具。该工具通过智能解析与IDE内快速图形化展示，帮助开发者高效理解 RISC-V 汇编指令内容。（项目地址：[https://github.com/hust-open-atom-club/riscv-asm-analyzer](https://github.com/hust-open-atom-club/riscv-asm-analyzer)）

**九**

**LKML Bot**

LKML-BOT 主要针对 Linux 内核邮件列表（LKML）及子系统邮件列表的实时监控需求，提出了一种基于智能机器人的自动化监控与通知技术方案，通过订阅机制、PATCH 卡片管理与过滤规则，实现邮件列表的智能监控、分类推送与交互式管理，帮助开发者及时跟踪内核补丁讨论与更新。

（项目地址：[https://github.com/hust-open-atom-club/lkml-bot](https://github.com/hust-open-atom-club/lkml-bot)）

**十**

**开源成果**

![“武汉市开源创新中心”授牌仪式现场，代表手持牌匾合影](/assets/images/20251231_club_2025_annual_review/img-05.webp)

[华科大开源创新研究院正式成立](https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247486542&idx=1&sn=bc0d985d9fdd30b02709f091248d2ef1&scene=21#wechat_redirect)

![开放原子开源基金会《2025年高校开源育人案例集》征集活动致谢状](/assets/images/20251231_club_2025_annual_review/img-06.webp)

开放原子开源基金会颁发的《2025年高校开源育人案例集》征集活动致谢状

![“校源行优秀社团”透明奖牌，开放原子开源基金会2025年颁发](/assets/images/20251231_club_2025_annual_review/img-07.webp)

俱乐部获2025年校源行优秀社团

![“校源行优秀指导老师奖”奖牌，获奖者为华中科技大学慕冬亮](/assets/images/20251231_club_2025_annual_review/img-08.webp)

![“校源行优秀指导老师奖”奖牌，获奖者为华中科技大学周威](/assets/images/20251231_club_2025_annual_review/img-09.webp)

![“校源行优秀指导老师奖”奖牌，获奖者为华中科技大学李珍](/assets/images/20251231_club_2025_annual_review/img-10.webp)

华科开放原子开源俱乐部慕冬亮、周威、李珍三名老师获“校源行优秀指导老师奖”

![“武汉市十大优秀开源软件项目”证书颁发仪式现场，获奖代表手持证书合影](/assets/images/20251231_club_2025_annual_review/img-11.webp)

[RustSBI 项目入选武汉市优秀开源软件项目](https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247486403&idx=1&sn=9cf33cba013f18405a7e3826cb8bbe4c&scene=21#wechat_redirect)

![内核邮件列表邮件截图，显示将慕冬亮（Dongliang Mu）加入中文文档翻译审阅者名单的 MAINTAINERS 修改](/assets/images/20251231_club_2025_annual_review/img-12.webp)

[俱乐部指导老师慕冬亮获Linux内核社区Reviewer席位](https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247486334&idx=1&sn=372e79e4b26bd08b7983615ca5b14be8&scene=21#wechat_redirect)

![2025年武汉市“优秀开源开发者”证书颁发仪式现场，获奖者手持证书合影](/assets/images/20251231_club_2025_annual_review/img-13.webp)

[俱乐部师生入选武汉市“优秀开源开发者”](https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247486866&idx=1&sn=d6e5ca656e0582d5298160d6eba7656d&scene=21#wechat_redirect)

![deepin（深度）社区“2025年度合作伙伴·高校开源推广奖”奖牌与奖杯](/assets/images/20251231_club_2025_annual_review/img-14.webp)

[获deepin（深度）社区年度合作伙伴·高校开源推广奖](https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247488400&idx=1&sn=192868ee71a887a632ab02fa6f46f72c&scene=21#wechat_redirect)

**2025**

**年度开源竞赛**

2025 summary

**一**

**2024年开源安全奖励计划**

2024年3月，在中央网信办指导下，中国网络空间安全协会会同中国互联网发展基金会、国内开源社区及全国32所高校网络安全学院共同组织实施了“开源安全奖励计划”。我们俱乐部成员在本次奖励计划中表现突出，累计获奖达**44人次**,俱乐部付才老师，李珍老师，慕冬亮老师**获评“优秀指导教师”**。（[2024年开源安全奖励计划](https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247487290&idx=1&sn=dc736a09f4cfaa0149e0dd20a613efdb&scene=21#wechat_redirect)）

![“开源安全奖励计划（2024年）”优秀学生一等奖荣誉证书，获奖者为丁鹏宇、胡崟昊、向明轩、万传浩](/assets/images/20251231_club_2025_annual_review/img-15.webp)

![“开源安全奖励计划（2024年）”优秀学生一等奖荣誉证书，获奖者为宋佳轩、曾云翔、朱文哲、王可馨](/assets/images/20251231_club_2025_annual_review/img-16.webp)

**二**

**2025年度OSCAR“开源项目及社区”**

10月28日，由中国信息通信研究院联合中国互联网协会等组织的2025年度“开源+”典型案例征集活动结果正式公布。经过初审、复试和终评的严格筛选，俱乐部**RustSBI安全引导程序**成功荣获“开源项目及社区”奖项。（[2025年度OSCAR“开源项目及社区”](https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247488015&idx=1&sn=708fb6c06c464bb9ebacd431ee4065a2&scene=21#wechat_redirect)）

![OSCAR“开源+项目及社区”颁奖现场，大屏列出 Apache Pulsar、RustSBI安全引导程序等获奖项目](/assets/images/20251231_club_2025_annual_review/img-17.webp)

**三**

**全国大学生操作系统设计赛**

由全国计算机教育研究会主办的第五届全国大学生操作系统设计赛中，俱乐部三位老师：苏曙光、慕冬亮和王杰所指导的四支学生团队荣获**一等奖1项，二等奖3项**。（[全国大学生操作系统设计赛](https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247487388&idx=1&sn=563b9489c77b53ce41899ed967df26d8&scene=21#wechat_redirect)）

![2025全国大学生计算机系统能力大赛颁奖典礼现场，参赛队员与指导老师在红色背景板前合影](/assets/images/20251231_club_2025_annual_review/img-18.webp)

四

**Rust数据结构与算法学习赛**

2024年11月至12月期间，第二届开放原子大赛--**Rust数据结构与算法训练学习赛**线上圆满举行，吸引了全国各地的高校同学参与，其中不乏清华大学、北京大学等顶尖高校的参赛选手。在本次比赛中，俱乐部成员**林观韬**同学和**邝嘉诺**同学表现优异，分别获得**三等奖**和**优秀奖**；**慕冬亮**老师获得**优秀指导教师/教练奖**。（[Rust数据结构与算法学习赛](https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247486738&idx=1&sn=01ae76d9aeae2ff7a1edff520c9765a2&scene=21#wechat_redirect)）

![“Rust数据结构与算法学习赛”三等奖荣誉证书，获奖者为林观韬](/assets/images/20251231_club_2025_annual_review/img-19.webp)

![“Rust数据结构与算法学习赛”优秀奖荣誉证书，获奖者为邝嘉诺](/assets/images/20251231_club_2025_annual_review/img-20.webp)

**2025**

**年度开源实习**

2025 summary

今年俱乐部正式启动开源实习计划，共开展两次开源实习生的招募活动。实习任务聚焦多个核心开源项目，涵盖代码开发、项目维护、技术文档撰写等多个方向，包括了开源安全工具开发、OpenHarmony开源项目贡献在内的多样化实习项目。

同时，俱乐部也积极参与“2025开源之夏”社区项目，将开源之夏项目需求与我们俱乐部核心开源项目——华中科技大学开源镜像站相结合，为广大学子提供项目实习机会。

俱乐部组织校内以及校外同学来开展开源实习，不仅仅是向外辐射俱乐部的开源影响力，更是对“武汉开源创新中心” 所提出的聚焦开源生态建设与技术落地这一政策的生动实践。（[武汉开源创新中心开源实习](https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247487506&idx=1&sn=fd088646ee3b95856877794e5af2b737&scene=21#wechat_redirect)[金银湖实验室实习](https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247486548&idx=1&sn=4c0ebd82c06caa82d130675eed79d2ee&scene=21#wechat_redirect)[2025开源之夏](https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247486710&idx=1&sn=cf178cd190f05b2e791875b345a62fe8&scene=21#wechat_redirect)）

**2025**

**年度开源活动组织**

2025 summary

**一**

**开源维护者大揭秘系列活动**

2025年1月25号俱乐部举办了开源维护者大揭秘系列的第七期宣讲活动。在此次宣讲会上，俱乐部邀请到了来自ViudiraTech社区和plos-clan社区，两个由学生组成的开源社区的开源维护者们，给大家带来关于自制操作系统相关内容的介绍。（[开源维护者大揭秘](https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247486319&idx=1&sn=a32fce58f6a98ba3b7277c8977168ebc&scene=21#wechat_redirect)）

**二**

**WHLUG线下沙龙系列活动**

2025年俱乐部继续与deepin社区合作，共同联合举办三次WHLUG线下沙龙活动，邀请到来自业界、学界的各位专家和贡献者们共同参与，为大家提供一个分享Linux相关技术 ，分享开源、开发想法的平台。（[WHLUG线下沙龙系列活动](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzkxMzUzMzIxMw==&action=getalbum&album_id=3712982890225909767#wechat_redirect)）

![WHLUG 线下沙龙系列推文列表截图](/assets/images/20251231_club_2025_annual_review/img-21.webp)

**三**

**源来喻见你系列活动**

源来喻见你系列活动是俱乐部今年推出的全新技术交流活动，一共举办了五场。活动从第一期的“如何学习操作系统”入门指导开始，逐步深入到第二、四期的具体技术社区和实时系统等专业领域，最后在第五期展示了学生团队的实践成果。活动覆盖了研究生、大学生、高中生、高校教师、行业社区领袖等群体，体现了开源社区“人人皆可参与，人人皆可贡献”的开放精神。（[源来喻见你系列活动](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzkxMzUzMzIxMw==&action=getalbum&album_id=4266325811357401094#wechat_redirect)）

**四**

**开源鸿蒙开发者大会 2025**

2025年5月24日在深圳举办的第五届开源鸿蒙开发者大会（OHDC·2025），展现了OpenHarmony生态的蓬勃活力。大会正式发布了OpenHarmony 5.1 Release版本，并宣布项目开源四年多来累计代码量已突破1.3亿行，汇聚了全球8600余名开发者，标志着该系统从“可用”向“好用”迈进。新版本聚焦手表、PC等多设备形态，在ArkUI框架、图形渲染效率与安全能力上实现重要升级。

![开源鸿蒙开发者大会 2025 展区现场，参会者围观机械臂演示](/assets/images/20251231_club_2025_annual_review/img-22.webp)

值得一提的是，我们华科开放原子开源俱乐部也派出了多名学生代表参与本次大会。与会同学深度体验了国产开源操作系统的前沿进展与技术氛围，正如一位学生代表所言：“作为学生，我们既是见证者，更是建设者——期待未来能与开源鸿蒙共同成长，让代码点亮更多可能。”此次参与也体现了俱乐部积极连接学术与产业、推动成员融入主流开源生态的努力。大会整体呈现出一场以开放、协作、共赢为核心的技术盛宴，为未来生态发展指明了方向。（[开源鸿蒙开发者大会](https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247486749&idx=1&sn=58d1db067dfd48cf802a0f633de8aea5&scene=21#wechat_redirect)）

![开源鸿蒙开发者大会 2025 现场，俱乐部师生在大会背景板前合影](/assets/images/20251231_club_2025_annual_review/img-23.webp)

**五**

**2025CCF中国开源大会**

2025年8月2日在上海西岸国际会展中心举办的CCF中国开源大会“开源教育与开源生态创新”分论坛，聚焦于开源人才培养与生态体系构建。论坛由北京大学计算机学院副院长周明辉教授领衔，汇聚了来自华中科技大学的慕冬亮副教授等顶尖高校学者。慕冬亮老师分享题为“天时地利人和：华科开源生态建设经验”的主题演讲，系统介绍了华中科技大学在开源文化建设、学生社区运营及内核贡献等方面的实践成果。（[CCF中国开源大会](https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247487213&idx=1&sn=9f6858c0d3201dbaeda9b41bfc069bb3&scene=21#wechat_redirect)）

**六**

**第17届开源开发工具大会**

2025年12月7日，第17届开源开发工具大会（OSDT2025）线上举办。大会聚焦编译工具链、系统软件、开源生态等前沿方向，汇聚了来自各领域的开发者与实践者。华中科技大学开放原子开源俱乐部的多位成员也将在本次大会中分享他们的项目进展与技术思考：1.泽文，介绍了《Rust for QEMU：架构演进、现状分析与贡献指南》，展现俱乐部在 Rust 系统软件方向的上游贡献成果；2.ChenMiao 带来题为《基于Capstone的Rust重构与RISC-V反汇编生态实践》的分享，深入分享俱乐部项目 Robustone 在RISC-V工具链生态中的实践与探索。（[开源开发工具大会](https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247488270&idx=1&sn=5ae5aaacc76932eee619099f81f1be2a&scene=21#wechat_redirect)）

**2025**

**年度“开源+科研”成果**

2025 summary

**一**

![PortGPT 论文标题与作者信息截图，论文题为 Towards Automated Backporting Using Large Language Models](/assets/images/20251231_club_2025_annual_review/img-24.webp)

由华中科技大学网络空间安全学院联合美国西北大学、加拿大滑铁卢大学、Canonical Ltd.、武汉金银湖实验室等单位合作完成的学术论文《PortGPT: Towards Automated Backporting Using Large Language Models》被IEEE S&P正式录用。论文由华科大开源俱乐部指导老师**慕冬亮**老师指导，俱乐部**李朝阳**同学为第一作者，**宋静怡**同学为第二作者。该工作同时也被CLK和OpenEuler Summit 收录并由李朝阳发表演讲([喜报 \| 俱乐部李朝阳同学稿件获 CLK 大会接收](https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247487775&idx=1&sn=eb2fc2d1b92d8c46ab634d8416b6822d&scene=21#wechat_redirect))

**二**

![TIFS 录用论文推文截图，介绍《More Granular, Less Trust》一文](/assets/images/20251231_club_2025_annual_review/img-25.webp)

由华中科技大学网络空间安全学院联合北京大学、美国乔治梅森大学、阿里巴巴集团、武汉金银湖实验室等单位合作完成的学术论文《More Granular, Less Trust: Enforcing Intra-Process Isolation with Arm CCA in an Untrusted Management Environment》被IEEE TIFS正式录用。论文由华科大开源俱乐部指导老师**王杰**、**周威**老师共同指导，**刘士琦**同学为第一作者，俱乐部骨干、R² SIG成员、RustSBI项目负责人**蒋周奇**同学为共同一作。([论文发表 \| 俱乐部师生论文获TIFS录用](https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247488145&idx=1&sn=5c8c5b7706fb9f32e235c0af73ee9a19&scene=21#wechat_redirect))

**三**

![SoK 论文标题与作者信息截图，论文题为 Take a Deep Step into Linux Kernel Hardening Effectiveness from the Offensive-Defensive Perspective](/assets/images/20251231_club_2025_annual_review/img-26.webp)

由华中科技大学网络空间安全学院联合中关村实验室、美国西北大学、武汉金银湖实验室等单位合作完成的学术论文《SoK: Take a Deep Step into Linux Kernel Hardening Effectiveness from the Offensive-Defensive Perspective》被 NDSS 2026 正式录用。论文由华科大开源俱乐部指导老师**慕冬亮**老师指导，俱乐部**胡崟昊**同学为第一作者，**丁鹏宇**同学为第二作者。([论文发表 \| 俱乐部师生论文获CCF-A类安全顶会 NDSS 录用](https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247488357&idx=1&sn=1e22a0e984ea99fa12ec1e8232dffd74&scene=21#wechat_redirect))

**2025**

**年度开源课程建设**

2025 summary

**一**

**信息技术导论**

在每届大一学生必修的《信息技术导论》这门课中，慕冬亮老师将开源通识融入课程，为网安新生普及开源知识以及宣传开源精神，激发同学们对开源的兴趣。

![《信息技术导论》课堂现场，讲台屏幕展示“开源许可证是开源生态建设的基石”幻灯片](/assets/images/20251231_club_2025_annual_review/img-27.webp)

**二**

**系统安全**

慕冬亮老师在《系统安全》课程中融入大量开源元素。慕老师创建的 **pwn.hust.college** 平台以**“实践出真知”**、**“未知攻焉知防”**和**“寓教于乐”**为理念，融入神奇宝贝动画的趣味元素，为学生学习和动手实践网络空间安全的核心概念提供了丰富的课程资源，受到同学们一致的欢迎与喜爱；同时，鼓励学生对 **pwn.hust.college** 平台开源仓库进行贡献，并将开源贡献计入到课程加分奖励中，完成“取之开源，用于开源”的良性循环。目前该平台由俱乐部负责维护，并已将主架构仓库以及所有实践练习仓库全部开源，同时以俱乐部指导教师付才老师，慕冬亮老师，周威老师为主申请的**“角色沉浸式攻防闯关教育平台建设”**在今年的华中科技大学校级本科教学成果奖申报中**荣获二等奖**。

![pwn.hust.college 平台首页，标语为“未知攻，焉知防！”与“实践出真知！”](/assets/images/20251231_club_2025_annual_review/img-28.webp)

**三**

**其它课程**

此外，我们俱乐部新加入了“安全培训”课程，并与时俱进，在课程教学中引入AI助手，进一步提高同学们的上课体验，帮助同学们更好学习系统安全的相关知识。

![pwn.hust.college 平台课程列表，含系统安全、系统安全实验、漏洞利用安全培训与内核攻防实践](/assets/images/20251231_club_2025_annual_review/img-29.webp)

**2025**

**结语**

2025 summary

回首这一年，由衷感谢学校及学院为俱乐部发展提供的大力支持，感谢各友好开源组织与我们的深度协同。开源之火，始于共建，成于共享。

感谢每一位关注我们的开发者与朋友，你们的持续参与是编辑部打磨优质内容的不竭动力。

凡是过往，皆为序章。新的一年，让我们继续秉承开源共享精神，深耕开源生态，共同拓宽开源技术边界。祝大家新年快乐，代码无 Bug，生活皆胜意！

**20**

**25**

![](/assets/images/20251231_club_2025_annual_review/img-01.webp)
