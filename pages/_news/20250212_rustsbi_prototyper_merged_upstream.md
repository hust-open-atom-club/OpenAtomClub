---
title: "【开源捷报】RustSBI Prototyper合并至社区主仓，推动安全引导标准化"
layout: splash
excerpt: "2025-02-12"
date: 2025-02-12
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247486324&idx=1&sn=dedc86d86a1209100daa9acff3a87c73&chksm=c0ee61c1990c6a770622e367025916006ef85d039fc07642491dac12aade4de398b0a6e31a19&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

经过八个月的孵化开发，RustSBI团队宣布将RustSBI Prototyper项目正式合并至主仓库，完成项目成立以来最大规模架构升级。

作为一款安全稳定的RISC-V M-mode裸机固件，RustSBI Prototyper已实现对十余款主流发行版与操作系统内核的标准化支持，兼容QEMU、NEMU等多款模拟器及U-Boot引导的裸机平台，并与OpenSBI动态固件协议达成二进制级兼容。此次合并有效降低多仓库协作的维护成本，用户与开发者现可通过主仓库统一获取经过充分验证的成熟方案、定制化参考实现及持续技术支持。

特别感谢核心开发团队的贡献：邢志昂（西北工业大学）、罗传杰（杭州电子科技大学）、陈宗耀（东南大学）、赵星宇（武汉大学）、王振辰（华中科技大学）。

团队八个月的协作攻关为RustSBI生态奠定了重要技术基础，期待RustSBI和Prototyper项目未来更多的开源创新成果！

---

**项目链接**：[https://github.com/rustsbi/rustsbi/tree/main/prototyper](https://github.com/rustsbi/rustsbi/tree/main/prototyper)

**合并请求链接**：[https://github.com/rustsbi/rustsbi/pull/95](https://github.com/rustsbi/rustsbi/pull/95)

---

\> RustSBI是针对国产 RISC-V 架构的安全引导程序，旨在为教学、科研和产业界提供性能指标优异、安全性高的引导程序，可完成安全引导、内核调试和可信环境等多项功能。RustSBI 适用于裸机固件、虚拟化软件和模拟器的开发工作，具有大模型 Agent 项目模块，可有效提升系统软件开发者的开发效率。RustSBI已被RISC-V 国际标准收录为 RISC-V SBI 接口的参考实现，其实现编号为 4。
