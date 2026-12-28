---
title: "俱乐部基础设施系列（一）：gitea 代码托管平台"
layout: splash
excerpt: "2025-03-19"
date: 2025-03-19
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247486436&idx=1&sn=3c5724d4c9ed2c2129d8b6f73a52950d&chksm=c0f9eaf3d7cf1fe3300b66e33756970641c1b38dbfbf8171abe5a9372cff5008425543789ad9&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

为了给俱乐部成员的日常学习和研究提供更好的技术支持，我们俱乐部计划搭建一系列的基础设施并完善配套功能。而今天要向大家推荐的就是我们俱乐部部署的Gitea代码托管平台。

## 关于平台

Gitea 是一个轻量级的 DevOps 平台软件。从开发计划到产品成型的整个软件生命周期，他都能够高效而轻松的帮助团队和开发者。在功能上，他包括 Git 托管、代码审查、团队协作、软件包注册和 CI/CD等等。我们俱乐部就是采用本地部署Gitea的方式,为大家提供一个自建的代码托管服务。

![HUST OpenAtom Club 的 Gitea 平台首页及镜像站入口](/assets/images/20250319_club_infrastructure_01_gitea/img-01.webp)

## 平台优势

1.基于Gitea的部署，不仅支持代码托管，还支持问题跟踪、团队协作、持续集成等功能，覆盖了成员们平时代码开发的基本流程和需要。

3.支持SSO方式登录。支持使用HUST身份认证系统登录访问

4.配套服务支持。后续俱乐部还将为成员提供包括文件存储，overleaf等在内的多项配套基础服务支持，帮助成员们更好使用和管理自己的代码仓库

## 如何使用

**网址：** [https://git.cse.hust.edu.cn/](https://git.cse.hust.edu.cn/)

**登录方式：** 邮箱登录，也可以直接使用HUST身份认证进行登录

欢迎各位俱乐部成员们积极使用，也鼓励大家提出更多的功能建议。我们俱乐部也将积极采纳，力争为大家提供一个更加便捷，更加强大的代码托管平台。
