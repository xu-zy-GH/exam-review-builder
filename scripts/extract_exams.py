# -*- coding: utf-8 -*-
"""批量抽取真题目录的文本并标记扫描件。
用法: python extract_exams.py <真题目录> [输出目录]
输出: <输出目录>/txt/*.txt ；stdout 打印每份文件的字符数；<200 视为扫描/乱码。
"""
import sys, os, glob, subprocess, io

def main():
    src = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(src, '_extract', 'txt')
    os.makedirs(out, exist_ok=True)
    pdfs = sorted(glob.glob(os.path.join(src, '*.pdf')))
    bad = []
    for p in pdfs:
        name = os.path.splitext(os.path.basename(p))[0]
        dst = os.path.join(out, name + '.txt')
        subprocess.run(['pdftotext', '-layout', '-enc', 'UTF-8', p, dst],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        n = 0
        if os.path.exists(dst):
            t = io.open(dst, encoding='utf-8', errors='ignore').read()
            n = len(t.strip())
        print('%8d  %s' % (n, name))
        if n < 200:
            bad.append(p)
    if bad:
        print('\n疑似扫描/乱码（需渲染成图片逐页识读）：')
        for p in bad:
            print('  ', p)
        print('示例: pdftoppm -r 150 -png "%s" <ascii_prefix>  # 输出前缀用 ASCII 名' % bad[0])

if __name__ == '__main__':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    main()
