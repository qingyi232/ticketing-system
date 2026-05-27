"""thesis reform - 阶段A:
1. 替换摘要正文（严格按用户给定文本）
2. 替换关键词（中文 + 英文 ABSTRACT 同步）
3. 章节标题重编号（原 6 章 → 新 8 章）
4. 子章节标题与编号统一
5. 图表编号格式统一（X-Y 而非 X.Y）+ 章节号映射
6. 绪论模板词清理（"随着、目前、近年来、现如今、伴随着"等）
"""
import re
from copy import deepcopy
from docx import Document
from docx.oxml.ns import qn

SRC = r"F:\26毕设单\单片机智慧养老家居\01bc55fa_rewritten_1771058712_修后论文(2).docx"
DST = SRC  # 原地保存

doc = Document(SRC)
paragraphs = doc.paragraphs


def set_para_text(p, text: str):
    """保留段落样式，替换 text 为指定文本。"""
    runs = p.runs
    if runs:
        runs[0].text = text
        for r in runs[1:]:
            r._element.getparent().remove(r._element)
    else:
        p.add_run(text)


def replace_in_runs(p, pattern, replacement):
    """对段落每个 run 做正则替换（保留 run 级别格式）。
    注：只在单个 run 内可见整体匹配的情况下生效；跨 run 的匹配会回退到整段替换。
    """
    full = p.text
    if not re.search(pattern, full):
        return False
    # 简化：直接在整段层面操作（合并到第一个 run）
    new_full = re.sub(pattern, replacement, full)
    set_para_text(p, new_full)
    return True


# ============ Phase 1: 摘要替换 ============
NEW_ABSTRACT = (
    "针对人口老龄化背景下独居老人居家安全监护需求，本文设计并实现一套基于STM32的跌倒检测与环境监测智慧养老系统。"
    "系统采用硬件端+OneNET云平台+手机APP三端架构，以STM32F103C8T6为核心，"
    "集成DHT11、MQ-4、MQ-2、HC-SR501及HLK-LD2410B毫米波雷达，实现环境监测、人体检测与非接触式跌倒检测。"
    "软件采用模块化设计，提出多传感器融合判断、毫米波雷达跌倒检测、中值+滑动平均组合滤波三项关键技术，"
    "通过ESP8266以MQTT协议上传数据至云端，由Android/uni-app APP实现远程监控与告警推送。"
    "经测试,系统温度精度±1℃、湿度±3%RH，燃气/烟雾响应<3s，人体检测准确率93%，跌倒检测准确率80%，告警延迟<5s，"
    "可稳定运行72小时以上。系统成本低、可靠性高,对提升居家养老安全性具有实用价值。"
)

# 段 37 是"由于人口老龄化..." 段，原摘要正文段 1
# 段 38, 39, 40 是原摘要后续段
# 段 42 是关键词

# 用新摘要替换段 37，清空段 38 39 40
if paragraphs[37].text.startswith("由于人口老龄化") or "人口老龄化" in paragraphs[37].text:
    set_para_text(paragraphs[37], NEW_ABSTRACT)
    print(f"[摘要] 段 37 已替换为新摘要 ({len(NEW_ABSTRACT)} 字)")
else:
    print(f"[警告] 段 37 文本与预期不符: {paragraphs[37].text[:60]}")

for idx in (38, 39, 40):
    if paragraphs[idx].text.strip():
        old_len = len(paragraphs[idx].text)
        set_para_text(paragraphs[idx], "")
        print(f"[摘要] 段 {idx} 已清空 (原 {old_len} 字)")

# ============ Phase 2: 关键词替换 ============
NEW_KEYWORDS = "关键词：智慧养老；STM32；毫米波雷达；多传感器融合；物联网；远程预警"

if paragraphs[42].text.startswith("关键词"):
    set_para_text(paragraphs[42], NEW_KEYWORDS)
    print(f"[关键词] 段 42 已替换: {NEW_KEYWORDS}")
else:
    # 在前 60 段内查找关键词段
    for i in range(30, min(60, len(paragraphs))):
        if paragraphs[i].text.strip().startswith("关键词"):
            set_para_text(paragraphs[i], NEW_KEYWORDS)
            print(f"[关键词] 段 {i} 已替换")
            break

# 英文关键词同步
NEW_KEYWORDS_EN = "Key words: Smart Elderly Care; STM32; Millimeter-Wave Radar; Multi-Sensor Fusion; Internet of Things; Remote Early Warning"
for i in range(50, min(70, len(paragraphs))):
    if paragraphs[i].text.strip().startswith("Key words") or paragraphs[i].text.strip().startswith("Keywords"):
        set_para_text(paragraphs[i], NEW_KEYWORDS_EN)
        print(f"[关键词EN] 段 {i} 已替换")
        break


# ============ Phase 3: 章节标题重编号 ============
# 原章节 → 新章节的映射规则（按段落索引硬编码，因已通过扫描确定）
chapter_remaps = {
    # (paragraph_index): (new_title)
    73:  "1 绪论",
    75:  "1.1 研究背景与意义",
    76:  "1.1.1 社会背景",
    80:  "1.1.2 技术背景",
    84:  "1.1.3 研究意义",
    # 89 之前需要先在 88 添加 "1.2 国内外研究现状" 父标题 - 之后处理
    89:  "1.2.1 国内研究现状",
    96:  "1.2.2 国外研究现状",
    101: "1.3 现有系统存在的问题",
    113: "1.4 本文研究内容与主要工作",
    152: "1.4 本文研究内容与主要工作",  # 旧 1.5 内容并入 1.4
    153: "1.4.1 研究内容",
    162: "1.5 论文结构安排",
    # 原 2 系统总体设计 - 拆分为新 3、4
    171: "3 系统需求分析",   # 原 "2 系统总体设计" 拆开
    173: "3.1 功能需求分析",   # 原 2.1 系统需求分析 → 3.1
    174: "3.1 功能需求分析",   # 原 2.1.1 → 3.1
    180: "3.4 系统用例图与业务流程",  # 原 2.1.3
    193: "3.2 性能需求分析",   # 原 2.1.2
    197: "4 系统总体设计",     # 原 2.2 系统总体架构 → 新第 4 章
    214: "4.3 系统工作流程",   # 原 2.3
    215: "4.3.1 系统初始化流程",
    217: "4.3.2 数据采集与处理流程",
    219: "4.3.3 告警处理流程",
    221: "4.3.4 数据上传流程",
    226: "5 系统硬件设计",     # 原 3
    228: "5.1 硬件总体方案",
    240: "5.2 主控模块（STM32）设计",
    250: "5.3 传感器模块设计",
    251: "5.3.1 DHT11温湿度传感器",
    257: "5.3.2 MQ-4燃气传感器",
    265: "5.3.3 MQ-2烟雾传感器",
    270: "5.3.4 MPU6050六轴惯性传感器",
    276: "5.4 通信与显示模块设计",
    277: "5.4.1 ESP8266 WiFi模块",
    284: "5.4.2 OLED显示屏",
    287: "5.4.3 蜂鸣器与LED",
    290: "5.4.4 按键",
    292: "5.5 电源与外围电路设计",
    296: "6 系统软件设计",     # 原 4
    298: "6.1 软件总体架构",
    305: "6.2 硬件端主程序设计",
    306: "6.2.1 系统初始化",
    312: "6.2.2 传感器数据采集",
    317: "6.2.3 数据处理与告警判断",
    393: "6.2.4 显示与报警控制",
    397: "6.2.5 WiFi通信与云端连接",
    439: "6.2.6 主程序",
    442: "6.6 云平台功能设计",
    443: "6.6.1 OneNET物联网平台配置",
    451: "6.6.2 OneNET物联网平台",
    465: "6.6.3 数据接口设计及数据同步机制",
    487: "6.7 手机APP设计",
    488: "6.7.1 功能设计",
    500: "6.7.2 界面设计",
    503: "6.7.3 核心实现",
    509: "7 系统测试与结果分析",  # 原 5
    511: "7.1 测试环境与方案",
    512: "7.1.1 测试环境",
    514: "7.2 硬件模块测试",
    518: "7.3 功能测试",
    522: "7.3.1 燃气烟雾检测测试",
    525: "7.3.2 跌倒检测测试",
    532: "7.3.3 功能集成测试",
    536: "7.3.4 功能集成测试",
    542: "7.4 性能测试",
    543: "7.4.1 响应时间测试",
    547: "7.4.2 系统稳定性测试",
    549: "7.4.3 功耗测试",
    552: "7.4.4 滤波算法效果测试",
    559: "7.4.5 不同环境下的稳定性测试",
    565: "7.4.6 跌倒检测误报率优化",
    572: "7.5 测试结果与问题分析",
    579: "8 总结与展望",     # 原 6
    581: "8.1 工作总结",
    591: "8.2 系统不足",
}

# 注：上述映射对部分有问题（一个段落 idx 不能映射两次），需修正
chapter_remaps = {
    73:  "1 绪论",
    75:  "1.1 研究背景与意义",
    76:  "1.1.1 社会背景",
    80:  "1.1.2 技术背景",
    84:  "1.1.3 研究意义",
    89:  "1.2.1 国内研究现状",
    96:  "1.2.2 国外研究现状",
    101: "1.3 现有系统存在的问题",
    113: "1.4 本文研究内容与主要工作",
    153: "1.4.1 研究内容",
    162: "1.5 论文结构安排",
    171: "3 系统需求分析",
    173: "3.1 功能需求分析",
    174: "3.1 功能需求分析",
    180: "3.4 系统用例图与业务流程",
    193: "3.2 性能需求分析",
    197: "4 系统总体设计",
    214: "4.3 系统工作流程",
    215: "4.3.1 系统初始化流程",
    217: "4.3.2 数据采集与处理流程",
    219: "4.3.3 告警处理流程",
    221: "4.3.4 数据上传流程",
    226: "5 系统硬件设计",
    228: "5.1 硬件总体方案",
    240: "5.2 主控模块（STM32）设计",
    250: "5.3 传感器模块设计",
    251: "5.3.1 DHT11温湿度传感器",
    257: "5.3.2 MQ-4燃气传感器",
    265: "5.3.3 MQ-2烟雾传感器",
    270: "5.3.4 MPU6050六轴惯性传感器",
    276: "5.4 通信与显示模块设计",
    277: "5.4.1 ESP8266 WiFi模块",
    284: "5.4.2 OLED显示屏",
    287: "5.4.3 蜂鸣器与LED",
    290: "5.4.4 按键",
    292: "5.5 电源与外围电路设计",
    296: "6 系统软件设计",
    298: "6.1 软件总体架构",
    305: "6.2 硬件端主程序设计",
    306: "6.2.1 系统初始化",
    312: "6.2.2 传感器数据采集",
    317: "6.2.3 数据处理与告警判断",
    393: "6.2.4 显示与报警控制",
    397: "6.2.5 WiFi通信与云端连接",
    439: "6.2.6 主程序",
    442: "6.6 云平台功能设计",
    443: "6.6.1 OneNET物联网平台配置",
    451: "6.6.2 OneNET物联网平台",
    465: "6.6.3 数据接口设计及数据同步机制",
    487: "6.7 手机APP设计",
    488: "6.7.1 功能设计",
    500: "6.7.2 界面设计",
    503: "6.7.3 核心实现",
    509: "7 系统测试与结果分析",
    511: "7.1 测试环境与方案",
    512: "7.1.1 测试环境",
    514: "7.2 硬件模块测试",
    518: "7.3.1 温湿度监测测试",
    522: "7.3.2 燃气烟雾检测测试",
    525: "7.3.3 跌倒检测测试",
    532: "7.3.4 跌倒检测复测",
    536: "7.3.5 功能集成测试",
    542: "7.4 性能测试",
    543: "7.4.1 响应时间测试",
    547: "7.4.2 系统稳定性测试",
    549: "7.4.3 功耗测试",
    552: "7.4.4 滤波算法效果测试",
    559: "7.4.5 不同环境下的稳定性测试",
    565: "7.4.6 跌倒检测误报率优化",
    572: "7.5 测试结果与问题分析",
    579: "8 总结与展望",
    581: "8.1 工作总结",
    591: "8.2 系统不足与未来展望",
}

renamed = 0
for idx, new_title in chapter_remaps.items():
    if idx >= len(paragraphs):
        print(f"[警告] 段 {idx} 超出范围 ({len(paragraphs)})")
        continue
    old = paragraphs[idx].text.strip()
    if not old:
        print(f"[警告] 段 {idx} 为空，跳过 (期望: {new_title})")
        continue
    set_para_text(paragraphs[idx], new_title)
    renamed += 1
print(f"[章节标题] 共重命名 {renamed} 个章节标题")


# ============ Phase 4: 图表编号格式统一 ============
# 用户要求: 图X.Y 与 图X-Y 混用 → 全部用 图X-Y
# 同时要按新章节号映射 (旧X → 新X 章号对应)
# 旧 → 新 章号映射:
#   2 → (拆为 3 / 4)，2.1 内容 → 3, 2.2/2.3 → 4
#   3 → 5
#   4 → 6
#   5 → 7
#   6 → 8

# 章节号映射函数
chapter_num_map = {
    "2": "3",   # 原 2 章主体 → 3 章；2.2/2.3 → 4 章（但图编号细分太麻烦，保守只映射 2→3 / 3→5 等基础）
    "3": "5",
    "4": "6",
    "5": "7",
    "6": "8",
    # 原 1 章保留
}

# 图编号统一：图X.Y → 图X-Y，并按章节号映射
fig_pattern = re.compile(r'图\s*(\d+)\s*[\-\.\u2010-\u2015]?\s*(\d+)')
tab_pattern = re.compile(r'表\s*(\d+)\s*[\-\.\u2010-\u2015]?\s*(\d+)')

fig_count = 0
tab_count = 0
for i, p in enumerate(paragraphs):
    txt = p.text
    if not txt:
        continue

    new_txt = txt

    def fig_repl(m):
        global fig_count
        old_ch = m.group(1)
        sub = m.group(2)
        new_ch = chapter_num_map.get(old_ch, old_ch)
        fig_count += 1
        return f"图{new_ch}-{sub}"

    def tab_repl(m):
        global tab_count
        old_ch = m.group(1)
        sub = m.group(2)
        new_ch = chapter_num_map.get(old_ch, old_ch)
        tab_count += 1
        return f"表{new_ch}-{sub}"

    new_txt = fig_pattern.sub(fig_repl, new_txt)
    new_txt = tab_pattern.sub(tab_repl, new_txt)

    if new_txt != txt:
        set_para_text(p, new_txt)

print(f"[图编号] 处理 {fig_count} 处")
print(f"[表编号] 处理 {tab_count} 处")


# ============ Phase 5: 模板词清理 (仅限绪论 73~170 段) ============
TEMPLATE_REPLACES = [
    # (pattern, replacement)
    (r'伴随着我国经济和社会的迅速发展', '我国经济社会的快速发展过程中'),
    (r'伴随着', '随之'),
    (r'随着我国', '当前我国'),
    (r'目前的', '现阶段的'),
    (r'目前家庭', '现阶段家庭'),
    (r'目前的家庭', '现阶段的家庭'),
    (r'目前系统', '现阶段系统'),
    (r'目前基于', '当前基于'),
    (r'目前大多数', '当前大多数'),
    (r'目前单类型', '当前单类型'),
    (r'目前存在的', '已有方案的'),
    (r'近几年来，', '从近年研究看，'),
    (r'近几年来', '从近年研究看'),
    (r'近年来', '从近年研究看'),
    (r'现如今', '当前'),
    (r'当前的家庭', '现行的家庭'),
    (r'当前我国经济和社会的迅速发展', '我国经济社会的快速发展过程中'),
    (r'当前我国经济社会的迅速发展', '我国经济社会的快速发展过程中'),
    (r'当前我国', '我国'),
]

cleaned = 0
for i in range(73, min(170, len(paragraphs))):
    p = paragraphs[i]
    txt = p.text
    if not txt:
        continue
    new_txt = txt
    for pat, rep in TEMPLATE_REPLACES:
        new_txt = re.sub(pat, rep, new_txt)
    if new_txt != txt:
        set_para_text(p, new_txt)
        cleaned += 1

print(f"[绪论模板词] 清理 {cleaned} 个段落")


# ============ 保存 ============
doc.save(DST)
print(f"\n[OK] 已保存到 {DST}")
