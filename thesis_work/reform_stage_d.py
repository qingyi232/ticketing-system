"""thesis reform - 阶段D:
1. 第 2 章对称交换（标题序列翻转）
2. 物理移动 3.4 节到 3.3 之后
3. 物理移动 6.2.2/6.2.3 子节到 6.3 之前（让 6.2 节子节聚集在一起）
4. 插入 5.3.5 HC-SR501 + 5.3.6 HLK-LD2410B 占位
5. 插入 7.3 功能测试 顶级标题
"""
import re
from copy import deepcopy
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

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


def swap_text(paragraphs, i, j):
    t1 = paragraphs[i].text
    t2 = paragraphs[j].text
    set_para_text(paragraphs[i], t2)
    set_para_text(paragraphs[j], t1)


def insert_para_before_element(target_p, text: str):
    new_p_xml = OxmlElement('w:p')
    if text:
        new_r = OxmlElement('w:r')
        new_t = OxmlElement('w:t')
        new_t.text = text
        new_t.set(qn('xml:space'), 'preserve')
        new_r.append(new_t)
        new_p_xml.append(new_r)
    target_p._element.addprevious(new_p_xml)
    return new_p_xml


def find_para_by_text(doc, text: str):
    for p in doc.paragraphs:
        if p.text.strip() == text:
            return p
    return None


doc = Document(SRC)
paragraphs = doc.paragraphs

# === Phase 1: 第 2 章对称交换 ===
# 当前: 171=2.5标题, 172=2.5内容, ..., 181=2标题, 182=2引言
# 期望: 171=2标题, 172=2引言, 173=2.1标题, 174=2.1内容, ..., 181=2.5标题, 182=2.5内容
swap_pairs = [
    (171, 181), (172, 182),
    (173, 179), (174, 180),
    (175, 177), (176, 178),
]
for a, b in swap_pairs:
    swap_text(paragraphs, a, b)
print(f"[修] 第 2 章对称交换 {len(swap_pairs)} 对")

# 保存中间结果（让 paragraphs 重新加载）
doc.save(DST)
doc = Document(DST)
paragraphs = doc.paragraphs

# === Phase 2: 物理移动 3.4 节到 3.3 之后 ===
# 3.4 节段位（基于扫描）: 段 192~204 (整个 3.4 章节包括标题 + 用例描述)
# 目标：移到 "4 系统总体设计" 段（段 213）之前
# 实际上正确位置是 3.3 节最后一段之后、4 章之前 → 即 213 之前

p_4_main = find_para_by_text(doc, "4 系统总体设计")
if p_4_main is None:
    print("[错] 未找到 '4 系统总体设计' 段")
else:
    # 收集 3.4 节段元素（192~204）
    paragraphs = doc.paragraphs
    elements_to_move = [paragraphs[i]._element for i in range(192, 205)]
    for elem in elements_to_move:
        p_4_main._element.addprevious(elem)
    print(f"[移动] 3.4 节 13 段已移到 '4 系统总体设计' 之前")

doc.save(DST)
doc = Document(DST)
paragraphs = doc.paragraphs

# === Phase 3: 物理移动 6.2.2/6.2.3 子节到 6.3 之前 ===
# 用文本定位
p_63 = find_para_by_text(doc, "6.3 数据采集与滤波算法")
p_622 = find_para_by_text(doc, "6.2.2 显示与报警控制")
p_623_main = find_para_by_text(doc, "6.2.3 主程序")
p_64 = find_para_by_text(doc, "6.4 跌倒检测算法设计")
p_65 = find_para_by_text(doc, "6.5 MQTT数据上传程序")
p_66 = find_para_by_text(doc, "6.6 云平台功能设计")

# 6.2.2 节范围：从 p_622 开始到 6.5 标题之前
# 6.2.3 节范围：从 p_623_main 开始到 6.6 标题之前
# 这样定位有依赖关系，需要小心

# 找 6.2.2 节的所有段元素
if p_622 and p_65 and p_63:
    body = p_622._element.getparent()
    # 收集 6.2.2 节段（从 p_622 到 p_65 之前）
    current = p_622._element
    section_622_elems = []
    while current is not None and current != p_65._element:
        section_622_elems.append(current)
        current = current.getnext()

    # 把它们移到 p_63 之前
    for elem in section_622_elems:
        p_63._element.addprevious(elem)
    print(f"[移动] 6.2.2 节 {len(section_622_elems)} 段已移到 6.3 之前")

doc.save(DST)
doc = Document(DST)

# 再处理 6.2.3 节
p_63 = find_para_by_text(doc, "6.3 数据采集与滤波算法")
p_623_main = find_para_by_text(doc, "6.2.3 主程序")
p_66 = find_para_by_text(doc, "6.6 云平台功能设计")

if p_623_main and p_66 and p_63:
    current = p_623_main._element
    section_623_elems = []
    while current is not None and current != p_66._element:
        section_623_elems.append(current)
        current = current.getnext()

    for elem in section_623_elems:
        p_63._element.addprevious(elem)
    print(f"[移动] 6.2.3 节 {len(section_623_elems)} 段已移到 6.3 之前")

doc.save(DST)
doc = Document(DST)

# === Phase 4: 在 5.3.4 MPU6050 节后插入 5.3.5 HC-SR501 + 5.3.6 HLK-LD2410B ===
# 在 "5.4 通信与显示模块设计" 段之前插入
p_54 = find_para_by_text(doc, "5.4 通信与显示模块设计")
if p_54:
    insert_5_3_extra = [
        "5.3.5 HC-SR501 人体红外传感器",
        "HC-SR501是一款基于热释电效应的被动式人体红外感应模块。模块工作电压4.5~20V，输出高低电平（高电平3.3V），探测范围约7米、感应角度约120°，具有触发模式与重复触发模式可选，并设有延时和距离调节电位器。本系统将HC-SR501部署在主要活动区域，用作\u201c人体在场\u201d辅助判断，与毫米波雷达进行融合，提升跌倒检测在静止状态下的可靠性。",
        "5.3.6 HLK-LD2410B 毫米波雷达",
        "HLK-LD2410B是一款24GHz调频连续波（FMCW）毫米波雷达模块，具备非接触感知人体距离、运动状态与微小生命体征的能力，对环境光照、衣物遮挡等不敏感，且不存在可穿戴设备的佩戴负担与摄像头的隐私争议。模块通信接口为UART（默认256000bps），支持目标距离、运动能量值、静止能量值等多种参数输出。本系统利用该雷达数据进行非接触式跌倒检测：当人体重心快速下降超过50cm、速度大于100cm/s且持续时间小于1秒时判定为疑似跌倒，再经过5秒二次校验后触发告警。",
    ]
    for txt in insert_5_3_extra:
        new_p_xml = OxmlElement('w:p')
        new_r = OxmlElement('w:r')
        new_t = OxmlElement('w:t')
        new_t.text = txt
        new_t.set(qn('xml:space'), 'preserve')
        new_r.append(new_t)
        new_p_xml.append(new_r)
        p_54._element.addprevious(new_p_xml)
    print(f"[插入] 5.3.5 + 5.3.6 共 {len(insert_5_3_extra)} 段")

doc.save(DST)
doc = Document(DST)

# === Phase 5: 在 7.3.1 之前插入 "7.3 功能测试" 顶级标题 ===
p_731 = find_para_by_text(doc, "7.3.1 温湿度监测测试")
if p_731:
    new_p_xml = OxmlElement('w:p')
    new_r = OxmlElement('w:r')
    new_t = OxmlElement('w:t')
    new_t.text = "7.3 功能测试"
    new_t.set(qn('xml:space'), 'preserve')
    new_r.append(new_t)
    new_p_xml.append(new_r)
    p_731._element.addprevious(new_p_xml)
    print("[插入] 7.3 功能测试 顶级标题")

# === 保存 ===
doc.save(DST)
print(f"\n[OK] 阶段D 完成，已保存到 {DST}")
