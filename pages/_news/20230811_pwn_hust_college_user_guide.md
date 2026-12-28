---
title: "pwn.hust.college 食用指南"
layout: splash
excerpt: "2023-08-11"
date: 2023-08-11
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247483736&idx=1&sn=e783f8af71615863d3bfb9c3a226709f&chksm=c0698ed9de221d69e2c0da007d27d95344f84174a58adbc4fc94cda60cfd99dedada207eacf4&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

pwn.hust.college食用指南🍉

注册

![首页右上角红框标出的注册按钮](/assets/images/20230811_pwn_hust_college_user_guide/img-01.webp)

点击平台点击左上角“注册”按钮，跳转到注册界面，填写个人的用户名、邮箱及密码完成注册。（注意保证密码强度）

![注册页面的用户名、邮箱和密码输入框](/assets/images/20230811_pwn_hust_college_user_guide/img-02.webp)

登录

![首页右上角红框标出的登录按钮](/assets/images/20230811_pwn_hust_college_user_guide/img-03.webp)

点击平台点击右上角“登录”按键，跳转到登录界面。输入用户名和密码，即可登录。

![登录页面的用户名或邮箱与密码输入框](/assets/images/20230811_pwn_hust_college_user_guide/img-04.webp)

食用方式

登录成功后，点击“道场”按钮，进入题目关卡。

![道场页面的课程列表](/assets/images/20230811_pwn_hust_college_user_guide/img-05.webp)

我们选择对应的Courses - “CSE SCS2081 - Fall 2023 - 软件安全” 进行对应的练习。

![课程页中红框标出的 Simple Demo 模块](/assets/images/20230811_pwn_hust_college_user_guide/img-06.webp)

作为食用指南，本次使用 Simple Demo 作为参考样例，帮助大家快速食用。

![Simple Demo 模块中红框标出的 Level 1.0 关卡与 Start 按钮](/assets/images/20230811_pwn_hust_college_user_guide/img-07.webp)

进入 Simple Demo，选择挑战关卡“Level 1.0”，然后点击 Start 按钮，开启挑战。我们有三种方式进行解题相应的挑战关卡。

方式一：工作空间

题目开启后，点击页面上边栏工作空间。

![页面顶部红框标出的工作空间入口](/assets/images/20230811_pwn_hust_college_user_guide/img-08.webp)

进入工作空间后，如下图所示。

![浏览器中的 VS Code 工作空间欢迎页](/assets/images/20230811_pwn_hust_college_user_guide/img-09.webp)

按 F1，打开在搜索栏中打开 Terminal

![命令面板中红框标出的新建终端选项](/assets/images/20230811_pwn_hust_college_user_guide/img-10.webp)

打开命令行，挑战关卡的 flag 存放在根目录/flag，challenge 也存放在根目录/challenge。首先，我们尝试读取 /flag 发现并没有权限读取。通过查看 /flag 权限，我们可以得知，/flag 必须是由 root 用户才可以进行读取。然后，我们查看 challenge 中的题目，发现题目 simple-demo-level1.0 拥有 setuid 权限，也就可以查看 root 用户才能查看的/flag文件。

![终端查看 /flag 权限并列出 challenge 目录](/assets/images/20230811_pwn_hust_college_user_guide/img-11.webp)

我们的目的即是通过攻击 challenge 目录下的题目，进而读取到根目录下的 flag。对于 Simple Demo 中的题目，我们通过简单的执行即可获得 flag。

![终端运行 simple-demo-level1.0 后输出 flag](/assets/images/20230811_pwn_hust_college_user_guide/img-12.webp)

我们将 flag 提交到平台，题目即可完成。

![输入 flag 提交并点击红框标出的 Submit 按钮](/assets/images/20230811_pwn_hust_college_user_guide/img-13.webp)

方式二：桌面

当题目开启后，点击界面上方的“桌面”按钮，等待桌面加载。

![顶部红框标出的桌面按钮与连接中提示](/assets/images/20230811_pwn_hust_college_user_guide/img-14.webp)

加载完成后，进入了虚拟桌面，我们点击 Home 进入家目录。

![虚拟桌面及 File System、Home 等图标](/assets/images/20230811_pwn_hust_college_user_guide/img-15.webp)

通过执行 challenge，我们可成功获得 flag。

![虚拟桌面中 /challenge 文件管理器与输出 flag 的终端](/assets/images/20230811_pwn_hust_college_user_guide/img-16.webp)

方式三：SSH远程登录

我们登录成功后，点击右上角“设置”按钮，进入设置界面。

![设置页面中的简介与入门说明](/assets/images/20230811_pwn_hust_college_user_guide/img-17.webp)

在设置界面，点击 “SSH 公钥”，设置虚拟机中的公钥，用于远程 SSH 登录。

![用户设置页中红框标出的 SSH 公钥选项卡](/assets/images/20230811_pwn_hust_college_user_guide/img-18.webp)

将公钥文件内容填写入文本框中，然后点击更新。

![已填入公钥的输入框与红框标出的 Update 按钮](/assets/images/20230811_pwn_hust_college_user_guide/img-19.webp)

如果没有生成过公私钥，我们可以通过命令生成公私钥对儿。

| Bash ssh-keygen -f key -N '' |
| --- |

![终端执行 ssh-keygen 生成密钥对并显示指纹](/assets/images/20230811_pwn_hust_college_user_guide/img-20.webp)

通过本地对应的私钥，即可进行连接。

| Bash ssh -i ~/.ssh/key -p 22222 hacker@pwn.hust.college |
| --- |

![终端通过 SSH 连接 pwn.hust.college](/assets/images/20230811_pwn_hust_college_user_guide/img-21.webp)

连接成功后，我们可通过 challenge 目录下的题目，顺利获取 flag。

![SSH 连接后运行题目获取 flag](/assets/images/20230811_pwn_hust_college_user_guide/img-22.webp)
