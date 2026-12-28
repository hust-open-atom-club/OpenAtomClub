---
title: "精彩回顾｜Linux内核维护人员经验分享"
layout: splash
excerpt: "2024-07-09"
date: 2024-07-09
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247484354&idx=1&sn=f43a9bf47b882024b0f07f43ddae8cd0&chksm=c0ec2521ac8f4c9f371d03ea2ff64d7d5d059874070cac07673cead369813efaa179fd3fce4b&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

就在刚刚过去的周六，我们开源俱乐部很荣幸迎来了三位资深的内核维护人员，分享他们对于内核维护的经验和理解。接下来就让我们一起来回顾一下本次会议的精彩内容吧！  

**一个内核Maintainer的自白**

**主讲人：陈华才**  

![主讲人陈华才在办公室使用笔记本电脑的照片](/assets/images/20240709_linux_kernel_maintainers_talk_review/img-01.webp)

陈华才博士，是龙芯中科内核负责人，多年来致力于内核开源贡献和研究。本次会议上，他主要从什么是龙芯、如何成为Maintainer和共识的重要性三个方面为同学们进行了介绍。他先是介绍了内核Maintainer是什么，有哪些工作，很好地为同学们厘清了内核Maintainer的主要概念与基本任务。接下来，作为龙芯架构的Maintainer，他又介绍了龙芯CPU与指令集。这些细致入微的讲解，让同学们对龙芯CPU和指令集都有了较为清晰的认识。而关于如何成为一名合格的内核Maintainer，陈博士更是结合自己的亲身经历，提出三个重要认识：万事开头难、厚积才能薄发、用爱发电(Just For Fun)，并以此鼓励同学们在内核贡献的道路上戒骄戒躁。最后，陈博士还和同学们谈了他对于共识的理解，提醒大家作为Maintainer，如何平衡专断和民主，并在做决定的过程中学会协商和沟通。可以说，陈博士真的是将一个Maintainer的成长经历和处理事情的方法都毫无保留地分享给了同学们，将未来内核Maintainer的接力棒交到了同学们手上。  

**中文内核文档现状与未来计划**

**主讲人：司延腾**  

![主讲人司延腾在水边的个人照片](/assets/images/20240709_linux_kernel_maintainers_talk_review/img-02.webp)

这一部分是由龙芯中科内核工程师司延腾老师主讲，talk的内容主要围绕中文内核文档展开，包括了文档现状、如何翻译、如何更新、规范建设四个部分。在文档现状部分，司延腾老师先是为我们详细介绍了整个文档的框架建设，包括一些重点文件夹和主要功能介绍的文档。接下来是文档翻译部分。司延腾老师通过一个具体的例子，从克隆到目录拷贝再到后续修改，逐个操作地为同学们介绍了翻译一个文档的完整过程，充分具有实操性。关于文档更新，司延腾老师也是列出了一套详细的流程供同学们学习参考，并举例了一个典型的update补丁进行具体讲解 。最后，司延腾老师还提出了一些翻译规范的要求，并鼓励大家积极参与到中文文档的翻译工作中来，为内核知识的分享与传播做出自己的贡献。

**成为内核Reviewer的学习之旅**

**主讲人：程志浩**  

![主讲人程志浩在户外的个人照片](/assets/images/20240709_linux_kernel_maintainers_talk_review/img-03.webp)

最后一部分是由华为内核工程师程志浩带来的自己成为内核Reviewer的学习经历和心得。关于如何学习Linux，他提出从自己感兴趣的模块开始，先了解这个模块的框架再学习它的代码实现，最后再将自己的理解形成博客进行记录。接下来，他又具体为我们在校学生提供了一些检测内核问题的方法和建议，包括使用开源测试套，关注社区优秀列表，使用故障注入等手段来发现问题。那么如何在这个基础上为社区进一步做贡献呢？程志浩工程师也为我们提出了几个方案：可以像前面一样做测试，也可以针对已有问题编写测试用例，当然也可以针对问题提交补丁等等。而在本次talk中，他也分享了自己提交补丁的例子，和成为Reviewer的感受，为大家呈现了一个完整的内核Reviewer的心路历程，让同学们对内核Reviewer也有了较为清楚的认识。

本次会议一共邀请了三名内核工作的专家，为大家详细介绍了Linux内核相关的学习方法、文档翻译和如何进行社区贡献，同时也为大家介绍了内核Maintainer和Reviewer的职责和义务，可谓干货满满。相信大家也对Linux内核有了更多了解，也希望越来越多的同学加入进来，一起为Linux内核开源社区做出自己的贡献。

视频回放在B站 “华科开放原子俱乐部”账号下面，详见下方：

(1) 【Linux 内核维护者大揭秘之“一个内核Maintainer的自白”】 [https://www.bilibili.com/video/BV1WYhfe5ERx/?share\_source=copy\_web&vd\_source=e6c9f94f68aebca880435fc2dac7647a](https://www.bilibili.com/video/BV1WYhfe5ERx/?share_source=copy_web&vd_source=e6c9f94f68aebca880435fc2dac7647a)

(2)【Linux 内核维护者大揭秘之“中文内核文档现状与未来计划”】 [https://www.bilibili.com/video/BV1JchfeKEDf/?share\_source=copy\_web&vd\_source=e6c9f94f68aebca880435fc2dac7647a](https://www.bilibili.com/video/BV1JchfeKEDf/?share_source=copy_web&vd_source=e6c9f94f68aebca880435fc2dac7647a)

(3)【Linux 内核维护者大揭秘之“成为内核 Reviewer 的学习之旅”】 [https://www.bilibili.com/video/BV1JchfeKEqt/?share\_source=copy\_web&vd\_source=e6c9f94f68aebca880435fc2dac7647a](https://www.bilibili.com/video/BV1JchfeKEqt/?share_source=copy_web&vd_source=e6c9f94f68aebca880435fc2dac7647a)
