---
title: "kernel 文档翻译系列（六）：Linux 内核 CVE 分配"
layout: splash
excerpt: "2024-08-18"
date: 2024-08-18
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247484464&idx=1&sn=6a9c14e9978cccf930e031b0c2083b77&chksm=c0d6bf5cf6f5904b8e27f1c8a72d05f2d6d8fb1f47341ae8c8f3a0d98a23ba8692c2b85f6b9a&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

## Linux Kernel CVE Assignment

## CVEs

Common Vulnerabilities and Exposure(CVE®) 编号是作为一种明确的方式来识别、定义和登记公开披露的安全漏洞。随着时间的推移，它们在内核项目中的实用性已经下降，CVE 编号经常以不适当的方式和不适当的原因分配。因此，内核开发社区倾向于避免使用它们。然而，分配 CVE 和其他形式的安全标识符的持续压力，以及内核社区之外的个人和公司的持续滥用，已经清楚地表明内核社区应该控制这些 CVE 分配。

Linux 内核开发团队确实有能力为潜在的 Linux 内核安全问题分配CVE。当然，CVE 的分配<sup>[1]</sup>独立于内核安全漏洞报送过程。

所有分配给 Linux 内核的CVE列表可以在 Linux-cve 邮件列表的存档中找到，如 [https://lore.kernel.org/linux-cve-announce/](https://lore.kernel.org/linux-cve-announce/) 所示。要获得分配的 CVE 通知，请“订阅”该邮件列表。要获得分配的 CVE 通知，请订阅该邮件列表：`<https://subspace.kernel.org/subscribing.html>` 。

## 过程

作为正常稳定发布过程的一部分，可能存在安全问题的内核更改由负责 CVE 编号分配的开发人员识别，并自动为其分配 CVE 编号。这些分配作为通告经常发布在 linux-cve-announce 邮件列表上。

注意，由于 Linux 内核在系统中的特殊地位，几乎任何漏洞都可能被利用来危害内核的安全性，但是当漏洞被修复后，利用的可能性通常不明显。因此，CVE 分配团队过于谨慎，并将 CVE 编号分配给他们识别的任何漏洞修复。这就解释了为什么 Linux 内核团队会发布大量的 CVE。

如果 CVE 分配团队错过了任何用户认为应该分配 CVE 的特定修复，请发送电子邮件到cve@kernel.org，那里的团队将与您一起工作。请注意，不应将潜在的安全问题发送到此邮箱，它仅用于为已发布的内核树中的漏洞修复分配CVE。如果你觉得你发现了一个未修复的安全问题，请按照安全漏洞的报送流程<sup>[2]</sup>发送给 Linux 内核社区。

Linux 内核中未修复的安全问题不会自动分配 CVE；只有在安全修复可用并应用于稳定内核树后，CVE 分配才会自动发生，并且它将通过安全修复的 Git 提交编号进行跟踪。如果有人希望在提交安全修复之前分配CVE，请联系内核 CVE 分配团队，从他们的一批保留编号中获得相应的CVE编号。

对于目前没有得到稳定/长期支持（LTS, LongTerm Support）内核团队积极支持的内核版本中发现的任何问题，都不会分配 CVEs。当前支持的内核分支列表可以在 [https://kernel.org/releases.html](https://kernel.org/releases.html) 上找到。

## 被分配CVE的争论

对于为特定内核更改分配的 CVE，其争论或修改的权限仅属于受影响的相关子系统的维护者。这一原则确保了漏洞报告的高度准确性和可问责性。只有那些具有深厚专业知识和对子系统深入了解的个人，才能有效评估报告漏洞的有效性和范围，并确定其适当的 CVE 指定策略。在此指定权限之外，争论或修改CVE的任何企图都可能导致混乱、不准确的报告，并最终危及系统。

## 无效的CVE

如果发现的安全问题存在于仅由 Linux 发行版支持的 Linux 内核中，即安全问题是由于 Linux 发行版所做的更改导致，或者 Linux 发行版内核版本不再是 Linux 内核社区支持的内核版本，那么 Linux 内核 CVE 团队将不能分配 CVE，必须从 Linux 发行版本身请求。

任何由内核分配 CVE 团队以外的任何组针对 Linux 内核为积极支持的内核版本分配的CVE都不应被视为有效的 CVE。请在通知内核 CVE 分配团队，以便他们可以通过 CNA 修复过程使这些条目失效。

## 特定CVE的适用性

由于 Linux 内核可以以许多不同的方式使用，外部用户可以通过许多不同的方式访问它，或者根本没有访问，因此任何特定 CVE 的适用性取决于 Linux 用户，而不是 CVE 分配团队。请不要与我们联系来确定任何特定 CVE 的适用性。

此外，由于源代码树非常大，而任何一个系统都只使用源代码树的一小部分，因此任何 Linux 用户都应该意识到，大量分配的 CVEs 与他们的系统无关。

简而言之，我们不知道您的用例，也不知道您使用的是内核的哪个部分，因此我们无法确定特定的 CVE 是否与您的系统相关。

与往常一样，最好采取所有发布的内核更改，因为它们是由许多社区成员在一个统一的整体中一起进行测试的，而不是作为个别的精选更改。还要注意，对于许多内核错误来说，整体问题的解决方案并不是在单个更改中找到的，而是在彼此之上的许多修复的总和。理想情况下，CVEs 将被分配给所有问题的所有修复，但有时我们将无法注意到一些修复，因此某些修复可能在没有 CVE 的情况下被采取。

**注意：**[本文章](http://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247483899&idx=1&sn=827034e975826ee538575ef0089e7629&chksm=c17d7189f60af89fe1d8ef695f6eb1b590b2336a87c2686502e20166a5714213145c41d78ce5&scene=21#wechat_redirect)已在之前发布，本文为重置版。  

---

译自：[https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/Documentation/process/cve.rst](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/Documentation/process/cve.rst)

选题：mudongliang 译者：gitveg 校对：mudongliang 发布者：gitveg

本文由 **HCTT 翻译团队** 原创翻译，**华中科技大学开放原子开源俱乐部** 荣誉推出。

### 参考资料

\[1\]

**CVE 的分配**: *[https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/Documentation/process/security-bugs.rst](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/Documentation/process/security-bugs.rst)*

\[2\]

**安全漏洞的报送流程**: *[https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/Documentation/process/security-bugs.rst](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/Documentation/process/security-bugs.rst)*
