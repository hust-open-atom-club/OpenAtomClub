---
title: "技术实践 ｜ 在龙芯3A6000上安装 CodeWhale(原DeepSeek-TUI)"
layout: splash
excerpt: "2026-06-10"
date: 2026-06-10
source_url: "https://mp.weixin.qq.com/s/mW3U43Hjz7oza2OtUEm6RQ"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

**前言**

龙芯3A6000，基于自主研发的LoongArch指令集架构，是国产桌面CPU的一座里程碑。deepin V23.1，作为国产Linux桌面发行版的标杆，对龙芯的适配已日趋成熟，日常使用相当流畅。而Rust，自1.71版本起正式将LoongArch纳入Tier 2支持（含主机工具），越来越多的Rust生态项目可以在龙芯上原生编译运行了。

CodeWhale（原DeepSeek-TUI），一个纯Rust实现的终端AI编程智能体，无需Node.js，无需Python，自包含二进制——天然适合在龙芯+deepin上折腾一番。

本文将手把手带你在龙芯3A6000 + deepin V23.1环境下，从零完成Rust工具链安装、源码编译，直到运行CodeWhale（原DeepSeek-TUI）的全过程。

**01 环境准备**

本次测试环境如下：

**项目**

**信息**

| 处理器 | 龙芯3A6000 四核（2.5GHz） |
| --- | --- |
| 操作系统 | deepin V23.1（LoongArch64） |
| 架构 | LoongArch64（ABI 2.0 / 新世界） |

deepin V23.1龙芯版为 **ABI 2.0（新世界）** 版本，内核和glibc版本均满足Rust官方要求，无需额外折腾。先来确认一下系统环境：

```bash
# 查看架构
uname -m

# 查看内核版本
uname -r
# deepin V23.1龙芯版内核 >= 6.6，满足要求

# 查看glibc版本
ldd --version
# deepin V23.1 glibc >= 2.36，满足要求
```

![终端显示 loongarch64 架构、内核版本与 glibc 版本](/assets/images/20260610_install_codewhale_on_loongson_3a6000/img-01.webp)

**02 安装开发工具链**

编译Rust项目之前，先把C/C++编译工具链装好——有些Rust crate底层依赖C库，缺了会编译失败。

deepin为Debian系发行版，直接用***apt*** 搞定：

```bash
sudo apt update
sudo apt install build-essential pkg-config libssl-dev git curl libdbus-1-dev
```

**03 安装Rust工具链**

Rust自1.71版本起，通过rustup正式分发LoongArch64预编译工具链，安装方式和x86平台完全一致。推荐通过rustup安装，可灵活切换Rust版本，且确保拿到最新的稳定版。

```nginx
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
```

安装过程中选择默认选项（直接按回车即可）。装完之后加载环境变量：

```bash
source"$HOME/.cargo/env"
```

来，验证一下：

```css
rustc --version
cargo --version
```

![终端显示 rustc 和 cargo 版本均为 1.96.0](/assets/images/20260610_install_codewhale_on_loongson_3a6000/img-02.webp)

看到版本号输出，说明Rust工具链已经在龙芯上安家了。

**04 配置Cargo镜像源**

国内访问crates.io速度有时可能不太理想，配置镜像源可大幅加速依赖下载。

编辑 ***~/.cargo/config.toml：***

```cs
mkdir -p ~/.cargo
cat > ~/.cargo/config.toml << 'EOF'
[source.crates-io]
replace-with = "tuna"

[source.tuna]
registry = "sparse+https://mirrors.tuna.tsinghua.edu.cn/crates.io-index/"

[net]
git-fetch-with-cli = true
EOF
```

**05 安装 CodeWhale（原DeepSeek-TUI)**

CodeWhale（原DeepSeek-TUI）是一个面向DeepSeek V4的终端原生编程智能体，100% Rust实现，自包含二进制，无运行时依赖。

目前官方建议直接通过 ***cargo install***：

```nginx
cargo install codewhale-cli --locked
# 安装TUI交互界面（提供交互式终端 UI）
```

安装完成后验证：

```shell
$ codewhale --version
codewhale 0.8.54
```

如果想从源码编译，编译过程需要下载依赖并从源码构建，龙芯3A6000上大约 **15 分钟**（视网络和CPU负载而定），泡杯茶等一等就好。

```shell
$ git clone https://github.com/Hmbown/CodeWhale.git
$ cd CodeWhale
$ cargo install --path crates/cli --locked   # provides codewhale
$ cargo install --path crates/tui --locked   # provides codewhale-tui
$ codewhale --version
codewhale 0.8.54 (9463266cb127)
```

**06 开始使用**

启动交互式TUI，只需一个命令：

```
codewhale
```

首次启动时，CodeWhale（原DeepSeek-TUI）会自动引导你配置API Key——按提示输入即可，无需提前单独配置。配置完成后，就正式进入TUI交互界面了。

试试这些常用操作：

```nginx
# 一次性提问
codewhale "用Rust写一个Hello World"

# 自动模式——自动选模型和推理强度
codewhale --model auto "帮我分析这段代码的性能瓶颈"

# YOLO模式——自动批准工具调用，适合可信工作区
codewhale --yolo

# 恢复上次会话
codewhale resume --last

# 切换中文界面（在TUI内输入）
/config locale zh-Hans
```

TUI内几个常用快捷键：

**快捷键**

**比赛队伍**

| Shift+Tab | 切换推理强度（off / high / max） |
| --- | --- |
| Ctrl+K | 命令面板 |
| F1 | 搜索帮助面板 |
| /model auto | 切换Auto模式 |
| /skills | 查看技能列表 |

**07 实际体验**

在龙芯3A6000 + deepin V23.1环境下，CodeWhale（原DeepSeek-TUI）的整体表现令人满意：

- **编译**： cargo install 全量编译约10-20分钟，属于Rust项目的正常编译时间
- **运行**： TUI启动即时响应，在deepin终端中交互流畅
- **推理**： 思考模式流式输出稳定，代码编辑和Shell执行功能正常
- **资源占用**： 二进制体积约30-50MB，运行时内存占用较低

deepin V23.1龙芯版经过多轮迭代优化，日常办公和开发体验已相当流畅。龙芯3A6000的SPEC CPU 2006性能已接近Intel十代酷睿i3水平，跑个终端AI编程工具绰绰有余。

**结语**

龙芯3A6000 + deepin V23.1 + Rust + CodeWhale（原DeepSeek-TUI）——国产自主指令集、国产桌面系统、开源编程语言、开源AI工具，这条链路跑通了。deepin V23.1经过持续迭代，龙芯版日常使用已相当流畅；Rust对LoongArch的Tier 2官方支持，让越来越多的Rust生态项目可以在龙芯上\"开箱即用\"地编译运行。

我们华科开放原子开源俱乐部长期关注国产基础软件生态建设，欢迎对龙芯、Rust、开源安全感兴趣的同学加入我们的Linux内核SIG和开源工坊活动，一起为国产开源生态做贡献！

**"开源并非一蹴而就的事业，而是一场默默耕耘与培育生态的修行。"**

**参考链接**

- CodeWhale（原DeepSeek-TUI项目）：[https://github.com/Hmbown/CodeWhale/](https://github.com/Hmbown/CodeWhale/)
- Rust LoongArch支持：[https://doc.rust-lang.org/nightly/rustc/platform-support/loongarch-linux.html](https://doc.rust-lang.org/nightly/rustc/platform-support/loongarch-linux.html)
- 龙架构开发者指南：[https://loongfans.cn/sdk](https://loongfans.cn/sdk)
- 龙芯开源社区：[https://www.loongnix.cn](https://www.loongnix.cn)

Assisted-by: DeepSeek V4 Pro
