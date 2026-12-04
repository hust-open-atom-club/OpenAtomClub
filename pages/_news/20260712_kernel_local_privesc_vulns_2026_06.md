---
title: "2026年6月Linux内核本地提权漏洞盘点"
layout: splash
excerpt: "2026-07-12"
date: 2026-07-12
source_url: "https://mp.weixin.qq.com/s/vvOUoqRHHgdgbWEH9AxGsw"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

2026 年 6 月，Linux 内核漏洞热点仍然是本地提权漏洞。本月的高危 LPE（Local Privilege Escalation）漏洞可归为 6 组，7 个 CVE。概括来看，主要有三条线索：一是页缓存（page cache）污染类漏洞继续出现新的利用路径；二是 Netfilter、事件通知与内核锁/futex 子系统中接连暴露 UAF 或时序敏感漏洞；三是 CIFS/SMB 客户端与用户态 helper 链路出现信任边界问题。各条线索殊途同归：本地普通用户也能发起利用，并直接获得 root 权限。

## 01 eventpoll UAF 相邻变体（CVE-2026-43074, CVE-2026-46242）

- **披露时间**：5 月 12 日（CVE-2026-43074），6 月 11 日（CVE-2026-46242）
- **漏洞模块**：事件通知子系统（epoll/eventpoll）
- **漏洞原理**：两个漏洞均是因`fs/eventpoll.c`的 epoll 对象释放时机有问题而形成。CVE-2026-43074（epollution）是`ep_free()`过早释放了`struct eventpoll`，攻击者借助 NPerm 塞入一份伪造的 epoll 遍历数据，由此构造提权路径。CVE-2026-46242（Bad Epoll）则是一处释放竞争（file-release race）：`ep_remove()`/`ep_remove_file()`清空 file 对象上的指针后，仍在临界区里继续使用这个 file；并发的`__fput()`一旦赶在此时递减引用计数，file 就连同`struct eventpoll`被提前释放，UAF 随之出现。

### 关键特征：

- eventpoll UAF 的相邻变体，触发路径不同但影响类似
- 两个漏洞均具备本地提权能力
- 漏洞细节和 PoC 均已公开，Debian、Ubuntu 已确认影响与修复状态
- epollution 的修复会“顺手堵掉”Bad Epoll 公开 PoC 的利用原语，但没有修掉其底层竞态。
- 两者并非组合利用，需分别确认补丁状态

### 缓解措施：

暂无通用的有效缓解措施，建议及时更新内核。

## 02 CIFSwitch（CVE-2026-46243）

- **披露时间**：5 月 28 日
- **漏洞模块**：SMB/CIFS 客户端（cifs.spnego/request-key/cifs.upcall）
- **漏洞原理**：CIFS 的 `cifs.spnego`key description 中包含 `pid`、`uid`、`creduid`、`upcall_target`等权限相关字段，原本应由内核 CIFS 路径生成。但漏洞允许用户态伪造同类型 description，并通过 `request_key()`触发以 root 权限运行的 `cifs.upcall`。在 `upcall_target=app`场景下，`cifs.upcall`会信任攻击者提供的 `pid`并切入对应命名空间，随后在权限下降前执行 NSS 查询，从而加载攻击者控制的 `libnss_*.so.2`，最终实现本地提权。

### 关键特征：

- 跨内核 CIFS 客户端与 cifs-utils 用户态 helper 的信任边界漏洞
- 可由本地非特权用户触发 root 代码执行
- 技术细节与 PoC 已公开
- 不依赖传统内核内存破坏
- 影响依赖 cifs-utils、CIFS 模块、非特权 user/mount namespace 及 LSM 策略
- Linux Mint、CentOS Stream 9、Rocky Linux 9、Kali、AlmaLinux、SLES 等环境默认可利用；Debian、Ubuntu 等在安装 cifs-utils 后存在风险

### 缓解措施：

禁用`cifs`模块（blacklist cifs）或卸载`cifs-utils`；将`cifs.spnego`规则改为`keyctl negate`；设置`kernel.unprivileged_userns_clone = 0`或`user.max_user_namespaces = 0`

## 03 nf\_tables 单字符提权（CVE-2026-23111，One-Character Bug）

- **披露时间**：6 月 8 日
- **漏洞模块**：Netfilter 子系统（nf\_tables）
- **漏洞原理**：`nft_map_catchall_activate()`中一处元素活跃状态检查（element activity check）的逻辑写反，导致事务回滚（abort）时本该重新激活的已失效 catchall 元素被跳过，仍然活跃的元素反被再次激活，引用计数随之错乱，最终形成 UAF。一个多余的`!`，成为“One-Character Bug”的由来。本地非特权用户可借助 user namespace 触发漏洞并提权至 root。

### 关键特征：

- 单字符级逻辑错误就足以引发内核 UAF，成因简单但利用链完整
- 依赖`CONFIG_USER_NS`、`CONFIG_NF_TABLES`，以及 user namespace + nftables 攻击面
- 具备容器逃逸能力，影响容器、多用户、CI/CD 及沙箱环境
- 漏洞细节和 PoC 均已公开，已在 Debian Bookworm/Trixie、Ubuntu 22.04/24.04 LTS 上验证

### 缓解措施：

设置`kernel.unprivileged_userns_clone = 0`或`user.max_user_namespaces = 0`

## 04 pedit COW（CVE-2026-46331）

- **披露时间**：6 月 17 日
- **漏洞模块**：流量控制子系统（Traffic Control/act\_pedit）
- **漏洞原理**：`act_pedit`在改写数据包头部时，会先计算需要写时复制（COW）的 skb（socket buffer）范围，但该计算未覆盖执行阶段引入的运行时偏移（runtime offset），导致部分写入区域仍指向共享内存页。在具备`CAP_NET_ADMIN`等网络管理权限的环境中，攻击者可通过 tc 数据包编辑触发对 page cache 的受控写入，进而篡改 SUID-root 文件的页缓存内容，实现本地提权。

### 关键特征：

- 页缓存污染型本地提权，攻击效果与 Dirty Frag 家族相似
- 已有公开 PoC（packet\_edit\_meme），可实现本地 root 提权
- 利用门槛较高：需具备`CAP_NET_ADMIN`，或通过 user/network namespace 获得等价的网络管理权限
- 主要影响允许非可信用户配置`tc/act_pedit`的容器、多租户和 CI 环境
- 该问题最初看似普通的数据损坏，实际可用于篡改 SUID-root 文件的页缓存

### 缓解措施：

禁用`act_pedit`模块（`blacklist act_pedit`）；防止不可信容器获得`CAP_NET_ADMIN`权限

## 05 DirtyClone（CVE-2026-43503）

- **披露时间**：6 月 25 日
- **发现方**：JFrog 安全研究团队（JFrog Security Research）
- **漏洞模块**：XFRM 网络栈（SKB fragment 处理路径）
- **漏洞原理**：DirtyClone 是 Dirty Frag 家族的又一个变种，落在原补丁没能堵死的一条残留路径上。克隆数据包时，`__pskb_copy_fclone()`等负责 skb 分片转移的辅助函数丢掉了共享分片标记（`SKBFL_SHARED_FRAG`），内核便把只读文件在页缓存中的内容误当成可原地修改的数据。攻击者据此篡改`/usr/bin/su`等 SUID-root 文件的页缓存，实现提权。

### 关键特征：

- 即使已应用 Dirty Frag 补丁，仍可能受该残留路径影响
- 漏洞细节和 PoC 均已公开
- 影响 Debian、Ubuntu、Fedora 等主流发行版，启用 IPsec/XFRM 相关功能的环境风险更高

### 缓解措施：

禁用`esp4`、`esp6`、`rxrpc`模块

## **06 GhostLock（CVE-2026-43499）**

- **披露时间**：6 月 25 日
- **漏洞模块**：内核锁与 futex 子系统（rtmutex/futex\_requeue）
- **漏洞原理**：清理函数 `remove_waiter()`本应以真正的等待任务 `waiter::task`为准去摘除节点，却错用了当前任务 `current`。在 futex PI requeue 的回滚路径上，这一错用会导致摘除 rbtree 节点时未持有 `waiter::task`的 `pi_lock`，同时等待任务的 `pi_blocked_on`状态也未被正确清理，从而留下悬垂指针；后续优先级继承（PI）调整再次访问该状态时，可形成栈上 UAF，并带来本地提权风险。

### **关键特征：**

- 漏洞细节、PoC 均已公开
- 普通容器与宿主共用内核，满足利用前提时，容器内的低权限进程可以攻击宿主内核
- 潜伏约 15 年，可追溯到 2011 年 rtmutex 重构
- Debian、SUSE、Red Hat 等主流发行版已确认受影响

### **缓解措施：**

暂无通用的有效缓解措施，建议及时更新内核。

---

## 总结与建议

本月 6 组漏洞的攻击面汇总如下：

| 漏洞 | CVE | 攻击面 | 需竞争？ | PoC 公开？ | 影响广度 |
| --- | --- | --- | --- | --- | --- |
| eventpoll UAF 相邻变体 | CVE-2026-43074/6242 | epoll/eventpoll | 是/eventpoll 生命周期竞争 | 是 | ★★★★☆ |
| CIFSwitch | CVE-2026-46243 | cifs.spnego/request-key/cifs.upcall | 否/信任边界错误 | 是 | ★★★☆☆ |
| nf_tables 单字符提权漏洞 | CVE-2026-23111 | nf_tables + user namespace | 是/事务回滚 UAF | 是 | ★★★★☆ |
| pedit COW | CVE-2026-46331 | tc/act_pedit | 否/SKB 克隆写时复制缺陷 | 是 | ★★★★☆ |
| DirtyClone | CVE-2026-43503 | XFRM/SKB fragments | 否/克隆对象污染 | 是 | ★★★★★ |
| GhostLock | CVE-2026-43499 | rtmutex / futex_requeue | 是/依赖 requeue-PI 回滚时序 | 是 | ★★★★★ |

### 通用修复建议：

1. **及时升级内核**：已发布安全更新的发行版应尽快更新并重启；尚未发布更新的环境，应持续跟踪发行版公告并优先采取临时缓解措施
2. **容器环境加固**：收紧容器运行时安全策略，禁止非可信容器创建命名空间、获取`CAP_NET_ADMIN`、访问高危网络管理接口等危险操作
3. **审计系统日志**：排查是否存在未授权提权活动，重点关注异常 SUID 程序调用、nftables/tc 配置变更、容器逃逸迹象，以及低权限用户异常执行 root 命令的行为

这个月更值得留意的是补丁的“保质期”：Dirty Frag 打好了补丁，转眼 DirtyClone 换了路径又能成功利用；

深入来看，几个漏洞的根都埋在“陈年老码”里：epollution 和 Bad Epoll 能追溯到同一处 2023 年的旧提交，GhostLock 潜伏了 15 年，CIFSwitch 内核侧漏洞在 2007 年左右即存在。这类问题大多难以靠单个 CVE 解决，真正的防护还是要养成良好的习惯：关注安全资讯，及时更新内核，非必要权限不给，高危接口少暴露。

Assisted-by: ChatGPT 5.5, Claude Opus 4.8
