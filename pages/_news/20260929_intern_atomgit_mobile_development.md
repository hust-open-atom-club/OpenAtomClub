---
title: "开源实习招募 | AtomGit Mobile开发"
layout: splash
excerpt: "2026-09-29"
date: 2026-09-29
source_url: "https://mp.weixin.qq.com/s/Z3F9-Zm_LM7-WxdYfUvjmQ"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

你是否想过，把 AtomGit 的协作工作台装进口袋？ 在手机上查看项目动态、处理待办 Issue、评审 Pull Request、跟进流水线状态，并让每一次评论、批准和已读操作都能真实回读、状态一致？

华科开放原子开源俱乐部现发布开源实习课题，招募 **Android / Kotlin / Jetpack Compose 方向同学**，两人组队，共同打造一款面向 AtomGit 用户的 **原生 Android 移动工作台**。

不是简单套壳网页，也不是调用几个 API 的演示 Demo。你将围绕真实 OpenAPI，逐端点验证认证、权限、分页与响应字段，构建以 **动态、待办、通知、我的**为核心入口、能够安装和使用的首版移动应用。

## 课题速览

- **课题名称**：AtomGit Mobile Android 客户端的设计与实现
- **指导导师**：慕冬亮
- **开发语言**：Kotlin；UI 使用 Jetpack Compose
- **项目时长**：12 周，项目合计 240–320 人时，以 280 人时为排期基线；领取课题后 3 个月内完成开发与验收
- **团队规模**：2 名同学协作开发
- **投入说明**：两人平均分担时，每人每周约投入 10–14 小时；前两周根据团队经验与接口验证结果复核投入
- **难度等级**：高级
- **版本目标**：交付以了解项目动态和处理当前用户 AtomGit 待办为核心、能够安装和使用的首版移动工作台。第 2 周确定验收范围，第 10 周完成首版功能，第 11–12 周用于测试、修复、文档与验收

## 项目深度解析：打造 AtomGit 的移动工作台

AtomGit 提供仓库托管、Issue 跟踪、合并请求、流水线等开发协作能力。本课题以现有 AtomGit 工作台的任务组织方式为主要参考，以官方给出的资源接口 OpenAPI 为数据来源，建设面向用户的 Android 移动工作台。

应用以 **动态**为默认首页，帮助用户了解本人及选定项目的近期活动；通过 **待办**发现需要自己处理的事项，进入上下文，完成评论或评审并确认结果；仓库、文件和流水线用于支撑待办处理，也可从“我的项目”“我的组织”进入浏览。

首版以原生 Android 应用直接访问已验证接口为基本方案。OAuth 若依赖保密的服务端凭据，或后续需要实时推送服务，另行设计服务端并重新评估范围，不包含在本课题工时内。

核心目标是：

**构建一款以“动态、待办、通知、我的”为四入口、能够真实处理 AtomGit Issue/PR 待办、并在专用测试环境中完成写入后回读闭环的 Android 移动工作台。**

你将围绕三条主线展开：

### 1\. 工作台调研与接口验证

- 梳理现有工作台的待处理/跟进分类、状态、筛选和事项详情路径
- 验证动态、待办、通知、我的项目、我的组织、Issue、PR、CI 等接口能力
- 核实 PAT 登录、OAuth 条件、权限差异、分页、排序、去重和计数口径
- 第 2 周末形成实际接口验证记录，冻结首版验收范围

### 2\. 架构与核心闭环

- 采用 Android 官方推荐分层架构与单向数据流
- Kotlin、Jetpack Compose、Material 3、ViewModel、Coroutines/Flow、Hilt、Retrofit/OkHttp、Room、DataStore、Coil
- 单 Activity，底部仅设 **动态、待办、通知、我的**四个入口，登录后默认进入动态首页
- 优先评估 Navigation 3；第 2 周固定兼容的稳定版本与导航方案
- 凭据使用 Android Keystore 管理密钥，标准加密 API 加密 Token 后保存密文；凭据密文排除备份
- 打通“登录 → 动态首页 → 切换待办 → Issue/PR → 评论/批准 → 回读结果 → 更新待办列表”完整流程

### 3\. 测试、真机与交付

- 单元测试覆盖 ViewModel、Repository、分页、错误映射、限流、取消和写入失败处理
- 使用 Fake Repository、本地 Mock HTTP 服务和脱敏契约样例验证 Android 实际网络客户端
- Compose UI 测试覆盖登录后默认进入动态首页、四入口切换、通知定位事项、评论/批准后返回列表及错误恢复
- 真机检查弱网、断网、令牌失效、权限不足、重复点击、旋转和进程重建
- 交付签名 Release APK，验证干净安装与基本升级流程

---

## 我们寻找这样的同学

如果你符合以下条件中的一个或多个，欢迎申请：

- 具有 Android App 开发经验者优先，有 Kotlin 或 Jetpack Compose 项目实践者更佳；**既有项目经验不是报名硬性条件**
- 具备编程基础，能够使用或在项目初期掌握 Kotlin、Android Studio、Gradle 和 Android 基本生命周期
- 熟悉 Jetpack Compose、Material 3、状态提升、深色模式和基本自适应布局
- 理解分层架构、单向数据流（UDF）、单一事实来源（SSOT），掌握 ViewModel、StateFlow、Coroutines 和生命周期感知的状态收集
- 了解 Repository、按需 UseCase 和构造函数依赖注入，能够使用 Hilt 管理依赖
- 具备 REST API 对接能力，能够使用 Retrofit/OkHttp 处理认证、分页、错误、取消与受控重试
- 理解 PAT、OAuth 授权码、PKCE、浏览器回调和 Android Keystore 的作用及安全边界
- 理解 Git 仓库、分支、提交、Issue、PR 和代码评审的基本语义
- 能够编写单元测试、接口契约测试、Compose UI 测试和开发文档

加分项（有则更佳，没有亦可）：

- 有完整 Android 项目架构经验，熟悉 Compose 状态管理与导航
- 了解 Material 3、深色模式、自适应布局和无障碍基础
- 有 Retrofit/OkHttp、Room、DataStore、Hilt 实际使用经验
- 有 OAuth/PKCE、Android Keystore 或安全存储实践
- 有 AtomGit、GitHub 或其他代码托管平台 API 对接经验
- 有开源项目贡献经历，认同代码 Review 与协作开发流程

## 你的硬核成长

### 掌握真实移动端架构与工程实践

你将不是简单堆页面，而是按照 UI 层、数据层、可选领域层组织工程，在和 AtomGit 后端的协作中感受真实工程开发的工作流。

### 直面真实 API 的认证、分页、限流与一致性

你将逐端点验证接口，处理错误映射、超时、协程取消、响应体有界读取和脱敏等等请求细节。处理真实后端 API 的复杂性，在保证功能逻辑正确性的同时提高用户交互的体验。

### 体验从动态、待办到事项处理的完整移动闭环

你将实现动态首页、待办工作台、通知、我的项目/组织、项目详情、Issue 处理页、PR 处理页和 CI 上下文。切身实地地感受用户体验从设计到落地的全过程，

### 打造开源 Android 客户端项目

本课题预计周期为 **12 周 / 280 人时**，最终你将完成 AtomGit Android 移动工作台，并产出完整文档与测试报告。

最终成果需包括：

- 源码提交至课题指定的 AtomGit 仓库，CI 通过，依赖版本与构建步骤明确
- 基于 Kotlin + Jetpack Compose 的原生 Android 客户端
- 动态、待办、通知、我的，四入口及 Issue/PR 核心处理闭环
- 用户手册、架构与数据模型说明、实际接口调用清单、测试报告
- 签名 Release APK，验证干净安装与基本升级流程
- 技术博客或课题总结 PPT 等展示材料

## 如何加入

如果你对 Android 原生开发、Jetpack Compose、真实 API 对接、移动端协作工具和开源工程实践充满热情，欢迎申请本课题。

请将你的 **个人简历**（必须）和 **任何能够展示你工程能力的材料**（可选，如 AtomGit/GitHub 仓库、Compose 项目、APK、技术博客等）发送至招募邮箱。

📧 **邮箱地址**：dzm91@hust.edu.cn

邮件标题请注明：

`【开源实习申请】AtomGit Mobile Android 客户端 + 姓名`

华科开放原子开源俱乐部期待你的加入！

Assisted-by: DeepSeek V4.1 Flash
