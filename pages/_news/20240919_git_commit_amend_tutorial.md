---
title: "修改 Git 历史记录之 git commit --amend 学习"
layout: splash
excerpt: "2024-09-19"
date: 2024-09-19
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247484990&idx=1&sn=56bd99042a207ad00b8f0dd640259c62&chksm=c0c95872e652d6a33dfac9e7f17cfa6ac8bb37d7bf3da77744ed8d977cd931ea889ede7d7b76&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

我在 HCTT 项目审核 PR（Pull Request）的时候，经常发现一些同学在解决 comments 的时候都是通过追加一个新的 git commit 来完成，鲜少有同学直接修改 PR 中的 Git 历史提交来完成。这时候有同学就要问了，我们为什么要这样做呢？因为这样 Git 提交记录非常干净。本文就将介绍一下如何使用 git comment --amend 来修改已经提交的 PR 中的最后一个 Git 历史提交。注意，git commit --amend 只能修改最后一个 Git 历史提交，如果需要某个中间的 Git 历史提交，那需要 git rebase。我们留到下次来讲述。

这里我将用自己 fork 的 mudongliang/TranslateProject 仓库，编写一个简单的 PR 来讲述，正好也趁着这个机会给大家介绍我的 Github 使用习惯（虽然不是最好，但是也值得大家借鉴）。

1. 更新本地的 TranslateProject 到最新

```
git pull
```

2. 切换到一个新的分支 translate\_db\_md 开始做翻译或修改文件

```
git checkout -b translate_db_md
```

3. 根据 TranslateProject 的 Wiki 要求开始翻译，这样只是作为 demo，所以我仅作翻译请求的 PR。

```
---
status: translatig
title: "syz-db"
author: Syzkaller Community
collector: mudongliang
collected_date: 20240428
translating_date: 20240829
priority: 10
link: https://github.com/google/syzkaller/blob/master/docs/db.md
---
```

为了后续要做 PR 修改，我故意放了一个 typo - translatig，无法通过 CI 检查 4. 提交本地 commit，并推送到 Github 仓库

```
git add sources/syzkaller/db.md
git commit -m "request to translate syzkaller/db.md"
```

![终端 git log 显示分支上的两个提交记录](/assets/images/20240919_git_commit_amend_tutorial/img-01.webp)

5\. 将本地分支提送到 mudongliang/TranslateProject Github 仓库

```
git push --set-upstream origin translate_db_md
```

是不是觉得这个命令好长，很难记？不用担心，git push 命令会给我们提示，或使用配置自动化这个工作。

![终端提示当前分支没有上游分支并给出设置上游的命令](/assets/images/20240919_git_commit_amend_tutorial/img-02.webp)

6\. 下面我们按照 Wiki 中的步骤提交 PR，如下所示，

![GitHub 新建 PR 页面显示 1 个提交且描述为空](/assets/images/20240919_git_commit_amend_tutorial/img-03.webp)

[https://github.com/hust-open-atom-club/TranslateProject/pull/201](https://github.com/hust-open-atom-club/TranslateProject/pull/201)

7. 1分钟后，上游仓库中 TranslateProject CI 会通知我们说，有一个测试没通过。此处要感谢俱乐部常续本同学为 HCTT 项目编写 CI。

    ![CI 检查失败日志提示状态值 translatig 无效](/assets/images/20240919_git_commit_amend_tutorial/img-04.webp)

    ![GitHub 检查结果中 Check Article Validity 一项失败](/assets/images/20240919_git_commit_amend_tutorial/img-05.webp)
8. 接下来，在介绍如何修改 PR 中的 git 提交之前，我们简单说一下 git commit --amend 的两个功能

- 修改最后一次提交的 log message；
- 修改最后一次提交的文件修改；我们这次将使用第二个功能来修改status，具体如下所示

10. 修改 typo，并使用git add将该文件加入暂存区

```
git add sources/syzkaller/db.md
```

10. 使用 git commit --amend 来修改之前的 git 提交记录，此时，本地的 git status 如下所示

    ![终端 git status 显示本地与远端分支各有 1 个不同提交](/assets/images/20240919_git_commit_amend_tutorial/img-06.webp)
11. 最后，通过 git push -f 来更新 mudongliang/TranslateProject Github 仓库，此时 PR 会同步更新，如下所示，大家可以发现，PR 中此时还是只有 1 个 git commit。

    ![PR 页面显示 force-push 后旧提交被替换且提交数仍为 1](/assets/images/20240919_git_commit_amend_tutorial/img-07.webp)
12. 上游 CI 观测到 PR 更新会重新开始检测，但是仍然有错误。我们只需要重复之前的操作，修改文件内容即可

    ![CI 检查失败日志提示缺少 translator 元数据](/assets/images/20240919_git_commit_amend_tutorial/img-08.webp)
13. 最后我们添加了 translator 之后，CI 终于过了

    ![PR 页面显示再次 force-push 后分支提交已更新](/assets/images/20240919_git_commit_amend_tutorial/img-09.webp)

    ![PR 全部检查通过并显示 Merge pull request 按钮](/assets/images/20240919_git_commit_amend_tutorial/img-10.webp)

    结语：目前很多开源仓库（如 Syzkaller）都会要求 Git 仓库提交历史尽可能干净，所以大家需要掌握这个技能让自己在开源项目贡献中走得更远。
