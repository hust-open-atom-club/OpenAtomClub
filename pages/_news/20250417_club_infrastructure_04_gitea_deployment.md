---
title: "俱乐部基础设施系列（四）：Gitea部署介绍"
layout: splash
excerpt: "2025-04-17"
date: 2025-04-17
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247486514&idx=1&sn=dba58651366a9e51c65776af589fe099&chksm=c0ea182f4386dd2fe7395300c5af87e824bb1eb82efda00d583255e357c859c9813a20aae394&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

经过前面几期文章介绍，相信大家对我们华科开放原子开源俱乐部的gitea代码托管平台的使用已经有了初步了解。本期为大家带来的是关于 Gitea 部署情况的简单介绍。

![俱乐部 Gitea 平台首页截图](/assets/images/20250417_club_infrastructure_04_gitea_deployment/img-01.webp)

整体框架：

![Gitea 部署架构图：Nginx 网关、Gitea Server、Postgres 存储与 HUST SSO](/assets/images/20250417_club_infrastructure_04_gitea_deployment/img-02.webp)

使用docker进行部署管理：

```
services:
  server:
    image: gitea/gitea:latest
    container_name: gitea
    environment:
      - USER_UID=1000
      - USER_GID=1000
      - GITEA__database__DB_TYPE=postgres
      - GITEA__database__HOST=db:xxxx
      - GITEA__database__NAME={POSTGRES_DB}
      - GITEA__database__USER={POSTGRES_USER}
      - GITEA__database__PASSWD={POSTGRES_PASSWORD}
    restart: always
    volumes:
      - ./gitea:/data
      - /etc/timezone:/etc/timezone:ro
      - /etc/localtime:/etc/localtime:ro
    ports:
      - "22:22"
    depends_on:
      - db

  db:
    image: postgres:14
    restart: always
    environment:
      - POSTGRES_USER={POSTGRES_USER}
      - POSTGRES_PASSWORD={POSTGRES_PASSWORD}
      - POSTGRES_DB={POSTGRES_DB}
    volumes:
      - ./postgres:/var/lib/postgresql/data

  nginx:
    image: nginx:latest
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./gitea/nginx/conf:/etc/nginx/conf.d
      - ./gitea/nginx/ssl:/etc/nginx/ssl
    restart: unless-stopped
```

我们使用了nginx作为入口，统一处理HTTP/HTTPS请求并将流量反向代理到内部Gitea服务，方便管理Https证书的同时，也为未来部署多个服务打下基础。nginx配置文件如下：

```
server {
    listen 80;
    server_name git.cse.hust.edu.cn;

    return 301 https://$host$request_uri;
}

server {
    listen 443 ssl;
    server_name git.cse.hust.edu.cn;

    ssl_certificate /etc/nginx/ssl/git.cse.hust.edu.cn.crt;
    ssl_certificate_key /etc/nginx/ssl/git.cse.hust.edu.cn.key;

    location / {
        proxy_pass http://gitea:xxxx;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        client_max_body_size 0;
    }

    location /hust-login/ {
        proxy_pass http://cas-to-oidc:xxxx;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

这里我们设置了 **client\_max\_body\_size 0;** ，以避免在使用http协议上传/推送代码时，由于文件体积过大导致的nginx返回413 Request Entity Too Large的问题。 另外，为了方便俱乐部同学使用，我们还接入了华科SSO，可以在gitea后台进行配置。Gitea 还支持LDAP等多种认证方式，可以参考：[https://docs.gitea.com/zh-cn/usage/authentication](https://docs.gitea.com/zh-cn/usage/authentication)

![Gitea 认证源管理页面中 HUST OAuth2 认证源截图](/assets/images/20250417_club_infrastructure_04_gitea_deployment/img-03.webp)

最后我们还对主页、网站描述、图标等进行了自定义，使其更符合俱乐部内实际的使用场景，修改方式可以参考文档：[https://docs.gitea.com/zh-cn/next/administration/customizing-gitea](https://docs.gitea.com/zh-cn/next/administration/customizing-gitea)
