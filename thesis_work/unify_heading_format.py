"""统一所有章节标题的格式与第一章对应级别一致。

模板：
- "1 绪论" 作为 一级标题 模板
- "1.1 研究背景与意义" 作为 二级标题 模板
- "1.1.1 社会背景" 作为 三级标题 模板

操作：对每个章节标题段（一/二/三级），完全克隆模板段的 pPr 和 rPr 内容。
"""
import sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from copy import deepcopy
from docx import Document
from docx.oxml.ns import qn

SRC = r"F:\26毕设单\单片机智慧养老家居\01bc55fa_rewritten_1771058712_修后论文(2).docx"
DST = SRC

doc = Document(SRC)


def find_para(doc, text):
    for p in doc.paragraphs:
        if p.text.strip() == text:
            return p
    return None


# 取三个模板
TEMPLATES = {}
TEMPLATES[1] = find_para(doc, "1 绪论")
TEMPLATES[2] = find_para(doc, "1.1 研究背景与意义")
TEMPLATES[3] = find_para(doc, "1.1.1 社会背景")

if not all(TEMPLATES.values()):
    raise SystemExit("模板段未找到，请确认 1 绪论 / 1.1 研究背景与意义 / 1.1.1 社会背景 段存在")


def classify_level(text):
    """返回章节标题层级 (1/2/3)，非标题返回 None"""
    text = text.strip()
    if re.match(r'^[1-9]\s+\S', text):
        return 1
    if re.match(r'^[1-9]\d?\.\d+\.\d+\s+\S', text):
        return 3
    if re.match(r'^[1-9]\d?\.\d+\s+\S', text):
        return 2
    return None


def clone_format_from_template(target_p, template_p):
    """把 template_p 的 pPr 完整克隆到 target_p；并把 template_p 的第一个 run 的 rPr 应用到 target_p 的每个 run。"""
    target_elem = target_p._element
    template_elem = template_p._element
    
    # 1. 替换 pPr
    target_pPr = target_elem.find(qn('w:pPr'))
    template_pPr = template_elem.find(qn('w:pPr'))
    if template_pPr is None:
        return False
    
    new_pPr = deepcopy(template_pPr)
    if target_pPr is not None:
        target_elem.replace(target_pPr, new_pPr)
    else:
        target_elem.insert(0, new_pPr)
    
    # 2. 把模板的 第一个 run 的 rPr 应用到 target 的每个 run
    template_runs = template_p.runs
    if not template_runs:
        return False
    template_rPr = template_runs[0]._element.find(qn('w:rPr'))
    if template_rPr is None:
        return False
    
    for run in target_p.runs:
        old_rPr = run._element.find(qn('w:rPr'))
        new_rPr = deepcopy(template_rPr)
        if old_rPr is not None:
            run._element.replace(old_rPr, new_rPr)
        else:
            run._element.insert(0, new_rPr)
    
    return True


# 遍历所有段，凡是章节标题段，按级别用模板克隆格式
unified = {1: 0, 2: 0, 3: 0}
for p in doc.paragraphs:
    txt = p.text.strip()
    if not txt:
        continue
    level = classify_level(txt)
    if level is None:
        continue
    # 跳过模板段自身
    if txt in ("1 绪论", "1.1 研究背景与意义", "1.1.1 社会背景"):
        continue
    
    template = TEMPLATES[level]
    if clone_format_from_template(p, template):
        unified[level] += 1

print(f"[一级标题] 统一 {unified[1]} 个")
print(f"[二级标题] 统一 {unified[2]} 个")
print(f"[三级标题] 统一 {unified[3]} 个")

doc.save(DST)
print(f"\n[OK] 章节标题格式统一完成，已保存到 {DST}")
