---
title: "FFmpeg 9.0 发布，代号「Lei」——开源社区以最浪漫的方式，纪念一位中国开发者"
layout: splash
excerpt: "2026-08-05"
date: 2026-08-05
source_url: "https://mp.weixin.qq.com/s/GYrfwNno7LPeS2ryEnLOtg"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

\> ❝
\> 
\> 代码会过时，版本会迭代，但有些东西，会一直被记住。

---

## 🎬 FFmpeg 9.0 来了，代号「Lei」

2025 年 8 月 4 日，全球知名的开源多媒体框架 **FFmpeg** 正式发布了 **9.0 版本**。

![](/assets/images/20260805_ffmpeg_9_0_released/img-01.webp)

每一次 FFmpeg 大版本升级，都是音视频领域的一件大事。但这一次，除了令人兴奋的技术更新，还有一个特别之处让无数中国开发者动容——

**FFmpeg 9.0 的代号是「Lei」。**

这个名字，来自中国开发者 **雷霄骅（Lei Xiaohua，1991–2016）**。

---

## 👤 雷霄骅是谁？

如果你是一名音视频开发者，这个名字大概率不会让你陌生。

![](/assets/images/20260805_ffmpeg_9_0_released/img-02.webp)

雷霄骅是中国传媒大学数字电视技术方向的博士生，2013 年到 2016 年间，他在个人博客中发表了大量关于 FFmpeg 的技术文章——从源码分析、API 详解，到编解码器原理、流媒体协议，几乎覆盖了音视频开发的方方面面。

但他最了不起的地方，不是写了多少文章，而是**他让每一个复杂的概念都变得触手可及**。

#### 最简单的基于 FFmpeg 的视频编码器

![](/assets/images/20260805_ffmpeg_9_0_released/img-03.webp)

#### 最简单的基于 FFmpeg 的音频编码器

![](/assets/images/20260805_ffmpeg_9_0_released/img-04.webp)

#### 最简单的基于 FFmpeg 的推流器

![](/assets/images/20260805_ffmpeg_9_0_released/img-05.webp)

每一篇文章都配有完整的、可直接编译运行的 C/C++ 示例代码。他把 FFmpeg 的 API 调用流程拆解到最简，让初学者能够通过几行代码跑通一个完整流程，然后在此基础上逐步深入。

\> ❝
\> 
\> 他的目标很简单：**帮助音视频技术初学者快速上手。**

正因如此，开发者社区亲切地称他为——

**雷神。**

---

## 💡 FFmpeg 9.0 带来了什么？

### 🖼️ 新增动画 WebP 原生解码支持

WebP 是 Google 推出的图像格式，支持有损和无损压缩，同时支持动画（Animated WebP）。FFmpeg 9.0 新增了对 **Animated WebP 的原生解码支持**，这意味着：

- 可以直接用 FFmpeg 处理 `.webp` 动画文件
- 无需额外依赖其他解码库
- 在流媒体、内容审核、缩略图生成等场景中更加高效

对于依赖 WebP 格式的前端和多媒体应用来说，这是一项实用的增强。

### ⚡ Vulkan API 硬件加速再扩展

FFmpeg 9.0 进一步扩展了 **Vulkan** 的硬件加速能力，最引人注目的是新增了 **`v360_vulkan` 滤镜**。

Vulkan 是新一代低开销、跨平台的图形与计算 API，相比传统的 OpenGL 和 DirectX，它在视频处理中的优势在于：

- **更低的 CPU 开销**：GPU 计算更直接，减少 CPU-GPU 数据传输
- **更好的并行性能**：适合高分辨率视频的实时处理
- **跨平台一致性**：Windows、Linux、Android 均可受益

---

## 🕯️ 一个代号，一段记忆

中国开发者刘歧（Steven Liu）曾在 FFmpeg 社区邮件列表中提议，用「Lei」作为版本代号，以此纪念雷霄骅对 FFmpeg 和中国音视频开发者社区的深远影响。

![](/assets/images/20260805_ffmpeg_9_0_released/img-06.webp)

这个提议，如今有了答案。

**FFmpeg 9.0「Lei」。**

这大概是开源世界里，对一位开发者最浪漫的致敬方式之一：

\> ❝
\> 
\> **你已经离开了，但你写下的代码、拆开的知识、铺好的台阶，仍然在帮助后来者继续攀登。**

---

## 📌 如何获取 FFmpeg 9.0

- **官方网站**：[https://ffmpeg.org/download.html](https://ffmpeg.org/download.html)
- **发布说明**：[https://git.ffmpeg.org/gitweb/ffmpeg.git/blob/refs/heads/release/9.0:/RELEASE\_NOTES](https://git.ffmpeg.org/gitweb/ffmpeg.git/blob/refs/heads/release/9.0:/RELEASE_NOTES)
- **Git 仓库**：[https://git.ffmpeg.org/ffmpeg.git](https://git.ffmpeg.org/ffmpeg.git)

---

\> ❝
\> 
\> *开源不是一个人的英雄主义，而是一群人接力传递的火炬。*
\> 
\> *向每一位为开源社区添砖加瓦的开发者致敬。*

---

**📎 推荐阅读**

- 雷霄骅个人博客（归档）<sup>[1]</sup>
- FFmpeg 官方文档<sup>[2]</sup>
- FFmpeg 9.0 完整更新日志<sup>[3]</sup>

---

*本文参考了 FFmpeg 官方发布说明及 OSC 开源社区报道。*

Assisted-by:Kimi K2.6,Qwen-3.7

Reference

\[1\]

雷霄骅个人博客（归档）: *[https://blog.csdn.net/leixiaohua1020](https://blog.csdn.net/leixiaohua1020)*

\[2\]

FFmpeg 官方文档: *[https://ffmpeg.org/documentation.html](https://ffmpeg.org/documentation.html)*

\[3\]

FFmpeg 9.0 完整更新日志: *[https://git.ffmpeg.org/gitweb/ffmpeg.git/blob/refs/heads/release/9.0:/RELEASE\_NOTES](https://git.ffmpeg.org/gitweb/ffmpeg.git/blob/refs/heads/release/9.0:/RELEASE_NOTES)*
