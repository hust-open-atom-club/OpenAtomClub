---
title: "syzkaller文档翻译（十五）：配置"
layout: splash
excerpt: "2024-07-12"
date: 2024-07-12
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247484375&idx=1&sn=5278d6ff5ad57192093ffdf590b60bd7&chksm=c08c67babcf05ccf0c64a0c07dbee8d5c4854aa49d56d334effc326602770030ec31b3336d97&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

## 配置

Syzkaller 系统中的 `syz-manager` 进程操作由一个配置文件控制，该文件在调用时通过 `-config` 选项传递。这个配置可基于示例<sup>[1]</sup>进行编写。文件为 JSON 格式，包含多个参数<sup>[2]</sup>。

译自：[https://github.com/google/syzkaller/blob/master/docs/configuration.md](https://github.com/google/syzkaller/blob/master/docs/configuration.md)

选题：jxlpzqc 译者：gitveg 校对：mudongliang

本文由 **HCTT 翻译团队** 原创翻译，**华中科技大学开放原子开源俱乐部**荣誉推出。

### 参考资料

\[1\]

*[https://github.com/google/syzkaller/blob/master/pkg/mgrconfig/testdata/qemu.cfg](https://github.com/google/syzkaller/blob/master/pkg/mgrconfig/testdata/qemu.cfg)*

\[2\]

*[https://github.com/google/syzkaller/blob/master/pkg/mgrconfig/config.go](https://github.com/google/syzkaller/blob/master/pkg/mgrconfig/config.go)*
