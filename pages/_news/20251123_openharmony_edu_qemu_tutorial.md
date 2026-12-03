---
title: "OpenHarmony EDU Version for QEMU 编译运行教程"
layout: splash
excerpt: "2025-11-23"
date: 2025-11-23
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247488192&idx=1&sn=56726568f98424a567c665b984b553cc&chksm=c07f04b98a58ab01521d792e8ae6291756bfc56dca047467f4071bce59616ba69be0f387b4c8&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

Refer to OpenHarmony EDU Dist Docs<sup>[1]</sup>

## Vmware Configure

```
OS Disk Size: 300GOS Mem Size: 16G
```

由于笔者所用的设备是虚拟机，因此需要额外开启虚拟化以启用KVM：

![](/assets/images/20251123_openharmony_edu_qemu_tutorial/img-01.webp)

## OS Env

```
$cat /etc/os-release PRETTY_NAME="Ubuntu 22.04.5 LTS"NAME="Ubuntu"VERSION_ID="22.04"VERSION="22.04.5 LTS (Jammy Jellyfish)"
```

**Notice: 必须带桌面环境(ohos-edu版本的qemu可以启动界面)。**

## QEMU

QEMU Version: 10.0.6

没有使用系统包管理自带的QEMU包，通过下载源码自行编译：

QEMU source: [https://download.qemu.org/qemu-10.0.6.tar.xz](https://download.qemu.org/qemu-10.0.6.tar.xz)<sup>[2]</sup>

QEMU Dependency:

```
$ sudo apt install ninja-build build-essential zlib1g-dev pkg-config libglib2.0-dev binutils-dev libpixman-1-dev libfdt-dev
```

**Notice: 下面的依赖是必选项**

```
$ sudo apt install libsdl2-dev libsdl2-gfx-dev libsdl2-image-dev libsdl2-net-dev libsdl2-ttf-dev libopengl libslirp-dev libvirglrenderer-dev$ sudo apt install python3-venv python3-tomil$ sudo pip3 install meson
```

QEMU Build:

```
$ wget https://download.qemu.org/qemu-10.0.6.tar.xz$ tar Jxvf qemu-10.0.6.tar.xz$ cd qemu-10.0.6$ ./configure --prefix=/opt/qemu --target-list=x86_64-softmmu \    --enable-kvm \    --enable-debug \    --enable-opengl \    --enable-virglrenderer$ make -j6$ sudo make install$ sudo ln -sf /opt/qemu/bin/qemu-system-x86_64 /usr/bin/
```

**Notice:上面有一步是对生成的命令软连接到/usr/bin下，这样在使用sudo时root能够自动找到对应的可执行程序；如果读者不指定--prefix的情况下，默认能够检索到(大概)。**

## OHOS

OHOS Dependency:

```
$ sudo apt install binutils binutils-dev git git-lfs gnupg flex bison gperf build-essential zip curl zlib1g-dev gcc-multilib g++-multilib \    lib32ncurses5-dev x11proto-core-dev libx11-dev lib32z1-dev ccache libgl1-mesa-dev libxml2-utils xsltproc unzip m4 bc gnutls-bin ruby \    genext2fs device-tree-compiler make libffi-dev e2fsprogs pkg-config perl openssl libssl-dev libelf-dev libdwarf-dev u-boot-tools mtd-utils \    cpio doxygen liblz4-tool texinfo dosfstools mtools default-jre default-jdk libncurses5 apt-utils wget scons tar rsync git-core libxml2-dev \    lib32z-dev grsync xxd libglib2.0-dev libpixman-1-dev kmod jfsutils reiserfsprogs xfsprogs squashfs-tools pcmciautils quota ppp libtinfo-dev \    libtinfo5 libncurses5-dev libncursesw5 libstdc++6 gcc-arm-none-eabi vim ssh locales libxinerama-dev libxcursor-dev libxrandr-dev libxi-dev
```

因为所有的源码都是源于Gitee的，由于gitee在clone或者下载时需要身份验证，因此首先配置您的gitee账号信息

```
$ git config --global user.name "yourname"$ git config --global user.email "your-email-address"
```

OHOS整个项目的依赖管理基于repo工具，因此需要额外配置(该工具尚未在包管理中)：

```
$ mkdir -p workspace/ohos-edu$ cd workspace/ohos-edu$ curl https://gitee.com/oschina/repo/raw/fork_flow/repo-py3 -o repo$ chmox +x repo$ sudo cp repo /usr/bin
```

**Notice: 额外配置python环境，可以算作检查步骤**

```
$ sudo ln -sf /usr/bin/python3 /usr/bin/python$ sudo apt install python3-pip python3-requests
```

**Notice: 如果想要避免过多的python包污染环境，可以采用虚拟环境**

```
$ python3 -m venv ohos-virt-py$ source ohos-virt-py/bin/activate
```

OHOS Code Prepare:

```
(ohos-edu)$ repo init -u https://gitee.com/open-harmony-edu-dist/manifest -b refs/heads/OpenHarmony-5.0.2-Release --no-repo-verify(ohos-edu)$ repo sync -c(ohos-edu)$ repo forall -c 'git lfs pull'
```

**Notice: 执行完sync命令后，大概会下载40G左右的代码和依赖，forall命令会下载大概10G左右的代码和依赖**

OHOS Build Dependency Prepare:

```
(ohos-edu)$ bash build/prebuilts_download.sh(ohos-edu)$ ls ../openharmony_prebuilts/03a7b98353c5261f51bc2e5ec28dfed9.gn-linux-x86-20240510.tar.gz...
```

OHOS Build:

```
(ohos-edu)$ ./build.sh --product-name x86_64_virt+++++++++++++++++++++++++++++++++++++++++++++++++++++++++Build args: --product-name x86_64_virt+++++++++++++++++++++++++++++++++++++++++++++++++++++++++[OHOS INFO] Current Node.js version is v14.21.1[OHOS INFO] Node.js version check passed![OHOS INFO] Ohpm initialization started...[OHOS INFO] Current ohpm version is 5.0.2ohpm DEBUG: config set registry https://repo.harmonyos.com/ohpm/ohpm DEBUG: config set strict_ssl falseohpm DEBUG: config set log_level debug[OHOS INFO] installing pnpm...[OHOS INFO] installing hypium...[OHOS INFO] ohpm initialization successful!+++++++++++++++++++++++++++++++++++++++++++++++++++++++++[OHOS INFO] Start building...........[OHOS INFO] c targets overlap rate statistics[OHOS INFO] subsystem               files NO.        percentage        builds NO.        percentage        overlap rate[OHOS INFO] arkcompiler                 1866        5.5%            2453        6.7%        1.31[OHOS INFO] thirdparty                  7739        22.7%            9539        26.1%        1.23[OHOS INFO] updater                      337        1.0%             360        1.0%        1.07[OHOS INFO] ability                     1201        3.5%            1241        3.4%        1.03[OHOS INFO] accesscontrol                 18        0.1%              18        0.0%        1.00......[OHOS INFO] [OHOS INFO] c overall build overlap rate: 1.07......
```

**Notice: 我执行编译大概用两个小时左右，共计编译了约76000个文件；我的物理机器的CPU是9950x，给虚拟机开了8核；因此如果读者的CPU和核数未能达到笔者的性能，编译时长翻倍也是正常现象！**

OHOS QEMU Running:

```
(ohos-edu)$ ls out/x86_64_virt/packages/phone/images/bzImage  chip_prod.img  eng_system.img  ramdisk.img  sys_prod.img  system.img  updater.img  userdata.img  vendor.img
```

**Notice: 启动脚本需要额外修改配置，因为有一些配置项尚未支持(需要手动额外配置)，目前本教程支持最简启动**

```
(ohos-edu)$ vim vendor/edu/x86_64_virt/qemu_run.sh>>>>>> HEAD-netdev bridge,id=net0,br=virbr0 -device virtio-net-pci,netdev=net0,mac=12:22:33:44:55:66 \<<<<<<-netdev user,id=net0,hostfwd=tcp::2222-:55555 -device virtio-net-pci,netdev=net0 \
```

用下面的配置项替换掉上面的，然后就可以正常启动。详细解析可以参考 \[OHOS EDU Dict QEMU Docs\]( "OHOS EDU Dict QEMU Docs")

```
(ohos-edu)$ ./vendor/edu/x86_64_virt/qemu_run.sh
```

![](/assets/images/20251123_openharmony_edu_qemu_tutorial/img-02.webp)

## Fix

目前发现一个小bug，解决掉这个小bug后可以直接在(ohos-edu)目录运行qemu-run脚本：

```
(ohos-edu)$ vim qemu-run>>>>>> HEADboard=$(cat ohos_config.json | grep -oP '(?<="board": ")[^"]*' | sed -e 's/\\//g')kernel_type=$(cat ohos_config.json | grep -oP '(?<="kernel": ")[^"]*' | sed -e 's/\\//g')product=$(cat ohos_config.json | grep -oP '(?<="product": ")[^"]*' | sed -e 's/\\//g')product_path=$(cat ohos_config.json | grep -oP '(?<="product_path": ")[^"]*' | sed -e 's/\\//g')<<<<<<board=$(cat out/ohos_config.json | grep -oP '(?<="board": ")[^"]*' | sed -e 's/\\//g')kernel_type=$(cat out/ohos_config.json | grep -oP '(?<="kernel": ")[^"]*' | sed -e 's/\\//g')product=$(cat out/ohos_config.json | grep -oP '(?<="product": ")[^"]*' | sed -e 's/\\//g')product_path=$(cat out/ohos_config.json | grep -oP '(?<="product_path": ")[^"]*' | sed -e 's/\\//g')
```

```
(ohos-edu)$ ./qemu-runboard: x86_64_virtEnter to start qemu[y/n]:
```

![](/assets/images/20251123_openharmony_edu_qemu_tutorial/img-03.webp)

参考资料

\[1\]

OpenHarmony EDU Dist Docs: *[https://gitee.com/open-harmony-edu-dist/EduDist\_Docs](https://gitee.com/open-harmony-edu-dist/EduDist_Docs)*

\[2\]

[https://download.qemu.org/qemu-10.0.6.tar.xz](https://download.qemu.org/qemu-10.0.6.tar.xz): *[https://download.qemu.org/qemu-10.0.6.tar.xz](https://download.qemu.org/qemu-10.0.6.tar.xz)*
