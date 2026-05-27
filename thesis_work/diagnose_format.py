"""诊断文档格式问题：
1. 检查每段的字体/字号/样式
2. 检查每个表格的边框设置（是否三线表）
3. 找出"格式异常"的段落（与多数不同）
"""
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn
from collections import Counter

SRC = r"F:\26毕设单\单片机智慧养老家居\01bc55fa_rewritten_1771058712_修后论文(2).docx"

doc = Document(SRC)


def get_para_format(p):
    """提取段落第一个 run 的格式特征"""
    if not p.runs:
        return ('-', '-', '-')
    r = p.runs[0]
    font = r.font
    size = font.size.pt if font.size else None
    name = font.name or '-'
    bold = font.bold
    return (name, size, bool(bold))


# Phase 1: 段落格式分布
fmt_counter = Counter()
for p in doc.paragraphs:
    fmt = get_para_format(p)
    fmt_counter[fmt] += 1

print('=== 段落格式分布 (前 15 个) ===')
for fmt, cnt in fmt_counter.most_common(15):
    print(f'  {fmt}: {cnt}')

print()
print('=== 没有 run 的空段 ===')
empty_count = sum(1 for p in doc.paragraphs if not p.runs)
print(f'  数量: {empty_count}')

print()
print('=== 表格边框诊断 ===')
for i, table in enumerate(doc.tables):
    tbl = table._element
    tblPr = tbl.find(qn('w:tblPr'))
    tblBorders = tblPr.find(qn('w:tblBorders')) if tblPr is not None else None
    if tblBorders is None:
        print(f'  表 {i}: [无 tblBorders] rows={len(table.rows)}, cols={len(table.columns)}')
        continue
    borders = {}
    for child in tblBorders:
        tag = child.tag.split('}')[-1]
        val = child.get(qn('w:val'))
        sz = child.get(qn('w:sz'))
        borders[tag] = f'{val}/{sz}'
    print(f'  表 {i}: rows={len(table.rows)} borders={borders}')

# Phase 2: 新插入的段落识别
# 我们插入的段落 typically 段落属性少
# 让我看一下"3.3 可行性分析"等新插入段的格式
print()
print('=== 部分新插入段落 / 新章节标题段格式抽样 ===')
sample_texts = [
    "2 相关技术与理论基础",
    "2.1 STM32嵌入式技术",
    "3.3 可行性分析",
    "4.1 系统设计目标与原则",
    "4.5 数据库设计",
    "5.6 硬件实物与连接图",
    "7.3 功能测试",
    "7.6 测试结论",
    "8.3 未来展望",
    "图6-8 数据滤波流程图",
    "图6-9 跌倒检测流程图",
]

for txt in sample_texts:
    for p in doc.paragraphs:
        if p.text.strip() == txt:
            fmt = get_para_format(p)
            print(f'  [{txt[:35]:35s}] {fmt}')
            break
    else:
        print(f'  [{txt[:35]:35s}] 未找到')

print()
print('=== 对比：原文已有章节标题段的格式 (作为基准) ===')
base_texts = [
    "1 绪论",
    "1.1 研究背景与意义",
    "1.1.1 社会背景",
    "3 系统需求分析",
    "5 系统硬件设计",
]
for txt in base_texts:
    for p in doc.paragraphs:
        if p.text.strip() == txt:
            fmt = get_para_format(p)
            print(f'  [{txt[:35]:35s}] {fmt}')
            break
    else:
        print(f'  [{txt[:35]:35s}] 未找到')
