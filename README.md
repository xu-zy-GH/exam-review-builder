# exam-review-builder

把**历年真题**变成**可打印的复习题 / 模拟卷 / 专题**的 WorkBuddy Skill：
提取真题 → 分析命题规律 → 组卷出题 → 写解析 → 校对交付。
面向理工科与偏数学的经管课程（大学物理、概率统计、高数、线代、微观经济学、计量经济学等）。

入口见 [`SKILL.md`](SKILL.md)。

## 流程

1. **提取**：`scripts/extract_exams.py` 批量抽 PDF 文本，字数过少判为扫描件另行识读。
2. **分析**：`scripts/keyword_audit.py` 统计考点词频（0 命中 = 没考过，不出题），整理题模与难度锚点。
3. **组卷**：按「基本模型 + 一处变形 + 微积分思想」原创变式，LaTeX + TikZ 排版（规则见 `references/`）。
4. **解析**：每题给考点、思路、分步推导、易错。
5. **校对**：`audit_tex.py`（编号/选项/答案一致）、`dedupe_check.py`（跨文件去重）、`page_parity.py`（双面打印页数）。

## 七条铁律

不搬真题只模仿 · 考纲以真题词频为准 · 难度以真题为锚 · 已打印内容锁死 ·
专题与章节题不重复 · 答案=解析 · 版式与图是交付的一部分。

## 安装

复制或克隆本目录到技能目录：

```bash
git clone https://github.com/xu-zy-GH/exam-review-builder.git
# Windows: C:\Users\<user>\.workbuddy\skills\exam-review-builder
# macOS/Linux: ~/.workbuddy/skills/exam-review-builder
```

依赖：Python 3（脚本仅用标准库）、TeX Live（xelatex + ctex + tikz）、poppler（`pdftotext` / `pdftoppm` / `pdfinfo`）。
