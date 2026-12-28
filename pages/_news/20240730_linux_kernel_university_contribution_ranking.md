---
title: "Linux 内核高校贡献排行榜"
layout: splash
excerpt: "2024-07-30"
date: 2024-07-30
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247484439&idx=1&sn=980baff6049109bcf226f51702cf98c5&chksm=c0aa52a4ed36a1992f24c2b85430100f4b66264d7addd3d9511c7e14d464c659d763c1707067&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

Linux内核高校贡献排行榜，是由我们华中科技大学开放原子俱乐部根据Linux官方统计数据所给出的全球各高校在Linux内核方面的补丁总数统计而成的榜单。本榜单依据各高校域名对 其Linux 内核开源贡献进行排行，以此鼓励大家积极向 Linux 内核开展开源贡献。

（注：部分高校的内核贡献者不一定使用学校域名提交内核补丁，例如，我们俱乐部指导教师慕冬亮老师最早开始做贡献使用的是 Gmail，后续才改成了华科邮箱。因此本站根据高校域名进行统计,难免有所疏漏,最终排名仅供参考）。

> **如何查看榜单：**
> 
> 直接访问榜单网址：[https://edurank.hust.openatom.club/](https://edurank.hust.openatom.club/)

> **开源仓库地址：**[https://github.com/hust-open-atom-club/linux-edu-rank](https://github.com/hust-open-atom-club/linux-edu-rank)

> **如何在本地运行该仓库：**
> 
> 克隆仓库，并在本地运行指令：

```
./linux-statistic.py --path /path/to/linux-kernel-repo --branch BRANCH_NAME --repo DISPLAY_REPO_NAME
```

> 相关结果将以 result.json 文件和 detail 文件夹的形式保存，通过本地浏览器查看  

![Linux 内核高校贡献排行榜网页：按高校域名统计的补丁排行榜，列表中包含麻省理工学院、哈佛大学、浙江大学等](/assets/images/20240730_linux_kernel_university_contribution_ranking/img-01.webp)

榜单界面

本网站目前采用 Github Action 每日自动更新内核仓库数据与网站页面。

一直以来,高校师生都是我们开源世界的生力军，我们俱乐部也希望通过排行榜这一种形式,来激发广大高校师生参与开源活动的热情,并进一步激励大家使用各自高校的域名向Linux内核社区提交开源贡献。同时，也欢迎大家向我们俱乐部开源仓库（[https://github.com/hust-open-atom-club/linux-edu-rank](https://github.com/hust-open-atom-club/linux-edu-rank)）做贡献。
