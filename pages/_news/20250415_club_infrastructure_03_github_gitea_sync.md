---
title: "俱乐部基础设施系列（三）：GitHub仓库和Gitea仓库的双向同步"
layout: splash
excerpt: "2025-04-15"
date: 2025-04-15
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247486493&idx=1&sn=4cd490e27fee60104472251d19e0999b&chksm=c05b790ddec791c90e918a7c2165f28e5c8963de909fef45b91a5d4153c58823590afedc26c4&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

本期给大家带来的是一期如何同步俱乐部Gitea平台和GitHub的实用小白教程，其主要目的是同步GitHub仓库和Gitea仓库的推送和拉取。

## SSO登录

进入网站，点击登录选择HUST认证登录

![Gitea 登录页面，提供使用 HUST 认证登录的入口](/assets/images/20250415_club_infrastructure_03_github_gitea_sync/img-01.webp)

## Token获取

**1.GitHub**流程：点击个人头像→Settings→Developer Settings→Personal access tokens (classic)→Generate new token→勾选repo按钮→保存

**2.Gitea**流程：点击个人头像→设置→应用→点击选择权限→repository设置读写权限→点击生成令牌

上述的令牌都需要**自行复制**下来保存

## 仓库迁移

进入俱乐部Gitea平台，点击右上角加号选择迁移外部仓库并选择GitHub平台

![Gitea“从 GitHub 迁移”页面，填写仓库 URL 与访问令牌并勾选迁移项目](/assets/images/20250415_club_infrastructure_03_github_gitea_sync/img-02.webp)

URL链接处填写GitHub仓库链接，访问令牌选择GitHub的令牌，勾选对应需要的迁移项目。

## 设置拉取

![Gitea 仓库镜像设置面板，显示拉取镜像的状态与同步间隔](/assets/images/20250415_club_infrastructure_03_github_gitea_sync/img-03.webp)

完成上述步骤后进入“个人信息”板块就可以查看我们迁移进去的仓库。点击对应的仓库，并选择右上角的设置，此时“镜像设置”部分就已经完成了，当然大家也可以根据需要设置自动同步间隔，或者手动同步。

## 设置推送

![Gitea 推送仓库设置面板，填写远程仓库链接与授权信息并勾选“推送提交时同步”](/assets/images/20250415_club_infrastructure_03_github_gitea_sync/img-04.webp)

然后配置推送板块，填写远程仓库链接和用户名、令牌，并勾选“推送提交时同步”，这样就可以实现每次推送内容时自动同步。

目前，我们已经将所有俱乐部GitHub仓库同步到俱乐部Gitea平台，大家也可以通过俱乐部Gitea平台提交更新。
