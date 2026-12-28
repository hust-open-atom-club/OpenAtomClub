---
title: "从零开始配置 Discord Webhook：五分钟上手"
layout: splash
excerpt: "2025-10-14"
date: 2025-10-14
source_url: "https://mp.weixin.qq.com/s/EVv3KwoDl-duhonnc26Ilw"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

## 你是否遇到过这样的烦恼？

- GitHub 上代码更新，却总是后知后觉？
- 服务器状态异常，却没人第一时间提醒？
- 想让自己的应用消息直接推送到 Discord，却无从下手？

别担心！今天教你用 **Discord Webhook（网络钩子）** 实现一键消息推送，让重要通知自动送达指定频道，轻松实现消息聚合！

## 什么是 Webhook？

简单来说，Webhook 就像是 Discord 为外部服务开设的一条“专属通道”。 它允许 GitHub、Patreon、监控系统，甚至你自己的程序，**主动向 Discord 频道发送消息**。

## 前期准备

在开始之前，请确认你拥有服务器的 **「管理 Webhook」** 权限。 （通常服务器所有者或管理员具备此权限）

## 步骤详解

### 第一步：创建 Webhook

1. **打开服务器整合设置**

- 右键点击目标服务器
- 进入 **「服务器设置」 → 「整合」**

![Discord 服务器右键菜单中依次选择“服务器设置”和“整合”](/assets/images/20251014_discord_webhook_setup_in_five_minutes/img-01.webp)

2. **创建新的 Webhook**

- 在「Webhooks」部分点击 **「创建 Webhook」**

![Discord 整合页面的 Webhook 分区及“创建 Webhook”按钮](/assets/images/20251014_discord_webhook_setup_in_five_minutes/img-02.webp)

3. **配置 Webhook 参数**创建完成后，你会看到 Webhook 的详细设置页面：

- **名称**（可选）：例如“GitHub 通知机器人”
- **频道**（必选）：选择接收消息的文本频道
- **头像**（可选）：可上传自定义头像
- **Webhook URL**（非常重要！）：点击「复制」保存，这是你的专属访问地址

![Discord Webhook 配置页，可设置名称、频道并复制 URL](/assets/images/20251014_discord_webhook_setup_in_five_minutes/img-03.webp)

### 第二步：连接外部服务

#### GitHub 推送通知

1. 打开 GitHub 仓库
2. 进入 **Settings → Webhooks → Add Webhook**

![GitHub 仓库 Settings 的 Webhooks 页面及“Add webhook”按钮](/assets/images/20251014_discord_webhook_setup_in_five_minutes/img-04.webp)

3. 在 **Payload URL** 中粘贴你的 Webhook 地址，并在末尾添加 `/github`
4. 将 **Content type** 设置为 `application/json`

![GitHub Webhook 配置页，Payload URL 末尾添加 /github 并设置 application/json](/assets/images/20251014_discord_webhook_setup_in_five_minutes/img-05.webp)

5. 选择要触发的事件（例如 `Push`）并保存

之后，每当仓库有新提交时，Discord 频道就会自动收到更新通知！

![Discord 频道收到 GitHub 仓库新提交的推送通知](/assets/images/20251014_discord_webhook_setup_in_five_minutes/img-06.webp)

#### 🧩 自定义程序推送

如果你想从自己的脚本或系统发送消息，只需向 Webhook URL 发起一个 **HTTP POST 请求**，数据格式如下：

```
{
  "content": "你的通知内容",
  "username": "自定义名称",
  "avatar_url": "可选头像链接"
}
```

例如使用 Python：

```
import requests

url = "你的Webhook_URL"
data = {"content": "服务器已启动"}
requests.post(url, json=data)
```

程序运行时，Discord 频道就会收到通知！

![Discord 频道收到自定义程序发送的“服务器已启动”消息](/assets/images/20251014_discord_webhook_setup_in_five_minutes/img-07.webp)

## 安全提示

- **保护好 Webhook URL**：任何获得该链接的人都能向你的频道发消息。
- **定期检查与清理**：不再使用的 Webhook 记得及时删除，避免被滥用。

## 结语

学会使用 Discord Webhook，无论是 **项目更新、服务器监控、CI/CD 通知、还是自定义提醒**， 都能一站式推送到 Discord，让信息传递更高效、更酷炫！
