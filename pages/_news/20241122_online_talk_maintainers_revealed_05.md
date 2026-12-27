---
title: "华科线上宣讲-开源社区维护者大揭秘第五期"
layout: splash
excerpt: "2024-11-22"
date: 2024-11-22
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247485595&idx=1&sn=79db4bdc3adef06c41feedec7c019531&chksm=c0ade8d55894920d42754192f4545e3b428109265864125c1a2ad5f9e6cb226cfbc873a0b66b&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

华科线上宣讲-开源维护者大揭秘第五期活动将于11月23号（本周六）下午三点正式开始。本次宣讲会我们邀请到了RROS内核同步机制开发者山宇轩，为我们带来精彩的演讲。

## 活动内容

- 活动开场（5分钟）
- 宣讲嘉宾山宇轩，演讲主题《Building a dual-kernel architecture kernel with Rust》（45分钟）
- 提问环节（10分钟）

## 社区简介

**RROS项目**成立与2021年，初始目标是实现兼顾通用性、实时性与可靠性的操作系统，助力卫星软件生态。随着不断的深入，可能的应用场景边界不断扩展，包括工业控制、具身智能等。RROS以Rust-For-Linux社区与双内核中断虚拟化组件Dovetail为底座，采用Rust语言开发实时操作系统内核。至今，RROS已经完成内核基本功能，现阶段正在开发内核CI系统，并集成卫星单粒子翻转测试、内核性能测试、多架构支持测试等等，为下一阶段重构搭建基础设施。

## 嘉宾简介

山宇轩，北京邮电大学在读研究生。RROS社区成员，RROS内核同步机制开发者，2024 GSoC Cargo社区contributor

## 演讲大纲速览

《Building a dual-kernel architecture kernel with Rust》

1. RROS: A rustify real-time operating system kernel
2. Porting Dovetail into RISC-V architecture

## 会议二维码

![腾讯会议入会二维码，会议号 598 968 556](/assets/images/20241122_online_talk_maintainers_revealed_05/img-01.webp)

欢迎大家积极参与，多多转发，敬请关注后续精彩活动！

## 主办单位

> **华科开放原子开源俱乐部**是一个致力于促进开源文化发展、贡献优秀开源软件的活跃社区，我们坚信开源文化的重要性，相信共同的开源目标将会使我们变得更加强大和有影响力。因此，我们积极投入人力物力开展开源操作系统社区贡献，引导学校老师学生参与开源活动，向开源社区做出自己的贡献。

> **开源操作系统训练营**是由清华大学的陈渝老师和向勇老师于2020年发起，旨在通过使用Rust语言编写操作系统的实践，培养全国高校学生的操作系统开发技能。训练营全程免费，指导学员参与开源项目实战，探索设计与构建新一代安全高性能操作系统。

> **RustSBI**是针对国产 RISC-V 架构的安全引导程序，旨在为教学、科研和产业界提供性能指标优异、安全性高的引导程序，可完成安全引导、内核调试和可信环境等多项功能。RustSBI 适用于裸机固件、虚拟化软件和模拟器的开发工作，具有大模型 Agent 项目模块，可有效提升系统软件开发者的开发效率。RustSBI已被RISC-V 国际标准收录为 RISC-V SBI 接口的参考实现，其实现编号为 4。
