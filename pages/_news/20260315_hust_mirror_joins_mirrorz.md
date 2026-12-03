---
title: "从三个 PR 到正式展示：HUST Mirror 接入 MirrorZ"
layout: splash
excerpt: "2026-03-15"
date: 2026-03-15
source_url: "https://mp.weixin.qq.com/s/j6OTK0P1IMwislzuH6NTrQ"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

华中科技大学开源镜像站（HUST Mirror）已经稳定运行了很久，但“能稳定运行”并不等于“能被更多人方便找到”。

对于很多习惯通过聚合入口查找校园镜像资源的用户来说，MirrorZ 就是这样一个重要入口。也正因此，把 HUST Mirror 接入 MirrorZ，并不是简单地“补一个配置”，而是一次从数据解析、实例接入到站点展示的完整打通。

这次推动这件事的人，是一位目前正在读中学的年轻 Contributor。

![MirrorZ镜像站](/assets/images/20260315_hust_mirror_joins_mirrorz/img-01.webp)

MirrorZ镜像站

## 为什么 HUST Mirror 需要加入 MirrorZ

MirrorZ 提供的是镜像站索引与跳转服务。对用户来说，它解决的是“去哪里找一个可用镜像站”；对镜像站来说，它提供的是更高的可见度和更稳定的入口。

HUST Mirror 本身已经具备成熟的服务能力，但如果没有接入 MirrorZ，那么它依然会错过一部分依赖聚合入口触达镜像资源的用户。

今天我们在 教育网镜像站上的 HUST Mirror 主页 上看到的结果，其实背后对应的是三个仓库、三个 PR，以及一次非常典型的开源协作过程。

## 第一步：先让 MirrorZ “读懂” HUST Mirror

最先要解决的，不是展示，而是解析。

在 相关 PR1：mirrorz-parser#11 中，开发者为 `mirrorz-parser` 新增了 `hust.js`，并把它注册进解析入口。这个 PR 在 `2026-01-27` 合并，标题为 `feat: :sparkles: Add Hust Mirrors.`。

这一步的核心，是让 MirrorZ 能读取 HUST Mirror 的 `status.json`，再通过 `tunasync` 的逻辑把镜像状态整理成 MirrorZ 可以消费的数据格式。

如果把接入过程看成一条链路，那么 parser 就是第一环。只有 MirrorZ 先“看得懂” HUST Mirror，后面的接入和展示才有意义。

## 第二步：把 HUST Mirror 接到实例配置里

解析能力具备之后，下一步才是让 MirrorZ 的实例真正启用 HUST Mirror。

这部分对应 将 HUST Mirror 加入 MirrorZ 的 PR。

它做的事情看起来简单，却很关键：把 `hust` 同时加入了 `mirrorz.org`、`mirrors.cernet.edu.cn` 和本地测试实例相关配置。

也就是说，这不是把 HUST Mirror “写进某个页面”，而是把它接进了 MirrorZ 的实际运行链路里。只有做到这一步，前面新增的 parser 才会真正被站点使用。

## 第三步：把站点信息补齐到展示层

能被系统识别，还不等于能被用户完整理解。

所以第三步，是补齐站点展示所需的元数据。这对应 相关 PR2：mirrorz-json-site#8。

在这个 PR 中，开发者新增了 `hust.json`，把 HUST Mirror 的站点地址、Logo、简称、主页、问题反馈入口、镜像申请入口、邮箱、QQ群和磁盘容量等信息补入了 MirrorZ 的站点元数据层。

这一步完成之后，HUST Mirror 才能在 `/site` 页面中以一个完整站点的形态被展示出来，而不是只作为后台数据源存在。

## 从三个 PR，到用户真正看得见的结果

回过头看，将 HUST Mirror 接入 MirrorZ 完成的其实是一条完整链路：

- 在 `mirrorz-parser` 中解决“MirrorZ **如何理解** HUST Mirror”；
- 在 `mirrorz-config` 中解决“哪些实例**真正启用** HUST Mirror”；
- 在 `mirrorz-json-site` 中解决“用户**最终看到**怎样的 HUST Mirror”。

当这三部分真正拼起来之后，HUST Mirror 才从一个独立运行的校园镜像站，变成了 MirrorZ 体系中可被发现、可被展示、可被跳转的一员。

最终的结果，就是下面这张图所展示的样子：

![HUST Mirror in CERNET Mirror](/assets/images/20260315_hust_mirror_joins_mirrorz/img-02.webp)

HUST Mirror in CERNET Mirror

对于用户来说，最后看到的仅仅是一个站点页面和在搜索镜像时看到的“**HUST**”；但对于参与这件事的人来说，背后对应的是三次明确分工的提交、一次跨仓库的接入过程，以及合并之后仍需继续推进的收尾工作。

如果想看更通用的接入说明，读者也可以参考公众号此前推文： [MirrorZ添加镜像站简易教程](https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247489436&idx=1&sn=18f66b7aa559cdde85c70f720ac36dec&scene=21#wechat_redirect)。
