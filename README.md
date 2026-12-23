# exam-review-builder

把**历年真题**变成**可直接打印的复习题 / 模拟卷 / 专题**的完整工作流：提取真题 → 分析命题规律 → 组卷出题 → 写解析 → 校对交付。面向理工科与偏数学的经管课程（大学物理、概率论与数理统计、高等数学、线性代数、微观经济学、计量经济学等）。

> 这是一个 WorkBuddy / Claude Code 风格 Skill，入口为 [`SKILL.md`](SKILL.md)。

## 解决什么问题

- 拿到多年真题（文本层 PDF 或扫描件），不知道考什么、怎么变式；
- 出的复习题要么套公式太简单，要么超纲太难，和真题风格对不上；
- 题面与真题雷同，做完复习题真题就没法自测了；
- 选择题答案总偏向某个字母，计算题留白不够，双面打印页数对不上；
- TikZ 图标签重叠、图太小、答案只给公式不给过程。

## 工作流（五阶段）

| 阶段 | 做什么 | 工具 |
|---|---|---|
| 1 提取真题 | PDF 抽文本、扫描件渲染识读、建「年份×题号→考点」表 | `scripts/extract_exams.py` |
| 2 命题规律 | 结构演变表、模块权重、考点词频（0 命中=不出）、题模库、难度锚点 | `scripts/keyword_audit.py` |
| 3 组卷出题 | 按「基本模型 + 一处变形 + 微积分思想」原创变式；LaTeX + TikZ 排版；计算题定高留白 | `references/latex-typesetting.md`、`references/figures-tikz.md` |
| 4 写解析 | 每题给【考点】【思路】【分步推导/代入/单位】【易错】，数值复算 | — |
| 5 校对交付 | 编号与答案一致、选项字母均衡、跨文件去重、页数偶偶、逐页看图 | `scripts/audit_tex.py`、`scripts/dedupe_check.py`、`scripts/page_parity.py`、`scripts/renum_answers.py` |

## 七条铁律（详见 `SKILL.md`）

1. 不搬真题，只模仿；2. 考纲以真题词频为准；3. 难度以真题为锚；
4. 用户已打印/已完成的内容锁死不动；5. 专题与分章题不得重复；
6. 答案 = 解析（不是只给公式）；7. 版式与图是交付的一部分。

## 安装

把本目录整体复制 / 克隆到技能目录即可：

```bash
git clone https://github.com/xu-zy-GH/exam-review-builder.git
# Windows: 复制到 C:\Users\<user>\.workbuddy\skills\exam-review-builder
# macOS/Linux: 复制到 ~/.workbuddy/skills/exam-review-builder
```

## 目录结构

```
SKILL.md                       # 入口：触发条件、铁律、五阶段流程、事故对症表
references/
  workflow.md                  # 各阶段细节与判定标准
  latex-typesetting.md         # 版式规则（常量行、选择题列宽、计算题框高、带图选择题左文右图）
  figures-tikz.md              # TikZ 绘图规范（同心圆、标签避让、比例、插图大小）
  qa-checklist.md              # 交付前检查表 + 学科适配
scripts/
  extract_exams.py             # 批量抽真题文本，报告字数，标记扫描件
  keyword_audit.py             # 考点词频统计（0 命中即未考过）
  audit_tex.py                 # 题目/答案一致性、选项字母分布等审计
  dedupe_check.py              # 跨文件题目近似重复检测（Jaccard）
  page_parity.py               # PDF 页数奇偶检查（双面打印）
  renum_answers.py             # 答案题号重排
```

脚本均为纯 Python 标准库（`pdftotext`/`pdfinfo`/`pdftoppm` 需在 PATH 中），可按课程自由修改。
