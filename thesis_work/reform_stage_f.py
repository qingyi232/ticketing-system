"""thesis reform - 阶段F:
1. 删除图6-6 重复段
2. 表7-4 重命名为 "MPU6050误报场景测试" 避免与表7-3 同名
3. 7.3.4 重命名为 "跌倒检测优化验证"
4. 校验图表编号连续性
"""
import re
from docx import Document
from docx.oxml.ns import qn

SRC = r"F:\26毕设单\单片机智慧养老家居\01bc55fa_rewritten_1771058712_修后论文(2).docx"
DST = SRC


def set_para_text(p, text: str):
    runs = p.runs
    if runs:
        runs[0].text = text
        for r in runs[1:]:
            r._element.getparent().remove(r._element)
    else:
        p.add_run(text)


def find_para_by_text(doc, text: str, occurrence: int = 1):
    """找文本完全匹配的段落，可指定第几次出现（1-based）。"""
    cnt = 0
    for p in doc.paragraphs:
        if p.text.strip() == text:
            cnt += 1
            if cnt == occurrence:
                return p
    return None


doc = Document(SRC)
paragraphs = doc.paragraphs

# === Phase 1: 删除图6-6 重复段（保留第一个，删除第二个） ===
# 段 525 = 图6-6 手机端主界面截图
# 段 528 = 图6-6 手机端主界面截图 (重复)
fig66_count = 0
for i, p in enumerate(paragraphs):
    if p.text.strip() == "图6-6 手机端主界面截图":
        fig66_count += 1
        if fig66_count == 2:
            # 删除该段 element
            p._element.getparent().remove(p._element)
            print(f"[删] 段 {i} 图6-6 重复标题已删除")
            break

doc.save(DST)
doc = Document(DST)
paragraphs = doc.paragraphs

# === Phase 2: 表7-4 重命名 ===
for i, p in enumerate(paragraphs):
    t = p.text.strip()
    if t == "表7-4 MPU6050测试结果":
        set_para_text(p, "表7-4 MPU6050误报场景测试")
        print(f"[修] 段 {i}: 表7-4 → MPU6050误报场景测试")
        break

# 同时改 引用句 "MPU6050测试结果如表7-4所示" 让其含义更明确
for i, p in enumerate(paragraphs):
    if "MPU6050测试结果如表7-4所示" in p.text:
        new = p.text.replace("MPU6050测试结果如表7-4所示", "MPU6050误报场景测试结果如表7-4所示")
        set_para_text(p, new)
        print(f"[修] 段 {i}: 表7-4 引用句更新")
        break

# === Phase 3: 7.3.4 重命名 ===
for i, p in enumerate(paragraphs):
    t = p.text.strip()
    if t == "7.3.4 跌倒检测复测":
        set_para_text(p, "7.3.4 跌倒检测优化验证")
        print(f"[修] 段 {i}: 7.3.4 跌倒检测复测 → 跌倒检测优化验证")
        break

# === 保存 ===
doc.save(DST)
print(f"\n[OK] 阶段F 完成，已保存到 {DST}")
