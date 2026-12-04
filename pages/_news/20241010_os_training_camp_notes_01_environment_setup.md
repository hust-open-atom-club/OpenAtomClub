---
title: "开源操作系统训练营 - 学习心得系列 - 第一期《配环境这件事》"
layout: splash
excerpt: "2024-10-10"
date: 2024-10-10
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247485241&idx=1&sn=687c64409111669c059b40ef33e95a2f&chksm=c0ca6375b72c14e50fb4ea37446fc276ec10106409962a0de48fe595fbba73d29aa8cecf5c2a&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

**第一期：配环境这件事 - 以 Rust 和 Rustlings 为例**

`Rust` 是 语言 ， `rustlings` 是 程序

## 1\. 什么是环境？

## 环境的定义：

- 环境（Environment）是指开发、测试和运行软件所依赖的一组配置、工具和库。

- 它包含操作系统、编译器、依赖库、工具链等。
- 严格意义上，环境是软件能在计算机上正常运行所需的所有外部条件的集合。
- 但我们也会把 debug 工具，ide 插件视为提高开发效率、增强开发体验的“个人环境”。

## 常见的环境类型：

- 开发环境：开发人员编写、测试代码的环境。
- 测试环境：用于模拟生产环境以进行代码的测试。
- 生产环境：最终运行软件的实际环境。

这些环境需要互相配合，确保开发、测试与部署过程中的一致性。

## 2\. 为什么你应该关心环境问题？

## 报错问题

- 没配好环境就只能面对不停的报错报错报错

```
为什么不弄成一键安装的？
实际上大量服务老百姓的东西都是一键安装的，但是你是来学计算机的，你必须克服这一关，环境配置是学习过程中的必经之路。通过手动配置，你能掌握系统底层的工作原理，并为将来解决更复杂的问题打下基础。
```

## 兼容问题

- 环境差异可能导致程序在不同机器上无法正常运行，尤其是在项目初期忽视环境设置时，后续问题会变得棘手。

```
橘生淮南则为橘，生于淮北则为枳：同样的代码，在不同的环境下可能表现得完全不同。
你问为什么同样的代码在你的电脑上不能跑，你和马龙用一块球拍你也能拿大满贯吗？
```

## 依赖地狱

- 依赖地狱：不同软件依赖于不同版本的库或工具，可能导致兼容性问题，甚至无法正常编译运行。*（这是开发者要考虑的事，初学者暂时可能遇不到，但不妨碍你留个意）*

初期不重视环境问题，后期可能需要花费更多时间去排查和修复。

## 3\. 如何应对环境问题？

## 了解自己的本地属性：

1. 操作系统：你使用的是 `Windows`、`Linux` 还是 `macOS`？
2. CPU 架构：常见架构包括 `x86_64` 和 `ARM`
3. GPU：是否有 GPU，是否是英伟达的 GPU（可能需要 CUDA 支持）。
4. 环境变量：环境变量定义了程序如何运行。例如，`PATH` 环境变量决定了系统如何找到可执行文件。

```
这里正好引出一个初学者很容易养成的坏习惯
把代码写死了！！！这不对

$ 为什么要避免硬编码？

1. 维护麻烦：当你把路径、用户名、URL 等信息直接写在代码里，如果将来这些信息需要更改（比如换了数据库地址），你得手动修改每个用到这些信息的地方，这会让代码维护变得繁琐。
2.不灵活：硬编码的东西只适用于当前的环境。如果把代码搬到另一个环境（比如从你的电脑搬到服务器上），硬编码的路径或者设置可能会导致代码无法正常工作。
3.容易出错：硬编码值可能会出现不一致的情况，比如你更新了某个配置但忘了修改所有相关地方，导致代码运行时发生错误。

$ 环境变量的作用

环境变量可以让你在不修改代码的情况下改变程序的行为。它们能帮助程序根据运行时的不同情况（比如在哪个服务器上运行）加载不同的配置，非常灵活。
```

## 使用合适的工具：

1. `Cargo`：`Rust` 的包管理工具，管理依赖库和工具链，简化了 `Rust` 项目的环境配置。
2. `Docker`：用于创建隔离的容器化环境，解决操作系统层级的兼容性问题。`Docker` 提供了虚拟化操作系统的能力，确保开发环境与生产环境一致。

另外还有虚拟机、虚拟环境， `pip` 和 `maven` 等玩意儿也用于管理依赖和开发环境。

## 具体的例子

（以下内容皆以官方给的参考为主体）

## 1\. 安装 Linux 的环境。

对于 `windows` 的用户，推荐使用 `wsl2` 安装 `Ubuntu 22.04`，也可以使用 `vmware` 等虚拟机进行安装。如果在这一步存在问题，请联系助教。

```
这就是在做操作系统层面的确定，有多种途径获得一台操作系统为 linux 的机器
```

## 2\. 配置 Git 环境

创建 `ssh key`，用于 `ssh` 方式克隆 `github` 代码。在 `linux`环境下，使用 `ssh-keygen -t rsa -b 4096 -C "你的邮箱"`命令，创建 `ssh key`，下面的选项全部直接敲回车即可。随后使用 `cat ~/.ssh/id_rsa.pub` 命令查看生成的公钥，并完整的复制下来。在 `github` 仓库界面点击自己的头像，选择 `settings`。进入到设置页面后，点击左侧的 `SSH and GPG keys` 选项。点击 `New SSH key` 选项，并将复制下来的内容粘贴上去，添加该 `ssh key` 的描述。随后点击 `Add SSH key`，并一路点击确认即可。

```
这一步是在配 git ，有更方便更友好的替代方案，这实际上并不是核心的环境，因为 git 并不影响程序运行，但在这里是必要的，因为你要把代码提交上去，这相当于交作业，推荐新手试试 Github Desktop
```

## 3\. 本地安装rust。

进入 linux 环境下，参考 Arceos 教程 Rust 开发环境配置 - ArceOS Tutorial Book (rcore-os.cn) 中，找到 Rust 开发环境配置的章节，相应配置即可，你可以同时将后续需要的环境也配置好.

```
这里是在安装语言环境，也就是用 rust 这门语言需要的环境
```

### 安装 rustup 和 cargo

首先安装 `Rust` 版本管理器 `rustup` 和 `Rust` 包管理器 `cargo`，这里我们用官方的安装脚本来安装：版本管理器可以轻松切换不同的 `rustc` 版本，而 `Cargo` 作为包管理器，主要负责管理项目的依赖和工具链。 `rustc` 就是编译器 `curl https://sh.rustup.rs -sSf | sh` 如果通过官方的脚本下载失败了，可以在浏览器的地址栏中输入 `https://sh.rustup.rs` 来下载脚本，在本地运行即可。

```
可以把这个脚本下载下来，然后点进去看看
```

如果官方的脚本在运行时出现了网络速度较慢的问题，可选地可以通过修改 `rustup` 的镜像地址（修改为中国科学技术大学的镜像服务器）来加速：

```
export RUSTUP_DIST_SERVER=https://mirrors.ustc.edu.cn/rust-static
export RUSTUP_UPDATE_ROOT=https://mirrors.ustc.edu.cn/rust-static/rustup
curl https://sh.rustup.rs -sSf | sh
```

或者使用 tuna 源来加速 参见 `rustup` 帮助：

```
export RUSTUP_DIST_SERVER=https://mirrors.tuna.tsinghua.edu.cn/rustup
export RUSTUP_UPDATE_ROOT=https://mirrors.tuna.tsinghua.edu.cn/rustup/rustup
curl https://sh.rustup.rs -sSf | sh
```

或者也可以通过在运行前设置命令行中的科学上网代理来实现：e.g. Shadowsocks 代理，请根据自身配置灵活调整下面的链接

```
export https_proxy=http://127.0.0.1:1080
export http_proxy=http://127.0.0.1:1080
export ftp_proxy=http://127.0.0.1:1080
```

安装完成后，我们可以重新打开一个终端来让之前设置的环境变量生效。我们也可以手动将环境变量设置应用到当前终端，只需要输入以下命令：

```
  source $HOME/.cargo/env
```

接下来，我们可以确认一下我们正确安装了 `Rust` 工具链：

```
  rustc --version
```

可以看到当前安装的工具链的版本。

```
  rustc 1.70.0 (90c541806 2023-05-31)
```

**警告⚠️**

目前适用于操作系统实验开发的 rustc 编译器的版本为 1.73.0，你可以选择更新版本的 rustc 编译器。但注意只能用 rustc 的 nightly 类型的版本。可通过如下命令安装 rustc 的 nightly 版本，并把该版本设置为 rustc 的默认版本。

```
rustup install nightly
rustup default nightly
```

再次确认一下我们安装了正确的 `rustc` 版本：

```
sunny@SunnyDream:~$ rustc --version
rustc 1.73.0-nightly (33a2c2487 2023-07-12)
```

我们最好把软件包管理器 `cargo` 所用的软件包镜像地址 `crates.io` 也换成中国科学技术大学的镜像服务器来加速三方库的下载。

```
我们打开（如果没有就新建） ~/.cargo/config 文件，并把内容修改为：
[source.crates-io]
registry = "https://github.com/rust-lang/crates.io-index"
replace-with = 'ustc'
[source.ustc]
registry = "git://mirrors.ustc.edu.cn/crates.io-index"
  同样，也可以使用 tuna 源 参见 crates.io 帮助：
[source.crates-io]
replace-with = 'tuna'
[source.tuna]
registry = "https://mirrors.tuna.tsinghua.edu.cn/git/crates.io-index.git"
```

### 安装需求库

接下来安装一些 `Rust` 相关的软件包

```
rustup target add riscv64gc-unknown-none-elf
rustup component add llvm-tools-preview
rustup component add rust-src
```

**警告⚠️**

如果你更换了另外一个 `rustc` 编译器（必须是 `nightly` 版的），需要重新安装上述 `rustc` 所需软件包。`ArceOS` 仓库中的 `Makefile` 包含了这些工具的安装，如果你使用 `make run` 也可以不手动安装。

### 配个人开发环境

至于 `Rust` 开发环境，推荐 `JetBrains Clion + Rust` 插件 或者 `Visual Studio Code` 搭配 `rust-analyzer` 和 `RISC-V Support` 插件。

想要更多好用 `VS Code` 的好用插件可以看我的最新的文章 我的开源贡献工具链分享（小白向） - teapot1de的文章 - 知乎

**注解👉**

`JetBrains Clion` 付费商业软件，但对于学生和教师，只要在 `JetBrains` 网站注册账号，可以享受一定期限（半年左右）的免费使用的福利。

- `Visual Studio Code` 是开源软件，不用付费就可使用。
- 当然，采用 `VIM`，`Emacs` 等传统的编辑器也是没有问题的。

## 4\. clone实验仓库到本地。

在前面点击链接生成的仓库中，同样点击醒目的 `code` 绿色按钮，选择 `local` 下的 `ssh` 选项，复制下面的链接。随后回到本地 linux 环境下，使用 `git clone` 复制的链接的方式，将目标仓库 `clone` 到本地。随后，使用 `ls` 命令查看自己 `clone` 下来的文件夹，再使用cd命令进入到该文件夹下，使用 `cargo install --force --path .` 安装 `rustlings`。这就是把代码搞到你的本地，然后用 `cargo` 来安装写好的依赖项，你可以点开更目录下的，`cargo.toml` 看看

## 5\. 练习rustlings。

使用 `VSCode` 等编辑器，进入 `clon`e 下来的目录中，执行 `rustlings watch` 依次查看完成情况，并依次完成对应的练习。执行 `rustlings run` 练习名称去运行对应练习，也可以使用 `rustlings hint` 练习名称查看题解。

## 6\. 提交完成情况。

当做完部分或所有练习之后，在`rustlings`目录下执行 `git add .; git commit -m "update"; git push` 命令，把更新提交到`GithubClassroom`的`CI`进行自动评测。你可以在`github`仓库页面的`actions`分页看到你的`CI`提交结果，或者训练营官网查看自己的评分。

## 总结

## 我希望你了解（know）

- 到底什么是环境
- 我机器的本地属性有哪些
- 有哪些方法去解决环境问题

## 我希望你确信（believe）

- docker，cargo 挺好用的
- 从配环境开始一段新的学习
- 配环境的确有难度

## 我希望你感觉（feel）

- 配环境很重要
- 配环境有迹可循，不必焦虑

## 我希望你做（do）

- 带着脑子配环境，而不是一味按照教程
- 选择合适自己的搭环境的手段

---

## 第一期分享同学：易炜涵

第一期分享同学是来自南昌大学数学与计算机学院易炜涵同学，同时也是华中科技大学开源俱乐部成员。  

- GitHub：[https://github.com/ywh555hhh](https://github.com/ywh555hhh)
- 个人博客：[https://ywh555hhh.github.io/](https://ywh555hhh.github.io/)
