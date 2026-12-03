---
title: "syzkaller 文档翻译系列（六）：syzkaller的相关程序语法"
layout: splash
excerpt: "2024-04-18"
date: 2024-04-18
source_url: "https://mp.weixin.qq.com/s?__biz=MzkxMzUzMzIxMw==&mid=2247484090&idx=1&sn=149d19183ab2962dd1a4b95575315b8d&chksm=c0a6085bf510f65db2ba009af56a850bb18b152ac20e97cd6effa3c8bbc343fda9650c7b3733&scene=27#wechat_redirect"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

## **程序语法**

Syzkaller 使用一种紧凑的的领域特定语言（DSL）来记录其执行的程序（如记录到 log0 等输出文件）、测试其代码并将程序持久化地存储在语料库中（指corpus.db）。此页面提供了对相关程序语法的简要描述。一些有用的信息也可以在样例程序<sup>[1]</sup>和程序的反序列化<sup>[2]</sup>中找到。

连同执行选项，该 DSL 提供了 syz-executor 运行一个程序所需要的一切。

例如：

```makefile
r0 = syz_open_dev$loop(&(0x7f00000011c0), 0x0, 0x0)r1 = openat$6lowpan_control(0xffffffffffffff9c, &(0x7f00000000c0), 0x2, 0x0)ioctl$LOOP_SET_FD(r0, 0x4c00, r1)
```

该程序中的每一行描述了一个特定的系统调用的调用执行，前两个调用将返回结果存入临时变量 **`r0`** 和 **`r1`**，这两个变量将会作为调用参数传入第三个系统调用。

```sql
line = assignment | callassignment = variable " = " callcall = syscall-name "(" [arg ["," arg]*] ")"  ["(" [call-prop ["," call-prop*] ")"]arg = "nil" | "AUTO" | const-arg | resource-arg | result-arg | pointer-arg | string-arg | struct-arg | array-arg | union-argconst-arg = "0x" hex-integerresource-arg = variable ["/" hex-integer] ["+" hex-integer]result-arg = "<" variable "=>" argpointer-arg = "&" pointer-arg-addr ["=ANY"] "=" argpointer-arg-addr = "AUTO" | "(" pointer-addr ["/" region-size] ")"string-arg = "'" escaped-string "'" | "\"" escaped-string "\"" | "\"$" escaped-string "\""struct-arg =  "{" [arg ["," arg]*] "}"array-arg = "[" [arg ["," arg]*] "]"union-arg = "@" field-name ["=" arg]call-prop = prop-name ": " prop-valuevariable = "r" dec-integerpointer-addr = hex-integerregion-size = hex-integer
```

程序也可能包含空行和注释

```makefile
# 获取一个文件句柄r0 = openat(0xffffffffffffff9c, &AUTO='./file1\x00', 0x42, 0x1ff)# 执行一个写操作write(r0, &AUTO="01010101", 0x4)
```

### **内存管理**

程序测试用例中的内存管理是由 Syzkaller 实现的。它会为有需要的程序分配必要大小的虚拟内存区域并且设置指针的最终参数值。

通过使用 **`AUTO`** 关键字，程序可以为 Syzkaller 提供对数据存储的完全掌控。例如，当一个参数必须通过引用传递但其取值的确切位置不是特别重要时，使用 **`AUTO`** 关键字将会很方便。

```php
r1 = syz_genetlink_get_family_id$nl80211(&AUTO='nl80211\x00', 0xffffffffffffffff)ioctl$sock_SIOCGIFINDEX_80211(r0, 0x8933, &AUTO={'wlan0\x00', <r2=>0x0})
```

此外，一些数据可以（通过指定指针的地址偏移）“锚定” 到特定的地址。当一块内存区域必须在多个调用之间共享时，这一点可能尤其重要。在这种情况下，指针地址必须设置在 0x7f0000000000 偏移处。在实际执行之前，Syzkaller 会将指针调整到实际 mmap 区域的开头。

### **调用属性**

调用属性指定了有关如何执行一个特定调用的额外信息。程序中的每一个调用都有自己的调用属性集。如果未提供属性，Syzkaller 将采用默认的调用属性。

目前，Syzkaller 支持以下调用属性。

#### **错误注入**

语法：**`fail_nth: N`**。

该属性采用（十进制的）整型参数**`N`**。如果该参数为非负数，错误将会注入到第 **`N`** 次执行。

```nginx
r0 = openat$6lowpan_control(0xffffffffffffff9c, &(0x7f00000000c0), 0x2, 0x0)ioctl$LOOP_SET_FD(r0, 0x4c00, r0) (fail_nth: 5)
```

#### **异步**

语法：**`async`**。

指示 **`syz-executor`** 不要等待到该调用结束而是立即继续下一个调用。

```perl
r0 = openat(0xffffffffffffff9c, &AUTO='./file1\x00', 0x42, 0x1ff)write(r0, &AUTO="01010101", 0x4) (async)read(r0, &AUTO=""/4, 0x4)close(r0)
```

设置 **`async`** 标志时，请注意以下注意事项：

- 带有 **`async`** 属性的程序只能在线程模式下执行（即必须将 **`-threaded`** 标志传递给 **`syz-executor`**）。
- 每个带有 **`async`** 属性的调用都在单独的线程中执行，并且有一个可用线程数量上限（**`kMaxThreads = 16`**）。
- 如果一个带有 **`async`** 属性的调用生成了资源，请记住其他的调用可能会将其作为输入。如果届时生成资源的调用尚未执行完毕，**`syz-executor`** 将会将 0 作为参数传入依赖该资源的调用。

---

**译自：**[https://github.com/google/syzkaller/blob/master/docs/program\_syntax.md](https://github.com/google/syzkaller/blob/master/docs/program_syntax.md)

**选题：** dzm91\_hust **译者：** QGrain **校对：**hai119

本文由 HCTT 翻译团队原创翻译，华中科技大学开放原子开源俱乐部荣誉推出。

\[1\]:[https://github.com/google/syzkaller/tree/master/sys/linux/test](https://github.com/google/syzkaller/tree/master/sys/linux/test)

\[2\]:[https://github.com/google/syzkaller/blob/master/prog/encoding.go](https://github.com/google/syzkaller/blob/master/prog/encoding.go)
