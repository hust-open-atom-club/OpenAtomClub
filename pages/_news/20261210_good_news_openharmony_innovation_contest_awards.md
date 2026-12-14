---
title: "喜报 ｜ 华中科技大学开源鸿蒙技术俱乐部两支队伍在 2026 开源鸿蒙大学生创新大赛双双获奖"
layout: splash
excerpt: "2026-12-10"
date: 2026-12-10
source_url: "https://mp.weixin.qq.com/s/RSHDT3vxEFQ6TzEx31MzFw"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---
11 月 28 日，2026 开源鸿蒙技术大会在南京扬子江国际会议中心举行。大会由开源鸿蒙项目群技术指导委员会（TSC）主办、华为承办，参会规模超 7600 人，覆盖 800 余家生态企业、250 余所高校院所。大会期间，2026 开源鸿蒙大学生创新大赛获奖名单正式揭晓，华中科技大学开源鸿蒙技术俱乐部成员组成的两支队伍双双获奖。

## 赛事简介

2026 开源鸿蒙大学生创新大赛由开源鸿蒙项目群技术指导委员会主办、AtomGit 承办，面向全国高校学生开发者，聚焦开源鸿蒙技术生态建设。本届大赛设系统与技术创新、PC 专项积分赛、校园与创新应用三个赛道，共吸引全国 200 余所高校、1300 余名学生、700 余支队伍参赛。经线上初赛选拔与现场二十余位评审专家共同评审，最终 70 支高校队伍脱颖而出斩获全国奖项。

## 获奖详情

在系统与技术创新赛道中，俱乐部两支队伍同获潜力无限奖，指导教师均为周威老师。

### PolicyLoop 团队

**成员：** 苏子峰 · 王子优 · 曹灿

作品《PolicyLoop——OpenHarmony SELinux denial 日志多 agent 自动化解析》关心的是“日志读得懂、策略改得准”。答辩现场，他们把一条 `avc: denied` 从出现到被解释、被修复的完整链路讲了一遍。

![PolicyLoop 团队在系统与技术创新赛道答辩](/assets/images/20261210_good_news_openharmony_innovation_contest_awards/img-01.webp)

PolicyLoop 团队在系统与技术创新赛道答辩

![PolicyLoop 队员在答辩现场介绍作品的实现路径](/assets/images/20261210_good_news_openharmony_innovation_contest_awards/img-02.webp)

PolicyLoop 队员在答辩现场介绍作品的实现路径

### gema 团队

**成员：** 周承志 · 郑阿伟 · 李士伊

作品《面向 OpenHarmony 的多模态智能测试系统》站在应用侧，让上架前的那遍测试少一点“人肉点”。展台边、答辩台上，三张照片记录了他们的这一天。

![gema 团队在大会现场调试参赛作品](/assets/images/20261210_good_news_openharmony_innovation_contest_awards/img-03.webp)

gema 团队在大会现场调试参赛作品

![gema 团队在系统与技术创新赛道答辩](/assets/images/20261210_good_news_openharmony_innovation_contest_awards/img-04.webp)

gema 团队在系统与技术创新赛道答辩

![gema 队员在答辩现场回应评审的追问](/assets/images/20261210_good_news_openharmony_innovation_contest_awards/img-05.webp)

gema 队员在答辩现场回应评审的追问

## 作品简介

PolicyLoop 面向 OpenHarmony 的安全子系统。当系统功能被 SELinux 策略挡住时，日志里往往只留下一行 `avc: denied`，而规则又散落在上千个 `.te` 文件里，“看见报错就补一条 allow”便成了最常见的做法——但这很容易把一次越权尝试固化成永久授权。PolicyLoop 做的就是把这条日志读懂：判断这条拒绝该不该补、补在哪一条规则、权限该收多窄，再通过一条带复核与回归验证的流水线，完成策略修复与效果校验。

![PolicyLoop 平台界面：从输入一条 avc denial 日志，到定位策略、给出最小权限修复方案并完成验证](/assets/images/20261210_good_news_openharmony_innovation_contest_awards/img-06.webp)

PolicyLoop 平台界面：从输入一条 avc denial 日志，到定位策略、给出最小权限修复方案并完成验证

gema 的作品则站在应用侧。面向 OpenHarmony 应用，他们把界面理解、用例生成与执行反馈串成一条自动化测试链路，让应用在上架前能被更充分地“跑一遍”，减少过去只能靠人工点测才能发现的问题。

## 关于开源

两个项目的代码与文档均已开源，复现步骤与测试数据也一并公开。这种“留痕”的工作其实很费功夫，为什么还要坚持做？两支队伍的回答各有侧重：

> **PolicyLoop 队长苏子峰**：开源不是把代码放上去就完事。这是给人补权限的工具，别人得能复跑、能挑错、能接着改——经不起复现的结论，不算结论。

> **gema 团队队长周承志**：测试工具自己得先经得起测。用例和跑法都摊开，别人才看得清我们测到了什么、又漏了什么。

## 结语

再次祝贺 PolicyLoop 团队与 gema 团队在 2026 开源鸿蒙大学生创新大赛中获奖！

一支队伍盯着权限该收多窄，一支队伍盯着应用能跑多稳——都是不算显眼、却又在生态里绕不开的基础活。这种肯下“笨功夫”的扎实劲儿，恰恰是安全与质量方向最该有的样子。

前路漫漫，行则将至。期待俱乐部的每一位成员继续沉下心打磨技术，在国产操作系统的底座上，写下更多经得起检验的代码。
