"""精确定位所有含图片的段落"""
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn

doc = Document(r'F:\26毕设单\单片机智慧养老家居\01bc55fa_rewritten_1771058712_修后论文(2).docx')

print('=== 所有含 <w:drawing> 的段落 ===')
for i, p in enumerate(doc.paragraphs):
    # 检查段落 element 是否直接含 drawing 元素
    drawings = p._element.findall('.//' + qn('w:drawing'))
    if drawings:
        # 查找对应的图片标题段（通常紧邻其后）
        prev_text = doc.paragraphs[i-1].text.strip()[:30] if i > 0 else ''
        next_text = doc.paragraphs[i+1].text.strip()[:30] if i+1 < len(doc.paragraphs) else ''
        my_text = p.text.strip()[:30]
        print(f'[{i:4d}] {len(drawings)} drawing(s) | text:{my_text!r} | prev:{prev_text!r} | next:{next_text!r}')
