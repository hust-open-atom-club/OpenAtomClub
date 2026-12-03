---
title: "syzkaller文档翻译系列（四）：如何使用syzkaller"
layout: splash
excerpt: "2024-04-06"
date: 2024-04-06
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247484057&idx=1&sn=109019e65a2f7e1081de2697586b526d&chksm=c04a630187206f2263f22611a83db246bbd0eb6307a9b1fed8e941305e68c4e0e1d59a69ccc8&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

## 本文介绍继安装 syzkaller 后如何使用 syzkaller 。

**如何使用 syzkaller**

**运行方式**

启动 syz-manager 命令如下：

```
./bin/syz-manager -config my.cfg
```

syz-manager 进程将进入 VMs 并开始在其中进行模糊测试。\-config 命令行选项给出了配置文件的位置此处\[1\]对其进行了描述。syzkaller 发现的崩溃、统计信息和其他信息都暴露在管理器配置中指定的 HTTP 地址上。

**崩溃**

一旦 syzkaller 在某个 VM 中检测到内核崩溃，它将自动开始重现这个崩溃的过程（除非你在配置中指定 "reproduce": false）。默认情况下，它将使用 4 个 VM 来重现崩溃，然后缩小引起崩溃的程序。这可能会停止模糊测试，因为所有的 VM 可能都在忙于重现检测到的崩溃。重现一个崩溃的过程可能需要从几分钟到一个小时不等，这取决于崩溃是否容易重现或根本不可重现。由于这个过程并不完美，有一种尝试手动重现崩溃的方法，如此处\[2\]所描述。如果成功找到复现程序，它可以生成两种形式之一：syzkaller 程序或 C 程序。Syzkaller 总是尝试生成更用户友好的 C 语言复现程序，但有时因为各种原因失败（例如轻微不同的时间间隔）。如果 syzkaller 仅生成 syzkaller 程序，在这种情况下，有一种方式\[3\]可以执行这些程序来手动重现和调试崩溃

**Hub**

如果你正在运行多个 syz-manager 实例，有一种方法可以将它们连接起来并允许交换程序和复现程序，详细信息见这里\[4\]。

**报告错误**

查看这里\[5\]的说明，了解如何报告 Linux 内核错误。

译自：[https://github.com/google/syzkaller/blob/master/docs/usage.md](https://github.com/google/syzkaller/blob/master/docs/usage.md)  

选题：jxlpzqc 译者：moyihust 校对：mudongliang

本文由 HCTT 翻译团队\[6\] 原创翻译，华中科技大学开放原子开源俱乐部\[7\]荣誉推出。

---

\[1\]:TranslateProject/sources/syzkaller/configuration.md at master · hust-open-atom-club/TranslateProject (github.com)

\[2\]:TranslateProject/sources/syzkaller/reproducing\_crashes.md at master · hust-open-atom-club/TranslateProject (github.com)

\[3\]:TranslateProject/sources/syzkaller/reproducing\_crashes.md at master · hust-open-atom-club/TranslateProject (github.com)  

\[4\]:TranslateProject/sources/syzkaller/hub.md at master · hust-open-atom-club/TranslateProject (github.com)

\[5\]:TranslateProject/sources/syzkaller/linux/reporting\_kernel\_bugs.md at master · hust-open-atom-club/TranslateProject (github.com)

\[6\]:[https://github.com/hust-open-atom-club/translate-project](https://github.com/hust-open-atom-club/translate-project)  

\[7\]:[https://github.com/hust-open-atom-club](https://github.com/hust-open-atom-club)
