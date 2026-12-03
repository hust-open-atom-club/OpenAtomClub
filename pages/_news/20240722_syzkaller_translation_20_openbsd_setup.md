---
title: "syzkaller文档翻译（二十）：OpenBSD配置指南"
layout: splash
excerpt: "2024-07-22"
date: 2024-07-22
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247484406&idx=1&sn=ff2f6e3553afe752f9ba97d9fe9c8086&chksm=c0b502f343c7bc3d72c9a35b3568e90499f5859e03727ca2d87463da56f98ed691f318d1d2d6&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

## 指南

以下为创建 amd64 架构 OpenBSD 主机和 OpenBSD 虚拟机的指令。另外，主机必须运行 `-current` 分支。

在整个操作指南中使用的变量如下：

- `$KERNEL` - 自定义编译的内核，参见 编译内核<sup>[1]</sup>。如果遵循本指南，则默认值为 `/sys/arch/amd64/compile/SYZKALLER/obj/bsd`。
- `$SSHKEY` - 用于连接至虚拟机且**不含密码**的 SSH 密钥，建议使用专用密钥。
- `$USER` - 用于运行 syzkaller 的用户名。
- `$VMIMG` - 虚拟机磁盘镜像。
- `$VMID` - 最近启动的虚拟机的数字 ID。

## 安装 syzkaller

1. 安装依赖：

    ```
    # pkg_add git gmake go
    ```

    为了让 syzkaller 复现工具正常工作，还需要安装来自 ports 的 GCC：

    ```
    # pkg_add gcc
    ```
2. 复刻仓库：

    ```
    $ git clone https://github.com/google/syzkaller$ cd syzkaller$ gmake all
    ```

## 编译内核

若要成功编译一个 `GENERIC` 内核，kcov(4)<sup>[2]</sup> 必须启用：

```
$ cd /sys/arch/amd64$ cat <<EOF >conf/SYZKALLERinclude "arch/amd64/conf/GENERIC"pseudo-device kcov 1EOF$ cp -R compile/GENERIC compile/SYZKALLER$ make -C compile/SYZKALLER obj$ make -C compile/SYZKALLER config$ make -C compile/SYZKALLER
```

## 创建虚拟机

1. 必须配置 vmd(8)<sup>[3]</sup> 来允许非 root 用户创建虚拟机，这可以避免以 root 用户来运行 syzkaller：

    ```
    $ cat /etc/vm.confvm "syzkaller" {  disable  disk "/dev/null"  local interface  owner $USER  allow instance { boot, disk, memory }}
    ```
2. 创建磁盘映像：

    ```
    $ vmctl create -s 4G "qcow2:$VMIMG"
    ```
3. 安装虚拟机：

    ```
    $ vmctl start -c -t syzkaller -b /bsd.rd -d "$VMIMG" syzkaller-1
    ```

    对偏离默认值的问题的回答：

    ```
    Password for root account? ******Allow root ssh login? yes
    ```
4. 重启新创建的虚拟机并复制 SSH 密钥：

    ```
    $ vmctl stop -w syzkaller-1$ vmctl start -c -t syzkaller -d "$VMIMG" syzkaller-1$ ssh "root@100.64.${VMID}.3" 'cat \>~/.ssh/authorized_keys' \<$SSHKEY.pub
    ```
5. 可选地，可以禁用 ASLR 库来提升开机速度：

    ```
    $ ssh "root@100.64.${VMID}.3" 'echo library_aslr=NO \>\>/etc/rc.conf.local'
    ```
6. 最后，停止虚拟机：

    ```
    $ vmctl stop -w syzkaller-1
    ```

## 配置并运行 syzkaller

```
$ pwd~/go/src/github.com/google/syzkaller$ cat openbsd.cfg{  "name": "openbsd",  "target": "openbsd/amd64",  "http": ":10000",  "workdir": "$HOME/go/src/github.com/google/syzkaller/workdir",  "kernel_obj": "/sys/arch/amd64/compile/SYZKALLER/obj",  "kernel_src": "/",  "syzkaller": "$HOME/go/src/github.com/google/syzkaller",  "image": "$VMIMG",  "sshkey": "$SSHKEY",  "sandbox": "none",  "procs": 2,  "type": "vmm",  "vm": {    "count": 4,    "mem": 512,    "kernel": "$KERNEL",    "template": "syzkaller"  }}$ ./bin/syz-manager -config openbsd.cfg
```

### 参考资料

\[1\]

编译内核: *[https://hctt.hust.openatom.club/posts/syzkaller/openbsd/setup/#](https://hctt.hust.openatom.club/posts/syzkaller/openbsd/setup/#)编译内核*

\[2\]

kcov(4): *[https://man.openbsd.org/kcov.4](https://man.openbsd.org/kcov.4)*

\[3\]

vmd(8): *[https://man.openbsd.org/vmd.8](https://man.openbsd.org/vmd.8)*

译自：[https://github.com/google/syzkaller/blob/master/docs/openbsd/setup.md](https://github.com/google/syzkaller/blob/master/docs/openbsd/setup.md)

选题：jxlpzqc 译者：keepgogogo 校对：mudongliang

本文由 **HCTT 翻译团队** 原创翻译，**华中科技大学开放原子开源俱乐部** 荣誉推出。
