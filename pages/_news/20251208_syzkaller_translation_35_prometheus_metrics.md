---
title: "syzkaller文档翻译系列（三十五）：Prometheus metrics"
layout: splash
excerpt: "2025-12-08"
date: 2025-12-08
source_url: "https://mp.weixin.qq.com/s/StD3RsAsJIJZdU42d7H3kQ"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

## Prometheus metrics

syz-manager 指标暴露在 http 端点的 URI `/metrics` 路径。 目前从管理器导出的 Prometheus 指标包括 `syz_exec_total`、`syz_corpus_cover` 和 `syz_crash_total`。

可通过以下 Prometheus 客户端配置采集这些指标：

```
scrape_configs:
- job_name: syzkaller
  scrape_interval: 10s
  static_configs:
  - targets:
    - localhost:56741
```

指标值在 syz-manager 重启时会归零，且仅反映当前 syz-manager 进程的运行状态。

译自：[https://github.com/google/syzkaller/blob/master/docs/prometheus.md](https://github.com/google/syzkaller/blob/master/docs/prometheus.md)

选题：jxlpzqc 译者：CAICAIIs 校对：yinchunyuan

本文由 **HCTT 翻译团队** 原创翻译，**华中科技大学开放原子开源俱乐部** 荣誉推出。
