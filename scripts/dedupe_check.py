# -*- coding: utf-8 -*-
"""题目文本相似度查重（跨章/跨专题/对真题）。
用法: python dedupe_check.py <file1.tex> [file2.tex ...] [--thr 0.35] [--ref exam.txt]
  --ref: 可选，一个纯文本文件（真题抽出的 txt 合并），用来检测“照搬真题”。
原理: 每道题（\\qitem[ 或 \\item \\qbody{ 起）归一化为汉字/字母/数字 3-gram 集合，Jaccard 比较。
"""
import sys, io, re, itertools

def norm(s):
    s = re.sub(r'\\[a-zA-Z]+', ' ', s)
    s = re.sub(r'[\$\{\}\[\]\(\)\^_\\/|,.;:!?=+\-*<>\'"“”‘’：；，。、（）【】《》—…·\s]', '', s)
    return s

def grams(s, n=3):
    return {s[i:i+n] for i in range(max(0, len(s) - n + 1))}

def jac(a, b):
    if not a or not b: return 0.0
    return len(a & b) / len(a | b)

def problems(path):
    s = io.open(path, encoding='utf-8').read()
    # 去掉导言
    for marker in ('\\begin{document}',):
        if marker in s: s = s.split(marker, 1)[1]
    parts = re.split(r'(?=\\qitem\[)|(?=\\item\s+\\qbody\{)', s)
    out = []
    for p in parts[1:]:
        t = norm(p[:1200])
        if len(t) >= 12:
            out.append((t[:40], grams(t)))
    return out

def main():
    args = sys.argv[1:]; thr = 0.35; ref = None; files = []
    i = 0
    while i < len(args):
        if args[i] == '--thr': thr = float(args[i+1]); i += 2
        elif args[i] == '--ref': ref = args[i+1]; i += 2
        else: files.append(args[i]); i += 1
    allp = []
    for f in files:
        for head, g in problems(f):
            allp.append((f.split('/')[-1].split('\\')[-1], head, g))
    print('题目数:', len(allp), ' 阈值 Jaccard >=', thr)
    hits = 0
    for (f1, h1, g1), (f2, h2, g2) in itertools.combinations(allp, 2):
        s = jac(g1, g2)
        if s >= thr and (f1 != f2 or s >= thr + 0.06):
            hits += 1
            print('%.2f  [%s] %s  <->  [%s] %s' % (s, f1, h1[:26], f2, h2[:26]))
    if ref:
        rtxt = norm(io.open(ref, encoding='utf-8', errors='ignore').read())
        rg = grams(rtxt)
        for f1, h1, g1 in allp:
            # 滑窗比较：用该题 3-gram 命中率近似
            hit = len(g1 & rg) / max(1, len(g1))
            if hit >= 0.5:
                print('%.2f  [%s] %s  与真题高度相似' % (hit, f1, h1[:28]))
                hits += 1
    print('可疑重复对:', hits)

if __name__ == '__main__':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    main()
