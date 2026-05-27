"""快速检视论文 docx 文档结构：标题层级、表格、图片占位"""
from docx import Document
import os, sys, json

SRC = r"F:\26毕设单\单片机智慧养老家居\01bc55fa_rewritten_1771058712_修后论文(2).docx"

if not os.path.exists(SRC):
    print(f"FILE_NOT_FOUND: {SRC}")
    sys.exit(1)

doc = Document(SRC)
print(f"FILE_SIZE: {os.path.getsize(SRC)} bytes")
print(f"PARAGRAPHS: {len(doc.paragraphs)}")
print(f"TABLES: {len(doc.tables)}")
print(f"SECTIONS: {len(doc.sections)}")
print()

print("=== 段落样式分布 ===")
style_count = {}
for p in doc.paragraphs:
    s = p.style.name if p.style else "(none)"
    style_count[s] = style_count.get(s, 0) + 1
for k, v in sorted(style_count.items(), key=lambda x: -x[1]):
    print(f"  {k}: {v}")

print()
print("=== 全部标题层级（按出现顺序）===")
heading_idx = 0
for i, p in enumerate(doc.paragraphs):
    sname = p.style.name if p.style else ""
    if "Heading" in sname or "标题" in sname or "Title" in sname:
        text = (p.text or "").strip()[:80]
        print(f"  [#{heading_idx:03d} ¶{i:04d}] {sname:14s} | {text}")
        heading_idx += 1

print()
print("=== 表格预览（前 3 张表的尺寸 + 首行）===")
for ti, t in enumerate(doc.tables[:8]):
    rows, cols = len(t.rows), len(t.columns)
    first_row = " | ".join((c.text or "").strip()[:18] for c in t.rows[0].cells) if t.rows else ""
    print(f"  表{ti+1}: {rows}x{cols}  首行: {first_row}")

print()
print("=== 检查模板词在正文中出现的次数（前 200 段抽样）===")
TEMPL_WORDS = ["随着", "目前", "近年来", "现如今", "在如今", "随着时代", "如今"]
hit_count = {w: 0 for w in TEMPL_WORDS}
for p in doc.paragraphs:
    for w in TEMPL_WORDS:
        if w in (p.text or ""):
            hit_count[w] += 1
for w, c in hit_count.items():
    print(f"  '{w}': {c} 次")

print()
print("=== 检查图表编号格式分布 ===")
import re
RE_DASH = re.compile(r"图\s*\d+\s*[-–—]\s*\d+")
RE_DOT  = re.compile(r"图\s*\d+\s*\.\s*\d+")
RE_TBL_DASH = re.compile(r"表\s*\d+\s*[-–—]\s*\d+")
RE_TBL_DOT  = re.compile(r"表\s*\d+\s*\.\s*\d+")
fig_dash, fig_dot, tbl_dash, tbl_dot = 0, 0, 0, 0
fig_dash_examples, fig_dot_examples = [], []
for p in doc.paragraphs:
    t = p.text or ""
    for m in RE_DASH.findall(t):
        fig_dash += 1
        if len(fig_dash_examples) < 5: fig_dash_examples.append(m)
    for m in RE_DOT.findall(t):
        fig_dot += 1
        if len(fig_dot_examples) < 5: fig_dot_examples.append(m)
    tbl_dash += len(RE_TBL_DASH.findall(t))
    tbl_dot += len(RE_TBL_DOT.findall(t))
print(f"  图X-Y 格式: {fig_dash} 次 例:{fig_dash_examples}")
print(f"  图X.Y 格式: {fig_dot} 次 例:{fig_dot_examples}")
print(f"  表X-Y 格式: {tbl_dash} 次")
print(f"  表X.Y 格式: {tbl_dot} 次")

print()
print("=== 检查关键词段落 ===")
for i, p in enumerate(doc.paragraphs):
    t = (p.text or "")
    if "关键词" in t[:6] or "Keywords" in t[:10] or "Key words" in t[:12]:
        print(f"  ¶{i}: {t[:200]}")

print()
print("=== 摘要起始位置 ===")
for i, p in enumerate(doc.paragraphs):
    t = (p.text or "").strip()
    if t == "摘要" or t == "摘 要" or t.startswith("摘要"):
        print(f"  摘要标题: ¶{i} | {t[:50]}")
        # 摘要正文取下一段
        if i + 1 < len(doc.paragraphs):
            abstract = doc.paragraphs[i+1].text or ""
            print(f"  摘要正文前 200 字: {abstract[:200]}")
        break
