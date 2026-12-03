---
title: "syzkaller文档翻译（十六）：Linux 内核 USB/IP 子系统的模糊测试"
layout: splash
excerpt: "2024-07-15"
date: 2024-07-15
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247484389&idx=1&sn=6610d253a528c5965d1a677895b36431&chksm=c03cd3ac833979e31ad4454abefcb28d4e7c40417a4ed4a284cb7ffa171bbf541fa0cd54defe&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

## Linux 内核 USB/IP 子系统的模糊测试

Syzkaller 支持对 Linux 内核 USB/IP 子系统进行外部模糊测试。我们可以设置一个虚拟网络，并将 USB/IP 数据包发送到客户端内核，仿佛它们从外部服务器获取。USB/IP 模糊测试需要启用 USB/IP 配置。你可以在配置部分找到相关列表。

目前，Syzkaller 仅支持对 USB/IP 客户端进行模糊测试，这包括两个主要部分：

1. USB/IP 伪系统调用。
2. Syzkaller 描述。

### 配置

以下配置应该为 USB/IP 启用：

```
CONFIG_USBIP_CORE=yCONFIG_USBIP_VHCI_HCD=yCONFIG_USBIP_VHCI_HC_PORTS=8CONFIG_USBIP_VHCI_NR_HCS=8CONFIG_USBIP_HOST=yCONFIG_USBIP_VUDC=yCONFIG_USBIP_DEBUG=y
```

### 伪系统调用

目前，Syzkaller 定义了一个 USB/IP 伪系统调用和一个 USB/IP 特定的写系统调用（参见此处<sup>[1]</sup>获取伪系统调用和此处<sup>[2]</sup>获取其 syzkaller 描述）：

`syz_usbip_server_init` 设置 USB/IP 服务器。它创建一对连接的套接字并打开 `/sys/devices/platform/vhci_hcd.0/attach` 文件。随后，这个伪系统调用将 USB/IP 客户端的套接字描述符以及用于 USB/IP 连接的端口号、USB 设备 ID 和 USB 设备速度写入该文件，以便 USB/IP 客户端和服务器之间开始通信，并且客户端的内核可以从服务器接收 USB/IP 数据包。

`write$usbip_server` 通过使用服务器的套接字描述符向客户端发送 USB/IP 数据包（特别是 `USBIP_RET_SUBMIT` 和 `USBIP_RET_UNLINK` 数据包）。我们假设服务器可以发送任意 USB/IP 数据包，而不是模拟一个真实设备。这些数据包最终会进入客户端的内核并在那里解析。

### 进一步改进

1. 对 USB/IP 的服务器端进行模糊测试。
2. 收集来自 USB/IP 内核代码的覆盖率。

### 参考资料

\[1\]

*[https://github.com/google/syzkaller/blob/master/executor/common\_linux.h](https://github.com/google/syzkaller/blob/master/executor/common_linux.h)*

\[2\]

*[https://github.com/google/syzkaller/blob/master/sys/linux/usbip.txt](https://github.com/google/syzkaller/blob/master/sys/linux/usbip.txt)*
