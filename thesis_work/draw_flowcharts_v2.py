"""重绘 3 张流程图 v2:
- 节点用 Box/Ellipse/Diamond 对象表示，精确记录边界点
- 连线时使用 source.bottom -> target.top 等明确连接点
- 箭头明确指向节点边缘
"""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, Ellipse, FancyArrowPatch
import os

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'sans-serif']
plt.rcParams['axes.unicode_minus'] = False

OUTDIR = r"f:\26dan\票务系统二开\thesis_work\fig_out"
os.makedirs(OUTDIR, exist_ok=True)


class Node:
    """流程图节点基类，记录中心和尺寸，提供 4 个连接点。"""
    def __init__(self, cx, cy, w, h, text='', kind='box'):
        self.cx, self.cy, self.w, self.h = cx, cy, w, h
        self.text = text
        self.kind = kind
    
    @property
    def top(self):    return (self.cx, self.cy + self.h/2)
    @property
    def bottom(self): return (self.cx, self.cy - self.h/2)
    @property
    def left(self):   return (self.cx - self.w/2, self.cy)
    @property
    def right(self):  return (self.cx + self.w/2, self.cy)
    
    def draw(self, ax):
        if self.kind == 'ellipse':
            patch = Ellipse((self.cx, self.cy), self.w, self.h,
                            facecolor='#FFE4B5', edgecolor='black', linewidth=1.2)
        elif self.kind == 'diamond':
            pts = [self.top, self.right, self.bottom, self.left]
            patch = Polygon(pts, facecolor='#FFF4E5', edgecolor='black', linewidth=1.2)
        else:  # box
            patch = FancyBboxPatch((self.cx - self.w/2, self.cy - self.h/2), self.w, self.h,
                                   boxstyle="round,pad=0.02",
                                   facecolor='#E0F2FE', edgecolor='black', linewidth=1.2)
        ax.add_patch(patch)
        ax.text(self.cx, self.cy, self.text, ha='center', va='center', fontsize=9)


def arrow(ax, src, dst, label=None, label_xy=None, color='black'):
    """从 src 节点的端点画箭头到 dst 节点的端点。
    src/dst 可以是 (x, y) 元组 或 Node 对象的 .top/.bottom 等。
    """
    if isinstance(src, Node): src = src.bottom
    if isinstance(dst, Node): dst = dst.top
    a = FancyArrowPatch(src, dst, arrowstyle='->', mutation_scale=14,
                        color=color, linewidth=1.0,
                        connectionstyle='arc3,rad=0')
    ax.add_patch(a)
    if label is not None and label_xy is not None:
        ax.text(label_xy[0], label_xy[1], label, fontsize=8, color='red',
                ha='center', va='center',
                bbox=dict(boxstyle='round,pad=0.15', facecolor='white', edgecolor='none', alpha=0.9))


def hline_arrow(ax, src_xy, dst_xy, **kw):
    """水平/垂直直线箭头，src_xy, dst_xy 是坐标元组"""
    a = FancyArrowPatch(src_xy, dst_xy, arrowstyle='->', mutation_scale=14,
                        color='black', linewidth=1.0)
    ax.add_patch(a)


def polyline(ax, points, arrow_end=True):
    """折线，points 是 (x, y) 列表；末段带箭头"""
    for i in range(len(points) - 1):
        last = (i == len(points) - 2)
        a = FancyArrowPatch(points[i], points[i+1],
                            arrowstyle='->' if (last and arrow_end) else '-',
                            mutation_scale=14 if (last and arrow_end) else 0,
                            color='black', linewidth=1.0)
        ax.add_patch(a)


# ====================================================================
# 图 1: 系统主程序流程图
# ====================================================================
fig, ax = plt.subplots(figsize=(8, 14.5), dpi=220)
ax.set_xlim(0, 12)
ax.set_ylim(0, 27)
ax.axis('off')

# 主轴节点 cx=5
nodes = []
# 顶部
n_start = Node(5, 26, 2.4, 0.7, '开始', 'ellipse')
n_init = Node(5, 25, 3.2, 0.7, '系统初始化')
n_sensor = Node(5, 24, 3.2, 0.7, '传感器初始化')
n_wifi = Node(5, 23, 3.2, 0.7, 'WiFi 连接初始化')
n_oled = Node(5, 22, 3.2, 0.7, 'OLED 显示初始化')
n_check = Node(5, 20.6, 3.6, 1.2, '是否连接成功？', 'diamond')
n_reconn = Node(0.8, 20.6, 2.0, 0.7, '重新连接')
n_loop_label = Node(5, 19.0, 3.0, 0.6, '进入主循环')

for n in (n_start, n_init, n_sensor, n_wifi, n_oled, n_check, n_reconn, n_loop_label):
    n.draw(ax)

# 主循环节点
n_key = Node(5, 17.6, 3.6, 0.7, '① 按键扫描')
n_acq = Node(5, 16.6, 3.6, 0.7, '② 传感器数据采集')
n_filt = Node(5, 15.6, 3.6, 0.7, '③ 组合滤波算法处理')
n_judge = Node(5, 14.2, 3.6, 1.2, '④ 是否超过阈值？', 'diamond')
n_alarm = Node(9.2, 14.2, 2.6, 1.4, '声光报警\n+ 上传云端')
n_uptime = Node(5, 11.5, 3.6, 1.2, '⑤ 上传时间到？', 'diamond')
n_mqtt = Node(9.2, 11.5, 2.6, 1.4, 'MQTT 上传数据\n到 OneNET')
n_oled2 = Node(5, 9.2, 3.6, 0.7, '⑥ OLED 更新显示')
n_back = Node(5, 8.2, 3.4, 0.6, '⑦ 返回主循环')

for n in (n_key, n_acq, n_filt, n_judge, n_alarm, n_uptime, n_mqtt, n_oled2, n_back):
    n.draw(ax)

# 连线
arrow(ax, n_start, n_init)
arrow(ax, n_init, n_sensor)
arrow(ax, n_sensor, n_wifi)
arrow(ax, n_wifi, n_oled)
arrow(ax, n_oled, n_check)

# 是否连接成功？ 否 → 重新连接 → 回到 WiFi
arrow(ax, n_check.left, n_reconn.right, label='否', label_xy=(2.3, 21.0))
polyline(ax, [n_reconn.top, (0.8, 23), n_wifi.left])

# 是 → 主循环
arrow(ax, n_check.bottom, n_loop_label.top, label='是', label_xy=(5.5, 19.7))
arrow(ax, n_loop_label.bottom, n_key.top)
arrow(ax, n_key, n_acq)
arrow(ax, n_acq, n_filt)
arrow(ax, n_filt, n_judge)

# ④ 是 → 报警块
arrow(ax, n_judge.right, n_alarm.left, label='是', label_xy=(7.3, 14.55))
# ④ 否 → 直接进入 ⑤
ax.text(5.55, 13.3, '否', fontsize=8, color='red',
        bbox=dict(boxstyle='round,pad=0.15', facecolor='white', edgecolor='none', alpha=0.9))
arrow(ax, n_judge.bottom, n_uptime.top)

# 报警块 → ⑤
polyline(ax, [n_alarm.bottom, (9.2, 12.5), (n_uptime.right[0]+0.3, n_uptime.right[1]+0.5)])
arrow(ax, (n_uptime.right[0]+0.5, n_uptime.right[1]+0.2), n_uptime.right)

# ⑤ 是 → MQTT
arrow(ax, n_uptime.right, n_mqtt.left, label='是', label_xy=(7.3, 11.85))
# ⑤ 否 → 直接 ⑥
ax.text(5.55, 10.5, '否', fontsize=8, color='red',
        bbox=dict(boxstyle='round,pad=0.15', facecolor='white', edgecolor='none', alpha=0.9))
arrow(ax, n_uptime.bottom, n_oled2.top)

# MQTT → ⑥
polyline(ax, [n_mqtt.bottom, (9.2, 9.6), (n_oled2.right[0]+0.3, n_oled2.right[1])])
arrow(ax, (n_oled2.right[0]+0.5, n_oled2.right[1]), n_oled2.right)

# ⑥ → ⑦ → 返回循环 (回到 ①)
arrow(ax, n_oled2, n_back)
polyline(ax, [n_back.bottom, (5, 7.6), (0.4, 7.6), (0.4, 17.6), n_key.left])

ax.text(6, 0.5, '图 系统主程序流程图', ha='center', fontsize=11, fontweight='bold')

plt.tight_layout()
fig_main_path = os.path.join(OUTDIR, 'fig_main_program.png')
plt.savefig(fig_main_path, dpi=220, bbox_inches='tight', facecolor='white')
plt.close()
print(f'[图1] 已重画: {fig_main_path}')


# ====================================================================
# 图 2: 跌倒检测流程图
# ====================================================================
fig, ax = plt.subplots(figsize=(7.5, 12), dpi=220)
ax.set_xlim(0, 11)
ax.set_ylim(0, 22)
ax.axis('off')

ns = []
n_start2 = Node(5, 21, 2.4, 0.7, '开始', 'ellipse')
n_read   = Node(5, 19.5, 5.2, 0.7, '读取毫米波雷达距离数据')
n_calc   = Node(5, 18,   5.2, 0.7, '计算 ΔD 距离变化、V 变化速度')
n_cond   = Node(5, 16.2, 5.4, 1.4, 'ΔD>50cm 且\nV>100cm/s？', 'diamond')
n_normal = Node(9.4, 16.2, 1.8, 0.7, '正常')
n_wait5  = Node(5, 14.0, 4.8, 0.7, '等待 5 秒确认')
n_still  = Node(5, 12.2, 5.4, 1.4, '5 秒后仍倒地？', 'diamond')
n_cancel = Node(9.4, 12.2, 1.8, 0.7, '取消报警')
n_fall   = Node(5, 10.2, 4.6, 0.7, '判定跌倒')
n_alarm2 = Node(5, 8.7,  5.0, 0.7, '报警 + 上传 APP')
n_end2   = Node(5, 7.0,  2.4, 0.7, '结束', 'ellipse')

for n in (n_start2, n_read, n_calc, n_cond, n_normal, n_wait5, n_still, n_cancel, n_fall, n_alarm2, n_end2):
    n.draw(ax)

arrow(ax, n_start2, n_read)
arrow(ax, n_read, n_calc)
arrow(ax, n_calc, n_cond)
arrow(ax, n_cond.right, n_normal.left, label='否', label_xy=(8.2, 16.55))
arrow(ax, n_cond.bottom, n_wait5.top, label='是', label_xy=(5.55, 15.1))
arrow(ax, n_wait5, n_still)
arrow(ax, n_still.right, n_cancel.left, label='否', label_xy=(8.2, 12.55))
arrow(ax, n_still.bottom, n_fall.top, label='是', label_xy=(5.55, 11.1))
arrow(ax, n_fall, n_alarm2)
arrow(ax, n_alarm2, n_end2)

ax.text(5.5, 0.5, '图 跌倒检测流程图', ha='center', fontsize=11, fontweight='bold')
plt.tight_layout()
fig_fall_path = os.path.join(OUTDIR, 'fig_fall_detection.png')
plt.savefig(fig_fall_path, dpi=220, bbox_inches='tight', facecolor='white')
plt.close()
print(f'[图2] 已重画: {fig_fall_path}')


# ====================================================================
# 图 3: 数据滤波流程图
# ====================================================================
fig, ax = plt.subplots(figsize=(6, 10), dpi=220)
ax.set_xlim(0, 8)
ax.set_ylim(0, 16)
ax.axis('off')

n_s3   = Node(4, 15.0, 2.4, 0.7, '开始', 'ellipse')
n_raw  = Node(4, 13.5, 4.0, 0.7, '采集原始数据')
n_med  = Node(4, 12.0, 4.6, 0.7, '中值滤波去脉冲')
n_avg  = Node(4, 10.5, 5.0, 0.7, '滑动平均滤波平滑噪声')
n_out  = Node(4,  9.0, 4.0, 0.7, '输出稳定数据')
n_use  = Node(4,  7.5, 4.0, 0.7, '用于判断报警')
n_e3   = Node(4,  6.0, 2.4, 0.7, '结束', 'ellipse')

for n in (n_s3, n_raw, n_med, n_avg, n_out, n_use, n_e3):
    n.draw(ax)

arrow(ax, n_s3, n_raw)
arrow(ax, n_raw, n_med)
arrow(ax, n_med, n_avg)
arrow(ax, n_avg, n_out)
arrow(ax, n_out, n_use)
arrow(ax, n_use, n_e3)

ax.text(4, 0.5, '图 数据滤波流程图', ha='center', fontsize=11, fontweight='bold')
plt.tight_layout()
fig_filter_path = os.path.join(OUTDIR, 'fig_filter.png')
plt.savefig(fig_filter_path, dpi=220, bbox_inches='tight', facecolor='white')
plt.close()
print(f'[图3] 已重画: {fig_filter_path}')

print('\n[OK] 3 张流程图均已重新绘制（连线精确连接到节点边界）')
