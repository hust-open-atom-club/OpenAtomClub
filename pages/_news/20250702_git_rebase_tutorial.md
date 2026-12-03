---
title: "修改 Git 历史记录之 git rebase 学习"
layout: splash
excerpt: "2025-07-02"
date: 2025-07-02
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247487005&idx=1&sn=9e5097fd1ba45ffc38f75721d94ccb4f&chksm=c0cf7b24fa03bf5066b546a8c27cee5234d5fc88779bebf646d0cd93f511339cd465538057d8&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

自从成为 Linux 内核 Reviewer 后，我发现经常有需求去提交内核补丁集，然而，补丁集可能存在问题需要修复，但并不是最后一个commit，即不符合 git commit --amend 的条件。我们以如下 commit 列表为例进行说明，如果commit 5e43fda6c7e3 的代码提交信息有问题需要修改，则需要使用交互式变基(interactive rebase<sup>[1]</sup>)来完成。

```
# 查看提交历史，找到要修改的提交之前的那个提交$ git log --onelinece5603d746e1 (HEAD -> update_process) docs/zh_CN: update the translation of process/5.Posting.rst5e43fda6c7e3 docs/zh_CN: update the translation of process/2.Process.rst6cc2550da7eb docs/zh_CN: update the translation of process/7.AdvancedTopics.rst1c3590dfdbf0 docs/zh_CN: update the translation of process/6.Followthrough.rsta9a9c7f57db1 docs/zh_CN: update the translation of process/1.Intro.rst
```

## 1\. 启动交互式变基

```
# 启动交互式变基，即 git rebase -i COMMIT_HASH^# 替换 COMMIT_HASH 为要修改的提交之前的提交哈希git rebase -i 5e43fda6c7e3^
```

![](/assets/images/20250702_git_rebase_tutorial/img-01.webp)

## 2\. 标记要修改的提交

在打开的编辑器中：

1. 找到要修改的提交行，即 pick ce5603d746e1；
2. 将行首的 pick 改为 reword（或简写 r），即，使用当前 commit，但是仅修改代码提交信息；
3. 保存文件并关闭编辑器； 示例：

```
reword ce5603d746e1 docs/zh_CN: update the translation of process/5.Posting.rstpick 5e43fda6c7e3 docs/zh_CN: update the translation of process/5.Posting.rstv
```

## 3\. 修改提交信息

Git 自动会打开新的编辑器修改代码提交信息：

1. 编辑提交信息
2. 保存文件并关闭编辑器 上述操作即可完成变基操作，再次试用 git log --oneline 查看代码提交信息即可发现代码提交信息已修改。

## 4.F&Q

- 如果遇到冲突：

```
# 解决冲突后git rebase --continue
```

- 若想放弃操作：

```
git rebase --abort
```

参考资料

\[1\]

interactive rebase: *[https://juejin.cn/post/7038093620628422669](https://juejin.cn/post/7038093620628422669)*
