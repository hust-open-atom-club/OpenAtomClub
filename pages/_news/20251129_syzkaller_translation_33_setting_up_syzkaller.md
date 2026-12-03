---
title: "syzkaller文档翻译系列（三十三）：How to set up syzkaller"
layout: splash
excerpt: "2025-11-29"
date: 2025-11-29
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247488256&idx=1&sn=2d7239200e0a605a9321c25c4de3bd34&chksm=c020f5943414d56615f8f68eca101c54b2cc86e91c85fbbd72d15126208a173e222bd4cc224b&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

## 如何设置 syzkaller

针对 Linux 内核进行模糊测试的通用设置说明概述于此处<sup>[1]</sup>。

其他内核的配置方法请参见：Akaros<sup>[2]</sup>,FreeBSD<sup>[3]</sup>,Darwin/XNU<sup>[4]</sup>,Fuchsia<sup>[5]</sup>,NetBSD<sup>[6]</sup>,OpenBSD<sup>[7]</sup>,Windows<sup>[8]</sup>.

按照说明完成设置后，您应该能够运行 `syz-manager`，看到它执行测试程序，并能够访问 `http://127.0.0.1:56741`（或您在管理配置中指定的其他地址）提供的统计数据。若一切运行正常，典型的执行日志如下所示：

```
$ ./bin/syz-manager -config=my.cfg
2017/06/14 16:39:05 loading corpus...
2017/06/14 16:39:05 loaded 0 programs (0 total, 0 deleted)
2017/06/14 16:39:05 serving http on http://127.0.0.1:56741
2017/06/14 16:39:05 serving rpc on tcp://127.0.0.1:34918
2017/06/14 16:39:05 booting test machines...
2017/06/14 16:39:05 wait for the connection from test machine...
2017/06/14 16:39:59 received first connection from test machine vm-9
2017/06/14 16:40:05 executed 293, cover 43260, crashes 0, repro 0
2017/06/14 16:40:15 executed 5992, cover 88463, crashes 0, repro 0
2017/06/14 16:40:25 executed 10959, cover 116991, crashes 0, repro 0
2017/06/14 16:40:35 executed 15504, cover 132403, crashes 0, repro 0
```

此时重要的是需确保 syzkaller 能够收集已执行程序的代码覆盖率（除非您在配置中指定了 `"cover": false` 或您测试的内核尚未支持覆盖率收集）。网页上的 `cover` 计数器应显示非零值。

配置文件格式的更多信息请参见此处<sup>[9]</sup>。

故障排查技巧请参阅此文档<sup>[10]</sup>。

译自：[https://github.com/google/syzkaller/blob/master/docs/setup.md](https://github.com/google/syzkaller/blob/master/docs/setup.md)

选题：mudongliang 译者：CAICAIIs 校对：yinchunyuan

本文由 **HCTT 翻译团队** 原创翻译，**华中科技大学开放原子开源俱乐部**荣誉推出。

参考资料

\[1\]

此处: *linux/setup.md*

\[2\]

Akaros: *akaros/README.md*

\[3\]

FreeBSD: *freebsd/README.md*

\[4\]

Darwin/XNU: *darwin/README.md*

\[5\]

Fuchsia: *fuchsia/README.md*

\[6\]

NetBSD: *netbsd/README.md*

\[7\]

OpenBSD: *openbsd/setup.md*

\[8\]

Windows: *windows/README.md*

\[9\]

此处: *configuration.md*

\[10\]

此文档: *troubleshooting.md*
