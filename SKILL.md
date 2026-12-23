---
name: exam-review-builder
description: End-to-end workflow for turning past university exam papers into review sets, mock papers, or topic booklets for STEM and quantitative economics/management courses (大学物理、概率论与数理统计、高等数学、线性代数、微观经济学、计量经济学等). It covers ingestion of past papers (text layer or scanned images), keyword-frequency syllabus audit, ORIGINAL variant problem design that imitates but never copies past exams, LaTeX and TikZ typesetting with strict layout rules, detailed answer keys, and automated QA (numbering, MCQ answer balance, dedupe, page parity). Use when the user asks to 组卷 / 出复习题 / 出模拟卷 / 出专题 / 分析真题, or when generated problems are too easy or too hard, duplicate past papers, or have layout, figure, or answer issues.
agent_created: true
---

# 真题 → 组卷/复习题 工作流

把「真题语料」变成「可直接打印的复习题/模拟卷/专题」的完整流水线。适用于理工科与偏数学的经管课程：大学物理、概率论与数理统计、高等数学、线性代数、微观经济学、计量经济学、统计学等。

## 何时使用

- 用户给出某门课的历年卷（PDF/图片），要求出复习题、模拟卷、分章题、专题题；
- 用户要求「分析出题风格/考点/重难点」并据此出题；
- 用户对已出的题提出：太难/太简单、照搬真题、重复、排版乱、图看不清、答案不详细——用本 skill 的规则与脚本返工。

## 七条铁律（每次都先读）

1. **不搬真题，只模仿。** 真题原题、真题选填改成计算题、只改数字的同构题，都算「搬」。真题要留给用户整卷自测。做法：取真题的「基本模型 + 一处变形 + 微积分思想」，但换场景、换设问、换结构。出完用 `scripts/dedupe_check.py` 与真题/他章去重。
2. **考纲以真题为准。** 出题前统计考点词频（`scripts/keyword_audit.py`）。近 3–5 年真题里**一次都没出现**的知识点（如大物B里的光压、坡印亭、显微镜 NA、偏振度、μ子、双光子衰变、洛伦兹变换显式公式、波函数期望值）不要出；若已出，主动核查并替换。
3. **难度以真题为锚，不是以教材完整度。** 先读真题计算题：几问、用到什么数学（是否要解 ODE、求极值、变分？）。真题不考的数学工具不要引入（如阻尼导轨 ODE、不确定关系求极值）。变式≠加难，「基本模型 + 一处变形」才是真题风格。
4. **已交/已打印的内容锁死。** 用户说「XX 已打印/已做完」时，绝不动那部分；一次改动只碰用户点名的章节；批量操作前先在对话里确认范围。**不要在用户消息到达前对全卷跑批量重排**（曾因此误改用户已打印的章节）。
5. **专题与章节题不得重复。** 专题要另起炉灶：换了场景、换了设问才算新题。维护题目指纹清单（`scripts/dedupe_check.py`）跨文件查重。
6. **答案 = 解析。** 每题必须有【考点】【思路】【分步推导/代入/单位】【易错】。只写公式等于没写；数值必须复算。
7. **版式为交付的一部分。** 题目分章、答案另存、页数尽量偶数（双面打印）、字距行距统一、不改无关排版；图必须清晰、标注不重叠（`references/figures-tikz.md`）。

## 工作流

### 阶段 1 — 提取真题、建立语料

1. 把真题 PDF 拷到 ASCII 路径的工作目录（中文路径在 `pdftoppm` 输出时会静默失败）。
2. 批量抽文本：`python scripts/extract_exams.py <真题目录>` → 每份 `*.txt`，并报告字数；**字数过少（<200）的判为扫描件**。
3. 扫描件：`pdftoppm -r 150 -png <pdf> <ascii_prefix>` 渲染，用图像识读读题；字体编码损坏（乱码）的 PDF 也走这条路。
4. 建「年份 × 题号 → 题型/分值/考点」表（md），标注哪些是选择/填空/计算，以及明显重复年份。

### 阶段 2 — 分析命题规律

产出（可写为一份 md 手册）：结构演变表（题型×分值与年份）、模块权重、**词频表**、高频题模库、难度分级与陷阱清单、图形模型清单。
- 词频审计：`python scripts/keyword_audit.py <txt目录> 关键词1 关键词2 ...`，输出各词命中文件数与次数；0 命中=未考过。
- 高频题模：把真题按「基本模型」归类（如「填补法空腔」「光栅缺级」「相对论碰撞」），记下每类出现在哪年哪题。

### 阶段 3 — 组卷/出题

先问清（或合理默认后说明）：**范围**（全卷 / 分章 / 专题）、**格式**（仿真卷 15 选+4 计？分章复习？专题？）、**页数约束**（偶数页）、**答案详略**、**是否已打印某些章节**。

规则：
- 选择题走「基础概念/单公式」，计算题走「基本模型 + 一处变形 + 微积分/多步」——与真题分工一致。
- **选项分布均匀**：4 选项题各卷 A/B/C/D 各占 ≈1/4；同族数值选项（比值、角度、倍数、±系数）按大小排序。
- **计算题定高题框**：一页 2 题，留白按答案长度；题干+图在上、留白在下；不跨页切断。
- 出完立刻查重（`scripts/dedupe_check.py` 题目 vs 真题 vs 其他章节 vs 专题）。

LaTeX 模板与宏定义见 `references/latex-typesetting.md`；TikZ 画图规则见 `references/figures-tikz.md`；各学科适配要点见 `references/workflow.md`。

### 阶段 4 — 写答案

逐题写解析：考点 → 思路（为什么这样做）→ 分步（公式、代入、单位、方向）→ 易错/讨论。数值与极限校验（如 $a\ll d$、$x\to0$）。答案文件与题目文件分开命名（`*_答案.tex/pdf`）。

### 阶段 5 — 校对与交付

按 `references/qa-checklist.md` 逐项过；必须跑：
- `python scripts/audit_tex.py <题目.tex> <答案.tex>`：括号平衡、选项宏解析、答案字母↔选项内容、选项分布；
- `python scripts/dedupe_check.py <所有题目.tex>`：跨文件相似度；
- `python scripts/page_parity.py <pdf目录>`：题目页数是否为偶数；
- 重编：`xelatex -interaction=nonstopmode -halt-on-error`；出错看 `!` 行；
- 渲染抽查：`pdftoppm -r 110 -png` → 看图（标注重叠、公式溢出）；
- 交付：`present_files` 只给 `PDF_final/`（或同义目录）里的成品，并说明哪些章未改。

## 常见事故与对症（血泪清单）

| 事故 | 根因 | 预防 |
|---|---|---|
| 选择题答案被换成计算题解析 | `split('\ansitem{')` 后用 `num-16` 当下标，误改前面选择答案 | 一律用 `\\ansitem\{N\.\}` **正则锚点**定位；改完跑 `audit_tex.py` 检查前 16 条是否都带（字母） |
| 改坏 tex 报 `File ended while scanning use of \qitem` | 切片时吃掉了 `\qitem{...}` 的闭合 `}` 或 `\end{document}` | 每次改完跑 `scripts/check_braces.py`（深度=0）；优先「整文件重写」而不是切片 |
| 题目页数变奇数 | 增删题后没数页 | 定稿跑 `page_parity.py`；题目页数尽量偶 |
| 图挤/标注重叠/两圆不同心 | 缩放与偏移太小、标注放在图形内部 | 见 `references/figures-tikz.md`：scale≥0.85、标注放空白象限、白底填充 |
| 公式画成乱码/高频振荡 | `cos(deg(180*\x/4))` 二次角度换算 | pgfmath 三角函数吃角度：直接写 `cos(45*\x)` |
| 选项被拉开/折断 | 用 tabularx X 列拉伸 | 用定宽 `p{}` 列（0.235\linewidth ×4 或 0.475×2） |
| 刚出完题，下一轮忘了哪些考过 | 无词频/无去重 | 阶段 1、2 的词频表与题模库落盘为 md；每次出题前读一眼 |
| 用户已打印却改了文件 | 批量脚本没排除列表 | 批量改前确认「哪些章已打印」，脚本支持排除；打印过的章节只读 |
| 答案太简（「由……得……」） | 只贴公式 | 见阶段 4 的四段式；每问至少一句「为什么」 |

## 资源

- `scripts/extract_exams.py` — 批量 pdftotext + 扫描件检测
- `scripts/keyword_audit.py` — 考点词频（判「未考过/超纲」）
- `scripts/audit_tex.py` — 括号平衡、选项与答案字母一致性、字母分布
- `scripts/dedupe_check.py` — 题目文本指纹（跨文件查重）
- `scripts/renum_answers.py` — 答案按文档顺序重编号
- `scripts/page_parity.py` — PDF 页数奇偶检查
- `references/workflow.md` — 各阶段细则 + 学科适配（物理/概统/高数/微观/计量）
- `references/latex-typesetting.md` — LaTeX 模板、宏、题框、选项布局
- `references/figures-tikz.md` — TikZ 绘图规范与踩坑
- `references/qa-checklist.md` — 交付前校对清单（可打印成勾选项）
