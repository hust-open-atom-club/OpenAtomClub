---
title: "深入分析：xz后门事件的供应链攻击与应对策略"
layout: splash
excerpt: "2024-04-01"
date: 2024-04-01
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247484044&idx=1&sn=6cfeb543139a53895215b2eee191c731&chksm=c0826ebdd705f7d8b3b9dc561b905f28e0fa85d68c7dd5e8b0de16613f58d4c83d46ae525da4&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

2024 年 3 月 29 日，一封名为 "backdoor in upstream xz/liblzma leading to ssh server compromise" 的邮件被发送到 oss-security 的邮件列表，Andres Freund 指出，解压软件 xz 的上游发行版 5.6.0 和 5.6.1 中被植入了后门。很快，这个漏洞被分配为CVE-2024-3094，CVSS 评分为最高分 10 分，与当年的 log4j 漏洞评分一致。本文综合了近日网络上的资料，介绍了本次供应链投毒事件的时间线、后门的初步原理和后续应对措施。

**事件时间线**

![xz 后门事件时间线图：2021 年至 2024 年 3 月 Jia Tan 相关提交与账号活动](/assets/images/20240401_xz_backdoor_supply_chain_attack_analysis/img-01.webp)

•**2021 年**：11 月，JiaT75（Jia Tan）创建了 GitHub 账户，并在 libarchive 项目中提交了一个看似无害但实际可疑的补丁：前后打印的错误信息几乎完全相同，但对 safe\_fprintf 的调用被替换为对不安全的 fprintf 的调用。

![GitHub 上 JiaT75 在 libarchive 提交的补丁 diff，将 safe_fprintf 调用改为 fprintf](/assets/images/20240401_xz_backdoor_supply_chain_attack_analysis/img-02.webp)

•**2022 年**：4月，Jia Tan 通过邮件列表提交了一个补丁，随后一个新角色Jigar Kumar 出现，要求合并这个补丁。不久之后，Jigar Kumar 又开始向 Lasse Collin 施压，要求他再为 xz 增加一名 maintainer，此后便销声匿迹。三天后，JiaT75 向 xz 提交了第一个 commit 并逐渐变得活跃。迄今为止，JiaT75 是第二活跃的 contributor。

•**2023 年**：1 月，JiaT75 第一次合并了 commit，可见他已经获得了足够的信任。3 月，谷歌 oss-fuzz 中的主要联系人由 Lasse Collin 更新为了 JiaT75。6 月，Jia Tan 提交了一个最初由 Hans Jansen 编写的commit。一周后，由于上述 commit 引入了问题，Jia Tan 在 oss-fuzz 发起了一项 PR，要求在 fuzz builds 中禁用 ifunc。奇怪的是，Hans Jansen 的账户似乎是专门为了那个 commit 而创建的，前后的活动都很少。

•**2024 年**：2 月，Jia Tan 向 xz 提交了后门需要的最后的恶意测试文件。

**详解后门设计**

**“不成熟后门”的成长过程**

•引入两个看似无害、与软件构建流程无关但恶意的二进制测试文件。

￮tests/files/bad-3-corrupt\_lzma2.xz

￮tests/files/good-large\_compressed.lzma

•脚本build-to-host.m4，上游的 release 版本的压缩包中的脚本是恶意的，不同于github仓库中的版本。

攻击者利用上述恶意文件，将 liblzma 中的lzma\_crc32()和lzma\_crc64()函数用 IFUNC 替代，并增加crc32\_resolver()和crc64\_resolver()两个符号解析函数，进一步影响间接依赖于liblzma 的 sshd。

| IFUNC 是 GNU 工具链的一项功能，它允许开发人员创建给定函数的多个实现，并在运行时使用同样由开发人员编写的解析函数从这些实现中进行选择。 |
| --- |

**悄无声息地引入恶意** **payload**

1\. 使用 Github release 中的源码包中的configure命令时，恶意的 m4 脚本build-to-host.m4会在源码目录中使用**混淆的正则表达式**grep -aErls "#{4}\[\[:alnum:\]\]{5}#{4}$" $srcdir/ 2\>/dev/null匹配tests中的文件bad-3-corrupt\_lzma2.xz，进行简单的字节替换后该文件便可被修复为一个可以解压的文件，随后脚本解压并执行其中的恶意脚本。**可见包括后门的恶意文件的文件名并非明文出现在构建脚本中。**

![build-to-host.m4 脚本中隐藏文件名的代码片段，红线处为混淆的正则表达式](/assets/images/20240401_xz_backdoor_supply_chain_attack_analysis/img-03.webp)

文件名隐藏与恶意脚本执行

2\. bad-3-corrupt\_lzma2.xz 中 craft 的恶意脚本将在 make 时被执行，该脚本解压good-large-compressed.lzma并去除冗余的信息，获得一个新的 bash 脚本（称作inject.sh）并执行。

3\. inject.sh 脚本检查当前编译环境，仅当满足当前系统**使用** **glibc**、正在构建 **deb** **或 rpm**包等一系列条件时，将从good-large-compressed.lzma中再提取一个恶意的二进制 payload liblzma\_la-crc64-fast.o，并将该文件链接到生成的 liblzma 中，完成注入。

![从 good-large-compressed.lzma 中解压出 liblzma_la-crc64-fast.o 恶意 payload 的脚本片段](/assets/images/20240401_xz_backdoor_supply_chain_attack_analysis/img-04.webp)

解压解密good-large-compressed.lzma中的恶意 payload

**精准打击 sshd**

1.sshd本身并不直接依赖 liblzma，但是 sshd 通常会被 patch 以支持 systemd-notify 功能，使其他服务能在 sshd 启动时启动。而 liblzma 及其中的**恶意****payload 也会作为 libsystemd 的其他部分而被装载**。

2.恶意 payload 劫持crc32\_resolver()和crc64\_resolver()函数，修改其中的内容并劫持控制流到payload 中。

3.由于 sshd 编译时使用选项\-Wl,z,now，所有符号在装载时便需要解析完成（参考 IFUNC的说明），因此会依次调用已经被劫持的crc32\_resolver()和crc64\_resolver()。

4.当执行到crc64\_resolver()函数时，payload 会执行一系列环境检查，包括 sshd 的绝对路径是否为/usr/sbin/sshd、是否存在一些特殊环境变量等，检查通过后继续执行注入。

5.由于 sshd 还未被装载，crc64\_resolver()会**向动态链接器注册一个****hook 函数**，以监测符号的装载。当动态链接器装载符号RSA\_public\_decrypt时，payload 便通过修改 GOT 表的方式将该函数指向自身的恶意函数。

6.根据 **Filippo Valsorda** 的分析，hook 的RSA\_public\_decrypt函数将尝试使用一个固定的密钥通过 ChaCha20 算法对攻击者提供的公钥进行解密，若解密成功则将该内容传给system()函数，造成远程代码执行（RCE）。通常 sshd **以 root 权限执行**，若在 sshd 程序中产生 RCE 将造成极其严重的危害。

**影响与应对措施**

•安装了 5.6.0 或 5.6.1 版本的 xz 的 Linux 发行版，包括 Fedora, Debian, Alpine, Kali, OpenSUSE, Arch Linux 等。不包括 Red Hat Enterprise Linux, Ubuntu, Amazon Linux, Wolfi 等。

•不在/usr/sbin目录下的 sshd 不受影响。

Jia Tan 对 xz 仓库还存在其他的破坏，因此，此次事件的影响范围及程度还需要进一步分析。此外，libarchive 是否遭受了供应链投毒目前也尚不明晰。

**可以采取以下措施修复该漏洞：**

•目前各大发行版均采取相应措施应对该后门事件，**请立即升级您的系统**。

•环境变量yolAbejyiejuvnup=Evjtgvsh5okmkAvj可以使后门失效。

**总结**

纵观整个攻击过程，攻击者不仅在恶意代码注入的环节采取了眼花缭乱的混淆技术，在其它角度也采用了不少 tricks 来隐秘地达成他的目的：

1.攻击者抢在 ubuntu beta freeze 的几天前才尝试让新版本并入，以期望减少在测试期间被发现的时间。

2.xz-utils 项目的原维护者 Lasse Collin，有着定期进行 internet breaks 的习惯，而且最近正在进行，导致他没有 review 这些变动的机会。

3.有多个可疑账号，在“帮助”了攻击者后就不再活跃，让人怀疑可能是其小号。

4.使用 autotools 的 gnu 风格 c 项目在进行源码分发时通常会附带automake的产物，因此即使 release 的源码包与 git tree 不同，通常也是可接受的。攻击者便是利用这样的心理将恶意脚本夹带至没有人会注意的m4目录中。

总的来说，这是一次处心积虑的供应链投毒攻击，让我们意识到，在为爱发电的开源社区中，安全问题是我们仍需努力的一环。

**参考文献**

•[https://boehs.org/node/everything-i-know-about-the-xz-backdoor](https://boehs.org/node/everything-i-know-about-the-xz-backdoor)，（Everything I Know About the Xz Backdoor，Timeline）

•[https://www.openwall.com/lists/oss-security/2024/03/29/4](https://www.openwall.com/lists/oss-security/2024/03/29/4)（Discovery）

•[https://gist.github.com/smx-smx/a6112d54777845d389bd7126d6e9f504](https://gist.github.com/smx-smx/a6112d54777845d389bd7126d6e9f504)（payload 逆向分析）

•[https://tukaani.org/xz-backdoor/](https://tukaani.org/xz-backdoor/)（原 maintainer 的声明）

•[https://gist.github.com/q3k/af3d93b6a1f399de28fe194add452d01#file-hashes-txt-L115](https://gist.github.com/q3k/af3d93b6a1f399de28fe194add452d01#file-hashes-txt-L115)（恶意样本中提取出的字符串）

•[https://sourceware.org/glibc/wiki/GNU\_IFUNC](https://sourceware.org/glibc/wiki/GNU_IFUNC)（关于 glibc ifunc 及\-Wl,z,now）

•[https://gist.github.com/thesamesam/223949d5a074ebc3dce9ee78baad9e27](https://gist.github.com/thesamesam/223949d5a074ebc3dce9ee78baad9e27)（FAQ on the xz-utils backdoor）

•[https://github.com/libarchive/libarchive/pull/1609](https://github.com/libarchive/libarchive/pull/1609)（Jia向libarchive引入的可疑补丁）

•[https://git.tukaani.org/?p=xz.git;a=commit;h=6e636819e8f070330d835fce46289a3ff72a7b89](https://git.tukaani.org/?p=xz.git;a=commit;h=6e636819e8f070330d835fce46289a3ff72a7b89)（提交 tests 文件的 commit）

•[https://git.tukaani.org/?p=xz.git;a=commitdiff;h=ee44863ae88e377a5df10db007ba9bfadde3d314](https://git.tukaani.org/?p=xz.git;a=commitdiff;h=ee44863ae88e377a5df10db007ba9bfadde3d314)（引入 ifunc 机制的 commit）

•[https://git.tukaani.org/?p=xz.git;a=commit;h=f9cf4c05edd14dedfe63833f8ccbe41b55823b00](https://git.tukaani.org/?p=xz.git;a=commit;h=f9cf4c05edd14dedfe63833f8ccbe41b55823b00)（原 maintainer 修复被 Jia Tan 弄坏的 landlock sandbox check）

•[https://bsky.app/profile/filippo.abyssdomain.expert/post/3kowjkx2njy2b](https://bsky.app/profile/filippo.abyssdomain.expert/post/3kowjkx2njy2b)（RCE 浮出水面）

•[https://jfrog.com/blog/xz-backdoor-attack-cve-2024-3094-all-you-need-to-know/](https://jfrog.com/blog/xz-backdoor-attack-cve-2024-3094-all-you-need-to-know/)（xz backdoor 对多个发行版的影响）

•[https://www.zhihu.com/question/650826484/answer/3448806357](https://www.zhihu.com/question/650826484/answer/3448806357)
