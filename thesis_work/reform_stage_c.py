"""thesis reform - 阶段C:
1. 修复阶段B 反向插入导致的章节标题/内容颠倒（2/3.3/4.1-4.2/4.4-4.5/8.3）
2. 新增 6.3 / 6.4 / 6.5 三个章节（提升原 6.2.2/6.2.3/6.2.5 为独立节）
"""
import re
from docx import Document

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


doc = Document(SRC)
paragraphs = doc.paragraphs

# === Phase 1: 第 2 章周边修复 ===
# 互换：(171,172), (173,174), (175,176), (177,178), (179,180), (181,182)
for a, b in [(171, 172), (173, 174), (175, 176), (177, 178), (179, 180), (181, 182)]:
    swap_text(paragraphs, a, b)
print("[修] 第 2 章周边互换 6 对")

# === Phase 2: 3.3 可行性分析周边修复 ===
# 原顺序: 209=应用, 210=经济, 211=技术, 212=标题
# 应改为: 209=标题, 210=技术, 211=经济, 212=应用
# 互换 (209, 212) → 209=标题, 212=应用
# 互换 (210, 211) → 210=技术, 211=经济
swap_text(paragraphs, 209, 212)
swap_text(paragraphs, 210, 211)
print("[修] 3.3 周边互换 2 对")

# === Phase 3: 4.1/4.2 修复 ===
# 原: 213=4总, 214=4.2标题, 215=4.1内容, 216=4.1标题, 217=4.2内容
# 改为: 213=4总, 214=4.1标题, 215=4.1内容, 216=4.2标题, 217=4.2内容
# 互换 (214, 216)
swap_text(paragraphs, 214, 216)
print("[修] 4.1/4.2 标题互换")

# === Phase 4: 4.4/4.5 修复 ===
# 原: 246=4.5内容ER, 247=4.5内容平台, 248=4.5标题, 249=4.4内容, 250=4.4标题
# 改为: 246=4.4标题, 247=4.4内容, 248=4.5标题, 249=4.5内容平台, 250=4.5内容ER
# 互换 (246, 250), (247, 249)
swap_text(paragraphs, 246, 250)
swap_text(paragraphs, 247, 249)
print("[修] 4.4/4.5 周边互换 2 对")

# === Phase 5: 8.3 未来展望修复 ===
# 原: 622=内容, 623=标题
# 改为: 622=标题, 623=内容
swap_text(paragraphs, 622, 623)
print("[修] 8.3 标题/内容互换")

# === Phase 6: 6.3/6.4/6.5 新增 ===
# 原 6.2.2/6.2.3/6.2.5 子节升级为独立节
# 段位:
#   330: 6.2 硬件端主程序设计
#   331: 6.2.1 系统初始化
#   337: 6.2.2 传感器数据采集 → 6.3 数据采集与滤波算法
#   342: 6.2.3 数据处理与告警判断 → 6.4 跌倒检测算法设计
#   418: 6.2.4 显示与报警控制 → 保留为 6.2.2 显示与报警控制
#   422: 6.2.5 WiFi通信与云端连接 → 6.5 MQTT数据上传程序
#   464: 6.2.6 主程序 → 保留为 6.2.3 主程序
# 6.6 / 6.7 保留

rename_6 = {
    337: "6.3 数据采集与滤波算法",
    342: "6.4 跌倒检测算法设计",
    418: "6.2.2 显示与报警控制",
    422: "6.5 MQTT数据上传程序",
    464: "6.2.3 主程序",
}

for idx, new_title in rename_6.items():
    if idx < len(paragraphs):
        old_txt = paragraphs[idx].text.strip()
        if old_txt.startswith("6."):
            set_para_text(paragraphs[idx], new_title)
            print(f"[修] 段 {idx}: {old_txt[:40]} → {new_title}")

# === 保存 ===
doc.save(DST)
print(f"\n[OK] 阶段C 完成，已保存到 {DST}")
