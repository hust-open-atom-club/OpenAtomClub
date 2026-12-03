---
title: "syzkaller文档翻译系列（三）：基于 syzkaller 的研究工作"
layout: splash
excerpt: "2024-04-02"
date: 2024-04-02
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247484053&idx=1&sn=1518d326c21bdb06f39a6dcf6ab9e273&chksm=c0713a4481d4639113c316f8953fcda110f32b0f42e01b243d32a532d05559649257588805b2&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

本文介绍了基于 syzkaller 的研究工作。  

**基于 syzkaller 的研究工作**

尊敬的研究人员，如果您需要任何帮助，请随时通过 syzkaller@googlegroups.com 与我们联系。

较新的研究工作优先放置

- SyzDirect: Directed Greybox Fuzzing for Linux Kernel\[1\]
- KIT: Testing OS-Level Virtualization for Functional Interference Bugs\[2\]
- SyzDescribe: Principled, Automated, Static Generation of Syscall Descriptions for Kernel Drivers\[3\]
- GREBE: Unveiling Exploitation Potential for Linux Kernel Bugs\[4\]
- Precise Detection of Kernel Data Races with Probabilistic Lockset Analysis\[5\]
- Linux Kernel Enriched Corpus\[6\] : corpus.db\[7\]
- HotBPF - An On-demand and On-the-fly Memory Protection\[8\]
- KASPER: Scanning for Generalized Transient Execution Gadgets in the Linux Kernel\[9\]
- VaultFuzzer: A state-based approach for Linux kernel\[10\]
- Demystifying the Dependency Challenge in Kernel Fuzzing\[11\]
- SyzVegas: Beating Kernel Fuzzing Odds with Reinforcement Learning\[12\]
- SyzScope: Revealing High-Risk Security Impacts of Fuzzer-Exposed Bugs in Linux kernel\[13\]
- Rtkaller: State-aware Task Generation for RTOS Fuzzing\[14\]
- BSOD: Binary-only Scalable fuzzing Of device Drivers\[15\]
- Torpedo: A Fuzzing Framework for Discovering Adversarial Container Workloads\[16\]
- A Novel Dynamic Analysis Infrastructure to Instrument Untrusted Execution Flow Across User-Kernel Spaces\[17\]
- Healer is a kernel fuzzer inspired by syzkaller. (pdf)\[18\]
- SyzGen: Aut‍omated Generation of Syscall Specification of Closed-Source macOS Drivers\[19\] (source code)\[20\]
- Snowboard: Finding Kernel Concurrency Bugs through Systematic Inter-thread Communication Analysis\[21\]
- Undo Workarounds for Kernel Bugs\[22\] (source code)\[23\]
- HFL: Hybrid Fuzzing on the Linux Kernel\[24\]
- A Novel Dynamic Analysis Infrastructure to Instrument Untrusted Execution Flow Across User-Kernel Spaces\[25\]
- Industry Practice of Coverage-Guided Enterprise Linux Kernel Fuzzing\[26\]
- Agamotto: Accelerating Kernel Driver Fuzzing with Lightweight Virtual Machine Checkpoints\[27\] (source code)\[28\]
- Task selection and seed selection for Syzkaller using reinforcement learning \[29\](announce only)
- Empirical Notes on the Interaction Between Continuous Kernel Fuzzing and Development\[30\]
- FastSyzkaller: Improving Fuzz Efficiency for Linux Kernel Fuzzing\[31\]
- Charm: Facilitating Dynamic Analysis of Device Drivers of Mobile Systems\[32\] (video\[33\], slides\[34\], source code\[35\])
- ALEXKIDD-FUZZER: Kernel Fuzzing Guided by Symbolic Information\[36\]
- DIFUZE: Interface Aware Fuzzing for Kernel Drivers\[37\]
- MoonShine: Optimizing OS Fuzzer Seed Selection with Trace Distillation\[38\]
- RAZZER: Finding Kernel Race Bugs through Fuzzing\[39\]
- SemFuzz: Semantics-based Automatic Generation of Proof-of-Concept Exploits\[40\]
- Towards Automating Exploit Generation for Arbitrary Types of Kernel Vulnerabilities\[41\]
- KOOBE: Towards Facilitating Exploit Generation of Kernel Out-Of-Bounds Write Vulnerabilities\[42\]
- Synthesis of Linux Kernel Fuzzing Tools Based on Syscall\[43\]
- Drill the Apple Core: Up & Down\[44\]
- WSL Reloaded\[45\]

**其他内核模糊测试工作**  

- Hydra: Finding Semantic Bugs in File Systems with an Extensible Fuzzing Framework \[46\](github)\[47\]
- Janus: Fuzzing File Systems via Two-Dimensional Input Space Exploration\[48\] (github)\[49\]
- CoLaFUZE: Coverage-Guided and Layout-Aware Fuzzing for Android Drivers\[50\]
- KRACE: Data Race Fuzzing for Kernel File Systems\[51\]
- trinity\[52\]
- kAFL: Hardware-Assisted Feedback Fuzzing for OS Kernels \[53\](bridges AFL and Intel PT)
- kernel-fuzzing\[54\] (bridges AFL and KCOV)
- A gentle introduction to Linux Kernel fuzzing \[55\](bridges AFL and KCOV)
- IMF: Inferred Model-based Fuzzer\[56\]

另请参阅技术讲座页面\[57\]。

\[1\]:[https://dl.acm.org/doi/abs/10.1145/3576915.3623146](https://dl.acm.org/doi/abs/10.1145/3576915.3623146)

\[2\]:[https://doi.org/10.1145/3575693.3575731](https://doi.org/10.1145/3575693.3575731)

\[3\]:[https://github.com/seclab-ucr/SyzDescribe](https://github.com/seclab-ucr/SyzDescribe)

\[4\]:[https://zplin.me/papers/GREBE.pdf](https://zplin.me/papers/GREBE.pdf)  

\[5\]:[https://www.cs.columbia.edu/~gabe/files/oakland2023\_pla.pdf](https://www.cs.columbia.edu/~gabe/files/oakland2023_pla.pdf)

\[6\]:[https://github.com/cmu-pasta/linux-kernel-enriched-corpus](https://github.com/cmu-pasta/linux-kernel-enriched-corpus)

\[7\]:[https://github.com/cmu-pasta/linux-kernel-enriched-corpus/raw/main/corpus.db](https://github.com/cmu-pasta/linux-kernel-enriched-corpus/raw/main/corpus.db)  

\[8\]:[https://www.youtube.com/watch?v=1KSLTsgxaSU](https://www.youtube.com/watch?v=1KSLTsgxaSU)

\[9\]:[https://www.vusec.net/projects/kasper/](https://www.vusec.net/projects/kasper/)  

\[10\]:[https://hardenedvault.net/blog/2021-09-13-vaultfuzzer/](https://hardenedvault.net/blog/2021-09-13-vaultfuzzer/)

\[11\]:[https://conf.researchr.org/details/icse-2022/icse-2022-papers/89/Demystifying-the-Dependency-Challenge-in-Kernel-Fuzzing](https://conf.researchr.org/details/icse-2022/icse-2022-papers/89/Demystifying-the-Dependency-Challenge-in-Kernel-Fuzzing)

\[12\]:[https://www.usenix.org/conference/usenixsecurity21/presentation/wang-daimeng](https://www.usenix.org/conference/usenixsecurity21/presentation/wang-daimeng)

\[13\]:[https://www.usenix.org/conference/usenixsecurity22/presentation/zou](https://www.usenix.org/conference/usenixsecurity22/presentation/zou)

\[14\]:[http://www.wingtecher.com/themes/WingTecherResearch/assets/papers/emsoft21.pdf](http://www.wingtecher.com/themes/WingTecherResearch/assets/papers/emsoft21.pdf)  

\[15\]:[https://dmnk.co/raid21-bsod.pdf](https://dmnk.co/raid21-bsod.pdf)

\[16\]:[https://vtechworks.lib.vt.edu/handle/10919/104159](https://vtechworks.lib.vt.edu/handle/10919/104159)

\[17\]:[https://ieeexplore.ieee.org/abstract/document/9519439](https://ieeexplore.ieee.org/abstract/document/9519439)  

\[18\]:[http://www.wingtecher.com/themes/WingTecherResearch/assets/papers/healer-sosp21.pdf](http://www.wingtecher.com/themes/WingTecherResearch/assets/papers/healer-sosp21.pdf)

\[19\]:[https://www.cs.ucr.edu/~zhiyunq/pub/ccs21\_syzgen.pdf](https://www.cs.ucr.edu/~zhiyunq/pub/ccs21_syzgen.pdf)  

\[20\]:[https://github.com/seclab-ucr/SyzGen\_setup](https://github.com/seclab-ucr/SyzGen_setup)

\[21\]:[https://dl.acm.org/doi/10.1145/3477132.3483549](https://dl.acm.org/doi/10.1145/3477132.3483549)

\[22\]:[https://www.usenix.org/system/files/sec21fall-talebi.pdf](https://www.usenix.org/system/files/sec21fall-talebi.pdf)  

\[23\]:[https://trusslab.github.io/hecaton](https://trusslab.github.io/hecaton)

\[24\]:[https://www.ndss-symposium.org/wp-content/uploads/2020/02/24018-paper.pdf](https://www.ndss-symposium.org/wp-content/uploads/2020/02/24018-paper.pdf)  

\[25\]:[https://www.computer.org/csdl/proceedings-article/sp/2021/893400a402/1mbmHSlbmvK](https://www.computer.org/csdl/proceedings-article/sp/2021/893400a402/1mbmHSlbmvK)

\[26\]:[http://wingtecher.com/themes/WingTecherResearch/assets/papers/fse19-linux-kernel.pdf](http://wingtecher.com/themes/WingTecherResearch/assets/papers/fse19-linux-kernel.pdf)

\[27\]:[https://www.usenix.org/conference/usenixsecurity20/presentation/song](https://www.usenix.org/conference/usenixsecurity20/presentation/song)  

\[28\]:[https://github.com/securesystemslab/agamotto](https://github.com/securesystemslab/agamotto)

\[29\]:[https://groups.google.com/d/msg/syzkaller/eKPD4ZpJ66o/UqO\_K-SMFwAJ](https://groups.google.com/d/msg/syzkaller/eKPD4ZpJ66o/UqO_K-SMFwAJ)

\[30\]:[http://users.utu.fi/kakrind/publications/19/vulnfuzz\_camera.pdf](http://users.utu.fi/kakrind/publications/19/vulnfuzz_camera.pdf)

\[31\]:[https://iopscience.iop.org/article/10.1088/1742-6596/1176/2/022013](https://iopscience.iop.org/article/10.1088/1742-6596/1176/2/022013)

\[32\]:[https://www.usenix.org/system/files/conference/usenixsecurity18/sec18-talebi.pdf](https://www.usenix.org/system/files/conference/usenixsecurity18/sec18-talebi.pdf)  

\[33\]:[https://www.usenix.org/conference/usenixsecurity18/presentation/talebi](https://www.usenix.org/conference/usenixsecurity18/presentation/talebi)

\[34\]:[https://www.usenix.org/sites/default/files/conference/protected-files/security18\_slides\_talebi.pdf](https://www.usenix.org/sites/default/files/conference/protected-files/security18_slides_talebi.pdf)  

\[35\]:[https://trusslab.github.io/charm](https://trusslab.github.io/charm)

\[36\]:[https://www.cerias.purdue.edu/assets/symposium/2018-posters/829-D1B.pdf](https://www.cerias.purdue.edu/assets/symposium/2018-posters/829-D1B.pdf)

\[37\]:[https://acmccs.github.io/papers/p2123-corinaA.pdf](https://acmccs.github.io/papers/p2123-corinaA.pdf)  

\[38\]:[http://www.cs.columbia.edu/~suman/docs/moonshine.pdf](http://www.cs.columbia.edu/~suman/docs/moonshine.pdf)

\[39\]:[https://lifeasageek.github.io/papers/jeong:razzer.pdf](https://lifeasageek.github.io/papers/jeong:razzer.pdf)  

\[40\]:[https://www.informatics.indiana.edu/xw7/papers/p2139-you.pdf](https://www.informatics.indiana.edu/xw7/papers/p2139-you.pdf)

\[41\]:[https://i.blackhat.com/us-18/Thu-August-9/us-18-Wu-Towards-Automating-Exploit-Generation-For-Arbitrary-Types-of-Kernel-Vulnerabilities-wp.pdf](https://i.blackhat.com/us-18/Thu-August-9/us-18-Wu-Towards-Automating-Exploit-Generation-For-Arbitrary-Types-of-Kernel-Vulnerabilities-wp.pdf)

\[42\]:[https://www.usenix.org/system/files/sec20summer\_chen-weiteng\_prepub.pdf](https://www.usenix.org/system/files/sec20summer_chen-weiteng_prepub.pdf)  

\[43\]:[http://dpi-proceedings.com/index.php/dtcse/article/download/14990/14503](http://dpi-proceedings.com/index.php/dtcse/article/download/14990/14503)

\[44\]:[https://i.blackhat.com/eu-18/Wed-Dec-5/eu-18-Juwei\_Lin-Drill-The-Apple-Core.pdf](https://i.blackhat.com/eu-18/Wed-Dec-5/eu-18-Juwei_Lin-Drill-The-Apple-Core.pdf)  

\[45\]:[https://www.slideshare.net/AnthonyLAOUHINETSUEI/wsl-reloaded](https://www.slideshare.net/AnthonyLAOUHINETSUEI/wsl-reloaded)

\[46\]:[https://squizz617.github.io/pubs/hydra-sosp19.pdf](https://squizz617.github.io/pubs/hydra-sosp19.pdf)

\[47\]:[https://github.com/sslab-gatech/hydra](https://github.com/sslab-gatech/hydra)  

\[48\]:[https://gts3.org/assets/papers/2019/xu:janus.pdf](https://gts3.org/assets/papers/2019/xu:janus.pdf)

\[49\]:[https://github.com/sslab-gatech/janus](https://github.com/sslab-gatech/janus)  

\[50\]:[https://www.jstage.jst.go.jp/article/transinf/E104.D/11/E104.D\_2021NGP0005/\_pdf](https://www.jstage.jst.go.jp/article/transinf/E104.D/11/E104.D_2021NGP0005/_pdf)

\[51\]:([https://www.cc.gatech.edu/~mxu80/pubs/xu:krace.pdf](https://www.cc.gatech.edu/~mxu80/pubs/xu:krace.pdf)

\[52\]:[https://github.com/kernelslacker/trinity](https://github.com/kernelslacker/trinity)  

\[53\]:[https://www.usenix.org/system/files/conference/usenixsecurity17/sec17-schumilo.pdf](https://www.usenix.org/system/files/conference/usenixsecurity17/sec17-schumilo.pdf)

\[54\]:[https://github.com/oracle/kernel-fuzzing](https://github.com/oracle/kernel-fuzzing)  

\[55\]:[https://blog.cloudflare.com/a-gentle-introduction-to-linux-kernel-fuzzing/](https://blog.cloudflare.com/a-gentle-introduction-to-linux-kernel-fuzzing/)

\[56\]:[https://acmccs.github.io/papers/p2345-hanA.pdf](https://acmccs.github.io/papers/p2345-hanA.pdf)

\[57\]:/docs/talks.md  

选题人员：慕冬亮 翻译人员：Eliza 审核人员：慕冬亮
