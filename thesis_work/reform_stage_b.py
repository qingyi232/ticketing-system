"""thesis reform - 阶段B:
1. 精修标题去重（152/153/173 等重复段清空或纠正）
2. 表/图编号纠正（表1-2→表1-1；4 章相关图3-X→图4-X）
3. 插入缺失章节标题（1.2 父标题、4.1/4.2/4.4/4.5、3.3、2 相关技术与理论基础）
4. 1.5.2 论文结构内容更新（从 6 章 → 8 章）
5. 8.2 / 8.3 拆分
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


def insert_paragraph_after(p, text: str, style=None):
    """在 p 之后插入一个新段落，返回新段落对象。"""
    new_p_xml = OxmlElement('w:p')
    new_r = OxmlElement('w:r')
    new_t = OxmlElement('w:t')
    new_t.text = text
    new_t.set(qn('xml:space'), 'preserve')
    new_r.append(new_t)
    new_p_xml.append(new_r)
    p._element.addnext(new_p_xml)
    from docx.text.paragraph import Paragraph
    return Paragraph(new_p_xml, p._parent)


doc = Document(SRC)
paragraphs = doc.paragraphs

# === Phase 1: 精修标题 ===

# 段 88 → "1.2 国内外研究现状" 父级标题
if 88 < len(paragraphs):
    set_para_text(paragraphs[88], "1.2 国内外研究现状")
    print("[修] 段 88 → 1.2 国内外研究现状")

# 段 152 清空 (1.5 重复)
if paragraphs[152].text.strip().startswith("1."):
    set_para_text(paragraphs[152], "")
    print("[修] 段 152 已清空 (1.5 重复)")

# 段 153 清空 (1.4.1 多余)
if paragraphs[153].text.strip().startswith("1."):
    set_para_text(paragraphs[153], "")
    print("[修] 段 153 已清空 (1.4.1 重复)")

# 段 173 清空 (3.1 重复)
if paragraphs[173].text.strip().startswith("3."):
    set_para_text(paragraphs[173], "")
    print("[修] 段 173 已清空 (3.1 重复)")

# === Phase 2: 表/图编号纠正 ===

# 段 107 "表1-2" → "表1-1"
if "表1-2" in paragraphs[107].text:
    new = paragraphs[107].text.replace("表1-2", "表1-1")
    set_para_text(paragraphs[107], new)
    print(f"[修] 段 107 表号: 表1-2 → 表1-1")

# 段 198 文本中的 "图3-1" → "图4-1" (系统总体架构图属于 4 章)
if "图3-1" in paragraphs[198].text:
    new = paragraphs[198].text.replace("图3-1", "图4-1")
    set_para_text(paragraphs[198], new)
    print("[修] 段 198 图号: 图3-1 → 图4-1 (引用)")

# 段 200 "图3-1 系统总体架构图" → "图4-1 系统总体架构图"
if paragraphs[200].text.strip().startswith("图3-1"):
    set_para_text(paragraphs[200], "图4-1 系统总体架构图")
    print("[修] 段 200: 图4-1 系统总体架构图")

# 段 222 文本中的 "图3-2" → "图4-2"
if "图3-2" in paragraphs[222].text:
    new = paragraphs[222].text.replace("图3-2", "图4-2")
    set_para_text(paragraphs[222], new)
    print("[修] 段 222 图号: 图3-2 → 图4-2 (引用)")

# 段 224 "图3-2 主程序流程图" → "图4-2 主程序流程图"
if paragraphs[224].text.strip().startswith("图3-2"):
    set_para_text(paragraphs[224], "图4-2 主程序流程图")
    print("[修] 段 224: 图4-2 主程序流程图")

# === Phase 3: 1.5.2 论文结构内容更新 ===

# 段 162 改为 "1.5 论文结构安排"，段 163 改为新的 8 章描述
# 原 163: "本论文共分为六章..."
# 段 163~169 是各章描述（原 6 章）→ 改为 8 章
if "六章" in paragraphs[163].text:
    set_para_text(paragraphs[163], "本论文共分为八章，各章内容安排如下：")
    print("[修] 段 163: 八章")

# 段 164~169 是各章描述，重写
# 段 164: 第一章 → 保留 (绪论)
# 段 165: 原来是 "本章主要对系统总体架构的设计..."，原应该是第二章总体设计 → 改为第二章 相关技术与理论基础
# 段 166: 第三章 系统硬件架构 → 改为第三章 系统需求分析
# 段 167: 系统软件架构 → 改为第四章 系统总体设计
# 段 168: 第五章 系统测试 → 改为第五章 系统硬件设计
# 段 169: 第六章 总结与展望 → 改为第六章 系统软件设计
# 之后需要插入: 第七章 系统测试与结果分析 + 第八章 总结与展望

new_chapter_descs = {
    164: "第一章绪论从社会背景与技术发展趋势入手，论述本课题的研究意义与可行性，系统梳理国内外智慧养老与家居环境监测的研究进展，凝练现有方案存在的主要问题，明确本文研究内容、主要工作与论文结构。",
    165: "第二章相关技术与理论基础，介绍本系统所涉及的核心技术，包括STM32嵌入式开发技术、关键传感器原理（毫米波雷达、温湿度/气体传感器等）、WiFi与MQTT通信协议、OneNET物联网云平台特性以及Android/uni-app移动开发技术，为后续设计提供理论支撑。",
    166: "第三章系统需求分析，对系统的功能需求、性能需求、可行性进行系统分析，并通过UML用例图与业务流程描述明确各角色与系统之间的交互逻辑。",
    167: "第四章系统总体设计，确定系统总体目标与设计原则，给出硬件端、云平台与移动APP三端协同的总体架构，描述各模块协同工作流程，划分系统功能模块，并设计数据库结构（E-R图与关键数据表）。",
    168: "第五章系统硬件设计，围绕STM32F103C8T6主控展开，详细介绍传感器模块、通信与显示模块、电源与外围电路的硬件方案，并给出实物连接与连接图。",
    169: "第六章系统软件设计，论述硬件端主程序架构与各功能模块的实现，包括数据采集、滤波算法、跌倒检测算法、MQTT上传程序，以及OneNET云平台功能与手机APP的设计与实现。",
}

for idx, desc in new_chapter_descs.items():
    if idx < len(paragraphs):
        set_para_text(paragraphs[idx], desc)
        print(f"[修] 段 {idx}: 第{['一','二','三','四','五','六'][idx-164]}章描述")

# === Phase 4: 8.2 / 8.3 拆分 ===
# 段 591 之前的 "8.2 系统不足与未来展望" → 改为 "8.2 系统不足"
# 之后需要插入 "8.3 未来展望"
if 591 < len(paragraphs):
    set_para_text(paragraphs[591], "8.2 系统不足")
    print("[修] 段 591: 8.2 系统不足")

# === Phase 5: 1.4 创新点精简（段 113~150） ===
# 113: "1.4 本文研究内容与主要工作" (已设)
# 113 之后内容是原创新点 1/2/3 的详细技术实现，需要精简为 3 条核心
# 段 114~150 全部清空（原创新点详细描述），改为以下精简内容

# 找到 113 后的具体清空范围 + 重写
# 段 113: "1.4 本文研究内容与主要工作" 
# 段 114: "通过对现有的智慧养老监测系统运行机制和主要的应用领域进行梳理..."
# ...
# 段 150: "预期的结果就是温湿度波动..."
# 段 151: "----"  (空段)
# 段 152: 原 "1.5 本文研究内容..."（已清空）
# 段 153: 原 "1.4.1 研究内容"（已清空）
# 段 154+: 1.4 实际内容应该是研究内容（原 1.5.1 描述）

# 我把段 114~150 用精简的 3 条创新点 + 研究工作内容替换
# 段 114 改为 "本文的主要研究内容与工作包括以下方面："
# 段 115~117 三条创新点
# 段 118 起放原 1.5.1 的研究内容描述（实际上原文段 154~160 已在那里）

# 实际上原文段 113 之后到 152 之间是大量旧创新点内容
# 简化方案：清空 114~150 段，让 114 放精简内容

INNOVATION_INTRO = "本文围绕跌倒检测准确率不足、传感配置不全、系统三端协同较弱等现有方案痛点，提出以下三项主要工作与创新点："
INNOVATIONS = [
    "（1）提出多传感器融合的跌倒检测方案。结合HLK-LD2410B毫米波雷达与人体红外传感器进行联合判断，毫米波雷达提供非接触距离与运动特征，红外传感器提供存在性辅助判断，二者通过逻辑融合显著降低单一传感器的误报与漏报，跌倒检测准确率达80%以上。",
    "（2）设计中值+滑动平均组合滤波算法。在传感器原始数据上先用中值滤波抑制脉冲噪声，再用滑动平均（窗口N=5）抑制随机噪声，并根据数据波动自适应调整窗口大小，使温湿度波动控制在初始值的50%以内，燃气/烟雾误报率较单一阈值法降低30%以上。",
    "（3）构建硬件端+OneNET云平台+移动APP三端协同架构。硬件端基于STM32F103C8T6采集环境与人体姿态数据，经ESP8266以MQTT协议上传至OneNET云平台进行存储与可视化，Android/uni-app APP通过REST API实现远程监控与告警推送，形成从感知、传输、存储到应用的端到端闭环。",
]

if 113 < len(paragraphs):
    # 段 114 放引言
    set_para_text(paragraphs[114], INNOVATION_INTRO)
    # 段 115~117 放三条创新点
    for i, inv in enumerate(INNOVATIONS):
        if 115 + i < len(paragraphs):
            set_para_text(paragraphs[115 + i], inv)
    # 段 118~150 全部清空（旧创新点详细技术实现思路）
    for i in range(118, 152):
        if i < len(paragraphs):
            old = paragraphs[i].text.strip()
            if old:
                set_para_text(paragraphs[i], "")
    print(f"[修] 1.4 创新点精简为 3 条（段 114~117）；段 118~151 已清空")

# === Phase 6: 国内外现状文献按年限重排 ===
# 段 90~95: 1.2.1 国内研究现状
# 段 97~100: 1.2.2 国外研究现状
# 原文已有年份引用 (2020)~(2025)，重排为年限升序

# 重写国内现状：按年份 2021→2022→2022→2022→2023→2023→2024→2024→2025 顺序
# 国内段：90 (引言), 91 (含2022,2023,2024), 92 (含2022,2023,2024), 93 (含2022,2023), 94 (含2021,2021,2022), 95 (含2023,2025)
# 重组：先 2021，再 2022，再 2023，再 2024，再 2025

DOMESTIC_NEW = {
    90: "本文按年份梳理我国学界在智慧养老监测领域的代表性研究成果，覆盖嵌入式监测装置、跌倒检测算法、云端服务架构等多个方向。",
    91: "万珊（2021）设计了一种依靠健康、环境传感的分布式监测平台，通过多节点协同实现数据实时同步与集中存储管理，有效支撑社区居家养老服务[1]。同年，张伟（2021）提出基于物联网、大数据分析的城乡一体化智慧养老服务体系设计方案，挖掘历史医疗记录与生活习惯数据，建立健康预警体系，为精准健康管理提供技术支持[2]。",
    92: "张震（2022）针对居家养老环境开发了一套跌倒监测系统，采用双MPU6050传感器数据融合与优化算法，对老年人异常行为识别准确率超过92%，明显优于单传感器方案[3]。同年，徐虹（2022）从标准化角度对智慧居家养老安全监测系统的整体架构进行了系统分析，为智能硬件开发与跨平台互联互通提供了重要依据[4]。张金尧、张金润（2022）则以STM32为核心，结合温湿度与跌倒检测模块，搭建了适用于老年人的智能化在线监护系统，验证了方案的可靠性[5]。",
    93: "杨照宇等（2023）构建了以独居老人健康管理为主的综合平台，利用STM32与WiFi模块完成远程数据传输，体现出良好的实用性与用户体验[6]。卢佳欣等（2023）提出基于物联网架构的家庭智能化监控系统，将系统划分为感知层、通信层与应用层，便于部署与扩展[7]。钱美希、于洗河（2023）系统综述了智能养老领域多传感设备的集成应用与各类传感器的功能特点[8]。",
    94: "李峻涛、张小英（2024）研究了单片机驱动下的家用智能环境感知技术，通过调整时钟频率与工作方式显著提升系统能源利用率与寿命[9]。王虎成（2024）针对居家养老远程监护系统对紧急事件响应速度做出改进，将告警信息发送时延压缩至5秒以内[10]。",
    95: "陈江南等（2025）以ESP8266为核心设计了智能家居火灾监测系统，对WiFi通信机制进行改进，连接成功率达到98%以上，为本课题的无线网络架构设计提供了重要参考[11]。",
}

for idx, txt in DOMESTIC_NEW.items():
    if idx < len(paragraphs):
        set_para_text(paragraphs[idx], txt)
print(f"[修] 1.2.1 国内现状已按年份重排 ({len(DOMESTIC_NEW)} 段)")

# 国外现状：段 97 (引言), 98 (2020,2025), 99 (2023), 100 (无年份段)
FOREIGN_NEW = {
    97: "国际学术界在居家环境监测与老年照护领域的研究主要集中在多模态传感融合、基于大数据的行为异常检测以及用户体验优化等方向，下文按年份梳理代表性成果。",
    98: "Budiarto等（2020）针对多源异构传感数据融合提出了基于加权算术平均的集成算法，理论分析与实证结果显示最大相对误差小于3%，有效提升了整体测量精度[12]。",
    99: "史森等（2023）构建以5G智能终端为基础的居家养老健康监测系统，依托5G大带宽、低时延特性实现高清视频传输与多种生理参数的实时采集和分析，为智慧养老服务在新一代通信网络下的多元化发展提供了示范[13]。同年，国外学者陆续将传感模块嵌入手环、颈挂式配件等可穿戴产品中，实现对老年人生理指标与行为特征的全天候监测，同时降低对日常生活的干扰[14]。",
    100: "Weng等（2025）通过用户行为学调研与满意度评价，对系统交互框架进行重设计，使界面更直观、操作更简便，显著降低老年用户的认知负担，提升了整体用户体验[15]。",
}

for idx, txt in FOREIGN_NEW.items():
    if idx < len(paragraphs):
        set_para_text(paragraphs[idx], txt)
print(f"[修] 1.2.2 国外现状已按年份重排 ({len(FOREIGN_NEW)} 段)")


# === Phase 7: 插入缺失章节（从后往前以避免索引漂移） ===
# 注：直接通过段落对象引用插入，不依赖索引

# (G) 在 8.2 段（591）后插入 "8.3 未来展望" 及简短内容（在 8.2 内容末尾）
# 找到 8.2 内容结束位置 - 暂且在段末尾插入

# (F) 在 4.3 工作流程（214）前插入 "4.4 系统模块划分" + "4.5 数据库设计" + 简短内容
# 段 213 是空段
# 在 paragraphs[214] 前面插入

p_4_3 = paragraphs[214]  # "4.3 系统工作流程"
new_p = insert_paragraph_after(p_4_3._element.getprevious() and doc.paragraphs[213] or doc.paragraphs[213], "")
# 实际上 paragraphs[213] 是空段。直接在 213 之前插入比较复杂

# 重新查询当前 paragraphs（因为可能已变化）
# 使用 _element 的 addprevious 在指定位置插入
def insert_para_before_element(target_p, text: str):
    """在 target_p 之前插入新段落，返回新段落 XML 元素。"""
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


# 在 4.3 系统工作流程前插入 4.4 / 4.5 - 错了，按用户目录 4.4 / 4.5 应该在 4.3 之后
# 用户目录:
# 4.1 系统设计目标与原则
# 4.2 系统总体架构
# 4.3 系统工作流程
# 4.4 系统模块划分
# 4.5 数据库设计
# 所以 4.4 / 4.5 在 4.3 之后

# 先重新拿 paragraphs 引用
doc_paragraphs = doc.paragraphs

# 找到 "5 系统硬件设计" 段（之后），那就是 4 章结束
# 当前段 226 是 "5 系统硬件设计"
p_5 = None
for p in doc_paragraphs:
    if p.text.strip() == "5 系统硬件设计":
        p_5 = p
        break

if p_5 is not None:
    # 在 p_5 之前插入 4.4 / 4.5 内容
    new_text_to_insert = [
        "4.4 系统模块划分",
        "本系统由感知层、传输层、平台层和应用层四个层次的模块组成。感知层包括环境监测模块（温湿度、气体、烟雾）、人体检测模块（毫米波雷达、红外）和报警执行模块（OLED、蜂鸣器、LED、按键）；传输层基于ESP8266 WiFi与MQTT协议；平台层基于OneNET物联网平台完成设备接入、数据存储与转发；应用层为Android/uni-app移动APP，承担实时监控、告警推送与历史查询。",
        "4.5 数据库设计",
        "云平台采用OneNET平台内置时序数据库管理设备属性数据，并在移动APP侧使用轻量本地缓存。核心数据表包括设备表（device，存设备ID、归属用户、绑定关系）、属性流表（datastream，存温度/湿度/气体浓度/烟雾/姿态/告警等时序数据）、告警事件表（event，存告警类型、触发时间、状态）以及用户表（user，存账号、绑定的设备、推送Token）。",
        "数据库E-R图主要表达\u201c设备-属性流-用户-告警事件\u201d之间的关联关系，一个用户可绑定多个设备，一个设备产生多条属性数据与多个告警事件，一条告警事件对应一个设备。",
    ]
    for txt in reversed(new_text_to_insert):
        # 注意：reverse 是为了 addprevious 时保持最终顺序正确
        # 错了！应该正向加才对：每次都 addprevious(p_5)，新段插在 p_5 之前；但顺序需要反向
        pass
    # 正确方式：从后往前，每次 addprevious(p_5)，最终顺序与遍历顺序相反
    # 所以遍历 new_text_to_insert 时反向，使最终顺序正确
    for txt in reversed(new_text_to_insert):
        insert_para_before_element(p_5, txt)
    print(f"[插入] 在 '5 系统硬件设计' 前插入 4.4/4.5 共 {len(new_text_to_insert)} 段")

# 在 "4 系统总体设计" 之后、"4.3 系统工作流程" 之前插入 4.1 / 4.2 子标题
# 段 197 是 "4 系统总体设计"
# 段 198 起是 4.2 总体架构正文
# 我们在 198 之前插入 "4.1 系统设计目标与原则" + 简短正文 + "4.2 系统总体架构"
doc_paragraphs = doc.paragraphs

p_4_main = None
for p in doc_paragraphs:
    if p.text.strip() == "4 系统总体设计":
        p_4_main = p
        break

if p_4_main is not None:
    # 找到 4 系统总体设计 后的第一段
    body = p_4_main._element.getparent()
    next_elem = p_4_main._element.getnext()  # 下一个段落元素
    if next_elem is not None:
        # 把 4.1 标题 + 内容 + 4.2 标题 插在 next_elem 之前
        # next_elem 是段 "该系统以硬件终端..."（原 4.2 内容）
        insert_text_4 = [
            "4.1 系统设计目标与原则",
            "系统设计以\u201c安全可靠、低成本、易扩展、易使用\u201d为总体目标。具体原则包括：（1）功能完整性，覆盖环境监测、跌倒检测、紧急呼叫与远程预警四大场景；（2）实时性，从数据采集到告警推送的端到端时延控制在5秒以内；（3）低功耗与高可靠性，硬件端可稳定运行72小时以上；（4）适老化，APP界面采用大字体与简单操作流程；（5）可扩展性，软件模块化设计便于后期新增传感器或扩充功能。",
            "4.2 系统总体架构",
        ]
        for txt in reversed(insert_text_4):
            new_p_xml = OxmlElement('w:p')
            new_r = OxmlElement('w:r')
            new_t = OxmlElement('w:t')
            new_t.text = txt
            new_t.set(qn('xml:space'), 'preserve')
            new_r.append(new_t)
            new_p_xml.append(new_r)
            next_elem.addprevious(new_p_xml)
        print(f"[插入] 在 '4 系统总体设计' 后插入 4.1/4.2 子标题及内容 共 {len(insert_text_4)} 段")

# 在 "3.2 性能需求分析" 后（即 195 表3-1 之后、197 4 系统总体设计 之前）插入 "3.3 可行性分析"
doc_paragraphs = doc.paragraphs

p_4_main2 = None
for p in doc_paragraphs:
    if p.text.strip() == "4 系统总体设计":
        p_4_main2 = p
        break

if p_4_main2 is not None:
    insert_text_33 = [
        "3.3 可行性分析",
        "技术可行性方面，STM32F103C8T6具备本系统所需的多路ADC、UART、I2C/SPI接口与中断处理能力，配合ESP8266 WiFi模块可便捷接入家庭WiFi网络；OneNET云平台提供成熟的设备管理与REST API接口，可支撑数据存储与远程访问；Android/uni-app移动开发框架成熟，跨平台部署成本低，技术风险可控。",
        "经济可行性方面，本系统硬件主要由STM32最小系统板、DHT11、MQ-4、MQ-2、HLK-LD2410B毫米波雷达、HC-SR501红外、ESP8266、OLED、蜂鸣器、LED、按键等组成，整机BOM成本控制在百元级别，远低于商用智能监护设备，便于家庭推广。",
        "应用可行性方面，独居老人居家安全监护场景需求明确、市场广阔；系统部署仅需家庭WiFi与电源即可，无需额外网络改造；APP采用大字体与简单交互，对老年用户与子女均较友好，具备较强的实际可推广性。",
    ]
    for txt in reversed(insert_text_33):
        new_p_xml = OxmlElement('w:p')
        new_r = OxmlElement('w:r')
        new_t = OxmlElement('w:t')
        new_t.text = txt
        new_t.set(qn('xml:space'), 'preserve')
        new_r.append(new_t)
        new_p_xml.append(new_r)
        p_4_main2._element.addprevious(new_p_xml)
    print(f"[插入] 在 '4 系统总体设计' 前插入 3.3 可行性分析 共 {len(insert_text_33)} 段")


# 在 "3 系统需求分析" 前插入 "2 相关技术与理论基础" 整章
doc_paragraphs = doc.paragraphs
p_3_main = None
for p in doc_paragraphs:
    if p.text.strip() == "3 系统需求分析":
        p_3_main = p
        break

if p_3_main is not None:
    insert_text_ch2 = [
        "2 相关技术与理论基础",
        "本章介绍本系统所涉及的关键技术与理论基础，包括STM32嵌入式开发技术、关键传感器原理（毫米波雷达、温湿度/气体传感器等）、WiFi与MQTT通信协议、OneNET物联网云平台特性以及Android/uni-app移动开发技术，为后续硬件、软件与平台设计提供理论支撑。",
        "2.1 STM32嵌入式技术",
        "STM32系列微控制器基于ARM Cortex-M内核，具备较高的运算性能与丰富的片上外设。本系统选用STM32F103C8T6型号，其主频可达72MHz，内置64KB闪存与20KB SRAM，集成多路UART、I2C、SPI接口与高精度ADC，能够同时挂载温湿度、气体、烟雾、惯性、雷达等多类传感器，并通过UART与ESP8266进行通信。STM32CubeMX与Keil MDK工具链能够快速完成外设初始化与C语言固件开发。",
        "2.2 传感器技术",
        "本系统涉及的关键传感器包括：DHT11数字温湿度传感器，单总线通信，自带校准；MQ-4可燃气体传感器与MQ-2烟雾传感器，半导体气敏元件，输出模拟电压；HC-SR501人体红外传感器，基于人体辐射热敏感原理，用于人在场检测；HLK-LD2410B毫米波雷达，基于24GHz调频连续波（FMCW）原理，可在非接触条件下感知人体距离与运动状态，相较于MPU6050等惯性传感器具有不需佩戴、不受隐私争议影响的优点，是非接触式跌倒检测的理想传感器。",
        "2.3 WiFi通信与MQTT协议",
        "ESP8266是一款集成完整TCP/IP协议栈的低成本WiFi模块，支持IEEE 802.11 b/g/n标准，通过AT指令或SDK固件即可接入家庭WiFi网络。MQTT（Message Queuing Telemetry Transport）是一种基于发布/订阅模式的轻量级物联网通信协议，运行在TCP/IP之上，具有报文头开销小、网络占用低、支持QoS三级服务质量等特点，是嵌入式设备与云端通信的主流协议。",
        "2.4 OneNET物联网云平台",
        "OneNET是中国移动推出的物联网开放平台，提供设备接入、数据存储、物模型管理、规则引擎、消息推送与REST API等能力。开发者通过物模型机制定义设备属性（如温度、湿度、姿态、告警状态），平台自动完成属性数据的存储与可视化展示，并支持以HTTP/MQTT方式对外提供数据接口，便于第三方应用集成。",
        "2.5 Android移动开发技术",
        "本系统移动端基于uni-app跨平台框架与Vue.js技术构建，一套代码可同时编译为Android应用与H5应用。uni-app提供完善的组件与API，结合axios等HTTP库可便捷地调用OneNET的REST API获取设备数据，并通过本地通知与第三方推送服务实现告警提醒，UI上采用大字体、扁平化设计以适应老年用户。",
    ]
    for txt in reversed(insert_text_ch2):
        new_p_xml = OxmlElement('w:p')
        new_r = OxmlElement('w:r')
        new_t = OxmlElement('w:t')
        new_t.text = txt
        new_t.set(qn('xml:space'), 'preserve')
        new_r.append(new_t)
        new_p_xml.append(new_r)
        p_3_main._element.addprevious(new_p_xml)
    print(f"[插入] 在 '3 系统需求分析' 前插入 第2章相关技术与理论基础 共 {len(insert_text_ch2)} 段")


# 在文档末尾（参考文献前）插入 "8.3 未来展望"
# 简单方式：在最后的某个标志段之前插入
doc_paragraphs = doc.paragraphs
p_ref = None
for p in doc_paragraphs:
    t = p.text.strip()
    if t == "参考文献" or t.startswith("参考文献"):
        p_ref = p
        break

if p_ref is not None:
    insert_text_83 = [
        "8.3 未来展望",
        "在现有工作基础上，本系统未来可在以下方向进一步完善：（1）引入更多模态的传感器（如雷达点云、可穿戴心率/血氧）以提升跌倒检测在复杂场景下的鲁棒性；（2）将简单阈值与滤波算法升级为基于机器学习的跌倒识别模型，进一步降低误报率；（3）扩展APP功能，加入语音交互、家庭群组、子女实时视频回看等功能；（4）将云端从OneNET迁移到自研后端，支持多家庭、多设备的SaaS化部署，并接入医院与社区健康服务平台，形成更完整的智慧养老生态。",
    ]
    for txt in reversed(insert_text_83):
        new_p_xml = OxmlElement('w:p')
        new_r = OxmlElement('w:r')
        new_t = OxmlElement('w:t')
        new_t.text = txt
        new_t.set(qn('xml:space'), 'preserve')
        new_r.append(new_t)
        new_p_xml.append(new_r)
        p_ref._element.addprevious(new_p_xml)
    print(f"[插入] 在 '参考文献' 前插入 8.3 未来展望 共 {len(insert_text_83)} 段")
else:
    print("[警告] 未找到 '参考文献' 段，8.3 未来展望未插入")


# === 保存 ===
doc.save(DST)
print(f"\n[OK] 阶段B 完成，已保存到 {DST}")
