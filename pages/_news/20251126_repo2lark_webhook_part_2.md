---
title: "Repo2Lark: 让你的 Webhook 转发更加优雅（下）"
layout: splash
excerpt: "2025-11-26"
date: 2025-11-26
source_url: "https://mp.weixin.qq.com/s/IH-av0ey8AO3FHB3EZ_Ccg"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

## 利用 Repo2Lark 转发 Github Webhook 事件到飞书

在上一篇文章中，我们介绍了 Repo2Lark 的工作原理和本地部署方法，接下来我们将详细介绍 Repo2Lark 转发 Webhook 事件的详细步骤。除本篇文章之外，读者还可自行参考[这篇文章](https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247487767&idx=1&sn=c0e20a100a2e9ddf0af453ec5d5c8562&scene=21#wechat_redirect)和 [Github](https://github.com/jingfelix/Repo2Lark) 上给出的配置方法。需注意，如果是本地部署 Repo2Lark，使用时需要进行内网穿透。所以比较推荐使用 Zeabur 上的公网环境，接下来也通过公网环境进行演示。

## 创建飞书群聊机器人

首先选择要转发的飞书群聊，点击右上角三个点的符号，然后点击“设置--\>群聊机器人--\>添加机器人”，

![飞书群聊界面，右上角“更多”按钮被红圈标出，群内显示自定义机器人推送的代码消息](/assets/images/20251126_repo2lark_webhook_part_2/img-01.webp)

然后会看到如下的界面，选择第一个，“自定义机器人”，

![飞书“添加机器人”面板中红圈标出的自定义机器人选项](/assets/images/20251126_repo2lark_webhook_part_2/img-02.webp)

然后按照创建流程进行一个基础配置。进行到最后一步时，可以看到对应机器人的 Webhook URL，复制保存下来，继续完成机器人的创建。

![自定义机器人配置页中红圈标出的 Webhook 地址与末尾 Token](/assets/images/20251126_repo2lark_webhook_part_2/img-03.webp)

创建成功之后，飞书上的工作就已经基本完成了。

## Github Webhook 配置

找到想要实现转发功能的仓库，点击“Settings --\> Webhooks --\> Add webhook”，

![GitHub 仓库页面，上方 Settings 标签被红圈标出](/assets/images/20251126_repo2lark_webhook_part_2/img-04.webp)

![GitHub 仓库设置侧边栏中红圈标出的 Webhooks 选项](/assets/images/20251126_repo2lark_webhook_part_2/img-05.webp)

进入 webhook 的配置界面。这里需要重点注意的是“Payload URL”，这是实现转发功能的关键。输入格式为：[https://webhook.zeabur.app/open-apis/botv2/hook/](https://webhook.zeabur.app/open-apis/botv2/hook/){你的飞书 Webhook Token(即Webhook URL 末尾的乱码)}。

或者直接将飞书 Webhook URL 中的 "open.feushu.cn" 替换为 "webhook.zeabur.app"。

确保填写无误后，在\"Content Type\"行，选择\"application/json\"，在推送的事件上，建议勾选“Send me everything”，根据需要完成该界面的其他配置，图中仅为参考。

![GitHub Add webhook 表单，填入 Payload URL 并选择 application/json 与 Send me everything](/assets/images/20251126_repo2lark_webhook_part_2/img-06.webp)

最后点击\"Add webhook\"，完成 Github 的配置。

## Webhook 转发测试

这一步骤不是必需的，但是如果你不确定之前的步骤是否完全正确。可以在这一步进行一个验证。首先要确保你的 Repo2Lark 是处于运行状态的。然后打开你的目标仓库执行命令：

```
git commit --allow-empty -m "your commit message" #这是用来创建一个空提交，对代码不进行任何修改
git push origin < your branch > #一定要确保这个branch是你的仓库所处的branch
```

如果以上的配置没有任何错误，那么你应该可以看到飞书的转发消息。

![飞书群内 Repo2Lark 机器人推送 qzmz/TranslateProject 的代码提交消息](/assets/images/20251126_repo2lark_webhook_part_2/img-07.webp)

如果出现错误，可以按照这一篇和[上一篇文章](https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247488170&idx=1&sn=15147b97462d01d020b59ec26a886abd&scene=21#wechat_redirect)给出的步骤逐步排查。
