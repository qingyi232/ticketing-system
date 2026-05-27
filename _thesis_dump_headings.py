"""精确导出原 docx 所有段落的样式、加粗、字号、文本（前 80 字符）"""
from docx import Document
SRC = r"F:\26毕设单\单片机智慧养老家居\01bc55fa_rewritten_1771058712_修后论文(2).docx"
OUT = r"f:\26dan\票务系统二开\_thesis_paras.txt"
doc = Document(SRC)
with open(OUT, "w", encoding="utf-8") as f:
    for i, p in enumerate(doc.paragraphs):
        t = (p.text or "").strip()
        if not t and len(p.runs) == 0:
            continue
        b = ""
        sz = 0.0
        align = p.alignment
        for r in p.runs:
            if r.bold: b = "B"
            if r.font.size:
                ssz = r.font.size.pt if hasattr(r.font.size,'pt') else 0
                if ssz > sz: sz = ssz
        sname = p.style.name if p.style else ""
        meta = f"{b:1s}|{sz:5.1f}|{(sname[:6] if sname else ''):6s}"
        f.write(f"¶{i:04d} [{meta}] {t[:100]}\n")
print("OK", OUT)
