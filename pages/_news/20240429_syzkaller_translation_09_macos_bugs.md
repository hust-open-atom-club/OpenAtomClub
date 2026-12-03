---
title: "syzkaller文档翻译（九）：macOS 内核中已经找到的 BUG"
layout: splash
excerpt: "2024-04-29"
date: 2024-04-29
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247484138&idx=2&sn=fa82e4f362c0ef5c6792fbc6ffdc86a0&chksm=c0b97e7f9dc3313bf43c88ffa8f1ab3f733a5fbfa85fbe52271e3ad9f2cb51c18ab3fac3b149&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

[panicall](https://twitter.com/panicaII) 已经将 syzkaller ([[1]](https://i.blackhat.com/eu-18/Wed-Dec-5/eu-18-Juwei_Lin-Drill-The-Apple-Core.pdf)([video](https://www.youtube.com/watch?v=zDXyH8HxTwg)),[[2]](https://conference.hitb.org/hitbsecconf2019ams/materials/D2T2%20-%20PanicXNU%203.0%20-%20Juwei%20Lin%20&%20Junzhi%20Lu.pdf)) 移植到 `Darwin/XNU`，并发现了 [50 多个漏洞](https://twitter.com/panicaII/status/1070696972326133760))，包括在[苹果安全更新](https://support.apple.com/en-us/HT209341)中提到的 `CVE-2018-4447` 和 `CVE-2018-4435`。然而，他并没有将他的工作提交到 syzkaller 上游。

自 2021 年以来，Syzkaller 已经能够对 macOS 进行模糊测试，但由于许可证原因，它尚未集成到 syzbot 中。
