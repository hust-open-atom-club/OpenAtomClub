---
title: "新项目上线｜让 AI 帮你打 pwn 关卡：pwnhustcollege_skill 开源啦"
layout: splash
excerpt: "2026-06-30"
date: 2026-06-30
source_url: "https://mp.weixin.qq.com/s/6M9yTLo2uotx-0__84Z6RA"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

你有没有过这样的经历？

上了一节软件安全课，老师讲完栈溢出原理，你在 pwn.hust.college 上开始做题。SSH 登录、file 看类型、checksec 查保护、objdump 反汇编、strings 找线索——还没开始思考漏洞在哪，光侦察就花了半小时。等你想清楚是 ret2libc 还是 ROP 的时候，又要从零手写 pwntools 脚本……一关做完，大半天没了。

不是你不够聪明，而是太多精力被\"搬砖操作\"吃掉了。

现在，俱乐部开源了一个新项目——**pwnhustcollege\_skill**，让 AI 智能体帮你把搬砖的事全干了，你只做最该做的事：**判断与决策**。

🧠 它是什么  

pwnhustcollege\_skill 是一个基于 Codex（Claude Code）的 Skill 技能包，专为 pwn.hust.college 教学平台设计。它不是\"替你做题\"的作弊器，而是\"替你跑流程\"的自动化引擎——SSH 连接、二进制侦察、漏洞模式匹配、利用脚本生成与远程执行，全链路闭环，仅在漏洞类型判定这一核心决策点暂停，交由你确认后才继续。

一句话概括：**AI 跑流程，你做决策**。

🔄 四阶段自动化工作流  

**Phase 1｜连接与侦察**  
SSH 登录平台，一键执行侦察脚本 `recon.sh`——自动收集文件类型、安全保护（Stack Canary/NX/PIE/RELRO）、符号表、关键函数反汇编、可疑字符串等信息，生成结构化分析报告。

**Phase 2｜漏洞分析与决策**  
基于侦察数据，匹配 `pwn-patterns.md` 中的漏洞模式库，识别漏洞类型并提出利用策略。\*\*这是唯一的决策门控——必须由你确认后才会继续。\*\*AI 不替你做判断。

**Phase 3｜利用脚本生成**  
确认漏洞类型后，从 `exploit_template.py` 出发，自动适配具体漏洞（ret2dir 算偏移地址、搜索 ROP gadget 构建链、Shellcode 生成注入），将脚本写入远程主机并执行。

**Phase 4｜flag 输出**  
展示捕获的 flag，提示你通过平台 Web 界面手动提交——f**lag 提交始终由人完成**，确保教学评价的公正性。

🛡️ 支持的漏洞类型  

| 漏洞类型 | AI 怎么帮你 |
| --- | --- |
| ret2libc | 算偏移 → 打包 flag 函数地址 |
| ROP | 搜 gadget → 建 ROP 链 |
| 格式化字符串 | 定栈偏移 → 构造写入 payload |
| Shellcode | pwntools shellcraft 生成→ 注入 |
| Canary 绕过 | 泄漏 Canary→ payload 正确填充 |
| PIE 绕过 | 泄漏地址 → 算基址重定位 |

🏗️ 项目结构

![pwnhustcollege_skill 仓库目录结构](/assets/images/20260630_pwnhustcollege_skill_released/img-01.webp)

## 💡 为什么这件事有价值

传统 CTF 学习中，学生 80% 的精力消耗在工具操作层面——跑命令、读输出、调参数，真正思考漏洞原理的时间被严重压缩。本技能的设计哲学是：

**自动化的恰恰是你最应跳过的重复操作，保留的恰恰是你最应深思的判断环节。**

AI 不是替你学，而是帮你省——省下来的时间，留给理解 ret2libc 为什么能覆盖返回地址、ROP 链为什么要先 pop rdi、格式化字符串的 %n 到底写了什么。这才是 pwn 的灵魂。

## 🔑 三个关键设计决策

**远程执行，而非本地**——所有分析在平台远程主机上运行，工具已预装，你不需要本地配环境。

**单一决策门控**——全程自动化，只在\"漏洞类型 → 利用策略\"这一关键节点暂停。不多问，不少问，恰到好处。

**不自动化 flag 提交**——拿到 flag 还得你自己去网页提交，这是学习闭环的最后一步，AI 不帮你跳过。

## 🚀 快速上手与实战演示

> 使用 Codex 开始做题前，先点击平台关卡页面的 **Start** 按钮启动题目，确保 SSH 连接通畅。

将仓库作为 Codex Skill 加载后，只需在对话中提及 pwn.hust.college 的关卡，Skill 就会自动接管全流程。以下是我们用一道实际题目做的完整演示。

### 实战题目概览

这是我们要挑战的关卡——一个典型的教学关卡，需要根据关卡提示获取 flag。

![教学关卡页面及 vm -h 帮助信息](/assets/images/20260630_pwnhustcollege_skill_released/img-02.webp)

Codex 自动化运行过程

加载 Skill 后，只需告知关卡信息，Codex 便会自动接管全流程。首先是连接与侦察阶段——SSH 登录后自动执行 recon.sh，收集二进制保护信息和关键函数：

![Codex 加载 skill 后确认授权并读取题目描述](/assets/images/20260630_pwnhustcollege_skill_released/img-03.webp)

随后进入漏洞分析与利用阶段——AI 识别漏洞类型、生成并执行 pwntools 脚本，最终在终端输出捕获的 flag：

![Codex 通过 VM 执行命令后输出 flag](/assets/images/20260630_pwnhustcollege_skill_released/img-04.webp)

可以看到，从登录到拿到 flag，整个过程中你只需要在关键决策点确认漏洞类型，其余繁琐的工具操作全部由 AI 完成。

```perl
# 也可以单独使用侦察脚本
scp -i ~/.ssh/key scripts/recon.sh hacker@pwn.cse.hust.edu.cn:/home/hacker/
ssh -i ~/.ssh/key hacker@pwn.cse.hust.edu.cn 'bash /home/hacker/recon.sh'
```

> 项目地址
> 
> [https://github.com/hust-open-atom-club/pwnhustcollege\_skill](https://github.com/hust-open-atom-club/pwnhustcollege_skill)

如果你在 pwn.hust.college 上感到做题卡在了\"搬砖\"环节，不妨试下 pwnhustcollege\_skill。它不是要替你做题，而是帮你跳过最耗时的重复操作，把精力留给真正值得思考的部分——也许这就是你从\"跑命令\"到\"想原理\"的转折点。

Assisted-by: ima.copilot: DeepSeek V4
