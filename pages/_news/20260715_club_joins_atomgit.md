---
title: "俱乐部开辟开源第二阵地：入驻 AtomGit"
layout: splash
excerpt: "2026-07-15"
date: 2026-07-15
source_url: "https://mp.weixin.qq.com/s/2rji9hw4KfM5XlsmC2NBzw"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

> 多一个平台，多一条道路——让更多人更顺畅地参与开源。

---

## 一、我们做了什么

**华科开放原子开源俱乐部**正式在 AtomGit（开放原子开源基金会旗下代码托管平台）开设组织账号，将部分维护的仓库同步至 AtomGit 进行日常维护。

这是我们继 GitHub 之后的第二个开源阵地。原有的仓库与协作体系保持不变，AtomGit 上的仓库与现有仓库互有镜像，你可以在任一平台上找到我们的项目。

**为什么开辟“第二阵地”？**

此前俱乐部的 GitHub 组织账号曾被平台标记（flag），导致外部用户无法正常访问俱乐部项目，对俱乐部部分项目的维护和开发造成了困扰。虽然账号最终顺利解封，但这次经历让我们意识到——将所有项目完全押注在单一平台上，始终存在不确定性。开辟 AtomGit 第二阵地，既是未雨绸缪，也让俱乐部的开源项目拥有了更稳健、更具韧性的托管体系。

---

## 二、为什么是 AtomGit？

选择 AtomGit，我们主要考虑了以下几点：

**1\. 更稳定的国内访问体验**

对于以国内高校学生为主力的俱乐部成员来说，代码托管平台的访问稳定性直接影响日常协作效率。AtomGit 作为本土平台，在网络延迟和可达性上有着天然优势，能让大家 `git clone`、`git push` 更加顺畅。

**2\. 与开放原子生态的自然契合**

AtomGit 是开放原子开源基金会的官方托管平台，近两年在 CI/CD、Pages 部署、Issue 管理等核心能力上成熟度提升显著，入驻 AtomGit 是顺理成章的一步。

**3\. 多一个入口，多一群贡献者**

每一个开源项目都希望触达更多的开发者和用户。在 AtomGit 上开设阵地，意味着那些更习惯使用本土平台的开发者也能方便地找到我们、参与进来。

---

## 三、启动 AtomGit 首个项目：AtomGit CLI

> 让命令行成为 AtomGit 的高效入口。

除了同步现有仓库，我们还在 AtomGit 上启动了首个原创项目——**AtomGit CLI**（命令行工具 `ag`）。

![AtomGit 首页最新 G-Star 项目列表，红框标出华中科技大学开放原子开源俱乐部的 atomgit-cli 仓库](/assets/images/20260715_club_joins_atomgit/img-01.webp)

`ag` 是一款受 GitHub CLI (`gh`) 启发的 AtomGit 命令行工具，使用 Go 语言与 Cobra 框架开发，目前已发布 **v0.5.0**。它将 AtomGit 上的常见操作全部搬到了终端里，让你无需离开命令行即可高效完成日常开发工作流。

**目前已支持的功能：**

- 🔐 **认证管理**：支持 OAuth 浏览器登录与个人访问令牌（PAT），一键管理凭据
- 📦 **仓库操作**：创建、查看、克隆、Fork、删除仓库，支持分页列表
- 🔀 **Pull Request**：创建、查看、关闭 PR，支持行内评论、回复与树形评论展示
- 🐛 **Issue 跟踪**：创建、查看 Issue，支持评论与状态筛选
- 🏷️ **标签与版本**：管理仓库标签，查看版本信息
- 🌐 **跨平台支持**：提供 Linux、macOS、Windows (amd64/arm64) 预编译包，支持 GoReleaser 自动化发布

**快速上手：**

```
# 克隆项目
git clone https://gitcode.com/hust-open-atom-club/atomgit-cli.git

# 构建
cd atomgit-cli && make build

# 登录并开始使用
./bin/ag auth login
./bin/ag repo list
```

项目完全开源，欢迎 Star、试用和贡献代码！现在项目已经进入测试阶段，我们需要测试人员对项目功能进行细节而全面的测评，有兴趣的开发者可以通过邮箱联系我们。

> 📌 项目地址：[https://atomgit.com/hust-open-atom-club/atomgit-cli](https://atomgit.com/hust-open-atom-club/atomgit-cli)
> 
> 📌 联系邮箱：opensource@openatom.club

此外，我们还基于 `ag` CLI 构建了 **AtomGit Skills**——一套面向 AI 编码助手的可复用技能包，覆盖「计划 Issue → 实现代码 → 审查 PR」的完整开发流水线，让 AI 助手能够直接通过 `ag` 驱动 AtomGit 平台完成协作任务。欢迎一同探索 AI + 开源协作的更多可能 🚀

> 📌 项目地址：[https://atomgit.com/hust-open-atom-club/atomgit-skills](https://atomgit.com/hust-open-atom-club/atomgit-skills)

---

## 四、如何参与？

现在你可以通过 AtomGit 直接参与我们的项目了：

| 操作 | 说明 |
| --- | --- |
| 克隆仓库 | git clone https://gitcode.com/hust_open_atom_club/【仓库名】.git |
| 提交 Issue | 前往 AtomGit 对应仓库的 Issues 页面 |
| 提交 PR | Fork → 开发 → 向 AtomGit 仓库发起 Pull Request |
| 查看文档 | 各仓库 README 已同步更新 |

> 💡 原有参与渠道保持畅通，你可以在任意平台提交反馈，我们都会及时处理。

---

## 五、写在最后

开源的精神在于开放与协作，平台只是承载这种精神的容器。开辟第二阵地，不是为了告别什么，而是为了迎接更多人——让每一行代码被更多人看到，让每一个想参与的人都能畅通无阻地加入进来。

如果你对新阵地的使用有任何疑问或建议，欢迎在仓库 Issue 区提出，或者在俱乐部群内直接交流。

感谢每一位贡献者和关注者的支持 🚀

---

> 📌 俱乐部 AtomGit 主页：[https://atomgit.com/hust-open-atom-club](https://atomgit.com/hust-open-atom-club)
> 
> 📌 如有任何问题，欢迎通过 Issue 或俱乐部官方渠道联系我们。

Assisted-by:Deepseek-V4-Pro
