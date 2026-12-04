---
title: "开源俱乐部 Rust 生态再添明星项目：Robustone 家族正式亮相"
layout: splash
excerpt: "2026-01-26"
date: 2026-01-26
source_url: "https://mp.weixin.qq.com/s/TcCu1PXCusNTKRmxre249Q"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

在 RISC-V 生态蓬勃发展的今天，由华中科技大学开放原子开源俱乐部R² SIG组正式推出 Robustone 系列项目——这是一套以 Rust 语言重写的高性能反汇编工具生态，用现代化方式重新定义反汇编体验。项目包含本地反汇编引擎 Robustone 和在线工具 Robustone-Online 两个子项目。

## 关于R² SIG

R² SIG（Rust & RISC-V Special Interest Group） 是华中科技大学开源俱乐部下属的技术兴趣小组，专注于 Rust 语言与 RISC-V 架构方向的开源软件生态建设与研究。我们倡导“从底层出发”的系统创新精神，面向系统软件、工具链、安全固件与虚拟化等方向，推动国产软硬件生态协同发展。我们的组织发起和维护 Rust 语言和 RISC-V 架构的生态开源软件。

## 项目一：Robustone

**Rust 重写的 Capstone 反汇编引擎**

Robustone 是一个使用 Rust 语言编写的反汇编引擎，灵感来源于著名的开源项目 Capstone。Capstone 是一个轻量级的多平台、多架构反汇编框架，被广泛应用于安全研究、逆向工程等领域。然而，Capstone 使用 C 语言编写，存在潜在的内存安全问题，代码维护成本也较高。

Robustone 的目标是探索如何利用 Rust 的内存安全特性和现代语言优势，打造一个代码更清晰、可维护性更强的 Capstone 替代方案。目前项目已实现与原版 cstool 命令行工具高度兼容的接口和输出格式，开发者可以无缝切换使用。

### 技术特点

- 纯 Rust 实现，编译期保证内存安全，避免空指针、缓冲区溢出等常见漏洞
- 模块化的项目架构：robustone-core 负责架构特定的解码和格式化逻辑，robustone-cli 负责命令行交互
- 完善的测试框架，通过 Python 脚本自动对比 Robustone 与 Capstone 的输出结果，确保一致性
- 支持 RISC-V 32 位指令集，后续将逐步扩展更多架构

### 使用示例

```
# 解码 RISC-V 指令
make run -- riscv32 13000513 -d
```

**项目地址**：[https://github.com/hust-open-atom-club/Robustone](https://github.com/hust-open-atom-club/Robustone)

## 项目二：Robustone-Online

**前身为 riscv-online，现正式更名为 Robustone-Online**

Robustone-Online 是俱乐部开发的一款在线 RISC-V 反汇编工具。随着 Robustone 项目的发展壮大，我们决定将其纳入 Robustone 家族，统一品牌形象，正式更名为 Robustone-Online。

这是一款基于 WebAssembly 技术的在线 RISC-V 汇编反汇编工具，专为 RISC-V 开发者、学习者和研究人员设计。项目将 Rust 编写的反汇编核心编译为 WebAssembly，在浏览器中直接运行，无需任何本地安装和配置。

### 它能做什么？

简单来说：输入十六进制机器码，立即获得对应的 RISC-V 汇编指令。整个过程在浏览器本地完成，响应速度快，数据也不会上传到服务器。

### 技术特点

- 基于 WebAssembly 技术，Rust 核心编译后在浏览器中以接近原生的速度运行
- 零安装零配置，打开网页即可使用，支持所有现代浏览器
- 支持移动端访问，手机平板均可正常使用
- 自动识别 16 位和 32 位指令，支持解析 GNU objdump 输出格式

### 支持的 RISC-V 指令集扩展

| 扩展 | 状态 | 扩展 | 状态 |
| --- | --- | --- | --- |
| RV32I | 已支持 | RV64I | 已支持 |
| RVM (乘除法) | 已支持 | RVC (压缩指令) | 已支持 |
| RV32F (单精度浮点) | 已支持 | RV64F | 已支持 |
| RVZicsr (CSR指令) | 已支持 | RV32A/64A/128A (原子指令) | 已支持 |
| RV64D (双精度浮点) | 开发中 | RVB (位操作) | 开发中 |

### 本地部署

```
# 克隆项目
git clone https://github.com/hust-open-atom-club/robustone-online.git
cd robustone-online
# 构建 WebAssembly 模块
cd wasm-riscv-online
wasm-pack build
# 安装依赖并启动开发服务器
cd www
npm install
npm run start
```

启动后访问 [http://localhost:8080](http://localhost:8080) 即可使用。

**在线体验**：[https://rvdis.openatom.club/](https://rvdis.openatom.club/)

**项目地址**：[https://github.com/hust-open-atom-club/robustone-online](https://github.com/hust-open-atom-club/robustone-online)

## 两个项目的关系

Robustone 和 Robustone-Online 虽然都是反汇编工具，但定位有所不同：

| 对比项 | Robustone | Robustone-Online |
| --- | --- | --- |
| 运行环境 | 本地命令行 | 浏览器 |
| 目标用户 | 需要集成反汇编功能的开发者 | 快速查询指令的学习者和研究者 |
| 架构支持 | 计划支持多架构 | 专注 RISC-V |
| 技术路线 | 原生 Rust 库 | Rust + WebAssembly |

未来我们计划让 Robustone-Online 的核心模块直接复用 Robustone 的代码，实现真正的底层统一。

## 参与贡献

Robustone 系列项目正在积极开发中，我们欢迎各种形式的贡献：

- 报告 Bug 或提出功能建议
- 提交代码改进或新功能
- 完善文档和使用示例
- 添加测试用例

无论你是 Rust 新手还是资深开发者，无论你是 RISC-V 专家还是刚开始学习，都可以在这里找到参与的机会。

## 总结

从 riscv-online 到 Robustone-Online，不仅是一次更名，更标志着我们迈向 Robustone 统一生态的重要一步。我们希望通过 Rust 的安全与高效，为 RISC-V 开发者社区提供更好用的工具。

### 项目地址

- Robustone: [https://github.com/hust-open-atom-club/Robustone](https://github.com/hust-open-atom-club/Robustone)
- Robustone-Online: [https://github.com/hust-open-atom-club/robustone-online](https://github.com/hust-open-atom-club/robustone-online)

欢迎 Star、Fork、Issue、PR！
