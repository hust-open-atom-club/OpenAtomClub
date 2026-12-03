---
title: "syzkaller文档翻译（十）：Linux 所特有的 syzkaller 内部机制"
layout: splash
excerpt: "2024-04-29"
date: 2024-04-29
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247484138&idx=3&sn=e9566767afafbdb7803c7536769da576&chksm=c08084c056ece24ca16158ed3584970b65ca8949b419028df258e8b56272d0525e3f505d83f7&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

## Linux 所特有的 syzkaller 内部机制

可以使用 syzkaller 对一些 Linux 内核系统调用接口进行模糊测试：

- 有关网络堆栈的详细信息，请参阅这里<sup>[1]</sup>。
- 有关 USB 堆栈的详细信息，请参阅这里<sup>[2]</sup>。

### 参考资料

\[1\]

这里: *external\_fuzzing\_network.md*

\[2\]

这里: *external\_fuzzing\_usb.md*
