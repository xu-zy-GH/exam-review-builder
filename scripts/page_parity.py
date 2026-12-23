# -*- coding: utf-8 -*-
"""检查 PDF 页数奇偶（双面打印建议偶数页）。
用法: python page_parity.py <pdf目录> [--even-only]
"""
import sys, os, glob, subprocess

def pages(pdf):
    r = subprocess.run(['pdfinfo', pdf], capture_output=True)
    out = r.stdout.decode('utf-8', 'ignore')
    for line in out.splitlines():
        if line.startswith('Pages:'):
            return int(line.split()[1])
    return -1

def main():
    d = sys.argv[1]
    even_only = '--even-only' in sys.argv
    for p in sorted(glob.glob(os.path.join(d, '*.pdf'))):
        n = pages(p)
        tag = '偶' if n % 2 == 0 else '奇 <-- 需要凑偶'
        if even_only and n % 2 == 0:
            continue
        print('%-46s %3d  %s' % (os.path.basename(p), n, tag))

if __name__ == '__main__':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    main()
