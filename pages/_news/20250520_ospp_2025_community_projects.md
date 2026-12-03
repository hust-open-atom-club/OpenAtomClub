---
title: "“2025开源之夏”社区项目来袭"
layout: splash
excerpt: "2025-05-20"
date: 2025-05-20
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247486710&idx=1&sn=cf178cd190f05b2e791875b345a62fe8&chksm=c0329918b940ffed77c7ed2de2f96c93dd3541292c915ef844f42891bcd1bc4de1b0cf112238&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

"开源软件供应链点亮计划——2025开源之夏"活动正式开启，我们华中科技大学开放原子俱乐部也正式面向广大学子推出我们的"2025开源之夏"社区项目。

## 项目简介

**项目名称：**镜像站文档与 CLI 工具代码自动同步生成工具的研发<sup>[1]</sup>

**项目编号：** 25d040553

**项目简述：**hust-mirrors<sup>[2]</sup> 是华中科技大学开源镜像站<sup>[3]</sup>的前端项目，包括镜像站点的页面以及文档，hustmirror-cli<sup>[4]</sup>是一款能够帮助支持 POSIX shell 的操作系统快速换源的小工具。

但是，目前该项目存在帮助文档未能及时更新，部分关键镜像源文档缺失，CLI 工具和文档不统一等问题，为解决本问题，本选题目标为提供一套能够使得 CLI 工具和文档保持统一的工具，以维护常见软件源的文档和 CLI 工具。

## 项目产出要求

- 1.完成一个可以使得镜像站文档和 CLI 工具保持统一的工具：接收统一格式的镜像源定义作为输入，并能据此自动生成符合 hust-mirrors 项目要求的文档片段（以 MDX 格式）和 hustmirror-cli 工具所需的配置逻辑或 shell 脚本代码。

- 1.1.一个可以参考的实现方法：设计一种可以同时生成文件和 CLI 工具的 DSL （类似于 LaTex 中的 dtx 文件），通过一种 Python 或 JavaScript 完成的小工具，保证代码片段可以同时生成文档和 cli 工具，实现两者的统一

- 2.利用研发出的自动化工具，完成对 HUST 镜像站至少 15 个主流开源镜像源的定义、生成和集成工作。

## 项目技术要求

- 1.熟悉 Shell，以及 Python 或 JavaScript 类的脚本语言
- 2.熟练使用 Linux 或其他类 Unix 操作系统
- 3.熟悉各种软件源文件格式
- 4.如果做过文档维护类工作，或者写过一些编译器前端或 parser 类的项目为加分项

## 联系方式

**导师名称：** 程子丘

**导师邮箱：** jxlpzqc@qq.com

**报名时间：** 2025年6月9日截止

相关链接

\[1\]

镜像站文档与 CLI 工具代码自动同步生成工具的研发: *[https://summer-ospp.ac.cn/org/prodetail/25d040553](https://summer-ospp.ac.cn/org/prodetail/25d040553)*

\[2\]

hust-mirrors: *[https://github.com/hust-open-atom-club/hust-mirrors](https://github.com/hust-open-atom-club/hust-mirrors)*

\[3\]

华中科技大学开源镜像站: *[https://mirrors.hust.edu.cn/](https://mirrors.hust.edu.cn/)*

\[4\]

华中科技大学开源镜像站: *[https://github.com/hust-open-atom-club/hustmirror-cli](https://github.com/hust-open-atom-club/hustmirror-cli)*
