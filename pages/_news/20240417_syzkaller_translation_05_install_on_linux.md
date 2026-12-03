---
title: "syzkaller文档翻译系列（五）：Linux环境下如何安装 syzkaller"
layout: splash
excerpt: "2024-04-17"
date: 2024-04-17
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247484087&idx=1&sn=9d24a3d6a9d5724329f14f855e1c3b25&chksm=c0e3b7b5e9a716ba7eaae093f978731c423ab3719438d39eb6fe9a138076105b4ddb7c653161&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

本文介绍了linux环境下安装syzkaller的详细步骤。  

本章节描述使用 syzkaller 对 Linux 内核进行模糊测试的通用指导\[15\]。

针对特定虚拟机类型或内核架构的设置指南，请参阅以下页面：

- 安装: Ubuntu 主机，QEMU 虚拟机，x86-64 内核\[1\]
- 安装: Linux 主机，QEMU 虚拟机，arm64 内核\[2\]
- 安装: Linux 主机， QEMU 虚拟机， arm 内核\[3\]
- 安装: Linux 主机， QEMU 虚拟机， riscv64 内核\[4\]
- 安装: Linux 主机， QEMU 虚拟机， s390x 内核\[5\]
- 安装: Linux 主机， 安卓设备，arm32/64 内核\[6\]
- 安装: Linux 隔离主机\[7\]
- 安装: Ubuntu 主机， VMware 虚拟机， x86-64 内核\[8\]
- 安装: Ubuntu 主机， Odroid C2 开发板，arm64 内核 \[已过时\]\[9\]

## **安装**

Syzkaller 使用需要以下组件：

- Go 编译器和 syzkaller 本身
- 具有覆盖率支持的 C 编译器
- 增加了覆盖率的 Linux 内核
- 虚拟机或物理设备

如果你遇到任何问题，请查看故障排除\[10\]页面。

### **Go 和 syzkaller**

`syzkaller` 使用 Go 语言编写，构建需要 `Go 1.20+` 工具链。通常我们支持最新的两个 Go 版本。你可以使用以下命令安装工具链：

```bash
wget https://dl.google.com/go/go1.21.4.linux-amd64.tar.gztar -xf go1.21.4.linux-amd64.tar.gzexport GOROOT=`pwd`/goexport PATH=$GOROOT/bin:$PATH
```

其他选项请参见 Go: 下载和安装\[11\]。

下载并构建 `syzkaller`:

```bash
git clone https://github.com/google/syzkallercd syzkallermake
```

编译完成后，应在 `bin/` 目录中生成对应架构下的可执行文件。

注意：如果要进行跨操作系统/架构测试，需要在 `make` 命令中指定 `TARGETOS`、`TARGETVMARCH` 和 `TARGETARCH` 参数。详细信息请参阅 Makefile\[12\]。

### **环境设置**

如果在跨架构环境下进行模糊测试，可能需要正确设置 `binutils`，详见此处。

### **C 编译器**

Syzkaller 是一种基于覆盖率的模糊测试工具，因此需要使用支持覆盖率的内核进行构建，这要求使用较新版本的 GCC。覆盖率支持已被提交到 GCC，从 GCC 6.1.0 版本开始发布。确保您的 GCC 符合此要求，或者获取 syzbot\[13\] 使用的 GCC，参见此处\[14\]。

### **Linux 内核**

除了 GCC 中的覆盖率支持外，还需要在内核方面进行相应支持。KCOV 在内核版本 4.6 时合入 Linux 内核主线，并通过 `CONFIG_KCOV=y` 内核配置选项启用。对于旧版本的内核，至少需要将代码提交 kernel: add kcov code coverage \[16\]进行移植。此外，建议移植所有涉及 `kernel/kcov.c` 的内核补丁。

为了启用更多的 syzkaller 功能并提高漏洞检测能力，建议使用额外的配置选项，详见此页面\[17\]。

### **虚拟机设置**

Syzkaller 在工作虚拟机或物理设备上执行内核模糊测试。这些工作环境被称为虚拟机 (VMs)。Syzkaller 支持 QEMU、kvmtool 和 GCE 虚拟机、Android 设备以及 Odroid C2 开发板。

以下是一个 syzkaller VM 的通用要求：

- 模糊测试进程需要与外界通信，因此，VM 镜像需要包含网络支持。
- 使用 SSH 将模糊器进程的程序文件传输到 VM 中，因此，VM 镜像需要运行 SSH 服务器。
- 虚拟机的 SSH 配置应允许 `syz-manager` 配置中的 root 账户进行访问。换句话说，你应该能够执行 `ssh -i $SSHID -p $PORT root@localhost` 而不会提示输入密码（其中 `SSHID` 是 SSH 身份文件，`PORT` 是在 `syz-manager` 配置文件中指定的端口）。
- 内核通过 debugfs 条目导出覆盖率信息，因此，VM 镜像需要在 `/sys/kernel/debug` 挂载 debugfs 文件系统。

为了在 QEMU 中使用 syzkaller VM，请在主机系统上安装 QEMU，详细信息请参见 QEMU 文档\[18\]。同时，也可以使用 create-image.sh\[19\] 脚本创建适当的 Linux 镜像。

有关在 QEMU、Android 以及其他类型的 VM 上安装 syzkaller 的说明，请参见本文顶部的相关链接。

### **故障排除**

- QEMU 需要 root 权限才能使用 `-enable-kvm`。

    解决方案：将用户添加到 `kvm` 组 (`sudo usermod -a -G kvm` ，然后重新登录)。
- QEMU 崩溃并显示以下错误：

    ```sql
    qemu-system-x86_64: error: failed to set MSR 0x48b to 0x159ff00000000qemu-system-x86_64: /build/qemu-EmNSP4/qemu-4.2/target/i386/kvm.c:2947: kvm_put_msrs: Assertion `ret == cpu-\>kvm_msr_buf-\>nmsrs' failed.
    ```

解决方案：从 QEMU 命令行中删除 `-cpu host,migratable=off`。不过最简单的方法是将 `syz-manager` 配置文件中的 `qemu_args` 设置为 `-enable-kvm。`

`   `

选题人员： mudongliang 翻译人员：Tai-Xinwei 校对人员：mudongliang

本文由 HCTT 翻译团队原创翻译，华中科技大学开放原子开源俱乐部荣誉推出。

\[1\]:[https://hctt.hust.openatom.club/posts/syzkaller/linux/setup\_ubuntu-host\_qemu-vm\_x86-64-kernel](https://hctt.hust.openatom.club/posts/syzkaller/linux/setup_ubuntu-host_qemu-vm_x86-64-kernel)  

\[2\]:[https://hctt.hust.openatom.club/posts/syzkaller/linux/setup\_linux-host\_qemu-vm\_arm64-kernel](https://hctt.hust.openatom.club/posts/syzkaller/linux/setup_linux-host_qemu-vm_arm64-kernel)

\[3\]:[https://hctt.hust.openatom.club/posts/syzkaller/linux/setup\_linux-host\_qemu-vm\_arm-kernel](https://hctt.hust.openatom.club/posts/syzkaller/linux/setup_linux-host_qemu-vm_arm-kernel)

\[4\]:[https://hctt.hust.openatom.club/posts/syzkaller/linux/setup\_linux-host\_qemu-vm\_riscv64-kernel](https://hctt.hust.openatom.club/posts/syzkaller/linux/setup_linux-host_qemu-vm_riscv64-kernel)

\[5\]:[https://hctt.hust.openatom.club/posts/syzkaller/linux/setup\_linux-host\_qemu-vm\_s390x-kernel](https://hctt.hust.openatom.club/posts/syzkaller/linux/setup_linux-host_qemu-vm_s390x-kernel)

\[6\][https://hctt.hust.openatom.club/posts/syzkaller/linux/setup\_linux-host\_android-device\_arm-kernel](https://hctt.hust.openatom.club/posts/syzkaller/linux/setup_linux-host_android-device_arm-kernel)

\[7\]:[https://hctt.hust.openatom.club/posts/syzkaller/linux/setup\_linux-host\_isolated](https://hctt.hust.openatom.club/posts/syzkaller/linux/setup_linux-host_isolated)

\[8\]:[https://hctt.hust.openatom.club/posts/syzkaller/linux/setup\_ubuntu-host\_vmware-vm\_x86-64-kernel](https://hctt.hust.openatom.club/posts/syzkaller/linux/setup_ubuntu-host_vmware-vm_x86-64-kernel)

\[9\]:[https://hctt.hust.openatom.club/posts/syzkaller/linux/setup\_ubuntu-host\_odroid-c2-board\_arm64-kernel](https://hctt.hust.openatom.club/posts/syzkaller/linux/setup_ubuntu-host_odroid-c2-board_arm64-kernel)

\[10\]:[https://hctt.hust.openatom.club/posts/syzkaller/troubleshooting](https://hctt.hust.openatom.club/posts/syzkaller/troubleshooting)

\[11\]:[https://golang.org/doc/install](https://golang.org/doc/install)

\[12\]:[https://hctt.hust.openatom.club/Makefile](https://hctt.hust.openatom.club/Makefile)

\[13\]:[https://hctt.hust.openatom.club/posts/syzkaller/linux/coverage#binutils](https://hctt.hust.openatom.club/posts/syzkaller/linux/coverage#binutils)

\[14\]:[https://hctt.hust.openatom.club/posts/syzkaller/syzbot](https://hctt.hust.openatom.club/posts/syzkaller/syzbot)

\[15\]:[https://hctt.hust.openatom.club/posts/syzkaller/linux/setup#%e5%ae%89%e8%a3%85](https://hctt.hust.openatom.club/posts/syzkaller/linux/setup#%e5%ae%89%e8%a3%85)

\[16\]:[https://github.com/torvalds/linux/commit/5c9a8750a6409c63a0f01d51a9024861022f6593](https://github.com/torvalds/linux/commit/5c9a8750a6409c63a0f01d51a9024861022f6593)

\[17\]:[https://hctt.hust.openatom.club/posts/syzkaller/linux/kernel\_configs](https://hctt.hust.openatom.club/posts/syzkaller/linux/kernel_configs)

\[18\]:[http://wiki.qemu.org/Manual](http://wiki.qemu.org/Manual)

\[19\]:[https://github.com/google/syzkaller/tools/create-image.sh](https://github.com/google/syzkaller/tools/create-image.sh)
