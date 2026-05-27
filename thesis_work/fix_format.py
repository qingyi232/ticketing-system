"""修复格式问题：
1. 给所有新插入段落设置正确的字体/字号（与原文匹配）
   - 章号 (1, 2, ...): Times New Roman + 宋体, 15pt
   - 一级节 (1.1, 2.1, ...): Times New Roman + 宋体, 14pt
   - 二级节 (1.1.1, 1.1.2, ...): Times New Roman + 宋体, 12pt
   - 正文段: Times New Roman + 宋体, 12pt
2. 表格三线表完整重设（清理所有 cell 级 tcBorders，统一由 tblBorders 控制）
"""
import sys, io
import re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC = r"F:\26毕设单\单片机智慧养老家居\01bc55fa_rewritten_1771058712_修后论文(2).docx"
DST = SRC

doc = Document(SRC)


def set_run_format(run, en_font='Times New Roman', cn_font='宋体', size_pt=12, bold=False):
    """显式设置 run 的字体（中文 + 西文）+ 字号 + 粗体。"""
    run.font.name = en_font
    run.font.size = Pt(size_pt)
    run.bold = bold
    # 中文字体通过 w:rFonts 的 w:eastAsia 属性设置
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = OxmlElement('w:rFonts')
        rPr.append(rFonts)
    rFonts.set(qn('w:ascii'), en_font)
    rFonts.set(qn('w:hAnsi'), en_font)
    rFonts.set(qn('w:eastAsia'), cn_font)
    rFonts.set(qn('w:cs'), en_font)
    rFonts.set(qn('w:hint'), 'default')


def fix_para_format(p, size_pt=12, bold=False, cn_font='宋体'):
    """给段落每个 run 设置统一格式（Times New Roman + 指定中文字体）。"""
    if not p.runs:
        run = p.add_run("")
        runs = [run]
    else:
        runs = list(p.runs)
    for r in runs:
        set_run_format(r, size_pt=size_pt, bold=bold, cn_font=cn_font)


# ===== Phase 1: 修复段落格式 =====
# 段落分级规则：
# - "X 名称" (单数字 + 空格): 章号 → 15pt 加粗
# - "X.Y 名称": 一级节 → 14pt 加粗
# - "X.Y.Z 名称": 二级节 → 12pt 加粗
# - 其他段落: 正文 → 12pt 不加粗 (但只修复"无字体"的段，已有字体的不动)

new_paragraph_texts = set([
    # 第 2 章整章
    "2 相关技术与理论基础",
    "2.1 STM32嵌入式技术",
    "2.2 传感器技术",
    "2.3 WiFi通信与MQTT协议",
    "2.4 OneNET物联网云平台",
    "2.5 Android移动开发技术",
    # 3.3
    "3.3 可行性分析",
    # 4.1 / 4.4 / 4.5
    "4.1 系统设计目标与原则",
    "4.4 系统模块划分",
    "4.5 数据库设计",
    # 5.3.5 / 5.3.6 / 5.6
    "5.3.5 HC-SR501 人体红外传感器",
    "5.3.6 HLK-LD2410B 毫米波雷达",
    "5.6 硬件实物与连接图",
    # 7.3
    "7.3 功能测试",
    # 7.6
    "7.6 测试结论",
    # 8.3
    "8.3 未来展望",
    # 图标题
    "图6-8 数据滤波流程图",
    "图6-9 跌倒检测流程图",
])


def classify_para_level(text):
    """返回 (size_pt, bold, cn_font, is_chapter_heading) 元组。
    
    与原文一致：章节标题用 黑体；正文用 宋体；图表标题用 宋体 小五号。
    """
    text = text.strip()
    if re.match(r'^[1-9]\s+\S', text):  # "1 绪论"
        return (15, False, '黑体', True)
    if re.match(r'^[1-9]\d?\.\d+\.\d+\s+\S', text):  # "1.1.1 ..." (注意先匹配三层)
        return (12, False, '黑体', True)
    if re.match(r'^[1-9]\d?\.\d+\s+\S', text):  # "1.1 ..."
        return (14, False, '黑体', True)
    if re.match(r'^图\d+\-\d+\s+\S', text) or re.match(r'^表\d+\-\d+\s+\S', text):
        return (10, False, '宋体', False)  # 图表标题
    return (12, False, '宋体', False)  # 正文


fixed = 0
for p in doc.paragraphs:
    txt = p.text.strip()
    if not txt:
        continue
    # 检查该段落 run 是否已有显式字体
    has_font = False
    if p.runs:
        first_run = p.runs[0]
        if first_run.font.name or first_run.font.size:
            has_font = True

    # 三种情况强制重设：(a) 已知新插入段落 (b) 没字体的段 (c) 我们生成的图表标题（图6-8/6-9）
    is_new = txt in new_paragraph_texts
    should_fix = (not has_font) or is_new
    
    if should_fix:
        size_pt, bold, cn_font, _ = classify_para_level(txt)
        fix_para_format(p, size_pt=size_pt, bold=bold, cn_font=cn_font)
        fixed += 1

print(f"[修复段落] 共修复 {fixed} 个段落格式")

# 额外：扫描所有"新插入的章节标题段"，强制设置中文字体为黑体
# 因为之前一些段是用宋体设置的，需要改为黑体
extra_fixed = 0
for p in doc.paragraphs:
    txt = p.text.strip()
    if not txt:
        continue
    # 仅修复"新插入"的章节标题段
    if txt in new_paragraph_texts:
        size_pt, bold, cn_font, _ = classify_para_level(txt)
        fix_para_format(p, size_pt=size_pt, bold=False, cn_font=cn_font)
        extra_fixed += 1

print(f"[额外修复] 新插入章节标题强制黑体 {extra_fixed} 个")


# ===== Phase 2: 表格三线表彻底重设 =====
def reset_table_to_three_line(table):
    """彻底清除单元格内所有 tcBorders，统一用 tblBorders 控制。
    三线表规则：top=1.5pt, bottom=1.5pt, 表头下=0.75pt（用 trPr 不易实现，改用第一行单元格的 bottom）。
    """
    tbl = table._element
    tblPr = tbl.find(qn('w:tblPr'))
    if tblPr is None:
        tblPr = OxmlElement('w:tblPr')
        tbl.insert(0, tblPr)
    
    old_borders = tblPr.find(qn('w:tblBorders'))
    if old_borders is not None:
        tblPr.remove(old_borders)
    
    tblBorders = OxmlElement('w:tblBorders')
    border_settings = {
        'top':     {'val': 'single', 'sz': '18', 'space': '0', 'color': '000000'},
        'left':    {'val': 'nil'},
        'bottom':  {'val': 'single', 'sz': '18', 'space': '0', 'color': '000000'},
        'right':   {'val': 'nil'},
        'insideH': {'val': 'nil'},
        'insideV': {'val': 'nil'},
    }
    for bname, attrs in border_settings.items():
        b = OxmlElement(f'w:{bname}')
        for k, v in attrs.items():
            b.set(qn(f'w:{k}'), v)
        tblBorders.append(b)
    tblPr.append(tblBorders)
    
    rows = table.rows
    if not rows:
        return
    
    # 删除所有单元格的 tcBorders（让 tblBorders 起作用），唯独首行单元格的 bottom 加细线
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
            # 首行 (row_i==0) 的下边线：single 0.75pt
            # 其它行：所有边都 nil（让 tblBorders 控制外框）
            if row_i == 0:
                bottom = OxmlElement('w:bottom')
                bottom.set(qn('w:val'), 'single')
                bottom.set(qn('w:sz'), '8')
                bottom.set(qn('w:space'), '0')
                bottom.set(qn('w:color'), '000000')
                tcBorders.append(bottom)
                # 其余 nil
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


tables_fixed = 0
for tbl in doc.tables:
    reset_table_to_three_line(tbl)
    tables_fixed += 1

print(f"[修复表格] 共 {tables_fixed} 个表格重设为三线表")

# ===== 保存 =====
doc.save(DST)
print(f"\n[OK] 格式修复完成，已保存到 {DST}")
