---
title: "开源项目介绍 ｜ hust-mail-cli：在终端里收发华科邮箱邮件"
layout: splash
excerpt: "2026-10-25"
date: 2026-10-25
source_url: "https://mp.weixin.qq.com/s/S_aLrvZFQJRpA3hwb4hKHQ"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

最近，俱乐部开发了一款华科邮箱命令行工具 **hust-mail-cli**，使用 Go 编写，支持 Linux、macOS 和多种 CPU 架构。

做这个工具，主要是为了让智能体能通过命令行处理华科邮箱里的邮件。例如，按条件查找通知、阅读邮件正文、提取附件，或在用户明确授权后发送邮件。为此，我们把同步、搜索和阅读等操作做成了独立命令，提供结构化输出，方便智能体调用，也方便人直接在终端里使用。邮件同步到本地后，还可以用于备份和离线查询。

项目地址：[https://github.com/hust-open-atom-club/hust-mail-cli](https://github.com/hust-open-atom-club/hust-mail-cli)

![hust-mail-cli 的命令概览](/assets/images/20261025_hust_mail_cli_introduction/img-01.webp)

hust-mail-cli 的命令概览

## 先把邮件存到本地

配置好账号后，执行：

```
hust-mail-cli sync
```

工具会将邮件保存为 `.eml` 文件，正文和附件都在其中，默认放在 `~/HUST-Mail/` 目录。再次执行时，只下载本地缺少的邮件。

收信使用只读 IMAP，不会改变邮箱里的已读状态，也不会删除或修改远端邮件。本地归档同样不会跟随远端删除，适合留一份邮件备份。

默认同步所有可读取文件夹中的全部历史邮件。如果只是想先试用，可以缩小范围：

```
hust-mail-cli sync --mailbox INBOX --days 7
```

这条命令只下载收件箱中最近一周的邮件。`--days` 限制的是本次新增下载，不会清理已经保存的旧邮件。

第一次同步可能需要较长时间，终端会显示进度。SSH 断开或同步中断后，可以重新运行命令继续。

## 搜索、阅读和提取附件

邮件归档到本地后，查询和阅读都不需要连接邮箱。

比如，找主题中带“通知”的邮件：

```
hust-mail-cli search --subject "通知"
```

查正文里提到的内容：

```
hust-mail-cli search --body "项目进展"
```

也可以按发件人、收件人或日期筛选。想看最新的匹配结果，可以加上：

```
hust-mail-cli search "会议" --sort newest --limit 20
```

搜索结果里包含邮件路径，把路径传给 `read` 即可阅读：

```
hust-mail-cli read /path/to/message.eml
```

`read` 会解码邮件正文。只有 HTML 正文时，会转换成文本展示，不加载外部图片，也不执行脚本。需要保留原始格式的场合，可以使用 `read --raw` 输出原始邮件字节。

![在演示邮件中搜索主题，并阅读解码后的正文](/assets/images/20261025_hust_mail_cli_introduction/img-02.webp)

在演示邮件中搜索主题，并阅读解码后的正文

*本地搜索和阅读的实际输出。图中用 `jq` 选取部分搜索字段，方便展示；CLI本身不依赖 `jq`*

附件有单独的命令：

```
# 查看邮件里有哪些附件
hust-mail-cli attachments list /path/to/message.eml

# 导出到指定目录
hust-mail-cli attachments export /path/to/message.eml \
  --output ~/Downloads/mail-attachments
```

导出不会修改原始邮件，也不会覆盖目录里已经存在的文件。

![列出附件、导出附件，并查看导出的演示文件](/assets/images/20261025_hust_mail_cli_introduction/img-03.webp)

列出附件、导出附件，并查看导出的演示文件

## 发一封纯文本邮件

目前的发信功能比较简单，支持指定收件人、主题和纯文本正文：

```
hust-mail-cli send \
  --to recipient@example.com \
  --subject "运行结果" \
  --body-file report.txt
```

正文可以直接通过 `--body` 提供，也可以从文件或标准输入读取。对于在服务器上跑任务的同学，可以在任务完成后，将整理好的结果作为邮件正文发送。

只有显式执行 `send` 才会发信。同步、搜索和阅读不会触发发送。

暂时还不支持附件发送、HTML 邮件、回复和转发。命令显示提交成功，表示 SMTP 服务器已接受邮件，是否送达仍要以收件方为准。遇到提交结果不确定的情况，先检查邮箱，不要直接反复重发。

## 安装与配置

从源码安装需要 Go 1.26 或更新版本：

```
git clone https://github.com/hust-open-atom-club/hust-mail-cli.git
cd hust-mail-cli
make
make install
```

安装目录需要加入 `PATH`，也可以直接运行仓库里的 `./bin/hust-mail-cli`。

接下来，在华科邮箱网页端生成客户端专用密码。登录邮箱后，点击左上角头像，在菜单中选择“个人设置”。

![头像菜单中的个人设置入口](/assets/images/20261025_hust_mail_cli_introduction/img-04.webp)

头像菜单中的个人设置入口

进入个人设置后，首先看到个人信息页面，点击左侧的“安全设置”。

![个人设置页面左侧的安全设置入口](/assets/images/20261025_hust_mail_cli_introduction/img-05.webp)

个人设置页面左侧的安全设置入口

再选择顶部的“客户端专用密码”标签，就能看到“生成专用密码”按钮。

![客户端专用密码标签、生成按钮和已有的506 Agent条目](/assets/images/20261025_hust_mail_cli_introduction/img-06.webp)

客户端专用密码标签、生成按钮和已有的506 Agent条目

操作步骤：**头像 → 个人设置 → 安全设置 → 客户端专用密码 → 生成专用密码**。专用密码仅在生成时可见，生成后请妥善保存，请勿放进代码仓库或在其他公开场合暴露。

然后运行：

```
hust-mail-cli config init
```

依次填写完整邮箱地址、专用密码和归档目录即可。归档目录直接回车，使用默认的 `~/HUST-Mail/`。

IMAP 和 SMTP 的服务器地址、端口及 TLS 设置已经内置，不需要再填写。配置默认保存在：

```
~/.config/hust-mail-cli/config.json
```

专用密码会以明文保存在这个文件里，请妥善保管。初始化创建的配置文件权限为 `0600`，仅当前用户可以读写。

完成后，可以先检查连接：

```
hust-mail-cli doctor --timeout 15s
```

`doctor` 只检查连接和认证，不发送邮件，也不下载邮件。检查通过后，再执行 `sync`。

## 脚本和智能体怎么用

业务命令支持 `--json` 输出，搜索结果和邮件列表也可以交给其他程序处理。

项目还提供了 `schema` 命令，供智能体查询参数、调用约束以及命令可能产生的副作用：

```
hust-mail-cli schema
hust-mail-cli schema send
```

查询说明本身不会读取凭据或执行邮件操作。让智能体调用时，可以先查命令说明；发送真实邮件需要用户的明确授权。

更完整的参数和示例放在仓库的 `docs/` 目录中，日常使用可以先看 README，遇到具体问题再查对应文档。

项目还在继续完善。欢迎使用华科邮箱的同学试用，遇到问题可以提 Issue，说明运行环境、执行命令和错误信息，记得去掉密码及邮件中的私人内容。也欢迎提交 PR，或者帮助验证不同 Linux 发行版和 CPU 架构上的运行情况。

**项目仓库：** [https://github.com/hust-open-atom-club/hust-mail-cli](https://github.com/hust-open-atom-club/hust-mail-cli)
