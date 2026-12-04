---
title: "Syzkaller 文档翻译系列（一）：运行 syzkaller 程序"
layout: splash
excerpt: "2024-03-02"
date: 2024-03-02
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247483910&idx=1&sn=efc6f379af5707581885dc2364c1cc58&chksm=c0f72750e3d0ea070082fd1c30ec253b7e30146fc06bfb9a505ee8c6baef661a027bb136e48b&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

从今天开始，我们 HCTT 翻译团队将开始翻译 Syzkaller 文档项目。Syzkaller 是 Google 开发的一款内核模糊测试工具，基于syzlang语法编写的系统调用模板，使用模糊测试不断修改系统调用序列，并结合 Sanitizers 检查内核错误行为。Syzkaller 可以说是工业界和学术界中使用最为广泛的内核模糊测试工具。

本文描述了如何执行现有的 syzkaller 程序用以复现 bug。通过这种方式，你可以重放一个单独的程序或一个包含多个程序的完整执行日志。

1. 安装 Go 工具链（要求 Go 的版本不低于1.16）：从官网下载最新的 Go 发行版，并将其解压到 `$HOME/goroot`。

```
export GOROOT=$HOME/goroot
export GOPATH=$HOME/gopath
```

2. 下载 syzkaller 源码:

```
git clone https://github.com/google/syzkaller
```

请注意，你的 syzkaller 版本必须和生成待执行程序的 syzkaller 版本一致。

3. 构建需要的 syzkaller 二进制文件:

```
cd syzkaller
make
```

4. 将构建好的二进制文件和程序复制到待测试机器上（根据待测试机器，替换命令中的 `linux_amd64`）

```
scp -P 10022 -i bullseye.img.key bin/linux_amd64/syz-execprog bin/linux_amd64/syz-executor program root@localhost:
```

5. 在待测试机器上运行程序

```
./syz-execprog -repeat=0 -procs=8 program
```

下面是几个实用的 `syz-execprog` 参数：

```
  -procs int
      执行程序的并发进程数（默认值为 1）
  -repeat int
      重复执行的次数（0 代表无限执行）（默认值为 1）
  -sandbox string
      模糊测试的沙盒模式（none/setuid/namespace）（默认为 "setuid" 模式）
  -threaded
      是否使用线程模式（默认为 是）
```

`-threaded=0` 参数将会使程序作为一个简单的单线程系统调用序列来执行；而 `-threaded=1` 强制每个系统调用使用单独的线程，这样就可以在阻塞的系统调用上继续执行。

而较老版本的 syzkaller 还有如下参数：

```
  -collide
      是否使用冲突系统调用以引发数据竞争（默认为是）
```

`-collide=1` 参数的作用是当很多系统调用并发执行时，强制执行第二轮系统调用。当你使用较老版本的复现程序时，可能需要用到这个参数。

如果想要重放一个开头包含如下内容的复现程序：

```
# {Threaded:true Repeat:true RepeatTimes:0 Procs:8 Slowdown:1 Sandbox:none Leak:false NetInjection:true NetDevices:true NetReset:true Cgroups:true BinfmtMisc:true CloseFDs:true KCSAN:false DevlinkPCI:false USB:true VhciInjection:true Wifi:true IEEE802154:true Sysctl:true UseTmpDir:true HandleSegv:true Repro:false Trace:false LegacyOptions:{Collide:false Fault:false FaultCall:0 FaultNth:0}}
```

你需要基于文件头中的值调整对应的参数。其中，`Threaded`/`Procs`/`Sandbox` 与 `-threaded`/`-procs`/`-sandbox` 参数对应。如果 `Repeat` 的值为 `true`，则在 `syz-execprog` 的参数中添加 `-repeat=0`。

选题人员：慕冬亮 翻译人员：刘浩阳 校验人员：慕冬亮
