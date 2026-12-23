# LaTeX 排版规范（中文理科题卷）

## 模板骨架（XeLaTeX + ctexart）

```latex
\documentclass[UTF8,a4paper,zihao=-4,fontset=windows]{ctexart}
\usepackage[a4paper,top=2.3cm,bottom=2.1cm,left=2.1cm,right=2.1cm,headsep=0.55cm]{geometry}
\usepackage{amsmath,amssymb,tikz,enumitem,needspace,xcolor,fancyhdr,array,booktabs,tabularx}
\usetikzlibrary{arrows.meta,calc,angles,quotes,patterns,decorations.markings}
\setlength{\headheight}{15pt}
\linespread{1.18}
```

- 用 `ctexart` 的 `fontset=windows`（宋体/黑体/楷体已装）；页眉写「课程名 · 分章复习题」+ 章节名。
- 每个文件：`\markboth{第X部分\quad 章名}{}`；`\bigtitle[常数列]{主标题}{副标题}`（副标题可为空，但见下）。

## 关键宏（按需改名）

- **选项**：`\chfour{A}{B}{C}{D}` 用**定宽 p 列**（0.235\linewidth×4）不要 tabularx X 列（X 会拉开短选项）；长文字选项用 `\chtwo`（0.475×2）；超长用 `\chone`（单列）。
- **选择题体**：`\item \qbody{题干 + \chfour{...}}`，`\qbody` 是 `\parbox[t]{\linewidth}`，防止页底被切断。
- **计算题定高框**：`\qitem[11.2cm]{...}` = `\begin{minipage}[t][#1][t]{\linewidth} \stepcounter{qnum}\textbf{\arabic{qnum}.} ...`；**一页恰好 2 题（2×11.2cm）**，不跨页。`\qsection{二、计算题}` 前加 `\newpage` 使「选择页」与「计算页」分开。
- **小问**：`\begin{subq} \item ... \end{subq}`（enumitem 新列表，label=(\arabic*)）。
- `\bigtitle[3][]` 可选参数为「常用常量一行」，**副标题为空的答案文件不能写 `\\`**（会报 "There's no line here to end"），改用 `\par\vspace{}` 分段。
- 常量行加在标题区后要把标题后 `\vspace` 相应压小，保持正文起始位置与页数不变。

## 选项答案均衡（出题后必做）

- 选择 ≥16 题时按章均衡 4/4/4/4。可用脚本把正确项置换（记录原正确字母；脚本按正则 `\ansitem{N.}` 改字母，**不要**用「第几条」下标）。
- 同族数值选项（比值、角度、倍、带 ± 的系数）要**按大小升序**，不要随意置换；置换只对符号公式/纯文字选项做。

## 页数与留白

- A4 正文高 ≈ 25.3 cm（margin 2.3/2.1）。计算题框 11.2–12 cm；`\qitem` 数取偶数 → 题目页数为偶。
- 16 选择题占 2 页（8 或 10 题/页）；插入页眉/标题/常量行会占首块空间。
- 改题后**必须重数页**；题目页数偶，答案页数可奇。

## 编译与渲染

- `xelatex -interaction=nonstopmode -halt-on-error -output-directory=out <file>.tex`；之后 grep `^!` 与 `Overfull \\hbox`。
- 预览：`pdftoppm -r 110-130 -png -f N -l N out/x.pdf out/prev` → 看图。**输出前缀用 ASCII**。
- 成品归档到 `PDF_final/`；已被预览/打印的 PDF 可能被占用（"Device or resource busy"），此时另存或让用户关预览。

## 常见 TeX 事故
- 切片替换 `\qitem[...]{...}` 遗漏结尾 `}` → `File ended while scanning use of \qitem`。改后跑 `check_braces`。
- 空行/`\\` 在 `\if` 分支外 → "There's no line here to end"。
- `\text{中文}` 可能在数学模式里异常：中文尽量放数学外。
- `\dfrac` 在窄列中撑破：改列宽或改用 `\frac`。

## 带图选择题与计算题（左文右图）

- 图表放右侧用 `minipage[t]{0.27\linewidth}` + `\hfill`，题干放左 `minipage[t]{0.695\linewidth}`；**选项必须作为独立第 4 参数放在两列之后**，不能塞进左侧窄 minipage（长分式会互相重叠）。
- 左 minipage 内**不要**加 `\vspace{0pt}`：否则基线落在盒顶，`\item` 的编号会单独掉到上一行。右 minipage 保留 `\vspace{0pt}` 让图顶对齐。
- 选项两列两行且含分式时用带行距的 `\\[0.9em]` 版本（`\chtwos`），默认 `\\[0.18em]` 会上下重叠。
- 插进固定高 `\qitem` 框的图，scale 按右列 5 cm 宽取值（一般 0.95–1.2）；图过小（<3 cm）标签看不清，过大则挤掉书写留白。
- 宏定义集中在 `00_mockstyle.tex`（`\mcqfig`、`\qitemfig`、`\chtwos`），不要改动已打印章节共用的 `00_style.tex`。
- 宏参数用 `\newcommand{\mcqfig}[4][0.82]` 时，脚本改题只数 `\item \qbody{` 会漏掉 `\item \mcqfig`，审计脚本需同时匹配两种写法。
