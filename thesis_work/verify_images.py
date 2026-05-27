"""对比备份文件和当前文件的图片/表格数量"""
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from docx import Document
import zipfile

src_path = r'F:\26毕设单\单片机智慧养老家居\01bc55fa_rewritten_1771058712_修后论文(2).docx'
bak_path = r'F:\26毕设单\单片机智慧养老家居\01bc55fa_rewritten_1771058712_修后论文(2)_备份_20260513_014121.docx'

print('=== 备份文件 vs 当前文件 图片/表格对比 ===\n')

for label, path in [('备份', bak_path), ('当前', src_path)]:
    doc = Document(path)
    
    inline_shapes_count = len(doc.inline_shapes)
    
    with zipfile.ZipFile(path) as z:
        media_files = [n for n in z.namelist() if n.startswith('word/media/')]
        embed_files = [n for n in z.namelist() if n.startswith('word/embeddings/')]
    
    table_count = len(doc.tables)
    
    print(f'[{label}]')
    print(f'  inline_shapes (内联图形): {inline_shapes_count}')
    print(f'  word/media/ (媒体文件): {len(media_files)} 个')
    for m in media_files:
        name = m.split('/')[-1]
        print(f'    - {name}')
    print(f'  word/embeddings/: {len(embed_files)} 个')
    print(f'  表格: {table_count}')
    print()

# 额外：检查 docx XML 中 drawing 标签数量（图片定位）
print('=== drawing 标签数量（图片引用，理论=媒体文件被引用次数） ===')
for label, path in [('备份', bak_path), ('当前', src_path)]:
    with zipfile.ZipFile(path) as z:
        with z.open('word/document.xml') as f:
            content = f.read().decode('utf-8', errors='ignore')
    drawing_count = content.count('<w:drawing>') 
    pic_count = content.count('<pic:pic')
    blip_count = content.count('<a:blip ')
    print(f'  [{label}] <w:drawing> 标签: {drawing_count} | <pic:pic> 标签: {pic_count} | <a:blip> 标签: {blip_count}')
