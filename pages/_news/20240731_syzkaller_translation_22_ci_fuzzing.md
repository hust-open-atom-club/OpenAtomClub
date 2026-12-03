---
title: "syzkaller文档翻译系列（二十二）：Continuous integration fuzzing"
layout: splash
excerpt: "2024-07-31"
date: 2024-07-31
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247484443&idx=1&sn=4a6fcd90b9704a8be53b9b1cdc420d74&chksm=c0370744b91ab06e538a1507456ef89a377694ada32f85ab891bb18613046bf4b8204d539886&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

## 持续集成模糊测试

syz-ci<sup>[1]</sup> 命令为基于 syzakller 的持续模糊测试提供支持。它运行一些 syzkaller 管理器，并为这些管理器轮询并重建内核镜像，同时轮询并重建 syzkaller 二进制文件。

---

译自：

[https://github.com/google/syzkaller/blob/master/docs/ci.md](https://github.com/google/syzkaller/blob/master/docs/ci.md)

选题： jxlpzqc 译者： mudongliang 校对： gitveg

本文由 **HCTT 翻译团队** 原创翻译，**华中科技大学开放原子开源俱乐部**荣誉推出。

### **参考资料**

\[1\]

syz-ci: *[https://github.com/google/syzkaller/tree/master/syz-ci](https://github.com/google/syzkaller/tree/master/syz-ci)*
