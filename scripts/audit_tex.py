# -*- coding: utf-8 -*-
"""校验题目 tex + 答案 tex：括号平衡、选项宏、答案字母↔选项内容、字母分布。
用法: python audit_tex.py <题目.tex> <答案.tex>
统计 “\\item \\qbody{” 与 “\\item \\mcqfig” 形式的带图选择题与 “\\ansitem{n.}（X）” 选择答案。
"""
import sys, io, re, collections

def args4(s, i):
    """i 指向开头的 '{'；返回 4 个参数"""
    out = []; k = i
    for _ in range(4):
        while k < len(s) and s[k] != '{':
            k += 1
        d = 0; j = k
        while j < len(s):
            if s[j] == '{':
                d += 1
            elif s[j] == '}':
                d -= 1
                if d == 0:
                    break
            j += 1
        out.append(s[k + 1:j]); k = j + 1
    return out, k

def main():
    qf, af = sys.argv[1], sys.argv[2]
    q = io.open(qf, encoding='utf-8').read()
    a = io.open(af, encoding='utf-8').read()
    ok = True
    for name, s in [('题目', q), ('答案', a)]:
        d = s.count('{') - s.count('}')
        if d != 0:
            ok = False
            print('[FAIL] %s 括号不平衡: %+d' % (name, d))
        if '\\end{document}' not in s:
            ok = False
            print('[FAIL] %s 缺 \\end{document}' % name)

    # 解析选择题选项
    opts = {}
    for m in re.finditer(r'\\item\s+(?:\\qbody\{|\\mcqfig)', q):
        seg = q[m.end():m.end() + 3000]
        mo = re.search(r'\\(chfour|chtwo|chone)\{', seg)
        if not mo:
            continue
        i0 = m.end() + mo.end() - 1
        o4, _ = args4(q, i0)
        # 该题序号
        n = len(opts) + 1
        opts[n] = o4

    # 解析答案
    ans = {}
    head = a[:a.index('\\ansrule')] if '\\ansrule' in a else a
    for m in re.finditer(r'\\ansitem\{(\d+)\.\}（([ABCD])）?', head):
        ans[int(m.group(1))] = m.group(2)

    n_q = len(opts); n_a = len(ans)
    print('选择题题数 %d ；选择答案条数 %d' % (n_q, n_a))
    if n_q != n_a:
        ok = False; print('[FAIL] 选择题与答案数量不一致')
    dist = collections.Counter(ans.values())
    for L in 'ABCD':
        print('  %s: %d' % (L, dist.get(L, 0)))
    if n_a and max(dist.values()) - min(dist.values()) > max(1, n_a // 8):
        print('[WARN] 答案字母分布不均（建议每 16 题凑 4/4/4/4）')

    bad = []
    for n in sorted(opts):
        if n not in ans:
            bad.append((n, '缺答案')); continue
        letter = ans[n].strip('（）()')
        idx = 'ABCD'.index(letter) if letter in 'ABCD' else -1
        if idx < 0 or len(opts[n]) != 4:
            bad.append((n, '选项解析失败')); continue
        if not opts[n][idx].strip():
            bad.append((n, '答案字母对应的选项为空'))
    if bad:
        ok = False
        print('[FAIL] 异常条目:', bad)
    print('结论:', 'PASS' if ok else 'NEEDS FIX')

if __name__ == '__main__':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    main()
