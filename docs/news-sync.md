# 公众号文章手工同步规范

本文说明如何手工把一篇俱乐部公众号文章（或其他正式来源的新闻）整理成官网 News 页面。手工整理和提交只需要浏览器、文本编辑器和 Git，不需要公众号后台权限，也不需要安装 `weoa-cli`；新闻模板见 [`pages/_news/_template.md`](../pages/_news/_template.md)，本地预览与构建环境配置见 [`docs/development.md`](development.md)。

## 1. 准备原文

### 维护者：导出已发表文章清单

`weoa-cli` 是俱乐部维护的公众号工具（[wechat-office-account-cli](https://github.com/hust-open-atom-club/wechat-office-account-cli)）。有公众号后台权限的维护者先确认登录状态并刷新本地缓存：

```shell
weoa-cli whoami
weoa-cli publish sync
weoa-cli publish export json > articles.json
```

- `whoami` 用来确认当前登录的是俱乐部公众号账号（开源内核安全修炼）。
- `publish sync` 把已发表文章索引同步到本地缓存；`publish export json` 从本地缓存导出全部未删除文章，导出前需要先同步。
- 需要缩小范围时可以使用 `publish export` 的 `--search <关键词>` 或 `-n <条数>` 参数。
- 在 Windows PowerShell 5 中，`>` 可能写出 UTF-16 编码的文件；可以改用 `weoa-cli publish export json | Out-File -Encoding utf8 articles.json`，或在 Git Bash 中执行。

如果维护者还没有登录态或登录已过期，先按 `weoa-cli` 的 README 执行 `weoa-cli auth login` 扫码登录；普通贡献者不需要这一步。

导出结果是一个 JSON 数组，每条记录包含以下字段（`cover`、`digest` 在缺失时可能省略，`publish_time` 为 `YYYY-MM-DD` 日期字符串，缺失时为 `"-"`）：

```json
{
  "title": "文章标题",
  "url": "https://mp.weixin.qq.com/s/xxxxxxxx",
  "publish_time": "2026-01-01",
  "cover": "封面图片地址",
  "digest": "文章摘要",
  "read_num": 0,
  "like_num": 0
}
```

完整导出文件、`~/.config/weoa-cli/session.json` 和 `cache.db` 只保存在维护者本地，不要提交进仓库，也不要把完整清单贴到 Issue 或 PR 里。

### 维护者：交付单条记录

完整清单不等于都要同步到官网。确定要同步某一篇后，只把这一条记录交给贡献者即可。例如用 `jq` 从导出文件中取出单条并去掉阅读数据：

```shell
jq '.[] | select(.url == "https://mp.weixin.qq.com/s/xxxxxxxx") | {title, url, publish_time, digest}' articles.json
```

没有 `jq` 时，用任意 JSON 查看器或文本编辑器复制对应的一条即可。交给贡献者的记录至少包含 `title`、`url` 和 `publish_time`，`digest` 可选，格式可以参考：

```json
{
  "title": "文章标题",
  "url": "https://mp.weixin.qq.com/s/xxxxxxxx",
  "publish_time": "2026-01-01",
  "digest": "文章摘要"
}
```

上例中的值都是占位内容。贡献者拿到这条记录后，用浏览器打开 `url` 阅读原文即可开始整理，**不需要**安装 `weoa-cli`，也**不需要**公众号登录态。原文不是公众号文章时，直接使用发布方的正式链接，不需要走 `weoa-cli`。

## 2. 查重

开始前先确认这篇文章还没有被同步过。在 `pages/_news/` 中搜索原文 URL 或短链接里 `/s/` 后面的标识：

```shell
grep -R "文章链接标识" pages/_news
```

（直接全文搜索 `pages/_news` 可同时覆盖带有 `source_url` 的文章以及早期把原文链接写在正文里的文章。）

也可以在编辑器的全局搜索里搜链接。查重时以**原文 URL**为准，不要只比较标题：

- 同一篇文章的链接可能带有 `scene`、`from`、`chksm` 等跟踪参数或 `#wechat_redirect` 片段；比较时忽略这些变化，保留 `__biz`、`mid`、`idx`、`sn` 等能定位文章的字段。短链接以 `/s/` 后面的 token 为准。
- URL 指向同一篇文章但标题不同：仍然是重复，应该更新已有页面，不要新建文件。
- 标题相同但 URL 不同：不能直接判定为重复，可能是转载或系列文章；先按新文章准备，并在 PR 里说明由维护者确认。

如果已经存在对应页面，先告诉维护者，不要重复创建。

## 3. 新建文件与命名

新文章统一使用下面的命名规则，三个位置共用同一个 `<YYYYMMDD>_<short_slug>`：

| 内容 | 规则 | 示例 |
| --- | --- | --- |
| 新闻文件 | `pages/_news/<YYYYMMDD>_<short_slug>.md` | `pages/_news/20260101_demo_activity.md` |
| 图片目录 | `assets/images/<YYYYMMDD>_<short_slug>/` | `assets/images/20260101_demo_activity/` |
| 正文图片 | `img-NN.webp`，按正文出现顺序从 `01` 开始编号 | `img-01.webp`、`img-02.webp` |

- `<YYYYMMDD>` 取原文的发布日期（北京时间），不是写 PR 的日期；它和 front matter 里的 `date` 保持一致。
- `<short_slug>` 用简短的英文或拼音小写词，用下划线连接，只使用字母、数字和下划线，不要有空格或中文。
- 仓库里早期新闻和图片目录的命名不完全统一，这是历史遗留。同步新文章时按上面的规则做，不要顺手重命名旧文件。
- 本规范只用于新增或更新单篇新闻，不批量修改已有文章；已有文章的日期格式清理由 [#71](https://github.com/hust-open-atom-club/OpenAtomClub/issues/71) 单独跟踪。

在仓库根目录复制模板（也可以在文件管理器里复制）：

```shell
cp pages/_news/_template.md pages/_news/20260101_demo_activity.md
```

模板 `_template.md` 以下划线开头，Jekyll 会忽略它，不会把它发布成新闻；不要直接在模板里写正式内容。

## 4. 填写 front matter

| 字段 | 怎么填 |
| --- | --- |
| `title` | 原文标题，完整保留。用英文双引号包住；正文里不要再重复写一遍标题。 |
| `layout` | 固定填写 `splash`。 |
| `excerpt` | 简短副标题。本站新闻按现有约定填写发布日期字符串，例如 `"2026-01-01"`，与 `date` 一致。 |
| `date` | 原文发布日期，写成 `YYYY-MM-DD`，不加引号，例如 `date: 2026-01-01`。它必须真实，并直接影响 `/news/` 列表页排序和 RSS 的发布时间与排序。 |
| `source_url` | 原文链接，用英文双引号包住。公众号文章填原文 URL，其他来源填发布方的正式链接；不要编造或使用无法追溯来源的地址。 |
| `header.overlay_image` | 固定填写 `/assets/images/index.jpg`（站点默认头图）。 |
| `header.overlay_filter` | 固定填写 `0.25`。 |

YAML 里如果 `title` 本身含有英文双引号，需要写成 `\"`；标题里有中文引号、全角标点则不用特殊处理。填完检查冒号后的空格和缩进，`overlay_image`、`overlay_filter` 要缩进在 `header:` 下面。

## 5. 整理正文

把原文正文照录为 Markdown，保留原文的事实、措辞和顺序，不要改写、翻译、总结或润色：

- **标题层级**：正文从 `##` 开始使用二级标题，更低一级用 `###`，保持原文的层级关系。
- **段落与格式**：段落之间空一行；有序/无序列表、引用（`>`）、粗体、斜体、行内代码、代码块、表格按 Markdown 写法保留。
- **链接**：写成 `[显示文字](完整 URL)`，保留原文的完整链接，不要删掉，也不要改成搜索链接。提交前逐条点开确认。
- **图片**：按后文“图片本地化”处理，保持原文图片的出现顺序，保留图片下方的说明文字。
- **署名**：原文中的“文字：xxx”“图片：xxx”“编辑：xxx”“供稿：xxx”等署名原样保留在对应位置，不要删改，也不要添加原文之外的私人信息。
- **公众号特有组件**：视频、音频、小程序卡片等无法直接搬进 Markdown 的内容，保留可访问的文字或链接，并在 PR 中说明处理方式，不要悄悄删掉，也不要编造内容。二维码图片按普通图片保存和引用。

从公众号复制出来的 HTML 可能带大量内联样式，整理时只需要转成语义正确的 Markdown，不需要复刻微信排版。

## 6. 图片本地化

1. 从原文中保存需要保留的原图（或者使用维护者提供的离线素材），不要只截低清缩略图；只能截图时请在 PR 中说明。
2. 建议统一转换为 WebP，按正文出现顺序命名为 `img-01.webp`、`img-02.webp`……放进与新闻文件同名的图片目录。
3. 正文里用站内绝对路径引用：

   ```markdown
   ![活动合影：讲者在投影幕前与听众交流](/assets/images/20260101_demo_activity/img-01.webp)
   ```

4. 每张内容图片都要有能说明画面内容的替代文本（`![这里写描述](...)`），不要留空，不要写成 `![image]`、`![图片](...)` 或直接重复文件名。
5. 图片必须保存在仓库里，不要引用微信 CDN（如 `mmbiz.qpic.cn`）或 GitHub 临时附件地址（如 `github.com/<用户>/<仓库>/assets/...`），这类外链会失效或无法长期访问。
6. 找不到原图或图片内容无法辨认时，先向维护者确认，不要用无关图片或占位图代替。

`weoa-cli` 导出记录自带的 `cover` 封面不一定出现在正文里；正文没有用到时不需要保存它，新闻头图统一使用默认的 `/assets/images/index.jpg`。

## 7. 最小示例

下面是一篇虚构的示例新闻，路径为 `pages/_news/20260101_demo_activity.md`。示例中的标题、日期、署名和链接都是虚构的（`example.com` 是保留域名），实际写作时全部替换为真实内容：

```markdown
---
title: "示例活动回顾：一次面向新手的开源分享"
layout: splash
excerpt: "2026-01-01"
date: 2026-01-01
source_url: "https://example.com/articles/demo-activity"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

1 月 1 日，示例社团举办了一场面向新手的开源分享活动。

## 活动内容

讲者介绍了如何阅读项目文档、提交第一个 Issue 和 PR。

![示例活动现场：讲者在投影幕前分享](/assets/images/20260101_demo_activity/img-01.webp)

活动合影

文字：示例社团　图片：示例社团
```

## 8. 提交前检查

- [ ] **front matter**：`title`、`layout`、`excerpt`、`date`、`source_url`、`header.overlay_image`、`header.overlay_filter` 齐全；`date` 是原文发布日期；没有残留 `YYYY`、`short_slug`、`example.com` 等占位内容。
- [ ] **内容**：原文的标题、段落、链接、图片顺序和署名都已保留；标题没有在正文开头重复出现。
- [ ] **图片**：预览时每张图都能加载；没有外链图片；每张图都有替代文本；文件夹与新闻文件同名。
- [ ] **链接**：正文中每条链接都能打开，且与原文一致。
- [ ] **构建**：按 [`docs/development.md`](development.md) 安装依赖后，在仓库根目录执行生产模式构建：

  ```shell
  # macOS / Linux / Git Bash
  JEKYLL_ENV=production bundle exec jekyll build
  ```

  ```powershell
  # Windows PowerShell
  $env:JEKYLL_ENV = "production"
  bundle exec jekyll build
  ```

  构建应无报错结束。也可以运行 `bundle exec jekyll serve`，打开 `http://localhost:4000/news/<YYYYMMDD>_<short_slug>/` 逐项检查页面。

- [ ] **资源引用**：确认文中引用的 `/assets/images/...` 路径全部存在。Linux/macOS/Git Bash 可以运行：

  ```shell
  grep -oE '/assets/images/[^")'"'"'[:space:]]+' pages/_news/20260101_demo_activity.md | sort -u |
    while read -r p; do [ -f ".$p" ] || echo "缺少图片：$p"; done
  ```

  没有输出就表示都能找到；上面的文件路径换成你要提交的文件。

- [ ] **不含敏感内容**：`git status` 和 diff 里只有新闻 Markdown 和本地图片；没有提交 `articles.json`、`session.json`、`cache.db`、Cookie、Token、登录二维码截图或任何其他凭据。

- [ ] **提 PR**：从自己的分支向 `master` 提交 Pull Request，创建后仓库的 [`ci-build.yml`](../.github/workflows/ci-build.yml) 会自动执行生产构建。PR 描述里写明原文链接、是否完成图片本地化，以及本地执行了哪些检查；本地没跑的检查要如实说明。

## 9. 凭据边界

- `weoa-cli` 的登录态（`~/.config/weoa-cli/session.json`）、本地缓存（`cache.db`）和导出的完整清单只属于维护者本地工作环境，**不要提交、粘贴或截图进仓库、Issue、PR 和聊天记录**。
- 贡献者从维护者处只需要拿到单条文章记录（标题、原文链接、发布时间等）以及可公开访问的原文，不需要也不应该索取公众号后台登录态或 Cookie。
- 一旦发现凭据被误提交，立刻通知维护者并在相关平台作废、轮换。
