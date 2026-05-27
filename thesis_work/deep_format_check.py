"""深度检查标题段和正文段的全部 XML 属性"""
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from lxml import etree

from docx import Document
from docx.oxml.ns import qn

doc = Document(r"F:\26毕设单\单片机智慧养老家居\01bc55fa_rewritten_1771058712_修后论文(2).docx")


def show_pPr_rPr(label, p):
    print(f'\n===== {label} =====')
    print(f'文本: {p.text[:50]!r}')
    pPr = p._element.find(qn('w:pPr'))
    if pPr is not None:
        print('--- pPr ---')
        print(etree.tostring(pPr, pretty_print=True).decode())
    else:
        print('(no pPr)')
    if p.runs:
        rPr = p.runs[0]._element.find(qn('w:rPr'))
        print('--- rPr (first run) ---')
        if rPr is not None:
            print(etree.tostring(rPr, pretty_print=True).decode())
        else:
            print('(no rPr)')


# 原文章节标题
for txt in ['1 绪论', '1.1 研究背景与意义', '1.1.1 社会背景']:
    for p in doc.paragraphs:
        if p.text.strip() == txt:
            show_pPr_rPr(f'原文 {txt}', p)
            break

# 我新插入的章节标题
for txt in ['2 相关技术与理论基础', '2.1 STM32嵌入式技术', '4.1 系统设计目标与原则']:
    for p in doc.paragraphs:
        if p.text.strip() == txt:
            show_pPr_rPr(f'新插入 {txt}', p)
            break

# 原文正文段
for p in doc.paragraphs:
    if p.text.strip().startswith('MPU6050是InvenSense'):
        show_pPr_rPr('原文正文段', p)
        break

# 我新插入的正文段
for p in doc.paragraphs:
    if p.text.strip().startswith('STM32系列微控制器基于ARM'):
        show_pPr_rPr('新插入正文段', p)
        break
