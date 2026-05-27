"""探测图4-2附近段落"""
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document

doc = Document(r'F:\26毕设单\单片机智慧养老家居\01bc55fa_rewritten_1771058712_修后论文(2).docx')
paragraphs = doc.paragraphs

print('=== 图4-2 标题段周边 ===')
for i, p in enumerate(paragraphs):
    if '图4-2' in p.text and p.text.strip().startswith('图4-2'):
        for j in range(max(0, i-3), min(len(paragraphs), i+3)):
            t = paragraphs[j].text.strip()
            xml_str = paragraphs[j]._element.xml
            has_pic = ('drawing' in xml_str) or ('<pic:pic' in xml_str)
            flag = '[IMG]' if has_pic else '     '
            print(f'[{j:4d}] {flag} {t[:80]!r}')
        print('---')
        break

print()
print('=== 6.3 与 6.4 节段位 ===')
for i, p in enumerate(paragraphs):
    t = p.text.strip()
    if t in ('6.3 数据采集与滤波算法', '6.4 跌倒检测算法设计', '6.5 MQTT数据上传程序'):
        print(f'[{i:4d}] {t}')

print()
print('=== 6.3 节内容预览 (找出节末尾位置) ===')
in_63 = False
for i, p in enumerate(paragraphs):
    t = p.text.strip()
    if t == '6.3 数据采集与滤波算法':
        in_63 = True
        print(f'[{i:4d}] {t}')
        continue
    if t == '6.4 跌倒检测算法设计':
        print(f'[{i:4d}] {t}')
        break
    if in_63:
        print(f'[{i:4d}] {t[:80]!r}')

print()
print('=== 6.4 节内容预览 ===')
in_64 = False
for i, p in enumerate(paragraphs):
    t = p.text.strip()
    if t == '6.4 跌倒检测算法设计':
        in_64 = True
        print(f'[{i:4d}] {t}')
        continue
    if t == '6.5 MQTT数据上传程序':
        print(f'[{i:4d}] {t}')
        break
    if in_64:
        print(f'[{i:4d}] {t[:80]!r}')
