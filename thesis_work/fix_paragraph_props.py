"""给新插入段落补齐段落级属性 (pPr):
- 章节标题段: 行距 line=400 rule=exact (20pt)
- 正文段: 首行缩进 2 字符 + align=left + 行距 20pt
- 图表标题段: align=center + 行距 20pt
"""
import sys, io
import re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC = r"F:\26毕设单\单片机智慧养老家居\01bc55fa_rewritten_1771058712_修后论文(2).docx"
DST = SRC

doc = Document(SRC)


def get_or_create_pPr(p):
    pPr = p._element.find(qn('w:pPr'))
    if pPr is None:
        pPr = OxmlElement('w:pPr')
        p._element.insert(0, pPr)
    return pPr


def set_ind(pPr, first_line='512', first_chars='200'):
    """添加/更新 ind 元素（首行缩进）"""
    ind = pPr.find(qn('w:ind'))
    if ind is None:
        ind = OxmlElement('w:ind')
        pPr.append(ind)
    ind.set(qn('w:firstLine'), first_line)
    ind.set(qn('w:firstLineChars'), first_chars)


def set_align(pPr, val):
    jc = pPr.find(qn('w:jc'))
    if jc is None:
        jc = OxmlElement('w:jc')
        pPr.append(jc)
    jc.set(qn('w:val'), val)


def set_spacing(pPr, line='400', rule='exact'):
    sp = pPr.find(qn('w:spacing'))
    if sp is None:
        sp = OxmlElement('w:spacing')
        pPr.append(sp)
    sp.set(qn('w:line'), line)
    sp.set(qn('w:lineRule'), rule)


# 新插入段落标记集
new_inserted_texts = set([
    "2 相关技术与理论基础",
    "2.1 STM32嵌入式技术",
    "2.2 传感器技术",
    "2.3 WiFi通信与MQTT协议",
    "2.4 OneNET物联网云平台",
    "2.5 Android移动开发技术",
    "3.3 可行性分析",
    "4.1 系统设计目标与原则",
    "4.4 系统模块划分",
    "4.5 数据库设计",
    "5.3.5 HC-SR501 人体红外传感器",
    "5.3.6 HLK-LD2410B 毫米波雷达",
    "5.6 硬件实物与连接图",
    "7.3 功能测试",
    "7.6 测试结论",
    "8.3 未来展望",
    "图6-8 数据滤波流程图",
    "图6-9 跌倒检测流程图",
])

# 这些是新插入段落附近的"正文段"。通过文本前缀判断（更稳）
new_body_prefixes = [
    "本章介绍本系统所涉及的关键技术与理论基础",
    "STM32系列微控制器基于ARM",
    "本系统涉及的关键传感器包括",
    "ESP8266是一款集成完整TCP/IP协议栈",
    "OneNET是中国移动推出的物联网开放平台",
    "本系统移动端基于uni-app跨平台框架",
    "技术可行性方面",
    "经济可行性方面",
    "应用可行性方面",
    "系统设计以\u201c安全可靠",
    "本系统由感知层",
    "云平台采用OneNET平台",
    "数据库E-R图主要表达",
    "HC-SR501是一款基于热释电效应",
    "HLK-LD2410B是一款24GHz",
    "本节给出系统硬件实物",
    "综合上述各项测试结果",
    "在现有工作基础上",
    "本文围绕跌倒检测准确率不足",
    "（1）提出多传感器融合的跌倒检测方案",
    "（2）设计中值+滑动平均组合滤波算法",
    "（3）构建硬件端+OneNET云平台",
]


def is_chapter_heading(text):
    return (re.match(r'^[1-9]\s+\S', text) is not None or
            re.match(r'^[1-9]\d?\.\d+(\.\d+)?\s+\S', text) is not None)


def is_fig_or_tab_caption(text):
    return (re.match(r'^图\d+\-\d+\s+\S', text) is not None or
            re.match(r'^表\d+\-\d+\s+\S', text) is not None)


fixed_heading = 0
fixed_body = 0
fixed_caption = 0

for p in doc.paragraphs:
    txt = p.text.strip()
    if not txt:
        continue
    
    is_new = txt in new_inserted_texts or any(txt.startswith(pref) for pref in new_body_prefixes)
    
    if is_new:
        pPr = get_or_create_pPr(p)
        if is_chapter_heading(txt):
            # 章节标题：行距 20pt，无首行缩进
            set_spacing(pPr, line='400', rule='exact')
            fixed_heading += 1
        elif is_fig_or_tab_caption(txt):
            # 图表标题：居中 + 行距 20pt
            set_align(pPr, 'center')
            set_spacing(pPr, line='400', rule='exact')
            fixed_caption += 1
        else:
            # 正文段：首行缩进 2 字符 + 行距 20pt + 左对齐
            set_ind(pPr, first_line='512', first_chars='200')
            set_align(pPr, 'left')
            set_spacing(pPr, line='400', rule='exact')
            fixed_body += 1

print(f"[修复] 章节标题段: {fixed_heading} 个")
print(f"[修复] 正文段: {fixed_body} 个")
print(f"[修复] 图表标题段: {fixed_caption} 个")

doc.save(DST)
print(f"\n[OK] 段落属性修复完成，已保存到 {DST}")
