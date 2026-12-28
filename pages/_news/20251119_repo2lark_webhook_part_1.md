---
title: "Repo2Lark：让你的 Webhook 转发更加优雅（上）"
layout: splash
excerpt: "2025-11-19"
date: 2025-11-19
source_url: "https://mp.weixin.qq.com/s/7ekVyg7NzqC4A8tKnAC89g"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

## 利用 Repo2Lark 转发 Github Webhook 事件到飞书

**Repo2Lark** 是使用 python 编写的开源软件，可以帮助我们把 Github 上的消息用一个美观的方式，优雅的转发至飞书。支持转发的事件有：`push`,`pull_request`,`issue`和`issue_comment`。目前提供两种部署方式，一种是利用 Zeabur 平台在线公共部署，另一种是利用Docker进行本地部署。下面我们会给出两种部署的具体步骤，如果想要进行本地部署，请前往[这里](https://github.com/jingfelix/Repo2Lark)下载源文件。

## 利用Zeabur进行公共部署

Repo2Lark 的 Github 界面贴心提供了一个“傻瓜操作”，[进入界面](https://github.com/jingfelix/Repo2Lark)后，会有一个‘使用 Zeabur 一键部署公用版’的提示，点击下面的 `DEPLOY TO ZEABUR` 按钮，会直接跳转到 Zeabur 平台上对应的项目界面。

![Repo2Lark 仓库 README，展示转发效果截图与“DEPLOY TO ZEABUR”按钮](/assets/images/20251119_repo2lark_webhook_part_1/img-01.webp)

然后点击‘部署’，

![在这里点击部署](/assets/images/20251119_repo2lark_webhook_part_1/img-02.webp)

弹性共享集群推荐选择 `Jakarta,Indonesia`，速度会更快一些。

![Zeabur“部署 Repo2Lark”弹窗，弹性共享集群选择 Jakarta, Indonesia](/assets/images/20251119_repo2lark_webhook_part_1/img-03.webp)

稍微等候一段时间，就可以正常使用 Repo2Lark 了。

![这是部署成功的界面](/assets/images/20251119_repo2lark_webhook_part_1/img-04.webp)

## 利用 Docker 本地部署 Repo2Lark

首先确保已经下载了对应的源代码，如果没有[点击这里](https://github.com/jingfelix/Repo2Lark)进行下载。

终端执行：

```
docker build -t name:version your_data_path #这是你的实际路径
```

如果没有任何问题，那么就可以利用 docker 命令查看对应部署的软件。

```
docker run -it name:version
```

执行之后就可以看到对应终端界面的打开，

![PowerShell 中 Docker 构建与启动 Repo2Lark 的终端输出，服务运行在 3030 端口](/assets/images/20251119_repo2lark_webhook_part_1/img-05.webp)

打开成功则部署完成。

## 如何实现转发 Github 事件到飞书

Repo2Lark 是一个自动化工具，在部署完成后，会直接接收 Github 发出的 HTTP POST 并完成解析，将得到的有效信息处理后转发到飞书中。

所以在完成 Repo2Lark 的部署后，只需保证 Github 仓库中的 Webhook url 配置无误即可。关于 Github 中 Webhook 的配置，详情参考[这篇文章](https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247487767&idx=1&sn=c0e20a100a2e9ddf0af453ec5d5c8562&scene=21#wechat_redirect)。
