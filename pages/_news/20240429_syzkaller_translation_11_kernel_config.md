---
title: "syzkaller文档翻译（十一）：Linux 内核编译配置"
layout: splash
excerpt: "2024-04-29"
date: 2024-04-29
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247484138&idx=1&sn=022d2ce4926037d622279f95e07abbae&chksm=c07e55b1bb26cf7fb5c66c787308baee477e929dfe20fa5634d50607e650def0b116c9b2e75e&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

`syzkaller` 推荐的内核配置一览。参考配置详见 syzbot config<sup>[1]</sup>。

## Syzkaller 功能

启用覆盖率收集对于提高模糊测试的有效性极其重要：

```
CONFIG_KCOV=yCONFIG_KCOV_INSTRUMENT_ALL=yCONFIG_KCOV_ENABLE_COMPARISONS=yCONFIG_DEBUG_FS=y
```

特别注意，如果你在测试一个旧版内核，`CONFIG_KCOV_ENABLE_COMPARISONS` 功能同样需要 `gcc8+` 和如下修改:

```
    kcov: support comparison operands collection    kcov: fix comparison callback signature
```

使用 内核内存泄露检测器 (kmemleak)<sup>[2]</sup> 检测内存泄漏：

```
CONFIG_DEBUG_KMEMLEAK=y
```

在网页界面显示代码覆盖率：

```
CONFIG_DEBUG_INFO=y
```

检测启用的内核系统调用和字长：

```
CONFIG_KALLSYMS=yCONFIG_KALLSYMS_ALL=y
```

为更好地构建沙盒：

```
CONFIG_NAMESPACES=yCONFIG_UTS_NS=yCONFIG_IPC_NS=yCONFIG_PID_NS=yCONFIG_NET_NS=yCONFIG_CGROUP_PIDS=yCONFIG_MEMCG=y
```

为利用 `namespace` 实现沙盒：

```
CONFIG_USER_NS=y
```

为了能够在虚拟机中运行，通常需要 `make kvm_guest.config`。

tools/create-image.sh<sup>[3]</sup> 生成的 Debian 镜像还需要：

```
CONFIG_CONFIGFS_FS=yCONFIG_SECURITYFS=y
```

推荐关闭如下配置（如果你的内核没有 arm64: setup: introduce kaslr\_offset()<sup>[4]</sup>和 kcov: make kcov work properly with KASLR enabled<sup>[5]</sup>两个代码提交，则如下配置必须关闭）：

```
# CONFIG_RANDOMIZE_BASE is not set
```

同时，推荐关闭可预测的网络接口命名机制。该机制可通过 syzkaller 配置或调整如下配置来关闭：

```
CONFIG_CMDLINE_BOOL=yCONFIG_CMDLINE="net.ifnames=0"
```

## 漏洞检测配置

Syzkaller 可与KASAN<sup>[6]</sup> （内核上游配置为 `CONFIG_KASAN=y`），KTSAN<sup>[7]</sup> （原型可用），KMSAN<sup>[8]</sup> （原型可用），或者 KUBSAN<sup>[9]</sup> (内核上游配置为 `CONFIG_UBSAN=y`) 配合使用。

为检测释放后使用和越界访问漏洞，启用 `KASAN`：

```
CONFIG_KASAN=yCONFIG_KASAN_INLINE=y
```

为使用故障注入测试，启动如下配置（syzkaller 会自动识别它）：

```
CONFIG_FAULT_INJECTION=yCONFIG_FAULT_INJECTION_DEBUG_FS=yCONFIG_FAULT_INJECTION_USERCOPY=yCONFIG_FAILSLAB=yCONFIG_FAIL_PAGE_ALLOC=yCONFIG_FAIL_MAKE_REQUEST=yCONFIG_FAIL_IO_TIMEOUT=yCONFIG_FAIL_FUTEX=y
```

请注意，如果你在测试一个旧版内核，你同样需要如下代码提交：

```
fault-inject: support systematic fault injectionfault-inject: simplify access check for fail-nthfault-inject: fix wrong should_fail() decision in task contextfault-inject: add /proc/<pid>/fail-nth
```

其他调试配置，越多越好，这里展示一些被证明特别有用的配置：

```
CONFIG_LOCKDEP=yCONFIG_PROVE_LOCKING=yCONFIG_DEBUG_ATOMIC_SLEEP=yCONFIG_PROVE_RCU=yCONFIG_DEBUG_VM=yCONFIG_REFCOUNT_FULL=yCONFIG_FORTIFY_SOURCE=yCONFIG_HARDENED_USERCOPY=yCONFIG_LOCKUP_DETECTOR=yCONFIG_SOFTLOCKUP_DETECTOR=yCONFIG_HARDLOCKUP_DETECTOR=yCONFIG_BOOTPARAM_HARDLOCKUP_PANIC=yCONFIG_DETECT_HUNG_TASK=yCONFIG_WQ_WATCHDOG=y
```

增加挂起/暂停时间限制来减少错误误报率：

```
CONFIG_DEFAULT_HUNG_TASK_TIMEOUT=140CONFIG_RCU_CPU_STALL_TIMEOUT=100
```

### 参考资料

\[1\]

syzbot config: *[https://github.com/google/syzkaller/dashboard/config/linux/upstream-apparmor-kasan.config](https://github.com/google/syzkaller/dashboard/config/linux/upstream-apparmor-kasan.config)*

\[2\]

内核内存泄露检测器 (kmemleak): *[https://github.com/hust-open-atom-club/TranslateProject/blob/master/sources/kernel/20240301%20Kernel%20Memory%20Leak%20Detector.md](https://github.com/hust-open-atom-club/TranslateProject/blob/master/sources/kernel/20240301%20Kernel%20Memory%20Leak%20Detector.md)*

\[3\]

tools/create-image.sh: *[https://github.com/google/syzkaller/tools/create-image.sh](https://github.com/google/syzkaller/tools/create-image.sh)*

\[4\]

arm64: setup: introduce kaslr\_offset(): *[https://github.com/torvalds/linux/commit/7ede8665f27cde7da69e8b2fbeaa1ed0664879c5](https://github.com/torvalds/linux/commit/7ede8665f27cde7da69e8b2fbeaa1ed0664879c5)*

\[5\]

kcov: make kcov work properly with KASLR enabled: *[https://github.com/torvalds/linux/commit/4983f0ab7ffaad1e534b21975367429736475205](https://github.com/torvalds/linux/commit/4983f0ab7ffaad1e534b21975367429736475205)*

\[6\]

KASAN: *[https://kernel.org/doc/html/latest/dev-tools/kasan.html](https://kernel.org/doc/html/latest/dev-tools/kasan.html)*

\[7\]

KTSAN: *[https://github.com/google/ktsan](https://github.com/google/ktsan)*

\[8\]

KMSAN: *[https://github.com/google/kmsan](https://github.com/google/kmsan)*

\[9\]

KUBSAN: *[https://kernel.org/doc/html/latest/dev-tools/ubsan.html](https://kernel.org/doc/html/latest/dev-tools/ubsan.html)*
