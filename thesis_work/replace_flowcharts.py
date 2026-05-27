"""替换/插入 3 张流程图到文档"""
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from docx import Document
from docx.shared import Cm, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC = r"F:\26毕设单\单片机智慧养老家居\01bc55fa_rewritten_1771058712_修后论文(2).docx"
DST = SRC

FIG_MAIN  = r"f:\26dan\票务系统二开\thesis_work\fig_out\fig_main_program.png"
FIG_FALL  = r"f:\26dan\票务系统二开\thesis_work\fig_out\fig_fall_detection.png"
FIG_FILTER= r"f:\26dan\票务系统二开\thesis_work\fig_out\fig_filter.png"


def find_para_by_text(doc, text: str, occurrence: int = 1):
    cnt = 0
    for p in doc.paragraphs:
        if p.text.strip() == text:
            cnt += 1
            if cnt == occurrence:
                return p
    return None


def make_picture_paragraph(doc, image_path, width_cm=12):
    """添加一张图片段（在文档末尾），返回该段。"""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    run.add_picture(image_path, width=Cm(width_cm))
    return p


def make_caption_paragraph(doc, text: str):
    """添加图题段（在文档末尾），返回该段。"""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.font.size = Pt(10)
    return p


doc = Document(SRC)

# ============ 1. 替换 图4-2 主程序流程图 ============
# 段 243 含原图，段 244 是 "图4-2 主程序流程图" 标题
paragraphs = doc.paragraphs
orig_img_para = None
caption_para = None
for i, p in enumerate(paragraphs):
    if p.text.strip() == "图4-2 主程序流程图":
        caption_para = p
        # 找前面含 drawing 的段
        for j in range(i-1, max(0, i-5), -1):
            drawings = paragraphs[j]._element.findall('.//' + qn('w:drawing'))
            if drawings:
                orig_img_para = paragraphs[j]
                break
        break

if orig_img_para is not None and caption_para is not None:
    # 添加新图片段到文档末尾
    new_pic_para = make_picture_paragraph(doc, FIG_MAIN, width_cm=13)
    # 移动到原图段位置之前
    orig_img_para._element.addprevious(new_pic_para._element)
    # 删除原图段
    orig_img_para._element.getparent().remove(orig_img_para._element)
    print("[替换] 图4-2 主程序流程图 已替换为新版本")
else:
    print("[警告] 未找到图4-2 主程序流程图原图")

doc.save(DST)
doc = Document(DST)

# ============ 2. 在 6.3 节末尾插入数据滤波流程图 ============
# 6.3 节标题段 → 段中间内容 → 6.4 节标题前插入新图
p_64 = find_para_by_text(doc, "6.4 跌倒检测算法设计")
if p_64 is not None:
    # 添加新图片段
    new_pic_para = make_picture_paragraph(doc, FIG_FILTER, width_cm=10)
    p_64._element.addprevious(new_pic_para._element)
    # 添加图题
    new_caption = make_caption_paragraph(doc, "图6-8 数据滤波流程图")
    p_64._element.addprevious(new_caption._element)
    print("[插入] 图6-8 数据滤波流程图 已插入到 6.3 节末尾")
else:
    print("[警告] 未找到 6.4 标题段")

doc.save(DST)
doc = Document(DST)

# ============ 3. 在 6.4 节中插入跌倒检测流程图 ============
# 找 "跌倒检测的核心代码如下" 段 之前的位置（即先讲算法、再上代码）
p_65 = find_para_by_text(doc, "6.5 MQTT数据上传程序")

# 找 6.4 内最后一个非代码段（"跌倒检测的核心代码如下"）之前的合适位置
target = None
for p in doc.paragraphs:
    if "跌倒检测的核心代码" in p.text:
        target = p
        break

if target is None:
    target = p_65  # fallback

if target is not None:
    new_pic_para = make_picture_paragraph(doc, FIG_FALL, width_cm=10)
    target._element.addprevious(new_pic_para._element)
    new_caption = make_caption_paragraph(doc, "图6-9 跌倒检测流程图")
    target._element.addprevious(new_caption._element)
    print("[插入] 图6-9 跌倒检测流程图 已插入到 6.4 节内")
else:
    print("[警告] 未找到 6.4 节内合适位置")

doc.save(DST)
print(f"\n[OK] 流程图替换完成，已保存到 {DST}")
