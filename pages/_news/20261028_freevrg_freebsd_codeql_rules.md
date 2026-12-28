---
title: "FreeVRG：用大模型把 FreeBSD 历史漏洞写成 CodeQL 规则"
layout: splash
excerpt: "2026-10-28"
date: 2026-10-28
source_url: "https://mp.weixin.qq.com/s/ZvUrfMjdsjvUY6Id54vvPA"
header:
  overlay_image: /assets/images/index.jpg
  overlay_filter: 0.25
---

FreeVRG 是华科开放原子开源俱乐部的开源实习课题项目，全称 FreeBSD Vulnerability Rule Generator，采用 MIT 许可开源，仓库地址为 `github.com/hust-open-atom-club/FreeVRG`。它可以把 FreeBSD 历史公告与补丁里的漏洞机制抽象成模式，再翻译成可执行的 CodeQL 规则。

## 仓库结构与数据

`agents/`、`core/`、`scripts/`、`prompts/` 是代码与提示词，`data/` 放样本、模式、规则与结果，`docs/` 是模块说明与 CVE 台账，`tests/` 是 pytest 用例。

![FreeVRG 仓库文件列表，含 agents、core、data 等目录](/assets/images/20261028_freevrg_freebsd_codeql_rules/img-01.webp)

| 项目 | 数据 |
| --- | --- |
| Python 代码 | 约 8.1k 行，41 个文件 |
| 测试用例 | 49 个（pytest） |
| 历史漏洞索引 | 368 条（FreeBSD SA 236条、上游 132条） |
| 结构化样本 | 89 个 |
| 唯一 QL 规则 | 45 条，台账登记 12 条 |
| 协作规模 | 29 次提交，2 位贡献者，8 个 PR（7 个已合并），0 个 issue |

数据截至 2026-09-25，规则状态见 `data/rule_registry.json`。

## 整体设计

![FreeVRG 三层结构示意图：数据层、Agent 层与控制层](/assets/images/20261028_freevrg_freebsd_codeql_rules/img-02.webp)

项目定位是「规则生成与验证系统」，不是让大模型直接当检测器：模型输出有波动，扫描结论却要能复现，所以扫描阶段只跑离线生成的 QL 规则。

按这个定位拆成三层。数据层刻意用目录加文件、不引数据库：样本、模式、规则、结果各管一类，产物全部落盘，每步输入输出都可审阅。Agent 层只放两个：Pattern Agent 归纳模式，Rule Agent 生成规则并做有限轮修正；两者任务性质不同，拆开更好调。控制层是 Orchestrator 与 Validator，全部确定性——没有它，系统会退化成规则能写不能编译、能编译不能召回、能召回但误报失控。取舍就一句话：Agent 可以不稳定，控制层必须可复现、可回放。

模式也有硬约束：必须给出 source、sink、sanitizer 三组字段。因为记的是机制而不是「哪个函数出过事」，只匹配形态的规则换个文件就失效。规则入库同样要过四关：结构检查、编译通过、漏洞版本命中、修复版本静默——最后一关最关键，只有在修好的代码上保持安静，才说明规则抓的是机制。

流程上还有三处同类取舍。数据集按年份切分而非随机切分，否则相近样本会同时进入生成与评测，可信度会打折，评测后新样本再回流；多 CVE 公告先拆成单 CVE 样本，混合 diff 会让人和模型一起抽象出错误的模式；泛化拆成 scope 与 semantic 两个维度，先窄后宽——窄规则保召回，宽规则找候选。

## 安装与使用

![FreeVRG 使用流程图：建索引、造样本、主链路、规则变体与机制验证](/assets/images/20261028_freevrg_freebsd_codeql_rules/img-03.webp)

### 环境与配置

需要 Python 3.11–3.12、PDM 与 CodeQL CLI（基线 2.25.6），确认 `codeql version` 可用后：

```
git clone https://github.com/hust-open-atom-club/FreeVRG.git
cd FreeVRG && pdm install
cp .env.example .env
```

配置全在 `.env`：必填 `LLM_BACKEND`（`mock` 或 `openai-compatible`）、`LLM_API_KEY`、`LLM_BASE_URL`；`PATTERN_MODEL` 与 `RULE_MODEL` 分别指定两个 Agent 的模型，`MAX_REPAIR_ROUNDS` 控制修复轮数，`CODEQL_PATH` 指向 CLI。

### 跑一个样本

```
pdm run python main.py data/samples/freebsd-sa-20-26.json
```

一次运行写出三份产物：`data/patterns/` 的模式文档、`data/rules/` 的 `.ql` 规则、`data/results/` 的校验记录。

### 生成规则变体

![规则变体的 scope 与 semantic 二维矩阵，标注 harness 回归、模块扫描与全库候选](/assets/images/20261028_freevrg_freebsd_codeql_rules/img-04.webp)

scope 取 `exact`／`component`／`freebsd`／`upstream` 决定扫哪里，semantic 取 `syntactic`／`structural`／`dataflow`／`semantic` 决定语义强度。

```
pdm run python scripts/generate_rule_variants.py data/patterns/freebsd-sa-20-26.md \
  --variant component:dataflow --overwrite
```

### 机制级验证

先由样本生成 harness，再建库并把 `VALIDATION_DATABASES_DIR` 指向库目录（库名约定 `<CVE>-vulnerable` 与 `<CVE>-fixed`），然后重跑主链路；失败按结构、编译、召回、误报、环境归因，超限转人工。

```
pdm run python scripts/generate_harnesses.py data/samples/freebsd-sa-20-26.json \
  --output-root data/generated-harnesses
scripts/build_harness_databases.sh --root data/generated-harnesses --force
```

### 建索引与拆多 CVE

索引从官方公告、上游仓库与 commit 元数据构建，按快照日期裁剪；样本由 fix commit 的 diff 抽出 before／after 函数体。

```
pdm run python scripts/build_dataset.py --output-dir data/dataset --snapshot-date 2026-06-21
pdm run python scripts/build_samples.py --dataset data/dataset/dataset_index.json \
  --freebsd-src vendor/freebsd-src --output-dir data/samples --sa-id FreeBSD-SA-20:26
```

多 CVE 公告这样拆，子样本会标注证据强度：

```
pdm run python scripts/split_multi_cve_sample.py data/samples/多CVE/FreeBSD-SA-XX-YY.json \
  --output-dir data/samples/split --overwrite
```

查覆盖用 `check_rule_coverage.py`，事实源是 `data/rule_registry.json`。

### 常见问题

| 现象 | 处理方式 |
| --- | --- |
| QL 编译失败 | 先看 QL Policy 的结构检查，再按标准库真实 API 做最小修改，不整条重写 |
| 缺少 harness 无法验证 | 先跑 generate_harnesses.py 与 build_harness_databases.sh |

## 收获与感悟

几个月下来最实在的收获，是明白让流程可复现比把功能写出来更难：同一条命令换台机器要出同样结果，失败了要能说清卡在哪一层。于是归因分类、修复轮数上限、产物落盘都固化进了代码，踩过的坑也写进了文档。

感谢指导老师和俱乐部同学的帮助与反馈。俱乐部面向全国高校开放实习，非本校的开源爱好者同样能参与；欢迎感兴趣的同学加入，一起在真实项目里练协作。
