---
title: "OpenHarmony标准系统编译与烧录 [适用于dayu200]"
layout: splash
excerpt: "2025-10-27"
date: 2025-10-27
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247487919&idx=1&sn=dd4b594268edb55a9b4ea7d768d96d99&chksm=c07fb29827252f1f22ab27fe19258dd26d6fb2093dc133c70d564d77c6af10b0779a731d1178&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

本手册将详细介绍如何编译并烧录 **Open Harmony** 标准系统。说明：鉴于华为的工具链并不支持在 `Ubuntu 22.04` 环境中执行，以下命令均在 Docker 容器（`Ubuntu 20.04`）中执行编译流程。

## 硬件平台说明

本教程使用硬件：**HH-SCDAYU200** 套件

以下描述摘自[HiHope官网](http://www.hihope.org/pro/pro1.aspx?mtt=54)

- 基于瑞芯微 RK3568，集成双核心架构 GPU 以及高效能 NPU ；
- 板载四核 64 位 Cortex-A55 处理器，采用 22nm 先进工艺，主频高达 2.0GHz；
- 支持蓝牙、Wi-Fi、音频、视频和摄像头等功能，拥有丰富的扩展接口，支持多种视频输入输出接口；
- 配置双千兆自适应 RJ45 以太网口，可满足 NVR、工业网关等多网口产品需求；
- 通过 SODIMM 314P 标准接口连接核心板与底板即形成一块完整的 AI 开发板。

## 准备说明

- 编译 **OpenHarmony** 需要大量磁盘空间和稳定网络。请确保主机满足：

- 磁盘：至少 **100 GB** 可用，如启用 `ccache` 则需要更多。
- 内存：建议 **16 GB** 以上（更多更好）
- 网络：稳定，建议在良好带宽下使用多线程下载工具

- 推荐在 **Docker 容器**中构建以便隔离环境和复现性；当然，您也可在物理机上直接构建。

## 主机准备（可选）

1. 安装 Docker

```
sudo apt update
sudo apt upgrade
sudo apt install -y apt-transport-https ca-certificates curl software-properties-common
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /usr/share/keyrings/docker-archive-keyring.gpg
echo "deb [arch=amd64 signed-by=/usr/share/keyrings/docker-archive-keyring.gpg] https://download.docker.com/linux/ubuntu $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
sudo apt update
sudo apt install -y docker-ce docker-ce-cli containerd.io
```

2. 拉取 Ubuntu 20.04 容器并启动：

```
sudo docker run -itd --name ubuntu2004 ubuntu:20.04
sudo docker exec -it ubuntu2004 /bin/bash
```

## 容器内基础依赖安装

在容器 shell 执行：

```
apt update && apt upgrade -y

apt install -y apt-transport-https ca-certificates curl software-properties-common \
    build-essential git git-lfs wget axel unzip nano ssh-client \
    python3 python3-pip python3-distutils python-is-python3 \
    ninja-build clang cmake ccache pkg-config
```

## SSH 与 Gitee 设置

## 生成 SSH Key（容器内）

```
ssh-keygen -t ed25519 -C "Gitee SSH Key"
```

## 查看并复制公钥到 Gitee

```
cat ~/.ssh/id_ed25519.pub
```

## 预先添加 gitee.com 主机 key，避免交互提示

```
ssh-keyscan gitee.com >> ~/.ssh/known_hosts
```

## 测试（如果无 shell 访问，可能会提示仅用于 git）

```
ssh -T git@gitee.com
```

安装 repo 脚本与 Python 环境

## 安装 repo 脚本

```
curl -s https://gitee.com/oschina/repo/raw/fork_flow/repo-py3 > /usr/local/bin/repo
chmod +x /usr/local/bin/repo
```

## 安装 pip 包

```
pip3 install -i https://repo.huaweicloud.com/repository/pypi/simple requests
```

如果出现 `/usr/bin/env: 'python': No such file or directory` 问题，安装 `python-is-python3` 可以创建 `python` 到 `python3` 的符号链接。

## 初始化并同步源码

```
mkdir -p ~/ohos && cd ~/ohos
```

## 拉取源码

此处拉取最新发布的 OpenHarmony 6.0.0 Release 源码

```
repo init -u git@gitee.com:openharmony/manifest.git -b refs/tags/OpenHarmony-v6.0-Release --no-repo-verify --depth=1
```

## 首次 sync

（根据网络情况调整 -j 并发数）

```
repo sync -c -j8 --fail-fast
```

## 遇到网络/权限问题时

可用 trace 或单线程 sync

```
repo --trace sync -cdf -j1 --fail-fast
```

## 确保 LFS 文件拉取

```
repo forall -c 'git lfs pull || true'
```

## 下载 prebuilts 与 SDK

OpenHarmony 项目包含 build/prebuilts\_download.sh 脚本来下载预置工具链。

## 在源码顶层运行

```
./build/build_scripts/env_setup.sh
bash build/prebuilts_download.sh
```

## 或者从镜像站点手动下载（使用 axel 并行）

```
axel -n 16 https://cidownload.openharmony.cn/.../ohos-sdk-full.tar.gz
tar -zxvf ohos-sdk-full.tar.gz -C /desired/path
```

## 构建 rk3568 镜像

两种常用方法：

- 项目顶层脚本
- hb工具构建

## 方法 A：使用项目提供的脚本

```
./build.sh --product-name rk3568
```

## 方法 B：使用项目提供的hb命令

```
hb set  #可交互式项目目标配置
hb build
```

构建完成后，镜像文件通常位于：`../out/rk3568/phone/images`

示例输出包含：

- MiniLoaderAll.bin
- uboot.img
- boot\_linux.img
- ramdisk.img
- system.img
- vendor.img
- updater.img
- userdata.img
- parameter.txt
- manifest\_tag.xml

## 镜像烧录

下载HiHope官方提供的固件烧录工具`RKDevTool.exe`：

[RKDevTool.exe - Gitee](https://gitee.com/hihope_iot/docs/tree/master/HiHope_DAYU200/%E7%83%A7%E5%86%99%E5%B7%A5%E5%85%B7%E5%8F%8A%E6%8C%87%E5%8D%97)打开工具后如图：

![瑞芯微开发工具主界面，下载镜像列表为空](/assets/images/20251027_openharmony_build_flash_dayu200/img-01.webp)

此时，我们需要将前文编译出来的镜像目录拷贝到上位机上提供给烧录工具进行操作。右击镜像列表空白处，选择导入配置：

![右键镜像列表弹出的菜单，红框标出“导入配置”](/assets/images/20251027_openharmony_build_flash_dayu200/img-02.webp)

选择生成目录中的`config.cfg`文件：

![文件选择窗口，选中 config.cfg](/assets/images/20251027_openharmony_build_flash_dayu200/img-03.webp)

即可导入烧录镜像列表与烧录分区偏移量。

![导入配置后的镜像列表与分区地址](/assets/images/20251027_openharmony_build_flash_dayu200/img-04.webp)

随后，使用随机附赠数据线链接开发板的`OTG`接口与上位机：

![开发板 OTG 接口接入蓝色数据线](/assets/images/20251027_openharmony_build_flash_dayu200/img-05.webp)

此时烧录工具应该可以识别到一个`maskrom`设备：

![工具状态栏显示“发现一个MASKROM设备”](/assets/images/20251027_openharmony_build_flash_dayu200/img-06.webp)

5.确认开发板是否进入烧写模式 如果界面显示\"发现一个 `LOADER` 设备\", 说明开发板进入 `Loader` 模式等待烧写固件。 如果界面显示\"没有发现设备\"， 说明开发板没有进入烧写模式， 请按以下操作步骤让开发板进入烧写模式

![开发板实拍图，红框标出需同时按下的两个按键](/assets/images/20251027_openharmony_build_flash_dayu200/img-07.webp)

a. 按住 `VOL-/RECOVERY` 按键（图中标注的①号键） 和 `RESET` 按钮（图中标注的②号键）不松开， 烧录工具此时显示“没有发现设备” ；

![工具状态栏显示“没有发现设备”](/assets/images/20251027_openharmony_build_flash_dayu200/img-08.webp)

b. 松开 `RESET` 键， 烧录工具显示“发现一个 `LOADER` 设备” ， 说明此时已经进入烧写模式

![工具状态栏显示“发现一个LOADER设备”](/assets/images/20251027_openharmony_build_flash_dayu200/img-09.webp)

c. 松开按键， 稍等几秒后点击执行进行烧录

![红框标出“执行”按钮，右侧日志显示准备下载](/assets/images/20251027_openharmony_build_flash_dayu200/img-10.webp)

如果烧写成功， 在工具界面右侧会显示下载完成：

![右侧日志显示各镜像下载完成，底部显示“下载完成”](/assets/images/20251027_openharmony_build_flash_dayu200/img-11.webp)

![烧录完成后开发板屏幕显示的“关于设备”页面（OpenHarmony 6.0）](/assets/images/20251027_openharmony_build_flash_dayu200/img-12.webp)

如果烧写失败，在工具界面右侧会用红色的字体显示烧写错误信息，更多出错信息查看 `Log` 目录下的文件。

## 常见问题与解决

- `ssh-keygen: command not found`：安装 openssh-client。
- `/usr/bin/env: 'python': No such file or directory`：安装 python-is-python3。
- repo 脚本 `Permission denied`：执行 chmod +x /usr/local/bin/repo。
- `Cannot find Ninja`：安装 ninja-build 或使用项目提供的 prebuilts ninja。
- `大量下载耗时或失败`：使用 axel/aria2c 并行下载，或降低 repo sync 的并发参数 `-j`。
- Hb build报错 `Exception: Please call hb utilities inside source root directory`：项目中存在hb版本冲突。使用如下命令安装源码中的hb：

```
pip3 uninstall ohos-build
pip3 install build/hb
```
