---
title: "MirrorZ添加镜像站简易教程"
layout: splash
excerpt: "2026-01-30"
date: 2026-01-30
source_url: "https://mp.weixin.qq.com/s/sdsO8TKgUtpv4-xwezRl4Q"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

## 前言

最近在把华科镜像站添加到MirrorZ的时候发现几乎没有教程和指引，特此编写一篇MirrorZ添加镜像站的简易教程。更多内容请参阅MirrorZ 社区指引<sup>[1]</sup>。

## 具体步骤

1. Fork 以下几个仓库：

mirrorz-org/mirrorz-config<sup>[2]</sup>

mirrorz-org/mirrorz-parser<sup>[3]</sup>

mirrorz-org/mirrorz-json-site<sup>[4]</sup>

2. 在`mirrorz-json-site`仓库中添加镜像站的配置。 创建一个文件，名为`镜像站名称.json`，例如`hust.json`。 添加你的镜像站的配置，格式如下：

```
{    "url": "镜像站地址",    "logo": "镜像站logo地址",    "abbr": "镜像站简称",    "name": "镜像站名称",    "homepage": "镜像站首页",    "issue": "镜像站问题反馈地址",    "request": "添加镜像请求地址",    "email": "反馈邮箱",    "group": "镜像站QQ群",    "disk": "磁盘大小"}
```

3. 在`mirrorz-parser`仓库中添加镜像站的解析脚本，如果你的镜像站是使用tunasync的，可以根据以下示范添加。

```
const tunasync = require("./tunasync");module.exports = asyncfunction (siteUrl) {const site = await (await fetch(siteUrl)).json();const mirrors = await tunasync("tunasync的地址/job");return {    site,    info: [],    mirrors,  }};
```

4. 在`mirrorz-config`仓库中添加镜像站的信息。在 mirrorz-config/config/mirrorz.org.json：upstream\_parser<sup>[5]</sup> 中添加解析器， 并启用 CORS<sup>[6]</sup> 为 mirrorz.org 镜像站点提供数据。 在 mirrorz-config/config/mirrorz.org.json：monitor\_mirrors<sup>[7]</sup>添加镜像站的地址。

参考资料

\[1\]

MirrorZ 社区指引: *[https://github.com/mirrorz-org/org/wiki](https://github.com/mirrorz-org/org/wiki)*

\[2\]

mirrorz-org/mirrorz-config: *[https://github.com/mirrorz-org/mirrorz-config](https://github.com/mirrorz-org/mirrorz-config)*

\[3\]

mirrorz-org/mirrorz-parser: *[https://github.com/mirrorz-org/mirrorz-parser](https://github.com/mirrorz-org/mirrorz-parser)*

\[4\]

mirrorz-org/mirrorz-json-site: *[https://github.com/mirrorz-org/mirrorz-json-site](https://github.com/mirrorz-org/mirrorz-json-site)*

\[5\]

mirrorz-config/config/mirrorz.org.json：upstream\_parser: *[https://github.com/mirrorz-org/mirrorz-config](https://github.com/mirrorz-org/mirrorz-config)*

\[6\]

启用 CORS: *[https://github.com/tuna/mirrorz/pull/60](https://github.com/tuna/mirrorz/pull/60)#issuecomment\-884801035*

\[7\]

mirrorz-config/config/mirrorz.org.json：monitor\_mirrors: *[https://github.com/mirrorz-org/mirrorz-config](https://github.com/mirrorz-org/mirrorz-config)*
