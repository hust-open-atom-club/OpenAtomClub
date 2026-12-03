---
title: "kernel 文档翻译系列（八）：Linux ABI 描述"
layout: splash
excerpt: "2024-08-20"
date: 2024-08-20
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247484476&idx=1&sn=9bf460b1a47fbd1ea575162e52796369&chksm=c0c3635b5204070ff4dbe5d9daf8d8650e408b40efcb6f745bf8fff57a3bb0b6036ccd7b0815&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

**一、ABI 稳定符号**

文档记录了开发者定义为稳定的接口。

用户空间程序可以没有限制地自由使用这些接口，并且这些接口将在未来至少2年内保证向后兼容。

大多数接口（如系统调用）预期将永远不会改变，并始终可用。

**二、ABI 测试符号**

文档记录了被认为稳定的接口，因为这些接口的主要开发已经完成。

接口可以被更改以添加新功能，但当前接口不会因此被破坏，除非在它们当中发现了严重错误或安全问题。

用户空间程序可以开始依赖这些接口，但它们必须清楚在这些接口被标记为稳定之前可能会发生的变化。

强烈鼓励使用这些接口的程序将其名称添加到这些接口的描述中，以便内核开发者在发生任何变化时可以轻松地通知它们。

**三、ABI 废弃符号**

文档记录了仍保留在内核中的接口，但它们已被标记为将在稍后某个时间点被移除。

接口的描述将记录其被废弃的原因，以及预期何时会被移除。

---

译自：[https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/Documentation/admin-guide/abi.rst](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/Documentation/admin-guide/abi.rst)

译自：[https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/Documentation/admin-guide/abi-stable.rst](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/Documentation/admin-guide/abi-stable.rst)

译自：[https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/Documentation/admin-guide/abi-testing.rst](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/Documentation/admin-guide/abi-testing.rst)

译自:[https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/Documentation/admin-guide/abi-obsolete.rst](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/Documentation/admin-guide/abi-obsolete.rst)

选题：tttturtle-russ 译者：ElizaXiao

本文由 HCTT 翻译团队 原创翻译，华中科技大学开放原子开源俱乐部荣誉推出。
