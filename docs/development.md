# 本地预览与部署

本站基于 [Jekyll](https://jekyllrb.com/) 和 [Minimal Mistakes](https://mmistakes.github.io/minimal-mistakes/) 主题，Ruby 依赖通过 [Bundler](https://bundler.io/) 管理（见 `Gemfile`）。推送到 `master` 后由 GitHub Actions 自动构建并发布，日常只需要在本地预览。

## 本地预览

1. 安装 Ruby 和 Bundler。`github-pages` 要求 Ruby 版本 ≥ 2.6 且 < 4.0，CI 使用的是 3.3，本地用 3.3 或 3.4 均可（Windows 下的安装可以参考 [Ruby 安装 - 菜鸟教程](https://www.runoob.com/ruby/ruby-installation-windows.html)）。装好 Ruby 后运行 `gem install bundler`。
2. 在仓库根目录安装依赖：

   ```shell
   bundle config set --local path vendor/bundle
   bundle install
   ```

   第一条命令让 Bundler 把 gem 装进项目内的 `vendor/bundle`（已在 `.gitignore` 里），不需要管理员权限；这条配置保存在 `.bundle/config`，同样不会被提交。

3. 运行 `bundle exec jekyll serve`，此时即可在 <http://localhost:4000/> 预览网站。

主题通过 `remote_theme` 从 GitHub 拉取，构建时需要能访问 GitHub；网络不稳时会报 `Jekyll::RemoteTheme::DownloadError`，重试即可。

## 构建整个网站

```shell
bundle exec jekyll build
```

生成的静态文件在 `_site/`。在命令行末尾添加 `--profile` 可以查看编译性能分析（每个源文件耗时），添加 `--trace` 可以在出错时输出 stack trace。

## 正式部署

正式部署由 GitHub Actions 完成，不需要手动操作：

- [`jekyll.yml`](../.github/workflows/jekyll.yml)：`master` 有新的 push 时（也可以手动触发）构建网站并发布到 GitHub Pages。
- [`ci-build.yml`](../.github/workflows/ci-build.yml)：向 `master` 提交 Pull Request 时执行同样的构建，确认网站能正常编译，同时检查 DSH 插件索引是否最新；不会部署。

两个 workflow 都使用 Ruby 3.3，构建命令是 `bundle exec jekyll build --baseurl <base_path>`，并设置环境变量 `JEKYLL_ENV=production`。这个变量让 `jekyll.environment` 变成 `production`，主题据此启用统计分析（`_includes/analytics.html`）和评论（`_layouts/single.html`）；本地预览时不需要设置。

## 前端脚本与 GUI Agent

如需调整网页导航助手（GUI Agent）的启用状态、调试行为或重新打包 `assets/js/gui-agent.min.js`，见 [`docs/gui-agent.md`](gui-agent.md)。
