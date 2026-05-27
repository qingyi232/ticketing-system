"""探测段落首行缩进 / 对齐方式 / 行距"""
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from docx import Document
from docx.oxml.ns import qn

SRC = r"F:\26毕设单\单片机智慧养老家居\01bc55fa_rewritten_1771058712_修后论文(2).docx"
doc = Document(SRC)


def get_para_props(p):
    pPr = p._element.find(qn('w:pPr'))
    if pPr is None:
        return {}
    res = {}
    ind = pPr.find(qn('w:ind'))
    if ind is not None:
        first = ind.get(qn('w:firstLine'))
        first_chars = ind.get(qn('w:firstLineChars'))
        left = ind.get(qn('w:left'))
        res['firstLine'] = first
        res['firstLineChars'] = first_chars
        res['left'] = left
    jc = pPr.find(qn('w:jc'))
    if jc is not None:
        res['align'] = jc.get(qn('w:val'))
    spacing = pPr.find(qn('w:spacing'))
    if spacing is not None:
        res['line'] = spacing.get(qn('w:line'))
        res['lineRule'] = spacing.get(qn('w:lineRule'))
    return res


# 抽样：原文正文段 + 我新插入段落
samples = [
    # 原文正文段
    ("原文正文1", "本系统采用分层架构的设计思想"),
    ("原文正文2", "MPU6050是InvenSense"),
    # 新插入段（占位段）
    ("新插入2.1", "STM32系列微控制器基于ARM"),
    ("新插入3.3", "技术可行性方面"),
    ("新插入4.1", "系统设计以"),
    ("新插入4.4", "本系统由感知层"),
    ("新插入4.5", "云平台采用OneNET"),
    ("新插入5.6", "本节给出系统硬件实物"),
    ("新插入7.6", "综合上述各项测试结果"),
    ("新插入8.3", "在现有工作基础上"),
]

print('=== 段落属性对比 ===')
for label, prefix in samples:
    found = False
    for p in doc.paragraphs:
        if p.text.strip().startswith(prefix):
            props = get_para_props(p)
            print(f'  {label:12s} "{prefix[:25]}..." -> {props}')
            found = True
            break
    if not found:
        print(f'  {label:12s} "{prefix[:25]}..." -> 未找到')
