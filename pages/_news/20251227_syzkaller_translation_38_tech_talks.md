---
title: "syzkaller文档翻译系列（三十八）：Tech talks"
layout: splash
excerpt: "2025-12-27"
date: 2025-12-27
source_url: "https://mp.weixin.qq.com/s/jX50XMtB4g0E8OQ11F2GWw"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

## 技术讲座

*按时间倒序排列*

- 为可模糊测试性设计用户态 API（UAPI）<sup>[1]</sup> 于 Linux Plumbers 2022<sup>[2]</sup>
- 提升 syzbot 报告对开发者的友好性<sup>[3]</sup> 于 Linux Plumbers 2022<sup>[4]</sup>
- syzkaller：持续覆盖引导式内核模糊测试实践<sup>[5]</sup>于 BlueHatIL 2020<sup>[6]</sup>\[演示文稿\]<sup>[7]</sup>\[幻灯片\]<sup>[8]</sup>
- 挡风玻璃上的漏洞：模糊测试 Windows 内核<sup>[9]</sup>于 BlueHatIL 2020<sup>[10]</sup>\[幻灯片\]<sup>[11]</sup>
- 模糊测试 OpenBSD 内核<sup>[12]</sup>
- FreeBSD 中的 syzkaller<sup>[13]</sup>
- Linux 内核模糊测试实践<sup>[14]</sup> 于 ISPRASOPEN-2019 (俄文)
- syzbot：进展与开放性问题<sup>[15]</sup>于 Linux Plumbers 2019<sup>[16]</sup>
- GWP-ASAN<sup>[17]</sup>于 Linux Plumbers 2019<sup>[18]</sup>
- syzkaller：进展与开放性问题<sup>[19]</sup>于 Linux Security Summit NA 2019<sup>[20]</sup>
- WSL 重装上阵<sup>[21]</sup>
- 钻探苹果核心：上下求索<sup>[22]</sup>于 Blackhat Europe 2018 \[幻灯片\]<sup>[23]</sup>
- NetBSD 内核模糊测试工具的演进<sup>[24]</sup>
- syzbot：自动化内核测试<sup>[25]</sup>于 Linux Plumbers 2018<sup>[26]</sup>
- syzbot 与千个内核漏洞的故事<sup>[27]</sup>于 Linux Security Summit NA 2018<sup>[28]</sup>\[幻灯片\]<sup>[29]</sup>
- syzkaller+KASAN<sup>[30]</sup>于 SIL2LinuxMP Workshop 2018<sup>[31]</sup>
- ubsan, kasan, syzkaller und co<sup>[32]</sup>
- syzkaller：下一代内核模糊测试器<sup>[33]</sup>于 Qualcomm Mobile Security Summit 2017
- syzkaller：未来发展<sup>[34]</sup>于 Linux Plumbers 2016<sup>[35]</sup>
- Sanitizers：新一代漏洞检测工具<sup>[36]</sup>于 Linux Plumbers 2016<sup>[37]</sup>
- 内核 Sanitizers：Linux 内核新一代漏洞检测工具<sup>[38]</sup>于 GeeKon 2015
- Linux 内核 AddressSanitizer/ThreadSanitizer<sup>[39]</sup>于 Linux Collaboration Summit 2013

## 文章

- 在 Linux 内核中寻找远程代码执行漏洞<sup>[40]</sup>
- 来自 Collabora<sup>[41]</sup>:

- syzkaller：内核模糊测试<sup>[42]</sup>
- 使用 syzkaller 检测 Linux 内核编程错误<sup>[43]</sup>
- 使用 syzkaller：模糊测试您的代码修改<sup>[44]</sup>

- 来自 HardenedLinux<sup>[45]</sup> 项目:

- 使用 syzkaller 与 qemu 进行内核质量保障<sup>[46]</sup> (教程：如何通过 qemu 配置 syzkaller)
- Syzkaller 崩溃演示<sup>[47]</sup> (教程：如何为 syzkaller 扩展新系统调用)
- 使用 syzkaller 进行内核调试<sup>[48]</sup> (通过 gdb 调试 syz-manager 创建的 qemu 虚拟机)
- 部分 syzkaller 内部机制解析<sup>[49]</sup>
- Ceph 文件系统模糊测试案例<sup>[50]</sup>

- 通过数据包套接字利用 Linux 内核漏洞<sup>[51]</sup>
- 覆盖引导式内核模糊测试与 syzkaller<sup>[52]</sup> (by David Drysdale)
- 调试 syzkaller 发现的内核崩溃<sup>[53]</sup> (by Quentin Casasnovas)

另请参阅研究页面<sup>[54]</sup>。

译自： [https://github.com/google/syzkaller/blob/master/docs/talks.md](https://github.com/google/syzkaller/blob/master/docs/talks.md)

选题：jxlpzqc 译者：CAICAIIs 校对： mudongliang

本文由**HCTT 翻译团队**原创翻译，**华中科技大学开放原子开源俱乐部**荣誉推出。

参考资料

\[1\]

为可模糊测试性设计用户态 API（UAPI）: *[https://lpc.events/event/16/contributions/1309/attachments/988/1979/Designing%20subsystems%20for%20testability\_fuzzing%20%28PDF%20version%29.pdf](https://lpc.events/event/16/contributions/1309/attachments/988/1979/Designing%20subsystems%20for%20testability_fuzzing%20%28PDF%20version%29.pdf)*

\[2\]

Linux Plumbers 2022: *[https://lpc.events/event/16/contributions/1309/](https://lpc.events/event/16/contributions/1309/)*

\[3\]

提升 syzbot 报告对开发者的友好性: *[https://lpc.events/event/16/contributions/1311/attachments/1013/1951/Making%20syzbot%20reports%20more%20developer-friendly.pdf](https://lpc.events/event/16/contributions/1311/attachments/1013/1951/Making%20syzbot%20reports%20more%20developer-friendly.pdf)*

\[4\]

Linux Plumbers 2022: *[https://lpc.events/event/16/contributions/1311/](https://lpc.events/event/16/contributions/1311/)*

\[5\]

syzkaller：持续覆盖引导式内核模糊测试实践: *[https://www.youtube.com/watch?v=YwX4UyXnhz0](https://www.youtube.com/watch?v=YwX4UyXnhz0)*

\[6\]

BlueHatIL 2020: *[https://www.bluehatil.com](https://www.bluehatil.com)*

\[7\]

\[演示文稿\]: *[https://docs.google.com/presentation/d/e/2PACX-1vRWjOOL45BclKsCPMzdWmvH12hu-Ld1cU5MbB1tqcBhjVIr1M\_qxZRE-ObKcVmqpCyqRAO62Sxm0\_aW/pub?start=false&loop=false&delayms=3000](https://docs.google.com/presentation/d/e/2PACX-1vRWjOOL45BclKsCPMzdWmvH12hu-Ld1cU5MbB1tqcBhjVIr1M_qxZRE-ObKcVmqpCyqRAO62Sxm0_aW/pub?start=false&loop=false&delayms=3000)*

\[8\]

\[幻灯片\]: *[https://msrnd-cdn-stor.azureedge.net/bluehat/bluehatil/2019/assets/doc/syzkaller%20Adventures%20in%20Continuous%20Coverage-guided%20Kernel%20Fuzzing.pdf](https://msrnd-cdn-stor.azureedge.net/bluehat/bluehatil/2019/assets/doc/syzkaller%20Adventures%20in%20Continuous%20Coverage-guided%20Kernel%20Fuzzing.pdf)*

\[9\]

挡风玻璃上的漏洞：模糊测试 Windows 内核: *[https://www.youtube.com/watch?v=\_\_7PAzgbprw](https://www.youtube.com/watch?v=__7PAzgbprw)*

\[10\]

BlueHatIL 2020: *[https://www.bluehatil.com](https://www.bluehatil.com)*

\[11\]

\[幻灯片\]: *[https://msrnd-cdn-stor.azureedge.net/bluehat/bluehatil/2019/assets/doc/Bugs%20on%20the%20Windshield%20Fuzzing%20the%20Windows%20Kernel.pdf](https://msrnd-cdn-stor.azureedge.net/bluehat/bluehatil/2019/assets/doc/Bugs%20on%20the%20Windshield%20Fuzzing%20the%20Windows%20Kernel.pdf)*

\[12\]

模糊测试 OpenBSD 内核: *[https://www.openbsd.org/papers/fuzz-slides.pdf](https://www.openbsd.org/papers/fuzz-slides.pdf)*

\[13\]

FreeBSD 中的 syzkaller: *[https://papers.freebsd.org/2019/octvendorsummit/johnston-syzkaller/](https://papers.freebsd.org/2019/octvendorsummit/johnston-syzkaller/)*

\[14\]

Linux 内核模糊测试实践: *[http://0x1.tv/20191206AG](http://0x1.tv/20191206AG)*

\[15\]

syzbot：进展与开放性问题: *[https://linuxplumbersconf.org/event/4/contributions/428/attachments/308/515/syzbot\_\_Plumbers\_2019.pdf](https://linuxplumbersconf.org/event/4/contributions/428/attachments/308/515/syzbot__Plumbers_2019.pdf)*

\[16\]

Linux Plumbers 2019: *[https://linuxplumbersconf.org/event/4/contributions/428/](https://linuxplumbersconf.org/event/4/contributions/428/)*

\[17\]

GWP-ASAN: *[https://linuxplumbersconf.org/event/4/contributions/425/attachments/307/513/GWP-ASAN\_\_Plumbers\_2019.pdf](https://linuxplumbersconf.org/event/4/contributions/425/attachments/307/513/GWP-ASAN__Plumbers_2019.pdf)*

\[18\]

Linux Plumbers 2019: *[https://linuxplumbersconf.org/event/4/contributions/425/](https://linuxplumbersconf.org/event/4/contributions/425/)*

\[19\]

syzkaller：进展与开放性问题: *[https://static.sched.com/hosted\_files/lssna19/16/syzkaller%20LSS%20NA%202019.pdf](https://static.sched.com/hosted_files/lssna19/16/syzkaller%20LSS%20NA%202019.pdf)*

\[20\]

Linux Security Summit NA 2019: *[https://lssna19.sched.com/event/RHaW](https://lssna19.sched.com/event/RHaW)*

\[21\]

WSL 重装上阵: *[https://www.slideshare.net/AnthonyLAOUHINETSUEI/wsl-reloaded](https://www.slideshare.net/AnthonyLAOUHINETSUEI/wsl-reloaded)*

\[22\]

钻探苹果核心：上下求索: *[https://www.youtube.com/watch?v=zDXyH8HxTwg](https://www.youtube.com/watch?v=zDXyH8HxTwg)*

\[23\]

\[幻灯片\]: *[https://i.blackhat.com/eu-18/Wed-Dec-5/eu-18-Juwei\_Lin-Drill-The-Apple-Core.pdf](https://i.blackhat.com/eu-18/Wed-Dec-5/eu-18-Juwei_Lin-Drill-The-Apple-Core.pdf)*

\[24\]

NetBSD 内核模糊测试工具的演进: *[https://troopers.de/downloads/troopers19/TROOPERS19\_AR\_Evolution\_of\_kernel.pdf](https://troopers.de/downloads/troopers19/TROOPERS19_AR_Evolution_of_kernel.pdf)*

\[25\]

syzbot：自动化内核测试: *[https://linuxplumbersconf.org/event/2/contributions/237/attachments/61/71/syzbot\_automated\_kernel\_testing.pdf](https://linuxplumbersconf.org/event/2/contributions/237/attachments/61/71/syzbot_automated_kernel_testing.pdf)*

\[26\]

Linux Plumbers 2018: *[https://linuxplumbersconf.org/event/2/contributions/237/](https://linuxplumbersconf.org/event/2/contributions/237/)*

\[27\]

syzbot 与千个内核漏洞的故事: *[https://www.youtube.com/watch?v=qrBVXxZDVQY](https://www.youtube.com/watch?v=qrBVXxZDVQY)*

\[28\]

Linux Security Summit NA 2018: *[https://lssna18.sched.com/event/FLYI/syzbot-and-the-tale-of-thousand-kernel-bugs-dmitry-vyukov-google](https://lssna18.sched.com/event/FLYI/syzbot-and-the-tale-of-thousand-kernel-bugs-dmitry-vyukov-google)*

\[29\]

\[幻灯片\]: *[https://events19.linuxfoundation.org/wp-content/uploads/2017/11/Syzbot-and-the-Tale-of-Thousand-Kernel-Bugs-Dmitry-Vyukov-Google.pdf](https://events19.linuxfoundation.org/wp-content/uploads/2017/11/Syzbot-and-the-Tale-of-Thousand-Kernel-Bugs-Dmitry-Vyukov-Google.pdf)*

\[30\]

syzkaller+KASAN: *[https://docs.google.com/presentation/d/e/2PACX-1vSEBicdYC8lHHglZeRt8zw-UQHSs8WohvF94X6th9vgNYDXEACla9-0QLf5T4Xgp-ue9I7ceIS-4InI/pub?start=false&loop=false&delayms=3000](https://docs.google.com/presentation/d/e/2PACX-1vSEBicdYC8lHHglZeRt8zw-UQHSs8WohvF94X6th9vgNYDXEACla9-0QLf5T4Xgp-ue9I7ceIS-4InI/pub?start=false&loop=false&delayms=3000)*

\[31\]

SIL2LinuxMP Workshop 2018: *[http://www.osadl.org/SIL2LinuxMP-Workshop-7-April-17-to-19.sil2linuxmp-workshop7.0.html](http://www.osadl.org/SIL2LinuxMP-Workshop-7-April-17-to-19.sil2linuxmp-workshop7.0.html)*

\[32\]

ubsan, kasan, syzkaller und co: *[https://www.youtube.com/watch?v=Acp0A9X1254&t=1699s](https://www.youtube.com/watch?v=Acp0A9X1254&t=1699s)*

\[33\]

syzkaller：下一代内核模糊测试器: *[https://www.slideshare.net/DmitryVyukov/syzkaller-the-next-gen-kernel-fuzzer](https://www.slideshare.net/DmitryVyukov/syzkaller-the-next-gen-kernel-fuzzer)*

\[34\]

syzkaller：未来发展: *[https://www.linuxplumbersconf.net/2016/ocw//system/presentations/3561/original/Syzkaller.pdf](https://www.linuxplumbersconf.net/2016/ocw//system/presentations/3561/original/Syzkaller.pdf)*

\[35\]

Linux Plumbers 2016: *[https://blog.linuxplumbersconf.org/2016/ocw/proposals/3561.html](https://blog.linuxplumbersconf.org/2016/ocw/proposals/3561.html)*

\[36\]

Sanitizers：新一代漏洞检测工具: *[https://blog.linuxplumbersconf.org/2016/ocw/system/presentations/3471/original/Sanitizers.pdf](https://blog.linuxplumbersconf.org/2016/ocw/system/presentations/3471/original/Sanitizers.pdf)*

\[37\]

Linux Plumbers 2016: *[https://blog.linuxplumbersconf.org/2016/ocw/proposals/3471.html](https://blog.linuxplumbersconf.org/2016/ocw/proposals/3471.html)*

\[38\]

内核 Sanitizers：Linux 内核新一代漏洞检测工具: *[https://docs.google.com/presentation/d/e/2PACX-1vQyApzKGeFnrfOETIscmnpvxRz9pVwzNTQE495LnP1MRXQjQmtZGr9LlN2ITplw73h-ma4ZVyq-33OV/pub?start=false&loop=false&delayms=3000](https://docs.google.com/presentation/d/e/2PACX-1vQyApzKGeFnrfOETIscmnpvxRz9pVwzNTQE495LnP1MRXQjQmtZGr9LlN2ITplw73h-ma4ZVyq-33OV/pub?start=false&loop=false&delayms=3000)*

\[39\]

Linux 内核 AddressSanitizer/ThreadSanitizer: *[https://www.youtube.com/watch?v=capbD\_aRz40](https://www.youtube.com/watch?v=capbD_aRz40)*

\[40\]

在 Linux 内核中寻找远程代码执行漏洞: *[https://xairy.io/articles/syzkaller-external-network](https://xairy.io/articles/syzkaller-external-network)*

\[41\]

Collabora: *[https://twitter.com/Collabora](https://twitter.com/Collabora)*

\[42\]

syzkaller：内核模糊测试: *[https://www.collabora.com/news-and-blog/blog/2020/03/26/syzkaller-fuzzing-the-kernel/](https://www.collabora.com/news-and-blog/blog/2020/03/26/syzkaller-fuzzing-the-kernel/)*

\[43\]

使用 syzkaller 检测 Linux 内核编程错误: *[https://www.collabora.com/news-and-blog/blog/2020/04/17/using-syzkaller-to-detect-programming-bugs-in-linux/](https://www.collabora.com/news-and-blog/blog/2020/04/17/using-syzkaller-to-detect-programming-bugs-in-linux/)*

\[44\]

使用 syzkaller：模糊测试您的代码修改: *[https://www.collabora.com/news-and-blog/blog/2020/05/12/using-syzkaller-fuzzing-your-changes/](https://www.collabora.com/news-and-blog/blog/2020/05/12/using-syzkaller-fuzzing-your-changes/)*

\[45\]

HardenedLinux: *[https://github.com/hardenedlinux](https://github.com/hardenedlinux)*

\[46\]

使用 syzkaller 与 qemu 进行内核质量保障: *[https://github.com/hardenedlinux/Debian-GNU-Linux-Profiles/blob/master/docs/harbian\_qa/fuzz\_testing/syzkaller\_general.md](https://github.com/hardenedlinux/Debian-GNU-Linux-Profiles/blob/master/docs/harbian_qa/fuzz_testing/syzkaller_general.md)*

\[47\]

Syzkaller 崩溃演示: *[https://github.com/hardenedlinux/Debian-GNU-Linux-Profiles/blob/master/docs/harbian\_qa/fuzz\_testing/syzkaller\_crash\_demo.md](https://github.com/hardenedlinux/Debian-GNU-Linux-Profiles/blob/master/docs/harbian_qa/fuzz_testing/syzkaller_crash_demo.md)*

\[48\]

使用 syzkaller 进行内核调试: *[https://github.com/hardenedlinux/Debian-GNU-Linux-Profiles/blob/master/docs/harbian\_qa/fuzz\_testing/syz\_debug.md](https://github.com/hardenedlinux/Debian-GNU-Linux-Profiles/blob/master/docs/harbian_qa/fuzz_testing/syz_debug.md)*

\[49\]

部分 syzkaller 内部机制解析: *[https://github.com/hardenedlinux/Debian-GNU-Linux-Profiles/blob/master/docs/harbian\_qa/fuzz\_testing/syz\_analysis.md](https://github.com/hardenedlinux/Debian-GNU-Linux-Profiles/blob/master/docs/harbian_qa/fuzz_testing/syz_analysis.md)*

\[50\]

Ceph 文件系统模糊测试案例: *[https://github.com/hardenedlinux/Debian-GNU-Linux-Profiles/tree/master/docs/harbian\_qa/fuzz\_testing/syz\_for\_ceph](https://github.com/hardenedlinux/Debian-GNU-Linux-Profiles/tree/master/docs/harbian_qa/fuzz_testing/syz_for_ceph)*

\[51\]

通过数据包套接字利用 Linux 内核漏洞: *[https://googleprojectzero.blogspot.com/2017/05/exploiting-linux-kernel-via-packet.html](https://googleprojectzero.blogspot.com/2017/05/exploiting-linux-kernel-via-packet.html)*

\[52\]

覆盖引导式内核模糊测试与 syzkaller: *[https://lwn.net/Articles/677764/](https://lwn.net/Articles/677764/)*

\[53\]

调试 syzkaller 发现的内核崩溃: *[http://vegardno.blogspot.de/2016/08/sync-debug.html](http://vegardno.blogspot.de/2016/08/sync-debug.html)*

\[54\]

研究页面: */docs/research.md*
