---
title: "如何为开源做贡献（二）贡献意味着什么"
layout: splash
excerpt: "2024-08-27"
date: 2024-08-27
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247484576&idx=1&sn=2ff573470d4f6b2a5571c6cc296bc5db&chksm=c0be487bcbe817c2be4e81ca525c24673d6c6cdc96cd37ef2b42f41c92990226563b3f2efd69&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

如果你是一名开源界的新手，可能会对贡献的流程心生畏惧。比如：该如何找到正确的项目？不懂编码又想参与怎么办？万一做错事情了怎么办？

其实没有关系的啦！条条大路通罗马，开源项目有太多的路径可以参与！以下是一些实用的技巧，帮助你快速的获得经验。

### 你不具备编码的能力

对于为开源做贡献常见的误解就是：为开源做贡献必须得提交代码。事实上，代码固然重要，但是项目中不需编码的重要部分经常被忽视<sup>[1]</sup>。你若做了这部分，对于项目来说可是莫大的贡献，而这根本就不需要什么撰写代码！

![](/assets/images/20240827_how_to_contribute_02_what_contribution_means/img-01.webp)

我被大家所熟知是因为为 CocoaPods 做了一些事, 其实大伙并不知道我实际并没有为 CocoaPods 本身做了什么，我大多数的工作是诸如撰写文档、品牌宣传之类的。

— @orta, "默认迁移到开源软件"<sup>[2]</sup>

即使你是一位开发者，非代码的贡献对于项目来说也是举足轻重的，尤其是对于社区的其他成员来说。用心维系这些关系能够让你有工作到项目其它部分的机会。

### 是否热衷于规划事件？

- 为项目组织研讨会或线下分享，一如 @fzamperin 为 NodeSchool 所做的那样<sup>[3]</sup>
- 为项目组织大型会议（假如它有的话）
- 帮助社区成员寻找合适的技术会议，且帮助有实力的成员提交演讲的拟稿

### 是否偏向于设计？

- 重新布置布局以提高项目的可用性
- 进行用户研究以重新组织和完善项目的导航或菜单
- 整理一个风格指南，以帮助项目有一致的视觉设计
- 创建t恤的艺术或一个新的标志，就像 hapi.js 的贡献者那样<sup>[4]</sup>

### 你是否热衷于写作？

- 撰写和改进项目的文档
- 能够以实例来展示项目该如何使用的
- 为项目撰写新闻稿，或者到邮件列表高调布道
- 为项目撰写教程，一如 pypa 的贡献者所做的<sup>[5]</sup>
- 翻译项目的文档为本土语言

![](/assets/images/20240827_how_to_contribute_02_what_contribution_means/img-02.webp)

说真心话， \[ 文档 \] 是非常重要的. 目前 Babel 的文档已经很棒了，这也是其杀手锏的特性之一。当然，还有一些章节需要大家的完善，即使是随便在哪儿增加一个段落都很感激。

— @kittens, "贡献者召集令"<sup>[6]</sup>

### 你喜欢组织活动吗？

- 链接重复的问题，并建议新的问题标签，使事物井井有条
- 通过开放新的问题，并建议关闭旧的，就像 @nzakas 为 eslint 做的<sup>[7]</sup>
- 把最近开放的问题阐述清晰，以推动讨论

### 享受编码的乐趣？

- 找到一个打开的问题并解决它，就像 @dianjin 为 Leaflet 做的<sup>[8]</sup>
- 想一想你是否可以帮忙写一个新的功能
- 自动化项目设置
- 改进工具和测试

### 热衷于帮助他人？

- 回答关于项目的问题，例如在 Stack Overflow（像 Postgres 的这个示例<sup>[9]</sup>）或者 reddit 上
- 为人们解答公开的问题
- 帮助缓和讨论板或对话渠道

### 在编码方面是否喜欢帮助他人？

- 为他人的提交审核代码
- 为如何利用项目撰写教程
- 为其他贡献者做导师，正如 @ereichert 为 @bronzdoc 在 Rust 项目中所做的那样<sup>[10]</sup>

### 其实不必一定是软件项目！

尽管人们一提起"开源"二字，默认就是指开源软件，其实不尽然，开源可以是任何事情的修饰，而不仅仅是指软件。比如图书、食谱、列表、以及任何可以开源的项目类别。

举例来说：

- @sindresorhus 创建了 "令人惊叹的" 列表<sup>[11]</sup>
- @h5bp 维护了针对前端开发者的面试题<sup>[12]</sup>
- @stuartlynn 和 @nicole-a-tesla 制作了收集关于海雀的有趣的事实<sup>[13]</sup>

尽管你是一名软件开发者，也可以去撰写一些文档去帮助新的入门者。其实项目中那些看起来令人生畏的项目并不是写代码，做开发者总得挑战自己，其实在做得过程中可以增强信心和获得全新的体验。

转载自：Open Source Guides（[https://opensource.guide/zh-hans/how-to-contribute/](https://opensource.guide/zh-hans/how-to-contribute/)）

参考资料

\[1\]

经常被忽视: *[https://github.com/blog/2195-the-shape-of-open-source](https://github.com/blog/2195-the-shape-of-open-source)*

\[2\]

默认迁移到开源软件: *[https://academy.realm.io/posts/orta-therox-moving-to-oss-by-default/](https://academy.realm.io/posts/orta-therox-moving-to-oss-by-default/)*

\[3\]

一如 @fzamperin 为 NodeSchool 所做的那样: *[https://github.com/nodeschool/organizers/issues/406](https://github.com/nodeschool/organizers/issues/406)*

\[4\]

就像 hapi.js 的贡献者那样: *[https://github.com/hapijs/contrib/issues/68](https://github.com/hapijs/contrib/issues/68)*

\[5\]

一如 pypa 的贡献者所做的: *[https://github.com/pypa/python-packaging-user-guide/issues/194](https://github.com/pypa/python-packaging-user-guide/issues/194)*

\[6\]

贡献者召集令: *[https://github.com/babel/babel/issues/1347](https://github.com/babel/babel/issues/1347)。*

\[7\]

就像 @nzakas 为 eslint 做的: *[https://github.com/eslint/eslint/issues/6765](https://github.com/eslint/eslint/issues/6765)*

\[8\]

就像 @dianjin 为 Leaflet 做的: *[https://github.com/Leaflet/Leaflet/issues/4528#issuecomment-216520560](https://github.com/Leaflet/Leaflet/issues/4528#issuecomment-216520560)*

\[9\]

像 Postgres 的这个示例: *[https://stackoverflow.com/questions/18664074/getting-error-peer-authentication-failed-for-user-postgres-when-to-ge](https://stackoverflow.com/questions/18664074/getting-error-peer-authentication-failed-for-user-postgres-when-to-ge)*

\[10\]

正如 @ereichert 为 @bronzdoc 在 Rust 项目中所做的那样: *[https://github.com/rust-lang/book/issues/123#issuecomment-238049666](https://github.com/rust-lang/book/issues/123#issuecomment-238049666)*

\[11\]

'令人惊叹的' 列表: *[https://github.com/sindresorhus/awesome](https://github.com/sindresorhus/awesome)*

\[12\]

面试题: *[https://github.com/h5bp/Front-end-Developer-Interview-Questions](https://github.com/h5bp/Front-end-Developer-Interview-Questions)*

\[13\]

收集关于海雀的有趣的事实: *[https://github.com/stuartlynn/puffin\_facts](https://github.com/stuartlynn/puffin_facts)*
