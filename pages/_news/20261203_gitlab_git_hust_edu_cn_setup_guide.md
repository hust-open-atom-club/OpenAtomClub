---
title: "从零搭建的 GitLab ｜ git.hust.edu.cn 配置指南"
layout: splash
excerpt: "2026-12-03"
date: 2026-12-03
source_url: "https://mp.weixin.qq.com/s/I2iBKvVBWhLj8dwLLmYJ2g"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---
如果要给全校师生做代码托管，我们该如何去实现呢？最省事的办法是买云服务、开个 GitHub 组织。直接利用现有的成熟平台，省事又安心。

但是真正落到校园场景里，事情远没有看起来那么简单：校内访问要快，数据最好不出校园；身份和账号最好统一，额外的账号会增加管理成本；仓库、构建产物、镜像加起来，存储空间要管够；还得有能用的 CI，最好构建也在校内跑......

这么看来自己搭建一个 GitLab 反而更加便利。然后，想法照进现实， [git.hust.edu.cn](https://git.hust.edu.cn) 就诞生了。

在接下来的篇幅中，我们将重点介绍**平台组件如何拼接、关键选型怎么抉择以及我们踩过哪些“坑”**。完整配置在 [gitlab-values](https://github.com/hust-open-atom-club/gitlab-values) 仓库中，大家可以直接拿去借鉴。

## **一、基座与存储：轻量底座，本地盘直连**

平台底座使用的是 **k3s**。它是 k8s 的轻量发行版，一条脚本就能装完，单机跑起来也不心疼资源——对一台校内服务器来说，这个体量刚刚好。

k8s 里分配持久卷，我们选择 **LVM + TopoLVM**：直接在 LVM 卷组上切盘给容器，不用再叠一层分布式存储。好处很直接——卷就是本地盘，读写性能直接提升一个档次，也不用再纠结\"对象存储该放哪\"的问题。

![终端执行 vgs 与 pvs 的输出，显示 k3s_topolvm 卷组及其可用空间](/assets/images/20261203_gitlab_git_hust_edu_cn_setup_guide/img-01.webp)

![kubectl 输出各命名空间的 PVC 列表，多数使用 topolvm-provisioner 存储类](/assets/images/20261203_gitlab_git_hust_edu_cn_setup_guide/img-02.webp)

## **二、外围依赖：一场许可证驱动的选型**

从 GitLab 19 起，官方 Helm Chart 不再自带 PostgreSQL、Redis、MinIO，得自己配置。而这三个的选型，几乎每一个都是被许可证推着走的。

**PostgreSQL** 用 CloudNativePG 起，主从、备份、故障切换都交给 Operator。但直接连会遇到一个很尴尬的 500：GitLab 的多进程模型很容易把数据库连接数打满，所以前面加了一层 **PgBouncer**，把应用侧的大量连接收敛成少量数据库连接。

**Redis** 换成 **Valkey**——Linux 基金会托管的、100% 兼容 Redis 协议的开源分支。这两年 Redis 的许可证改动频繁，与其担心合规，不如直接用干净的那个，客户端代码一行不改。

**MinIO** 换成 **SeaweedFS**。社区版停止维护之后，继续用它的风险不小；SeaweedFS 的 S3 网关刚好能顶替，GitLab 本体、备份、镜像仓库都指向它。

💡 三个替换有个共同点：**协议兼容，替换成本很低**。能用标准组件，就不要执着某个具体实现。

## **三、证书：让 cert-manager 去飞书群里找人**

校园网的机器**不能被外网访问**，域名验证只能用 DNS-01 挑战；我们又没有能自动改 DNS 记录的工具，每次改都得找老师手动操作。

于是我们写了一个 [cert-manager webhook](https://github.com/hust-open-atom-club/cert-manager-webhook-lark)：需要验证时，它把挑战信息发到飞书群；我们看到后转给老师加记录；验证通过，证书自动签发。

![飞书群内 cert-manager 机器人推送的 DNS-01 挑战消息，要求手动添加 TXT 记录](/assets/images/20261203_gitlab_git_hust_edu_cn_setup_guide/img-03.webp)

用\"人\"补上\"自动化\"缺的那一环，谈不上优雅，但它是现有约束下最省事的可靠解。

![kubectl 查看 gitlab-cert 证书，状态为 READY True](/assets/images/20261203_gitlab_git_hust_edu_cn_setup_guide/img-04.webp)

## **四、鉴权：给 HustPass 打三个补丁**

平台搭建之初，我们希望校内同学用 **HustPass** 登录、俱乐部同学用**飞书 OIDC** 登录。飞书那边很顺利，建个应用配好 OIDC 就行；HustPass 那边一路坎坷——它的 OAuth 2.0 实现有几处和标准不一致：

- 返回的用户信息里**只有学号、没有邮箱**，而 GitLab 必须要邮箱，只能在中间层按学号推一个补上；
- 取 token 的接口**不接受标准位置的 client 凭据**，中间层得改写一次请求；
- 第一次回调时 **不带 `code` 参数**（原因至今不明），首次登录必定失败，只能接管回调、发现缺 `code` 就自动重来一次。

为这三个问题去改 GitLab 源码，或者等对方修改，成本都太高，而且不太现实。我们的做法是写一个**轻量 Python 中间层**，把差异收拢在一处，再用 Traefik 的路由规则接管回调路径。

![华科开源代码托管平台登录页，提供统一身份认证与 HOAC Feishu 登录入口](/assets/images/20261203_gitlab_git_hust_edu_cn_setup_guide/img-05.webp)

## **五、部署与维护：落地之后**

### **启动**

地基铺完，GitLab 本体的反而很轻松：准备好 OIDC 和 SMTP 的 secret，写一份 values 文件，一条 Helm 命令完事。

唯一要提醒的是**首次启动的超时时间要给够**。数据库迁移加上镜像拉取，时间比想象中长，超时设短了会被判失败，白等一轮。

Runner 也在这份 values 里一起配好，注册到对应组织下。这样每次 `push` 触发的构建，都在校内节点上跑。

![GitLab 流水线 #20 已通过，包含 build-android 任务](/assets/images/20261203_gitlab_git_hust_edu_cn_setup_guide/img-06.webp)

### **监控**

各组件 metrics 都已写进仓库的 values，装一套 **kube-prometheus-stack**（Prometheus + Grafana + 告警）就能把数据收上来。

Grafana 上能看到资源占用、请求量、数据库连接数。其中 **PgBouncer 的连接数**尤其值得盯——它对应的正是前面那个 500 的隐患。

![Grafana 展示 GitLab Webservice 的 Sidekiq 与 Workhorse 运行指标](/assets/images/20261203_gitlab_git_hust_edu_cn_setup_guide/img-07.webp)

### **合规**

学校要求：**访问日志保留 180 天，并且能采集到请求的源 IP**。

这两条都不难，难在**要提前规划**。为此我们在 k3s 自带的 Traefik 上动了几刀：

\- 负载均衡调成**保留源 IP** 的模式，否则转发时源地址会被改写成节点内网地址，日志里只剩一个 IP，事后补不回来；

- 只信任内网网段的转发头，防止伪造；
- 为 SSH 单独开一个入口，因为 SSH 不像 HTTP 那样能靠域名分流；
- 访问日志只留必要字段，请求头整体丢掉，避免凭证、Cookie 落进日志。

日志最后用 **Loki + Alloy** 收集，180 天留存通过 Loki 的保留策略实现。

![Grafana 访问日志与 HTTP 请求面板，显示请求总数、状态码速率、P95 耗时和访问日志明细](/assets/images/20261203_gitlab_git_hust_edu_cn_setup_guide/img-08.webp)

## 后谈

下面三条建议虽然没有具体的操作步骤，但是会对你的实际部署过程大有裨益，毕竟代码可不会按照我们的预想出错。

**第一，能用标准组件就别迷信具体实现。** Valkey、SeaweedFS、CloudNativePG 都是各自领域里\"协议兼容、许可干净\"的选择，将来要换，成本也很低。

**第二，中间层是补齐第三方系统缺陷的合理位置。** 与其改动上游代码、或者干等对方补丁，不如写一个几十行的服务，把脏活收拢一处。

**第三，合规要前置。** 保留源 IP、留存日志这类事，设计错了就得推倒重来。务必提前做好规划安排，不要给自己挖坑。

平台已经开放登录，欢迎校内师生把课程项目、社团仓库、科研代码托管在我们的平台上。

也欢迎对云原生、GitLab 运维感兴趣的同学加入我们，一起维护这套设施——它现在跑在校园里，以后也可以跑在更多地方。

> ★
> 
> 📌 平台地址：[https://git.hust.edu.cn](https://git.hust.edu.cn)
> 
> 📌 部署配置：[https://github.com/hust-open-atom-club/gitlab-values](https://github.com/hust-open-atom-club/gitlab-values)
> 
> 📌 联系方式：opensource@openatom.club

![俱乐部在微信、哔哩哔哩和小红书平台的二维码](/assets/images/20261203_gitlab_git_hust_edu_cn_setup_guide/img-09.webp)
