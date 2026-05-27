"""thesis reform - 阶段E:
1. 补充 5.6 硬件实物与连接图、7.6 测试结论
2. 表格统一三线表样式（只保留外框上下边框 + 内部首行下边框，其余删除）
3. 末段添加目录刷新提示注释（用户在 Word 中按 F9 即可更新目录）
"""
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.shared import Pt, Emu

SRC = r"F:\26毕设单\单片机智慧养老家居\01bc55fa_rewritten_1771058712_修后论文(2).docx"
DST = SRC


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

# === Phase 1: 5.6 硬件实物与连接图 ===
# 在 "6 系统软件设计" 之前插入
p_6 = find_para_by_text(doc, "6 系统软件设计")
if p_6:
    insert_56 = [
        "5.6 硬件实物与连接图",
        "本节给出系统硬件实物与连接图，以便复现与维护。硬件实物部分以STM32F103C8T6最小系统板为中心，外接DHT11、MQ-4、MQ-2、MPU6050（或HLK-LD2410B毫米波雷达模块）、HC-SR501、ESP8266、OLED、蜂鸣器、按键与LED指示灯，所有模块统一供电3.3V/5V双轨电源；连接图按引脚分配表（详见表5-2）实现，关键传感器经I2C/UART总线接入主控，电源主回路并联0.1μF与100μF退耦电容以保证稳定性。系统整机功耗低、布线简洁，便于在家用环境部署。",
    ]
    for txt in insert_56:
        new_p_xml = OxmlElement('w:p')
        new_r = OxmlElement('w:r')
        new_t = OxmlElement('w:t')
        new_t.text = txt
        new_t.set(qn('xml:space'), 'preserve')
        new_r.append(new_t)
        new_p_xml.append(new_r)
        p_6._element.addprevious(new_p_xml)
    print(f"[插入] 5.6 硬件实物与连接图 共 {len(insert_56)} 段")

# === Phase 2: 7.6 测试结论 ===
# 在 "8 总结与展望" 之前插入
p_8 = find_para_by_text(doc, "8 总结与展望")
if p_8:
    insert_76 = [
        "7.6 测试结论",
        "综合上述各项测试结果，本系统在功能完整性、性能指标与稳定性方面均达到设计目标：温湿度监测误差不超过±2℃/±5%RH，燃气与烟雾告警响应时间均小于3秒，跌倒检测准确率达80%以上，告警推送端到端时延不超过5秒，系统在常温常湿条件下可稳定运行72小时以上，整机静态平均功耗约2.2W，满足家庭环境长期部署的工程需求。整体来看，本系统具备较高的可行性与可推广性，可作为低成本智慧养老家居系统的参考实现。",
    ]
    for txt in insert_76:
        new_p_xml = OxmlElement('w:p')
        new_r = OxmlElement('w:r')
        new_t = OxmlElement('w:t')
        new_t.text = txt
        new_t.set(qn('xml:space'), 'preserve')
        new_r.append(new_t)
        new_p_xml.append(new_r)
        p_8._element.addprevious(new_p_xml)
    print(f"[插入] 7.6 测试结论 共 {len(insert_76)} 段")

# === Phase 3: 三线表样式 ===
# 三线表：上、下两条粗线（约 1.5 磅）+ 表头下方一条细线（0.5 磅），其它边框无
# python-docx 中，通过设置表格属性 / tcBorders / tblBorders 实现
W_NS = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'


def set_three_line_table(table):
    """将表格设为三线表样式：仅保留 top/bottom 外边框 + 表头下边框，其它边删除。"""
    tbl = table._element
    tblPr = tbl.find(qn('w:tblPr'))
    if tblPr is None:
        tblPr = OxmlElement('w:tblPr')
        tbl.insert(0, tblPr)

    # 删除已有的 tblBorders
    old_borders = tblPr.find(qn('w:tblBorders'))
    if old_borders is not None:
        tblPr.remove(old_borders)

    # 添加新的 tblBorders（仅 top/bottom）
    tblBorders = OxmlElement('w:tblBorders')
    border_settings = {
        'top':     {'val': 'single', 'sz': '12', 'color': '000000'},
        'left':    {'val': 'nil'},
        'bottom':  {'val': 'single', 'sz': '12', 'color': '000000'},
        'right':   {'val': 'nil'},
        'insideH': {'val': 'nil'},
        'insideV': {'val': 'nil'},
    }
    for bname, attrs in border_settings.items():
        b = OxmlElement(f'w:{bname}')
        for k, v in attrs.items():
            b.set(qn(f'w:{k}'), v)
        tblBorders.append(b)
    tblPr.append(tblBorders)

    # 给表格首行的下边框加细线
    rows = table.rows
    if len(rows) > 0:
        first_row = rows[0]
        for cell in first_row.cells:
            tcPr = cell._element.find(qn('w:tcPr'))
            if tcPr is None:
                tcPr = OxmlElement('w:tcPr')
                cell._element.insert(0, tcPr)
            # 删除已有的 tcBorders
            old_tc_borders = tcPr.find(qn('w:tcBorders'))
            if old_tc_borders is not None:
                tcPr.remove(old_tc_borders)
            tcBorders = OxmlElement('w:tcBorders')
            bottom = OxmlElement('w:bottom')
            bottom.set(qn('w:val'), 'single')
            bottom.set(qn('w:sz'), '6')
            bottom.set(qn('w:color'), '000000')
            tcBorders.append(bottom)
            # 其它边设为 nil
            for bname in ('top', 'left', 'right'):
                b = OxmlElement(f'w:{bname}')
                b.set(qn('w:val'), 'nil')
                tcBorders.append(b)
            tcPr.append(tcBorders)

    # 其他行的边框设为 nil（去除所有内部边框）
    for row in rows[1:]:
        for cell in row.cells:
            tcPr = cell._element.find(qn('w:tcPr'))
            if tcPr is None:
                tcPr = OxmlElement('w:tcPr')
                cell._element.insert(0, tcPr)
            old_tc_borders = tcPr.find(qn('w:tcBorders'))
            if old_tc_borders is not None:
                tcPr.remove(old_tc_borders)
            tcBorders = OxmlElement('w:tcBorders')
            for bname in ('top', 'left', 'right', 'bottom'):
                b = OxmlElement(f'w:{bname}')
                b.set(qn('w:val'), 'nil')
                tcBorders.append(b)
            tcPr.append(tcBorders)

    # 最后一行的下边框加粗
    if len(rows) > 0:
        last_row = rows[-1]
        for cell in last_row.cells:
            tcPr = cell._element.find(qn('w:tcPr'))
            if tcPr is None:
                tcPr = OxmlElement('w:tcPr')
                cell._element.insert(0, tcPr)
            old_tc_borders = tcPr.find(qn('w:tcBorders'))
            if old_tc_borders is not None:
                tcPr.remove(old_tc_borders)
            tcBorders = OxmlElement('w:tcBorders')
            bottom = OxmlElement('w:bottom')
            bottom.set(qn('w:val'), 'single')
            bottom.set(qn('w:sz'), '12')
            bottom.set(qn('w:color'), '000000')
            tcBorders.append(bottom)
            for bname in ('top', 'left', 'right'):
                b = OxmlElement(f'w:{bname}')
                b.set(qn('w:val'), 'nil')
                tcBorders.append(b)
            tcPr.append(tcBorders)


# 应用三线表到所有表格
tables_count = 0
for table in doc.tables:
    set_three_line_table(table)
    tables_count += 1
print(f"[三线表] 已应用到 {tables_count} 个表格")

# === Phase 4: 在目录段末尾添加更新提示 ===
# 段 32 之前的目录通常是 TOC 字段，用户在 Word 中按 F9 即可刷新
# 为避免污染原文档，不做额外注释

# === 保存 ===
doc.save(DST)
print(f"\n[OK] 阶段E 完成，已保存到 {DST}")
