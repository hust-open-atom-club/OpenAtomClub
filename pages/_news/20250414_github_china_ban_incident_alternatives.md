---
title: "GitHub中国地区封禁事件始末,中国开发者何去何从？｜附国产代码托管平台推荐"
layout: splash
excerpt: "2025-04-14"
date: 2025-04-14
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247486476&idx=1&sn=514e37c0256072ecc4500d6aee9d8160&chksm=c09f9b7ebd3c708b644fce8a11c416a325f3f8b5a5fc795a4ce2b209937888bfdd42ebdc9dd3&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

相信许多朋友昨天都发现了，在使用国内IP访问GitHub官网时，页面显示“Access to this site has been restricted.”。确切来说，GitHub平台对于当前已经处于登录状态的用户来说仍然可以访问，如果尚未登录则在访问时提示 IP 对该站点的访问已被限制。

![GitHub 页面提示“Access to this site has been restricted.”](/assets/images/20250414_github_china_ban_incident_alternatives/img-01.webp)

网上也有许多帖子和文章就此事展开了激烈的讨论，疑似是GitHub平台对中国IP地址进行了访问屏蔽。此外，也有网友对平台进行了测试，测试显示只要归属地为中国大陆的 IP 地址都被禁止访问。推测数据库来源可能是 GeoIP 地址库，因此部分非中国 IP 地址例如新加坡 IP 可能因为数据库显示问题也遭到屏蔽。

![GitHub 事件报告页面，说明中国地区未登录用户访问已恢复](/assets/images/20250414_github_china_ban_incident_alternatives/img-02.webp)

但好在随着GitHub官方积极处理，从昨晚开始相关情况已经得到了缓解，官方也更新了相应的GitHub事件状态。根据官方回应，此次“中国地区未登录用户临时封禁访问”事件是由于平台配置变更产生的意外影响。至于为什么发生在这样一个敏感的时间点，又为什么只影响到中国地区的用户使用，我们就不得而知了。

但不管怎样，这都提醒了我们，自己的代码或许不能全放在GitHub这一个“篮子”里了。而如今，我们国内的许多代码托管平台也在日渐成熟，能够承担起大家日常的代码托管需求。下面就为大家推荐几个方便好用的国产代码托管平台。

- Gitee
- 网址：[https://gitee.com](https://gitee.com)

经常敲代码的朋友们应该都不陌生，与GitHub相比，Gitee在国内网络环境下访问速度更快，提供全中文界面和文档，更符合国内开发者的使用习惯，同时支持数据本地化存储，满足国内法规要求，适合国内团队进行高效协作和项目管理。

- GitCode
- 网址：[https://gitcode.com/](https://gitcode.com/)

GitCode是由CSDN和华为云联合打造的新一代开源代码托管平台，提供代码托管、协同研发、项目管理与开源运营支持等功能。与Gitee相比，GitCode更强调AI驱动、WebIDE、大模型托管等特色功能。

- AtomGit
- 网址：[https://atomgit.com/](https://atomgit.com/)

AtomGit是由开放原子开源基金会运营的代码托管平台，提供高可用的源码托管、极安全的代码存储、高性能的推拉体验等功能，支持代码扫描、自动化检查等特色功能，同时与GitHub兼容，方便国内开发者参与国际开源项目。与GitHub相比，AtomGit更注重满足中国开发者的需求，如数据主权、合规要求以及本地化服务，且其社区交流主要使用中文，更适合国内开发者的使用习惯。

- GitLink
- 网址：[https://gitlink.org.cn/](https://gitlink.org.cn/)

GitLink 是一个由CCF（中国计算机学会）支持的开源创新服务平台，提供分布式协作开发、流水线运维、代码分析、跨平台同步等功能。与GitHub相比，GitLink更注重国内开发者的需求，支持与GitHub、Gitee等平台的双向同步，确保多平台代码管理的高效性。此外，GitLink还提供多维度用户画像、在线Wiki文档和任务管理工具，帮助开发者更好地进行协作和项目管理。

> 「**华科开放原子开源俱乐部**」是一个致力于促进开源文化发展、贡献优秀开源软件的活跃社区，我们坚信开源文化的重要性，相信共同的开源目标将会使我们变得更加强大和有影响力。因此，我们积极投入人力物力开展开源操作系统社区贡献，引导学校老师学生参与开源活动，向开源社区做出自己的贡献。
