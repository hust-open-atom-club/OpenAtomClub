---
title: "Github 知识分享：分支保护（Branch Protection Rule）"
layout: splash
excerpt: "2026-03-15"
date: 2026-03-15
source_url: "https://mp.weixin.qq.com/s/VxiMxiWXfgu0wOg7bselvA"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

**GitHub** “小白”看过来！👋

今天想和大家聊聊 GitHub 里的“安全卫士”——**分支保护规则** (Branch Protection Rule)！🛡️

简单来说，它就像给你的主代码分支（通常是 `main` 或 `master`）装上了一道坚固的防火墙，防止因为误操作导致代码库“翻车”。🚗💨

### 🤔 为什么要用它？

想象一下，如果有人不小心直接向主分支推送了有问题的代码，或者强制覆盖了历史记录，后果可能会很严重！😱 分支保护规则可以强制团队遵循规范的协作流程，确保代码的稳定与安全。

### ⚙️ 它能做什么？

设置好规则后，你就可以：

- **禁止直接推送**：任何人（包括管理员）都不能直接 `git push` 到主分支。
- **强制代码审查**：所有修改必须通过 Pull Request (PR) 提交，并至少获得一名成员的批准。
- **要求状态检查**：PR 必须通过 CI/CD 流水线（如单元测试、代码格式检查）后才能合并。

### 🚀 如何设置？

别被名字吓到，设置起来超级简单！

1. 进入你的 GitHub 仓库，点击 **Settings**。

![GitHub 仓库页面，顶部 Settings 标签被红框标出](/assets/images/20260315_github_branch_protection_rule/img-01.webp)

2. 在左侧菜单选择 **Branches** ，点击 **add branch ruleset**。

![分支保护规则设置页，左侧 Branches 菜单和 Add branch ruleset 按钮被红框标出](/assets/images/20260315_github_branch_protection_rule/img-02.webp)

3. 找到 **Target branches**,点击 **Add target**添加目标分支。

![Target branches 设置区，Add target 下拉按钮被红框标出](/assets/images/20260315_github_branch_protection_rule/img-03.webp)

4. 常用的选项有：

- **Require a pull request before merging** (要求合并前必须有 PR)

![已勾选 Require a pull request before merging，Required approvals 设为 0](/assets/images/20260315_github_branch_protection_rule/img-04.webp)

- **Require status checks to pass**（要求状态检查通过）

![已勾选 Require status checks to pass，下方提示 No checks have been added](/assets/images/20260315_github_branch_protection_rule/img-05.webp)

- **Include administrators** (对管理员也生效，强烈推荐！)

注意，目前最新的 **Github** 分支保护规则（**Ruleset**）中，\"Include administrators\"功能被 **白名单（bypass）** 取代了，**白名单**为空，默认对所有人生效。

![Bypass list 为空，Add bypass 按钮被红框标出](/assets/images/20260315_github_branch_protection_rule/img-06.webp)

- **Block force pushes**(阻止强制推送)

![已勾选 Block force pushes（阻止强制推送）](/assets/images/20260315_github_branch_protection_rule/img-07.webp)

- **Require deployments to succeed**（要求部署成功）

![已勾选 Require deployments to succeed，未添加部署环境](/assets/images/20260315_github_branch_protection_rule/img-08.webp)

5. 点击 **Create**，大功告成！🎉

![Rules 规则列表页面，底部 Create 按钮被红框标出](/assets/images/20260315_github_branch_protection_rule/img-09.webp)

从现在开始，所有代码变更都必须通过 PR 进行，让你的项目管理更上一层楼！🚀

#GitHub #Git #编程 #软件开发 #新手教程
