---
title: "基于 OpenHarmony master 滚动构建镜像的 QEMU 运行与验证教程"
layout: splash
excerpt: "2026-09-05"
date: 2026-09-05
source_url: "https://mp.weixin.qq.com/s/7KTU4k4w7mDiWQWZ1Vh3og"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

## 基于 OpenHarmony master 滚动构建镜像的 QEMU 运行与验证教程

QEMU 是一款极其强大且广泛使用的开源虚拟化软件和机器模拟器,是当今开源计算生态中不可或缺的基石。在许多开源贡献者的努力下，现在 OpenHarmony master 已经可以较好地支持 QEMU 部署运行。

OpenHarmony 主线代码持续演进。除了固定的 Release 版本外，OpenHarmony CI 还会针对 `master` 分支持续生成滚动构建产物。通过这些构建产物，可以在不完整编译整个系统的情况下，快速获得接近当前主线状态的系统镜像，并在 QEMU 中进行启动、功能和兼容性验证。

本文记录如何从 OpenHarmony CI 获取 `master` 分支的一次成功滚动构建，提取其中的系统镜像，配置 QEMU 运行环境，并完成虚拟机启动和基本验证。

> ❝
> 
> 特别注意：本文使用的是 `master` 分支滚动构建产物，不是固定的 OpenHarmony Release 版本。由于 `master` 会持续变化，因此不一定保证实验过程可以对应所有版本。文中会记录构建实例标识、构建时间、Pipeline ID 以及 manifest 快照和校验值。

## 第一部分 准备镜像

### 一、下载原始构建产物

进入OpenHarmony CI 每日构建页面：[每日构建 \| OpenHarmony CI](https://dcp.openharmony.cn/workbench/cicd/dailybuild/dailylist)，选择项目 `openharmony`、分支 `master`，可以查看当前主线的不同构建流水线。

![OpenHarmony CI 每日构建页面：项目 openharmony、分支 master 的流水线列表与构建统计](/assets/images/20260905_openharmony_master_qemu_tutorial/img-01.webp)

本次下载的流水线名称为 `mini_system_tdd_test`，其测试任务名称为 `mini_system_tdd`。通过筛选得到：

![流水线名称筛选下拉框：输入 mini 后列出 mini_system 系列流水线](/assets/images/20260905_openharmony_master_qemu_tutorial/img-02.webp)

#### 本次构建的版本身份

“最新构建”是一个随时间变化的描述。本文使用的版本身份列表如下：

| 项目 | 内容 |
| --- | --- |
| 源码项目 | OpenHarmony |
| 源码分支 | master |
| 构建流水线 | mini_system_tdd_test |
| 测试任务 | mini_system_tdd |
| 设备类型 | Mini |
| 构建产品 | arm64_virt |
| 目标架构 | AArch64（ARM64） |
| 构建编号/实例标识 | 20260828_020425 |
| CI Pipeline ID | d723d5359a77498eab1df9d66e398b32 |
| 构建时间 | 2026-08-28 02:04:25 开始，03:55:15 构建成功 |
| Manifest 校验 | manifest_tag.xml，SHA-256：74CF39C864200570CF3DD77B95540FBA0719B6DDAC86AD18E4A8C0EEF92D6DFA |
| 镜像解压时间 | 2026-09-04 15:32:29 |

#### 本机实验配置

本文实验在 Windows 宿主机上完成，具体配置如下：

| 项目 | 本机配置或说明 |
| --- | --- |
| 宿主机操作系统 | Windows 11 Pro 26H1（Build 28120） |
| 宿主机架构 | x64 |
| 处理器 | 13th Gen Intel(R) Core(TM) i7-13700 |
| 内存 | 32GB DDR4 |
| 可用存储空间 | 600GB SSD |
| QEMU 版本 | 11.1.0 |
| QEMU 安装目录 | D:\Program Files\qemu |
| QEMU 虚拟机内存 | 4 GiB |

> ❝
> 
> 特别注意：本次从 OpenHarmony 每日构建的 `master` 渠道下载的是原始编译产物，该产物解压后预计包含 **300 万余个文件**，展开后的数据规模约为 **120 GB**。因此，开始下载前建议确认目标磁盘至少有 **250 GB 可用空间**。

### 二、提取系统镜像

本次下载的是完整的编译产物，保留了 OpenHarmony 的原始构建输出目录结构。可用的QEMU系统镜像位于 `out\arm64_virt\packages\phone\images`， `arm64_virt` 表示本次构建的产品配置为ARM64。

#### 1\. 确认产物解压目录

本次解压目录为：

```
D:\version-Daily_Version-mini_system_tdd_test-20260828_020425-mini_system_tdd_test
```

目录顶层可以看到 `out`、`daily_build.log` 和 `manifest_tag.xml`。其中：

- `out` 保存构建输出和镜像文件；
- `daily_build.log` 保存本次构建过程和成功信息；
- `manifest_tag.xml` 保存 520 个子仓库在本次构建中的 revision。

![解压目录顶层文件：out 文件夹、daily_build.log 与 manifest_tag.xml](/assets/images/20260905_openharmony_master_qemu_tutorial/img-03.webp)

#### 2\. 定位系统镜像目录

依次进入以下目录：

```
out
└─ arm64_virt
   └─ packages
      └─ phone
         └─ images
```

![images 目录中的系统镜像和启动文件：Image、ramdisk.img、system.img 等](/assets/images/20260905_openharmony_master_qemu_tutorial/img-04.webp)

#### 3\. 识别镜像和启动辅助文件

| 文件 | 用途 |
| --- | --- |
| Image | AArch64 Linux 内核镜像 |
| ramdisk.img | 初始 ramdisk，作为内核启动时的根文件系统 |
| system.img | OpenHarmony system 分区镜像 |
| vendor.img | vendor 分区镜像 |
| userdata.img | userdata 分区镜像，保存虚拟机运行时数据 |
| updater.img | updater 分区镜像 |
| sys_prod.img | sys_prod分区镜像 |
| chip_prod.img | chip_prod分区镜像 |
| qemu_profile.json | QEMU 机器、CPU、内存、磁盘和启动参数配置 |
| qemu_run.cmd/ qemu_run.sh | Windows / Linux 或 macOS 启动脚本 |

#### 4\. 复制到独立的 QEMU 工作目录

建议保留原始产物目录不变，并将整套 QEMU 文件复制到单独的运行目录。例如：

```
$src = 'D:\version-Daily_Version-mini_system_tdd_test-20260828_020425-mini_system_tdd_test\out\arm64_virt\packages\phone\images'
$dst = 'D:\OHOS_VM\images'
New-Item -ItemType Directory -Force -Path $dst | Out-Null
Copy-Item -Path (Join-Path $src '*') -Destination $dst -Recurse -Force
Get-ChildItem -LiteralPath $dst -File | Select-Object Name, Length
```

#### 5\. 做基本完整性检查

复制完成后，至少确认内核、ramdisk 和各分区镜像均存在，并检查文件是否可用：

```
$dst = 'D:\OHOS_VM\images'
$required = 'Image', 'ramdisk.img', 'system.img', 'vendor.img', 'userdata.img', 'updater.img', 'sys_prod.img', 'chip_prod.img', 'qemu_profile.json'
$required | ForEach-Object {
    $file = Join-Path $dst $_
    [pscustomobject]@{ Name = $_; Exists = (Test-Path -LiteralPath $file); Bytes = if (Test-Path -LiteralPath $file) { (Get-Item -LiteralPath $file).Length } else { 0 } }
}
```

## 第二部分 安装 QEMU 环境

本次镜像的目标架构为 AArch64，产品配置为 `arm64_virt`，因此需要使用 `qemu-system-aarch64`。不能使用面向 x86 或 x86\_64 客户机的 QEMU 启动程序。

### 1\. 下载并安装 Windows 版 QEMU

进入 QEMU 官方下载页面：[QEMU for Windows – Installers (64 bit)](https://qemu.weilnetz.de/w64/)，并下载QEMU安装程序：

![QEMU for Windows 下载页面：按年份列出安装程序与 SHA-512 校验文件](/assets/images/20260905_openharmony_master_qemu_tutorial/img-05.webp)

安装时可以选择默认选项。我们这里选择把软件安装到如下目录：

```
D:\Program Files\qemu
```

### 2\. 检查 QEMU 版本

检查版本：

```
& 'D:\Program Files\qemu\qemu-system-aarch64.exe' --version
& 'D:\Program Files\qemu\qemu-img.exe' --version
```

本文实验环境中的实际输出为 QEMU 11.1.0。此版本`qemu_profile.json` 一般要求 QEMU 版本不低于 5.1.0，我们可以选择最新稳定版本。

![PowerShell 执行 qemu-system-aarch64 --version，显示 QEMU 11.1.0](/assets/images/20260905_openharmony_master_qemu_tutorial/img-06.webp)

### 3\. 配置 QEMU PATH

为了让 `qemu_run.cmd` 和 PowerShell 可以直接找到 QEMU，建议将安装目录加入 PATH。在 Windows 的“系统属性 → 环境变量”中，将 `D:\Program Files\qemu` 加入用户 PATH 或系统 PATH。修改环境变量后，需要重新打开 PowerShell 或命令提示符窗口。

![Windows 环境变量编辑窗口：在 PATH 列表中新增 QEMU 安装目录并选中](/assets/images/20260905_openharmony_master_qemu_tutorial/img-07.webp)

### 4\. 检查 Python 环境

`qemu_run.cmd` 会调用 Python 启动器，因此还需要 Python 3.8 或更高版本。

```
python --version
```

可以在[Download Python \|](https://www.python.org/downloads/)[Python.org](http://Python.org)下载符合要求的版本。

## 第三部分 启动虚拟机

### 1\. 定义启动参数

由于复制后的 `D:\OHOS_VM\images` 是独立的浅目录，随包启动器直接在该目录执行时可能触发源码根目录层级检查，因此可以使用**原始产物目录**中保存的启动器，并显式指定复制后的镜像目录：

```
$launcher = 'D:\version-Daily_Version-mini_system_tdd_test-20260828_020425-mini_system_tdd_test\out\arm64_virt\packages\phone\images\qemu_launcher.py'
$profile = 'D:\OHOS_VM\images\qemu_profile.json'
$images = 'D:\OHOS_VM\images'
$qemuDir = 'D:\Program Files\qemu'
```

### 2\. 预览启动命令

首次启动前建议先打印最终 QEMU 命令。该操作不会启动虚拟机，也不会修改客户机数据：

```
python $launcher --profile $profile --images $images --qemu-dir $qemuDir print-command --instance 00
```

默认配置使用4 个虚拟 CPU、4096 MiB 内存，并将 AArch64 实例 `00` 的 HDC 端口转发到宿主机 `127.0.0.1:5655`，可以按需修改此配置。

![PowerShell 打印的 QEMU 启动参数：镜像路径、内存、CPU 与串口等完整命令行](/assets/images/20260905_openharmony_master_qemu_tutorial/img-08.webp)

### 3\. 创建实例 overlay

启动器不会直接写入原始 `.img` 文件，而是为可写分区创建 qcow2 overlay。首次启动前执行：

```
python $launcher --profile $profile --images $images --qemu-dir $qemuDir create --instance 00
```

创建成功后，实例状态目录通常位于：

```
C:\Users\<用户名>\AppData\Local\OpenHarmony\QEMU\State\instances\arm64_linux_full\<镜像标识>\00
```

其中会看到 `updater.qcow2`、`system.qcow2`、`vendor.qcow2`、`sys_prod.qcow2`、`chip_prod.qcow2` 和 `userdata.qcow2`。原始 `.img` 文件仍保存在 `D:\OHOS_VM\images`。

![PowerShell 执行 create 的输出：实例 00 已创建并显示 READY](/assets/images/20260905_openharmony_master_qemu_tutorial/img-09.webp)

### 4\. 启动虚拟机

前台启动适合第一次调试，可以直接观察串口输出：

```
python $launcher --profile $profile --images $images --qemu-dir $qemuDir --disk-cache writeback run --instance 00 --display sdl
```

> ❝
> 
> 特别注意：部分 Windows 环境中，启动器创建 qcow2 文件后会设置 Unix 风格的 `600` 权限。此设置可能使 QEMU 进程无法读取 overlay，启动时出现“Image is not in qcow2 format”或“拒绝访问”等误导性提示。此时先不要删除或重建镜像，可对当前实例目录补充当前用户的修改权限：

```
$instanceDir = 'C:\Users\HP-Pro\AppData\Local\OpenHarmony\QEMU\State\instances\arm64_linux_full\90d2c95385c3d933\00'
$account = [System.Security.Principal.WindowsIdentity]::GetCurrent().Name
$grant = ('{0}:(OI)(CI)M' -f $account)
icacls.exe $instanceDir /grant $grant /T
```

启动后可能会看到内核持续刷出类似的日志：

```
[105.298405] access_token_id: access_tokenid_ioctl: access tokenid cmd error, cmd:21523
```

![PowerShell 中的内核刷屏日志：access_token_id ioctl cmd error 21523 与 init 服务启动失败](/assets/images/20260905_openharmony_master_qemu_tutorial/img-10.webp)

这是 OpenHarmony 安全子系统 ATL（access token）的 ioctl 调用失败，`cmd:21523`（即 `0x5413`）。在该构建中，用户态 `accesstoken_service` 发出的 ioctl 命令内核 `access_tokenid` 驱动无法识别，于是 `cmd error` 并不断重试刷屏。它通常说明 master 滚动构建里用户态与内核的 access\_token 补丁版本不一致，属于真实的主线集成问题，而不是 QEMU、镜像挂载或权限配置的错误，并不影响客机正常使用。

启动成功后会打开 QEMU 图形窗口，同时在当前终端显示串口和 monitor 输出。首次启动可能需要等待一段时间。

![QEMU 窗口中的 OpenHarmony 桌面：相机、备忘录、软件更新等应用图标与状态栏](/assets/images/20260905_openharmony_master_qemu_tutorial/img-11.webp)

如果不需要图形窗口，也可以后台启动并使用 VNC：

```
python $launcher --profile $profile --images $images --qemu-dir $qemuDir --disk-cache writeback run --instance 00 --display vnc --background
```

AArch64 实例 `00` 的 VNC TCP 端口为 `6021`，HDC 端口为 `5655`。VNC 连接地址为：

```
127.0.0.1:6021
```

### 5\. 使用 HDC 验证系统

如果主机已经安装 HDC，可以连接到实例：

```
hdc tconn 127.0.0.1:5655
hdc -t 127.0.0.1:5655 shell
```

![命令提示符执行 hdc tconn 127.0.0.1:5655，提示 Target is connected](/assets/images/20260905_openharmony_master_qemu_tutorial/img-12.webp)

### 7\. 停止和重置实例

后台运行的实例使用 `stop` 请求正常关机：

```
python $launcher --profile $profile --images $images --qemu-dir $qemuDir stop --instance 00
```

客户机没有响应时，再使用强制退出：

```
python $launcher --profile $profile --images $images --qemu-dir $qemuDir stop --instance 00 --force
```

需要丢弃实例的全部写入并恢复到干净状态时执行：

```
python $launcher --profile $profile --images $images --qemu-dir $qemuDir reset --instance 00
```

`reset` 会删除并重建 qcow2 overlay，客户机内通过 HDC 写入的数据也会丢失。执行前应确认实例已经停止，并根据需要备份日志或测试数据。

完成启动、HDC 连接和日志检查后，即可进入软件安装、功能验证或问题复现步骤。

> ❝
> 
> 排错提示：`icacls` 的 `/T` 参数后面不要输入全角符号。例如把 `/T` 误写成 `/T、`（全角顿号）会直接报 `Invalid parameter "/T、"`，导致授权命令没有真正执行。另外 `$env:USERNAME` 有时只返回短账号名（如 `HP-Pro`），对部分域/管理员环境应改用上面的 `[System.Security.Principal.WindowsIdentity]::GetCurrent().Name` 以取得完整账号（如 `HP\HP-Pro`）。

> ❝
> 
> 注意：启动器默认对每个 qcow2 驱动使用 `cache=none`（即 Windows 上的 O\_DIRECT 直写）。在部分 Windows 环境下，`qemu-img info` 能正常识别镜像文件，但 `qemu-system` 用 `cache=none` 打开时却报 `Image is not in qcow2 format`，这是 O\_DIRECT 直写与 qcow2/raw backing 组合不兼容所致。加 `--disk-cache writeback` 改为回写缓存即可稳定启动；`writeback` 会在 QEMU 关闭时把写入刷到磁盘，不推荐用 `unsafe`，因为存在数据丢失风险。备选方案是设置环境变量 `QEMU_DISK_CACHE=writeback`。
