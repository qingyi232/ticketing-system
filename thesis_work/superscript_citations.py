"""把所有正文中的 [N] 文献引用编号改为上标 (superscript)。

实现：
- 遍历每个段落，扫描 [数字] 模式
- 对含引用的段，重建其 runs：用原首个 run 的 rPr 作为格式模板，
  把 [N] 部分单独 wrap 成 run + 加 vertAlign='superscript' 实现上标
"""
import sys, io
import re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from copy import deepcopy
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC = r"F:\26毕设单\单片机智慧养老家居\01bc55fa_rewritten_1771058712_修后论文(2).docx"
DST = SRC

CITATION_RE = re.compile(r'\[\d+\]')


def make_citations_superscript(p):
    text = p.text
    if not CITATION_RE.search(text):
        return 0
    
    if not p.runs:
        return 0
    
    # 用第一个 run 的 rPr 作为模板
    template_rPr = p.runs[0]._element.find(qn('w:rPr'))
    template_rPr_xml = deepcopy(template_rPr) if template_rPr is not None else None
    
    # 拆分 text
    parts = []
    last_end = 0
    for m in CITATION_RE.finditer(text):
        if m.start() > last_end:
            parts.append(('normal', text[last_end:m.start()]))
        parts.append(('cite', m.group()))
        last_end = m.end()
    if last_end < len(text):
        parts.append(('normal', text[last_end:]))
    
    cite_count = sum(1 for k, _ in parts if k == 'cite')
    
    # 删除所有 w:r 元素
    for r_elem in p._element.findall(qn('w:r')):
        p._element.remove(r_elem)
    # 注：含 hyperlink 等的复杂结构会被简化；但对纯文本段没问题
    
    # 依次添加新的 runs
    for kind, content in parts:
        if not content:
            continue
        new_r = OxmlElement('w:r')
        if template_rPr_xml is not None:
            new_r.append(deepcopy(template_rPr_xml))
        
        if kind == 'cite':
            rPr = new_r.find(qn('w:rPr'))
            if rPr is None:
                rPr = OxmlElement('w:rPr')
                new_r.insert(0, rPr)
            # 移除已有的 vertAlign
            old_va = rPr.find(qn('w:vertAlign'))
            if old_va is not None:
                rPr.remove(old_va)
            vertAlign = OxmlElement('w:vertAlign')
            vertAlign.set(qn('w:val'), 'superscript')
            rPr.append(vertAlign)
        
        new_t = OxmlElement('w:t')
        new_t.text = content
        new_t.set(qn('xml:space'), 'preserve')
        new_r.append(new_t)
        p._element.append(new_r)
    
    return cite_count


doc = Document(SRC)
total = 0
para_modified = 0
for p in doc.paragraphs:
    n = make_citations_superscript(p)
    if n > 0:
        total += n
        para_modified += 1

print(f'[处理] 修改了 {para_modified} 个段落，共 {total} 个 [N] 引用编号变为上标')

doc.save(DST)
print(f'\n[OK] 已保存到 {DST}')
