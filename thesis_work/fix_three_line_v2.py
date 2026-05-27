"""三线表 v2：通过单元格 tcBorders 直接控制（更可靠）。

每个单元格自己定义所有 4 个边：
- 首行单元格：top=1.5pt 粗线, bottom=0.5pt 细线, left=nil, right=nil
- 末行单元格：top=nil, bottom=1.5pt 粗线, left=nil, right=nil
- 中间行：top=nil, bottom=nil, left=nil, right=nil

这样 Word 渲染时绝对显示三线表样式（无需依赖 tblBorders）。
"""
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC = r"F:\26毕设单\单片机智慧养老家居\01bc55fa_rewritten_1771058712_修后论文(2).docx"
DST = SRC


def set_three_line_via_cells(table):
    """通过单元格 tcBorders 设置三线表（同时也保持 tblBorders 为兜底）。"""
    tbl = table._element
    tblPr = tbl.find(qn('w:tblPr'))
    if tblPr is None:
        tblPr = OxmlElement('w:tblPr')
        tbl.insert(0, tblPr)
    
    old_borders = tblPr.find(qn('w:tblBorders'))
    if old_borders is not None:
        tblPr.remove(old_borders)
    
    # tblBorders 兜底：top/bottom 粗线 + 其他 nil
    tblBorders = OxmlElement('w:tblBorders')
    for bname, sz in [('top', '12'), ('bottom', '12')]:
        b = OxmlElement(f'w:{bname}')
        b.set(qn('w:val'), 'single')
        b.set(qn('w:sz'), sz)
        b.set(qn('w:space'), '0')
        b.set(qn('w:color'), '000000')
        tblBorders.append(b)
    for bname in ('left', 'right', 'insideH', 'insideV'):
        b = OxmlElement(f'w:{bname}')
        b.set(qn('w:val'), 'nil')
        tblBorders.append(b)
    tblPr.append(tblBorders)
    
    rows = table.rows
    n = len(rows)
    if n == 0:
        return
    
    for row_i, row in enumerate(rows):
        is_first = (row_i == 0)
        is_last  = (row_i == n - 1)
        
        for cell in row.cells:
            tcPr = cell._element.find(qn('w:tcPr'))
            if tcPr is None:
                tcPr = OxmlElement('w:tcPr')
                cell._element.insert(0, tcPr)
            old = tcPr.find(qn('w:tcBorders'))
            if old is not None:
                tcPr.remove(old)
            
            tcBorders = OxmlElement('w:tcBorders')
            
            # TOP
            top = OxmlElement('w:top')
            if is_first:
                top.set(qn('w:val'), 'single')
                top.set(qn('w:sz'), '12')   # 1.5pt 粗线
                top.set(qn('w:space'), '0')
                top.set(qn('w:color'), '000000')
            else:
                top.set(qn('w:val'), 'nil')
            tcBorders.append(top)
            
            # LEFT / RIGHT 始终无
            for bname in ('left', 'right'):
                b = OxmlElement(f'w:{bname}')
                b.set(qn('w:val'), 'nil')
                tcBorders.append(b)
            
            # BOTTOM
            bottom = OxmlElement('w:bottom')
            if is_first:
                # 表头下方 0.5pt 细线
                bottom.set(qn('w:val'), 'single')
                bottom.set(qn('w:sz'), '4')
                bottom.set(qn('w:space'), '0')
                bottom.set(qn('w:color'), '000000')
            elif is_last:
                # 表格底部 1.5pt 粗线
                bottom.set(qn('w:val'), 'single')
                bottom.set(qn('w:sz'), '12')
                bottom.set(qn('w:space'), '0')
                bottom.set(qn('w:color'), '000000')
            else:
                bottom.set(qn('w:val'), 'nil')
            tcBorders.append(bottom)
            
            tcPr.append(tcBorders)


doc = Document(SRC)
count = 0
for tbl in doc.tables:
    set_three_line_via_cells(tbl)
    count += 1

print(f'[修复] 共 {count} 个表格通过单元格层级设置三线表')
print('  - 首行单元格: top=1.5pt 粗线, bottom=0.5pt 细线')
print('  - 末行单元格: bottom=1.5pt 粗线')
print('  - 其它单元格: top/bottom=nil')
print('  - 所有单元格: left/right=nil')

doc.save(DST)
print(f'\n[OK] 保存到 {DST}')
