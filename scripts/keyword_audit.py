# -*- coding: utf-8 -*-
"""统计考点关键词在真题语料中的出现次数（检查“未考过/超纲”）。
用法: python keyword_audit.py <txt目录> 关键词1 关键词2 ...
输出: 每个词的总次数 + 命中的文件列表；0 次建议不要出题。
"""
import sys, os, glob, io

def main():
    d = sys.argv[1]; kws = sys.argv[2:]
    files = sorted(glob.glob(os.path.join(d, '*.txt')))
    docs = {}
    for f in files:
        docs[os.path.basename(f)] = io.open(f, encoding='utf-8', errors='ignore').read()
    print('%-14s %6s  %s' % ('关键词', '命中', '文件'))
    for kw in kws:
        tot = 0; hit = []
        for n, t in docs.items():
            c = t.count(kw)
            if c:
                tot += c; hit.append('%s(%d)' % (n[:14], c))
        flag = '  <-- 0 命中：不要作为独立考点出题' if tot == 0 else ''
        print('%-14s %6d  %s%s' % (kw, tot, ' '.join(hit[:4]), flag))

if __name__ == '__main__':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    main()
