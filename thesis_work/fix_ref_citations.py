"""修复：把参考文献列表段中的 [N] 恢复为非上标（去除 vertAlign='superscript'）。

特征：参考文献列表段 以 [N] 开头（即 [N] 在段首位置）。
"""
import sys, io
import re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from docx import Document
from docx.oxml.ns import qn

SRC = r"F:\26毕设单\单片机智慧养老家居\01bc55fa_rewritten_1771058712_修后论文(2).docx"
DST = SRC

REF_HEAD_RE = re.compile(r'^\s*\[\d+\]')

doc = Document(SRC)

fixed = 0
for p in doc.paragraphs:
    txt = p.text.strip()
    if not REF_HEAD_RE.match(txt):
        continue
    # 该段以 [N] 开头，认为是参考文献列表段
    # 移除所有 w:r 中的 vertAlign='superscript'
    runs = p.runs
    for r in runs:
        rPr = r._element.find(qn('w:rPr'))
        if rPr is None:
            continue
        va = rPr.find(qn('w:vertAlign'))
        if va is not None and va.get(qn('w:val')) == 'superscript':
            rPr.remove(va)
            fixed += 1

print(f'[修复] 移除参考文献段中 {fixed} 个错误的上标')

doc.save(DST)
print(f'\n[OK] 已保存到 {DST}')
