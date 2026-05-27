"""绘制 3 张规范流程图 PNG:
1. fig_main_program.png  - 系统主程序流程图
2. fig_fall_detection.png - 跌倒检测流程图
3. fig_filter.png         - 数据滤波流程图
"""
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Polygon, Circle, Ellipse, FancyArrowPatch
import os

# 中文字体（Windows 默认黑体）
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'sans-serif']
plt.rcParams['axes.unicode_minus'] = False

OUTDIR = r"f:\26dan\票务系统二开\thesis_work\fig_out"
os.makedirs(OUTDIR, exist_ok=True)


def draw_terminal(ax, cx, cy, w=2.2, h=0.6, text=""):
    """椭圆形开始/结束节点"""
    e = Ellipse((cx, cy), w, h, facecolor='#FFE4B5', edgecolor='black', linewidth=1.2)
    ax.add_patch(e)
    ax.text(cx, cy, text, ha='center', va='center', fontsize=10)


def draw_box(ax, cx, cy, w=2.6, h=0.6, text=""):
    """矩形处理节点"""
    r = FancyBboxPatch((cx - w/2, cy - h/2), w, h, boxstyle="round,pad=0.02",
                       facecolor='#E0F2FE', edgecolor='black', linewidth=1.2)
    ax.add_patch(r)
    ax.text(cx, cy, text, ha='center', va='center', fontsize=9)


def draw_diamond(ax, cx, cy, w=2.6, h=1.0, text=""):
    """菱形判断节点"""
    pts = [(cx, cy + h/2), (cx + w/2, cy), (cx, cy - h/2), (cx - w/2, cy)]
    d = Polygon(pts, facecolor='#FFF4E5', edgecolor='black', linewidth=1.2)
    ax.add_patch(d)
    ax.text(cx, cy, text, ha='center', va='center', fontsize=9)


def draw_arrow(ax, x1, y1, x2, y2, label=None, lblx=None, lbly=None):
    """带箭头连接线"""
    a = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle='->', mutation_scale=14,
                        color='black', linewidth=1.0)
    ax.add_patch(a)
    if label is not None:
        if lblx is None: lblx = (x1 + x2) / 2 + 0.1
        if lbly is None: lbly = (y1 + y2) / 2
        ax.text(lblx, lbly, label, fontsize=8, color='red', ha='left', va='center')


# ====================================================================
# 图 1: 系统主程序流程图 (fig_main_program.png)
# ====================================================================
fig, ax = plt.subplots(figsize=(7.5, 14), dpi=220)
ax.set_xlim(0, 10)
ax.set_ylim(0, 26)
ax.axis('off')

# 顶部
draw_terminal(ax, 5, 25, text="开始")
draw_box(ax, 5, 24, text="系统初始化")
draw_box(ax, 5, 23, text="传感器初始化")
draw_box(ax, 5, 22, text="WiFi 连接初始化")
draw_box(ax, 5, 21, text="OLED 显示初始化")
draw_diamond(ax, 5, 19.5, w=3.2, h=1.2, text="是否连接成功？")
# 否 → 重新连接 (回到 WiFi 初始化)
draw_box(ax, 1.5, 19.5, w=2.0, text="重新连接")
draw_arrow(ax, 3.4, 19.5, 2.5, 19.5, label="否")
draw_arrow(ax, 1.5, 19.8, 1.5, 22, )
draw_arrow(ax, 1.5, 22, 3.7, 22)

# 是 → 进入主循环
draw_arrow(ax, 5, 18.9, 5, 18.2, label="是", lblx=5.15, lbly=18.5)
ax.text(5, 18, "进入主循环", ha='center', va='center', fontsize=10, fontweight='bold',
        bbox=dict(boxstyle="round,pad=0.3", facecolor='#FEF3C7', edgecolor='black'))

draw_box(ax, 5, 16.5, text="① 按键扫描")
draw_box(ax, 5, 15.5, text="② 传感器数据采集")
draw_box(ax, 5, 14.5, text="③ 组合滤波算法处理")
draw_diamond(ax, 5, 13, w=3.0, h=1.2, text="④ 是否超过阈值？")
# 是 → 声光报警 + 上传云端
draw_box(ax, 8.3, 13, w=2.6, h=1.4, text="声光报警 +\n上传云端")
draw_arrow(ax, 6.5, 13, 7.0, 13, label="是", lblx=6.6, lbly=13.25)
# 否 → 跳过
ax.text(5, 11.6, "否，不报警", fontsize=8, color='red', ha='center')

draw_arrow(ax, 5, 12.4, 5, 11.2)
draw_diamond(ax, 5, 10.4, w=3.0, h=1.2, text="⑤ 上传时间到？")
# 是 → MQTT 上传
draw_box(ax, 8.3, 10.4, w=2.6, h=1.4, text="MQTT 上传数据\n到 OneNET")
draw_arrow(ax, 6.5, 10.4, 7.0, 10.4, label="是", lblx=6.6, lbly=10.65)
ax.text(5, 9.0, "否", fontsize=8, color='red', ha='center')

draw_arrow(ax, 5, 9.8, 5, 8.6)
draw_box(ax, 5, 8.2, text="⑥ OLED 更新显示")

# 返回主循环 (从 OLED 更新返回到按键扫描)
draw_arrow(ax, 5, 7.9, 5, 7.4)
ax.text(5, 7.2, "⑦ 返回主循环", ha='center', va='center', fontsize=9, fontweight='bold',
        bbox=dict(boxstyle="round,pad=0.3", facecolor='#FEF3C7', edgecolor='black'))

# 反向箭头从主循环底部回到顶部
arr = FancyArrowPatch((5, 6.9), (0.4, 6.9), arrowstyle='-', linewidth=1.0, color='black')
ax.add_patch(arr)
arr2 = FancyArrowPatch((0.4, 6.9), (0.4, 16.5), arrowstyle='-', linewidth=1.0, color='black')
ax.add_patch(arr2)
arr3 = FancyArrowPatch((0.4, 16.5), (3.7, 16.5), arrowstyle='->', mutation_scale=14,
                       linewidth=1.0, color='black')
ax.add_patch(arr3)

# 连接线
for (y1, y2) in [(24.7, 24.3), (23.7, 23.3), (22.7, 22.3), (21.7, 21.3), (20.7, 20.1),
                 (17.7, 17), (16.2, 15.8), (15.2, 14.8), (14.2, 13.6)]:
    draw_arrow(ax, 5, y1, 5, y2)

# 从 ④ 报警块回到 ⑤ 判断
arr4 = FancyArrowPatch((8.3, 12.3), (8.3, 10.4), arrowstyle='->', mutation_scale=14, linewidth=1.0, color='black')
ax.add_patch(arr4)
# 从 ⑤ MQTT 块回到 ⑥
arr5 = FancyArrowPatch((8.3, 9.7), (8.3, 8.2), arrowstyle='->', mutation_scale=14, linewidth=1.0, color='black')
ax.add_patch(arr5)
arr5b = FancyArrowPatch((8.3, 8.2), (6.3, 8.2), arrowstyle='->', mutation_scale=14, linewidth=1.0, color='black')
ax.add_patch(arr5b)

# 标题
ax.text(5, 0.3, "图 系统主程序流程图", ha='center', fontsize=11, fontweight='bold')

plt.tight_layout()
fig_main_path = os.path.join(OUTDIR, "fig_main_program.png")
plt.savefig(fig_main_path, dpi=220, bbox_inches='tight', facecolor='white')
plt.close()
print(f"[图1] 已保存: {fig_main_path}")


# ====================================================================
# 图 2: 跌倒检测流程图 (fig_fall_detection.png)
# ====================================================================
fig, ax = plt.subplots(figsize=(7, 11), dpi=220)
ax.set_xlim(0, 10)
ax.set_ylim(0, 22)
ax.axis('off')

draw_terminal(ax, 5, 21, text="开始")
draw_box(ax, 5, 19.7, w=4.5, text="读取毫米波雷达距离数据")
draw_box(ax, 5, 18.4, w=4.5, text="计算 ΔD 距离变化、V 变化速度")
draw_diamond(ax, 5, 16.6, w=4.5, h=1.4, text="ΔD>50cm 且 V>100cm/s？")
# 否 → 正常
draw_box(ax, 8.5, 16.6, w=2.2, text="正常")
draw_arrow(ax, 7.25, 16.6, 7.4, 16.6, label="否", lblx=7.0, lbly=16.85)
# 是 → 等待 5 秒
draw_box(ax, 5, 14.5, w=4.5, text="等待 5 秒确认")
draw_arrow(ax, 5, 15.85, 5, 14.85, label="是", lblx=5.15, lbly=15.5)
draw_diamond(ax, 5, 12.6, w=4.5, h=1.4, text="5 秒后仍倒地？")
draw_arrow(ax, 5, 14.15, 5, 13.3)
# 否 → 取消报警
draw_box(ax, 8.5, 12.6, w=2.2, text="取消报警")
draw_arrow(ax, 7.25, 12.6, 7.4, 12.6, label="否", lblx=7.0, lbly=12.85)
# 是 → 判定跌倒
draw_box(ax, 5, 10.5, w=4.5, text="判定跌倒")
draw_arrow(ax, 5, 11.9, 5, 10.85, label="是", lblx=5.15, lbly=11.4)
draw_box(ax, 5, 9.2, w=4.5, text="报警 + 上传 APP")
draw_arrow(ax, 5, 10.2, 5, 9.55)
draw_terminal(ax, 5, 7.7, text="结束")
draw_arrow(ax, 5, 8.9, 5, 8.0)
# 顶部连线
draw_arrow(ax, 5, 20.7, 5, 20.0)
draw_arrow(ax, 5, 19.4, 5, 18.7)
draw_arrow(ax, 5, 18.1, 5, 17.3)

ax.text(5, 0.5, "图 跌倒检测流程图", ha='center', fontsize=11, fontweight='bold')
plt.tight_layout()
fig_fall_path = os.path.join(OUTDIR, "fig_fall_detection.png")
plt.savefig(fig_fall_path, dpi=220, bbox_inches='tight', facecolor='white')
plt.close()
print(f"[图2] 已保存: {fig_fall_path}")


# ====================================================================
# 图 3: 数据滤波流程图 (fig_filter.png)
# ====================================================================
fig, ax = plt.subplots(figsize=(5.5, 9), dpi=220)
ax.set_xlim(0, 8)
ax.set_ylim(0, 16)
ax.axis('off')

draw_terminal(ax, 4, 15, text="开始")
draw_box(ax, 4, 13.5, w=3.5, text="采集原始数据")
draw_box(ax, 4, 11.8, w=4, text="中值滤波去脉冲")
draw_box(ax, 4, 10.1, w=4.4, text="滑动平均滤波平滑噪声")
draw_box(ax, 4, 8.4, w=3.5, text="输出稳定数据")
draw_box(ax, 4, 6.7, w=3.5, text="用于判断报警")
draw_terminal(ax, 4, 5.2, text="结束")

for (y1, y2) in [(14.7, 14.0), (13.2, 12.4), (11.5, 10.7), (9.8, 8.9), (8.1, 7.2), (6.4, 5.5)]:
    draw_arrow(ax, 4, y1, 4, y2)

ax.text(4, 0.5, "图 数据滤波流程图", ha='center', fontsize=11, fontweight='bold')
plt.tight_layout()
fig_filter_path = os.path.join(OUTDIR, "fig_filter.png")
plt.savefig(fig_filter_path, dpi=220, bbox_inches='tight', facecolor='white')
plt.close()
print(f"[图3] 已保存: {fig_filter_path}")

print("\n[OK] 3 张流程图均已生成")
