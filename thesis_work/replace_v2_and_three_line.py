"""1. 用 v2 流程图替换文档中 3 张图
2. 三线表标准线条粗细：顶/底 1.5pt（sz=12）+ 表头下 0.5pt（sz=4）
"""
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from docx import Document
from docx.shared import Cm
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.enum.text import WD_ALIGN_PARAGRAPH

SRC = r"F:\26毕设单\单片机智慧养老家居\01bc55fa_rewritten_1771058712_修后论文(2).docx"
DST = SRC

FIG_MAIN  = r"f:\26dan\票务系统二开\thesis_work\fig_out\fig_main_program.png"
FIG_FALL  = r"f:\26dan\票务系统二开\thesis_work\fig_out\fig_fall_detection.png"
FIG_FILTER= r"f:\26dan\票务系统二开\thesis_work\fig_out\fig_filter.png"


def find_para_by_text(doc, text: str):
    for p in doc.paragraphs:
        if p.text.strip() == text:
            return p
    return None


def replace_image_before_caption(doc, caption_text, new_image_path, width_cm=13):
    """找到指定标题段，把它前面那个含图片的段中的图片替换为新图片。"""
    # 一次取列表后通过 element id 比较，避免 Paragraph 对象不一致问题
    paragraphs = list(doc.paragraphs)
    caption_para = None
    cap_idx = -1
    for idx, p in enumerate(paragraphs):
        if p.text.strip() == caption_text:
            caption_para = p
            cap_idx = idx
            break
    if caption_para is None:
        print(f'[警告] 未找到标题 {caption_text}')
        return False
    
    img_para = None
    for j in range(cap_idx-1, max(0, cap_idx-5), -1):
        drawings = paragraphs[j]._element.findall('.//' + qn('w:drawing'))
        if drawings:
            img_para = paragraphs[j]
            break
    
    if img_para is None:
        print(f'[警告] 未在 {caption_text} 前找到图片段')
        return False
    
    # 在 img_para 位置插入新图片段，然后删除原图片段
    new_para = doc.add_paragraph()
    new_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    new_para.add_run().add_picture(new_image_path, width=Cm(width_cm))
    
    img_para._element.addprevious(new_para._element)
    img_para._element.getparent().remove(img_para._element)
    print(f'[替换] {caption_text} 的图片')
    return True


doc = Document(SRC)

# 替换 3 张流程图
replace_image_before_caption(doc, "图4-2 主程序流程图", FIG_MAIN, width_cm=13)
doc.save(DST); doc = Document(DST)
replace_image_before_caption(doc, "图6-8 数据滤波流程图", FIG_FILTER, width_cm=8)
doc.save(DST); doc = Document(DST)
replace_image_before_caption(doc, "图6-9 跌倒检测流程图", FIG_FALL, width_cm=10)
doc.save(DST); doc = Document(DST)


# 三线表标准粗细
def set_three_line_strict(table):
    """三线表标准：top/bottom = 1.5pt（sz=12），表头下 0.5pt（sz=4），其它 nil"""
    tbl = table._element
    tblPr = tbl.find(qn('w:tblPr'))
    if tblPr is None:
        tblPr = OxmlElement('w:tblPr')
        tbl.insert(0, tblPr)
    
    old_borders = tblPr.find(qn('w:tblBorders'))
    if old_borders is not None:
        tblPr.remove(old_borders)
    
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
    for row_i, row in enumerate(rows):
        for cell in row.cells:
            tcPr = cell._element.find(qn('w:tcPr'))
            if tcPr is None:
                tcPr = OxmlElement('w:tcPr')
                cell._element.insert(0, tcPr)
            old = tcPr.find(qn('w:tcBorders'))
            if old is not None:
                tcPr.remove(old)
            tcBorders = OxmlElement('w:tcBorders')
            if row_i == 0:
                bottom = OxmlElement('w:bottom')
                bottom.set(qn('w:val'), 'single')
                bottom.set(qn('w:sz'), '4')
                bottom.set(qn('w:space'), '0')
                bottom.set(qn('w:color'), '000000')
                tcBorders.append(bottom)
                for bname in ('top', 'left', 'right'):
                    b = OxmlElement(f'w:{bname}')
                    b.set(qn('w:val'), 'nil')
                    tcBorders.append(b)
            else:
                for bname in ('top', 'left', 'right', 'bottom'):
                    b = OxmlElement(f'w:{bname}')
                    b.set(qn('w:val'), 'nil')
                    tcBorders.append(b)
            tcPr.append(tcBorders)


tcount = 0
for tbl in doc.tables:
    set_three_line_strict(tbl)
    tcount += 1
print(f'[三线表] 共 {tcount} 个表，标准粗细：顶/底 1.5pt + 表头下 0.5pt')

doc.save(DST)
print(f'\n[OK] 流程图替换 + 三线表标准化 完成，已保存 {DST}')
