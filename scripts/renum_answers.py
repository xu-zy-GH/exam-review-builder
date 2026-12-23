# -*- coding: utf-8 -*-
"""按文档顺序重排答案文件的 \\ansitem{n.}：第一个 \\ansrule 前为选择题 1..k，之后为计算题 k+1..
用法: python renum_answers.py <答案.tex>
务必在插入/删除答案后运行；只改编号，不动内容。
"""
import sys, io, re

def main():
    p = sys.argv[1]
    s = io.open(p, encoding='utf-8').read()
    i = s.index('\\ansrule')
    sel, rest = s[:i], s[i:]
    def seq(txt, start):
        n = [start - 1]
        def f(m):
            n[0] += 1
            return '\\ansitem{%d.}' % n[0]
        return re.sub(r'\\ansitem\{\d+\.\}', f, txt), n[0]
    sel, k = seq(sel, 1)
    rest, end = seq(rest, k + 1)
    io.open(p, 'w', encoding='utf-8').write(sel + rest)
    print('选择题 1-%d，计算题 %d-%d' % (k, k + 1, end))

if __name__ == '__main__':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    main()
