"""检视论文 - 输出到 utf-8 文件避免控制台编码问题"""
import sys, io, os, re
OUT = open(r"f:\26dan\票务系统二开\_thesis_report.txt", "w", encoding="utf-8")
def P(*a, **k):
    import builtins
    builtins.print(*a, file=OUT, **k)
from docx import Document
from docx.shared import Pt

SRC = r"F:\26毕设单\单片机智慧养老家居\01bc55fa_rewritten_1771058712_修后论文(2).docx"
doc = Document(SRC)

P("=== 关键词与摘要 ===")
for i, p in enumerate(doc.paragraphs):
    t = (p.text or "").strip()
    if "关键词" in t[:6] or "Keywords" in t[:10]:
        P(f"  ¶{i}: {t[:250]}")
    if t == "摘要" or t == "摘 要" or t == "Abstract":
        P(f"  摘要标题 ¶{i}: {t}")
        if i+1 < len(doc.paragraphs):
            P(f"  摘要正文 ¶{i+1}: {doc.paragraphs[i+1].text[:300]}")

P()
P("=== 用启发式识别标题（短文本 + 加粗 / 大字号）===")
HEAD_RE = re.compile(r"^\s*(\d+(\.\d+){0,3}|[一二三四五六七八九十]+章?|第\s*\d+\s*章|参考文献|致\s*谢|结论|附录|摘\s*要|Abstract)\s*")
PURE_TITLE_RE = re.compile(r"^\s*[一二三四五六七八九十]+\s*[、,，]\s*")

heads = []
for i, p in enumerate(doc.paragraphs):
    t = (p.text or "").strip()
    if not t or len(t) > 60:
        continue
    is_bold = False
    max_size = 0.0
    for r in p.runs:
        if r.bold:
            is_bold = True
        if r.font.size:
            sz = r.font.size.pt if hasattr(r.font.size, 'pt') else 0
            if sz > max_size:
                max_size = sz
    is_head = bool(HEAD_RE.match(t)) or (is_bold and len(t) <= 40) or max_size >= 14
    if is_head:
        heads.append((i, t, is_bold, max_size))

for i, t, b, sz in heads[:120]:
    flag = []
    if b: flag.append("B")
    if sz >= 14: flag.append(f"{sz:.0f}pt")
    P(f"  [¶{i:04d}] {('|'.join(flag)).ljust(8)} {t}")

P()
P(f"共识别 {len(heads)} 个候选标题段")

P()
P("=== 图片占位检查 ===")
img_cnt = 0
for p in doc.paragraphs:
    for r in p.runs:
        for c in r.element.iter():
            if c.tag.endswith('}drawing') or c.tag.endswith('}pict'):
                img_cnt += 1
                break
P(f"  内联图片/形状段落数: ~{img_cnt}")

P()
P("=== 章节首段（第N章N节）抽样 ===")
chapter_starters = []
for i, p in enumerate(doc.paragraphs):
    t = (p.text or "").strip()
    if re.match(r"^第\s*[一二三四五六七八九十0-9]+\s*章", t) or re.match(r"^\s*[1-9]\s+\S", t[:6]):
        chapter_starters.append((i, t[:80]))
for i, t in chapter_starters[:20]:
    P(f"  ¶{i}: {t}")
