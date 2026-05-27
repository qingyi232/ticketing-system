# -*- coding: utf-8 -*-
"""
申论素材讲解 PPT v2 - 详细版（30页）
主题：8400万新就业形态劳动者的期盼渐成现实
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
import os

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))

C_DARK = RGBColor(0x1A, 0x1A, 0x2E)
C_RED = RGBColor(0xC0, 0x39, 0x2B)
C_BLUE = RGBColor(0x1A, 0x5F, 0x7A)
C_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
C_LIGHT = RGBColor(0xEC, 0xF0, 0xF1)
C_GOLD = RGBColor(0xE6, 0x7E, 0x22)
C_DARK_TEXT = RGBColor(0x2C, 0x3E, 0x50)
C_GRAY = RGBColor(0x7F, 0x8C, 0x8D)
C_GREEN = RGBColor(0x27, 0xAE, 0x60)
C_PURPLE = RGBColor(0x8E, 0x44, 0xAD)
C_WARM_BG = RGBColor(0xFD, 0xF2, 0xE9)
C_COOL_BG = RGBColor(0xEB, 0xF5, 0xFB)
C_CARD_BG = RGBColor(0xF8, 0xF9, 0xFA)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)


def add_bg(slide, color):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, left, top, width, height, fill_color):
    shape = slide.shapes.add_shape(
        1, Inches(left), Inches(top), Inches(width), Inches(height)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.fill.background()
    return shape


def add_text_box(slide, left, top, width, height, text, font_size=18,
                 color=C_DARK_TEXT, bold=False, alignment=PP_ALIGN.LEFT,
                 font_name='Microsoft YaHei'):
    txBox = slide.shapes.add_textbox(Inches(left), Inches(top),
                                      Inches(width), Inches(height))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = font_name
    p.alignment = alignment
    return txBox


def add_multi_text(slide, left, top, width, height, lines, font_size=16,
                   color=C_DARK_TEXT, font_name='Microsoft YaHei',
                   bold_first=False, line_space=1.3):
    txBox = slide.shapes.add_textbox(Inches(left), Inches(top),
                                      Inches(width), Inches(height))
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, line in enumerate(lines):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = line
        p.font.size = Pt(font_size)
        p.font.color.rgb = color
        p.font.name = font_name
        p.space_after = Pt(font_size * 0.4)
        if bold_first and i == 0:
            p.font.bold = True
    return txBox


def add_header_bar(slide, title):
    add_rect(slide, 0, 0, 13.333, 0.8, C_BLUE)
    add_text_box(slide, 0.5, 0.1, 12, 0.6, title,
                 font_size=26, color=C_WHITE, bold=True)


def add_page_num(slide, num, total=30):
    add_text_box(slide, 12, 7.0, 1.2, 0.4, f'{num}/{total}',
                 font_size=10, color=C_GRAY, alignment=PP_ALIGN.RIGHT)


# ====================================================================
# Slide 1: 封面
# ====================================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, C_DARK)
add_rect(slide, 0, 0, 13.333, 0.12, C_RED)
add_rect(slide, 0, 7.38, 13.333, 0.12, C_RED)
add_rect(slide, 0, 3.0, 13.333, 0.03, C_GOLD)

add_text_box(slide, 1.5, 0.8, 10.3, 0.8, '公考申论 | 素材精讲系列',
             font_size=18, color=C_GOLD, bold=False, alignment=PP_ALIGN.CENTER)
add_text_box(slide, 1, 1.6, 11.3, 2.0,
             '8400万新就业形态劳动者\n的期盼渐成现实',
             font_size=42, color=C_WHITE, bold=True, alignment=PP_ALIGN.CENTER)
add_text_box(slide, 1.5, 3.4, 10.3, 0.8,
             '—— 总书记的关切 \u00b7 落地的回响',
             font_size=22, color=C_GOLD, alignment=PP_ALIGN.CENTER)
add_text_box(slide, 1.5, 4.5, 10.3, 0.5,
             '来源：人民日报 2026年5月10日',
             font_size=14, color=C_GRAY, alignment=PP_ALIGN.CENTER)

add_rect(slide, 1.5, 5.3, 10.3, 1.6, RGBColor(0x2C, 0x2C, 0x44))
add_multi_text(slide, 1.8, 5.4, 9.7, 1.4, [
    '本期内容要点',
    '\u2022 素材原文精读与核心金句提炼    \u2022 6项最新政策补充（2025-2026）',
    '\u2022 4大典型案例深度解析              \u2022 4个申论写作角度详解',
    '\u2022 高分表达金句库                      \u2022 "是什么-为什么-怎么办"写作实战框架',
], font_size=13, color=C_LIGHT, bold_first=True)

# ====================================================================
# Slide 2: 目录
# ====================================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, C_WHITE)
add_rect(slide, 0, 0, 0.15, 7.5, C_RED)
add_text_box(slide, 0.8, 0.4, 5, 0.8, '目 录  CONTENTS',
             font_size=30, color=C_DARK, bold=True)
add_rect(slide, 0.8, 1.1, 2.5, 0.04, C_RED)
add_page_num(slide, 2)

sections = [
    ('PART 01', '素材背景与时代意义', '新就业形态的宏观视角'),
    ('PART 02', '原文精读与核心金句', '总书记重要论述提炼'),
    ('PART 03', '关键人物与事件梳理', '从基层到中央的回应链'),
    ('PART 04', '核心数据全景', '10大关键数据速查'),
    ('PART 05', '最新政策补充（2025-2026）', '4项重大政策逐项解析'),
    ('PART 06', '典型案例深度解析', '4个案例+申论价值点评'),
    ('PART 07', '申论角度深度解析', '4个写作角度详解'),
    ('PART 08', '高分表达金句库', '直接可用的申论语句'),
    ('PART 09', '写作实战框架', '"是什么-为什么-怎么办"三段论+范文示例'),
    ('PART 10', '总结回顾', '一页回顾全部要点'),
]
for i, (part, title, desc) in enumerate(sections):
    y = 1.5 + i * 0.56
    color = C_RED if i % 2 == 0 else C_BLUE
    add_text_box(slide, 1.2, y, 1.5, 0.5, part, font_size=14, color=color, bold=True)
    add_text_box(slide, 3.0, y, 5, 0.5, title, font_size=16, color=C_DARK_TEXT, bold=True)
    add_text_box(slide, 8.5, y + 0.02, 4, 0.5, desc, font_size=12, color=C_GRAY)

# ====================================================================
# Slide 3: PART 01 素材背景
# ====================================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, C_WHITE)
add_header_bar(slide, 'PART 01  素材背景与时代意义')
add_page_num(slide, 3)

add_text_box(slide, 0.8, 1.2, 12, 0.5, '什么是"新就业形态劳动者"？',
             font_size=22, color=C_DARK, bold=True)
add_multi_text(slide, 0.8, 1.8, 5.5, 2.5, [
    '指依托互联网平台就业的劳动者群体，主要包括：',
    '',
    '\u2022 外卖骑手（美团、饿了么等）',
    '\u2022 快递员（顺丰、京东、三通一达等）',
    '\u2022 网约车司机（滴滴、T3出行等）',
    '\u2022 货运司机（货拉拉、满帮等）',
    '\u2022 直播从业者（主播、运营、带货等）',
    '\u2022 家政服务、即时配送等平台用工者',
], font_size=14, color=C_DARK_TEXT)

add_rect(slide, 7, 1.2, 5.5, 3.5, C_COOL_BG)
add_text_box(slide, 7.3, 1.3, 5, 0.5, '时代意义',
             font_size=18, color=C_BLUE, bold=True)
add_multi_text(slide, 7.3, 1.9, 5, 2.8, [
    '\u2460 规模庞大：8400万人，占职工总数21%',
    '',
    '\u2461 经济支柱："城市流动血液"，维系城市运转',
    '',
    '\u2462 治理盲区：传统劳动关系制度难以覆盖，',
    '   社保缺失、算法控制、职业伤害保障空白',
    '',
    '\u2463 改革标本：新业态倒逼制度创新，',
    '   是社会治理现代化的重要试验田',
], font_size=13, color=C_DARK_TEXT)

add_rect(slide, 0.8, 5.2, 11.7, 1.8, C_WARM_BG)
add_text_box(slide, 1.0, 5.3, 11.3, 0.4, '为什么是申论热点素材？',
             font_size=16, color=C_RED, bold=True)
add_multi_text(slide, 1.0, 5.8, 11.3, 1.2, [
    '\u2022 涵盖"人民至上""制度创新""基层治理""科技与人"等多个申论核心考点',
    '\u2022 习近平总书记多次亲自关切和指示，具有极高的政治站位和引用价值',
    '\u2022 素材鲜活、案例丰富，适用于申论大作文、对策题、案例分析等多种题型',
    '\u2022 2026年密集出台重大政策（首个中央文件+职业伤害保障全国推开），时效性极强',
], font_size=13, color=C_DARK_TEXT)

# ====================================================================
# Slide 4: 原文精读 - 核心金句（上）
# ====================================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, C_WHITE)
add_header_bar(slide, 'PART 02  原文精读 \u00b7 核心金句（上）')
add_page_num(slide, 4)

quotes_data = [
    ('金句一', '"一个时期有一个时期的问题，一个群体有一个群体的困难，我们要重视起来，不断解决。"',
     '2020年9月 湖南考察暨基层代表座谈会',
     '体现"问题导向"的执政理念——不回避矛盾，不忽视弱势群体。',
     '关键词：问题导向 · 群体关怀 · 主动作为'),
    ('金句二', '"各级党委和政府一定要关心他们，为他们的生活、工作、学习提供好服务。"',
     '2026年春节前夕 北京看望慰问基层干部群众',
     '从"管理"到"服务"的理念转变，强调政府的服务职能。',
     '关键词：服务型政府 · 民生保障 · 基层关怀'),
    ('金句三', '"社会工作一定要加强，对这些年出现的快递小哥、网约车司机、电商从业人员等，在管理服务上要跟上，填补好这个空白。"',
     '2025年3月 全国两会 江苏代表团审议',
     '"填补空白"意味着承认制度滞后性，体现改革的紧迫感和使命担当。',
     '关键词：制度补位 · 治理跟进 · 填补空白'),
]

for i, (label, quote, source, analysis, keywords) in enumerate(quotes_data):
    y = 1.1 + i * 2.0
    add_rect(slide, 0.5, y, 12.3, 1.8, C_CARD_BG)
    add_rect(slide, 0.5, y, 0.08, 1.8, C_RED)
    add_text_box(slide, 0.8, y + 0.05, 2, 0.35, label,
                 font_size=14, color=C_RED, bold=True)
    add_text_box(slide, 0.8, y + 0.35, 8, 0.6, quote,
                 font_size=15, color=C_DARK, bold=False, font_name='KaiTi')
    add_text_box(slide, 9.5, y + 0.35, 3, 0.4, source,
                 font_size=10, color=C_GRAY)
    add_text_box(slide, 0.8, y + 0.95, 11.5, 0.4,
                 f'申论解读：{analysis}',
                 font_size=12, color=C_BLUE)
    add_text_box(slide, 0.8, y + 1.35, 11.5, 0.35, keywords,
                 font_size=11, color=C_GOLD, bold=True)

# ====================================================================
# Slide 5: 原文精读 - 核心金句（下）
# ====================================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, C_WHITE)
add_header_bar(slide, 'PART 02  原文精读 \u00b7 核心金句（下）')
add_page_num(slide, 5)

quotes_data2 = [
    ('金句四', '"快递现在成为城市的流动血液，你们很辛苦，城市运转离不开你们，很不容易。"',
     '习近平总书记在北京前门与快递小哥交流',
     '"流动血液"的比喻精准定位了新就业群体的社会价值——不是边缘人，而是城市运转的核心力量。',
     '关键词：价值认同 · 职业尊严 · 城市脉搏'),
    ('金句五', '"要完善多渠道灵活就业的社会保障制度。"',
     '习近平总书记重要指示',
     '直指痛点核心——灵活就业者的社保"真空地带"，为制度改革指明方向。',
     '关键词：社会保障 · 灵活就业 · 制度完善'),
]

for i, (label, quote, source, analysis, keywords) in enumerate(quotes_data2):
    y = 1.1 + i * 2.2
    add_rect(slide, 0.5, y, 12.3, 2.0, C_CARD_BG)
    add_rect(slide, 0.5, y, 0.08, 2.0, C_RED)
    add_text_box(slide, 0.8, y + 0.05, 2, 0.35, label,
                 font_size=14, color=C_RED, bold=True)
    add_text_box(slide, 0.8, y + 0.4, 8, 0.6, quote,
                 font_size=15, color=C_DARK, font_name='KaiTi')
    add_text_box(slide, 9.5, y + 0.4, 3, 0.4, source,
                 font_size=10, color=C_GRAY)
    add_text_box(slide, 0.8, y + 1.0, 11.5, 0.5,
                 f'申论解读：{analysis}',
                 font_size=12, color=C_BLUE)
    add_text_box(slide, 0.8, y + 1.5, 11.5, 0.35, keywords,
                 font_size=11, color=C_GOLD, bold=True)

add_rect(slide, 0.5, 5.8, 12.3, 1.2, RGBColor(0xE8, 0xF6, 0xF3))
add_text_box(slide, 0.8, 5.9, 11.7, 0.3, '引用技巧提示',
             font_size=14, color=C_GREEN, bold=True)
add_multi_text(slide, 0.8, 6.3, 11.7, 0.7, [
    '\u2022 开头引用：直接用金句一/二作为文章开篇引言，提升政治站位',
    '\u2022 论证引用：金句三"填补空白"适合论证"制度供给跟进"类分论点',
    '\u2022 结尾升华：金句四"流动血液"适合结尾处升华主题',
], font_size=12, color=C_DARK_TEXT)

# ====================================================================
# Slide 6: 关键人物与事件梳理
# ====================================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, C_WHITE)
add_header_bar(slide, 'PART 03  关键人物与事件梳理')
add_page_num(slide, 6)

events = [
    ('2020.09', '湖南', '货运司机龙兵在座谈会反映行业痛点\n总书记：重视起来，不断解决', C_RED),
    ('2020.11', '全国', '4部门开展道路限高限宽设施\n和检查卡点专项整治', C_BLUE),
    ('2023', '全国', '中央社会工作部成立\n省市县三级部门组建完成', C_GREEN),
    ('2025.03', '全国两会', '总书记：管理服务上要跟上\n填补好这个空白', C_GOLD),
    ('2026.02', '北京', '总书记春节前看望外卖骑手\n叮嘱关心服务好新就业群体', C_RED),
    ('2026.03', '全国', '四部门印发《算法协商指引》\n15家平台签订协议', C_BLUE),
    ('2026.04', '全国', '中办国办发布首个中央文件\n《关于加强新就业群体服务管理的意见》', C_RED),
    ('2026.07', '全国', '职业伤害保障\n31省份全面推开', C_GREEN),
]

add_text_box(slide, 0.8, 1.0, 12, 0.5, '从基层反映 → 中央决策 → 制度落地 的完整回应链',
             font_size=16, color=C_DARK, bold=True)

for i, (time, place, desc, color) in enumerate(events):
    x = 0.5 + (i % 4) * 3.15
    y = 1.7 + (i // 4) * 2.8
    add_rect(slide, x, y, 2.9, 2.5, C_CARD_BG)
    add_rect(slide, x, y, 2.9, 0.5, color)
    add_text_box(slide, x, y + 0.05, 2.9, 0.4, f'{time} | {place}',
                 font_size=11, color=C_WHITE, bold=True, alignment=PP_ALIGN.CENTER)
    add_text_box(slide, x + 0.15, y + 0.6, 2.6, 1.8, desc,
                 font_size=12, color=C_DARK_TEXT)

# ====================================================================
# Slide 7: 核心数据全景（上）
# ====================================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, C_WHITE)
add_header_bar(slide, 'PART 04  核心数据全景（上）\u2014\u2014 规模与服务')
add_page_num(slide, 7)

data_cards = [
    ('8400\u4e07', '新就业形态劳动者总量', '占职工总数的21%\n是经济社会发展不可或缺的重要力量', C_RED),
    ('4.5\u4e07\u4e2a', '暖"新"驿站全国建成', '提供饮水、充电、休息、急救药箱\n技能提升、法律援助等服务', C_BLUE),
    ('3.5\u4e07\u4e2a', '友好场景建成数量', '友好社区、友好商圈等\n系列友好场景', C_GREEN),
    ('2000\u591a\u4e2a', '"司机之家"全国建成', '为货运司机提供\n洗衣、淋浴等服务', C_GOLD),
]

for i, (num, title, desc, color) in enumerate(data_cards):
    x = 0.5 + (i % 2) * 6.3
    y = 1.2 + (i // 2) * 3.0
    add_rect(slide, x, y, 5.9, 2.7, C_CARD_BG)
    add_rect(slide, x, y, 0.1, 2.7, color)
    add_text_box(slide, x + 0.4, y + 0.2, 5.2, 0.8, num,
                 font_size=40, color=color, bold=True)
    add_text_box(slide, x + 0.4, y + 1.0, 5.2, 0.4, title,
                 font_size=16, color=C_DARK, bold=True)
    add_text_box(slide, x + 0.4, y + 1.5, 5.2, 1.0, desc,
                 font_size=12, color=C_GRAY)

# ====================================================================
# Slide 8: 核心数据全景（下）
# ====================================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, C_WHITE)
add_header_bar(slide, 'PART 04  核心数据全景（下）\u2014\u2014 保障与治理')
add_page_num(slide, 8)

data_cards2 = [
    ('2700\u4e07+', '职业伤害保障累计参保', '2026年7月起31省份全面推开\n不以劳动关系为参保前提', C_RED),
    ('2000\u4e07+', '算法协商覆盖劳动者', '15家平台签订专项协议\n覆盖出行、配送、货运等行业', C_BLUE),
    ('3000\u4f59\u5bb6', '一站式调解中心', '坚持新时代"枫桥经验"\n多部门协同调解劳动纠纷', C_GREEN),
    ('3\u4e07\u591a\u4ef6', '累计调解劳动纠纷', '涉及劳动报酬、工伤赔偿\n合同争议等各类纠纷', C_GOLD),
]

for i, (num, title, desc, color) in enumerate(data_cards2):
    x = 0.5 + (i % 2) * 6.3
    y = 1.2 + (i // 2) * 3.0
    add_rect(slide, x, y, 5.9, 2.7, C_CARD_BG)
    add_rect(slide, x, y, 0.1, 2.7, color)
    add_text_box(slide, x + 0.4, y + 0.2, 5.2, 0.8, num,
                 font_size=40, color=color, bold=True)
    add_text_box(slide, x + 0.4, y + 1.0, 5.2, 0.4, title,
                 font_size=16, color=C_DARK, bold=True)
    add_text_box(slide, x + 0.4, y + 1.5, 5.2, 1.0, desc,
                 font_size=12, color=C_GRAY)

# ====================================================================
# Slide 9: 政策1 - 首个中央文件
# ====================================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, C_WHITE)
add_header_bar(slide, 'PART 05  最新政策 \u2460 首个中央文件')
add_page_num(slide, 9)

add_rect(slide, 0.5, 1.1, 12.3, 1.2, C_WARM_BG)
add_text_box(slide, 0.8, 1.15, 11.7, 0.4,
             '《关于加强新就业群体服务管理的意见》',
             font_size=20, color=C_RED, bold=True)
add_text_box(slide, 0.8, 1.6, 11.7, 0.6,
             '2026年4月26日 中共中央办公厅、国务院办公厅发布  |  我国首个专门关于新就业群体服务管理的中央文件',
             font_size=13, color=C_DARK_TEXT)

add_text_box(slide, 0.8, 2.5, 5.5, 0.4, '核心定位',
             font_size=16, color=C_BLUE, bold=True)
add_multi_text(slide, 0.8, 3.0, 5.5, 1.8, [
    '\u2022 新就业群体是"社会主义劳动者的重要组成部分"',
    '\u2022 是"经济社会发展不可或缺的重要力量"',
    '',
    '目标时间表：',
    '\u2022 到2027年：劳动用工逐步规范，从业环境显著改善',
    '\u2022 3-5年后：权益保障更加充分，职业认可度显著提升',
], font_size=13, color=C_DARK_TEXT)

add_text_box(slide, 7, 2.5, 5.5, 0.4, '六大重点领域',
             font_size=16, color=C_BLUE, bold=True)

areas = [
    ('\u2460 思想政治引领', '加强党建覆盖、工会组建'),
    ('\u2461 权益保障', '劳动报酬、休息权益、恶劣天气保护'),
    ('\u2462 算法治理', '规范算法、提高透明度、协商机制'),
    ('\u2463 社会保障', '职业伤害保障、医保、住房公积金'),
    ('\u2464 职业发展', '技能培训、职业认定、晋升通道'),
    ('\u2465 社会融入', '公共服务均等化、子女教育保障'),
]
for i, (area, detail) in enumerate(areas):
    y = 3.0 + i * 0.55
    add_text_box(slide, 7.0, y, 2.5, 0.45, area,
                 font_size=12, color=C_RED, bold=True)
    add_text_box(slide, 9.5, y, 3.2, 0.45, detail,
                 font_size=11, color=C_DARK_TEXT)

add_rect(slide, 0.5, 6.2, 12.3, 0.8, C_COOL_BG)
add_text_box(slide, 0.8, 6.25, 11.7, 0.7,
             '申论价值：首个中央文件 = 顶层设计到位，体现"党中央对新就业群体的高度重视"——可用于论证"制度供给的及时性与系统性"',
             font_size=13, color=C_BLUE, bold=True)

# ====================================================================
# Slide 10: 政策2 - 职业伤害保障
# ====================================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, C_WHITE)
add_header_bar(slide, 'PART 05  最新政策 \u2461 职业伤害保障全国推开')
add_page_num(slide, 10)

add_rect(slide, 0.5, 1.1, 12.3, 1.0, C_WARM_BG)
add_text_box(slide, 0.8, 1.15, 11.7, 0.35,
             '2026年7月1日起 | 31个省份 + 新疆生产建设兵团 全面推开',
             font_size=18, color=C_RED, bold=True)
add_text_box(slide, 0.8, 1.55, 11.7, 0.45,
             '"建立健全职业伤害保障制度"已写入"十五五"规划纲要',
             font_size=14, color=C_DARK_TEXT)

add_text_box(slide, 0.5, 2.3, 6, 0.4, '制度创新亮点',
             font_size=16, color=C_BLUE, bold=True)
add_multi_text(slide, 0.5, 2.8, 6, 2.5, [
    '\u2022 不以劳动关系为参保前提',
    '  （突破传统工伤保险的"劳动关系"门槛）',
    '',
    '\u2022 按日参保、按单计费、月度缴费',
    '  （适配平台经济灵活工作特征）',
    '',
    '\u2022 保障内容：医疗费、一次性伤残补助金、',
    '  伤残津贴等',
    '',
    '\u2022 累计参保已超 2700万人',
], font_size=13, color=C_DARK_TEXT)

add_text_box(slide, 7, 2.3, 5.5, 0.4, '"三年三步走"推进路径',
             font_size=16, color=C_BLUE, bold=True)

steps = [
    ('第一步（2022-2024）', '7省份试点 → 扩至17省份\n覆盖出行和即时配送行业7家平台'),
    ('第二步（2025-2026）', '扩至31省份\n新增出行、即时配送、同城货运\n共计新增14家平台'),
    ('第三步（2026-2027）', '全国全面推开\n中小平台企业年内总体纳入'),
]
for i, (step, desc) in enumerate(steps):
    y = 2.8 + i * 1.5
    add_rect(slide, 7, y, 5.5, 1.3, C_CARD_BG)
    add_rect(slide, 7, y, 5.5, 0.4, C_GREEN if i < 2 else C_GOLD)
    add_text_box(slide, 7.1, y + 0.02, 5.3, 0.35, step,
                 font_size=12, color=C_WHITE, bold=True)
    add_text_box(slide, 7.2, y + 0.45, 5.1, 0.8, desc,
                 font_size=11, color=C_DARK_TEXT)

add_rect(slide, 0.5, 6.5, 12.3, 0.7, C_COOL_BG)
add_text_box(slide, 0.8, 6.55, 11.7, 0.6,
             '申论价值："不以劳动关系为前提"= 制度创新突破传统框架，体现"改革要敢于破除体制机制障碍"——论证"精准制度供给"的典型素材',
             font_size=13, color=C_BLUE, bold=True)

# ====================================================================
# Slide 11: 政策3 - 算法协商指引
# ====================================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, C_WHITE)
add_header_bar(slide, 'PART 05  最新政策 \u2462 算法协商指引')
add_page_num(slide, 11)

add_rect(slide, 0.5, 1.1, 12.3, 0.8, C_WARM_BG)
add_text_box(slide, 0.8, 1.15, 11.7, 0.35,
             '《平台劳动规则和算法协商指引（试行）》',
             font_size=18, color=C_RED, bold=True)
add_text_box(slide, 0.8, 1.55, 11.7, 0.3,
             '2026年3月 | 全总 + 人社部 + 交通运输部 + 市场监管总局 四部门联合印发',
             font_size=13, color=C_DARK_TEXT)

add_text_box(slide, 0.5, 2.1, 6, 0.4, '五大协商核心内容',
             font_size=16, color=C_BLUE, bold=True)

items = [
    ('\u2460 订单分配', '分播单机制透明化'),
    ('\u2461 收入与抽成', '合理确定抽佣比例和上限'),
    ('\u2462 工作时长与休息', '防疲劳驾驶、恶劣天气保护'),
    ('\u2463 时间预估与路线规划', '"算法取中"原则，动态调整'),
    ('\u2464 考核与奖惩', '避免"一罚了之"，设预警机制'),
]
for i, (item, desc) in enumerate(items):
    y = 2.6 + i * 0.7
    add_rect(slide, 0.5, y, 0.08, 0.55, C_RED)
    add_text_box(slide, 0.8, y, 2.5, 0.5, item,
                 font_size=14, color=C_DARK, bold=True)
    add_text_box(slide, 3.3, y + 0.02, 3, 0.5, desc,
                 font_size=12, color=C_GRAY)

add_text_box(slide, 7, 2.1, 5.5, 0.4, '平台改革典型案例',
             font_size=16, color=C_BLUE, bold=True)

cases = [
    ('美团', '全面取消超时扣款，改为积分预警机制\n养老保险补贴覆盖全国百万骑手', C_GOLD),
    ('货拉拉', '降低部分长里程订单抽佣比例\n设定抽佣金额上限\n投入3.38亿元优化安全系统', C_GREEN),
    ('滴滴', '最高抽成从29%降到27%\n北京司机平均每月多赚580元', C_BLUE),
]
for i, (name, desc, color) in enumerate(cases):
    y = 2.6 + i * 1.4
    add_rect(slide, 7, y, 5.5, 1.2, C_CARD_BG)
    add_rect(slide, 7, y, 0.08, 1.2, color)
    add_text_box(slide, 7.3, y + 0.05, 1.5, 0.35, name,
                 font_size=14, color=color, bold=True)
    add_text_box(slide, 7.3, y + 0.4, 5, 0.7, desc,
                 font_size=11, color=C_DARK_TEXT)

add_rect(slide, 0.5, 6.5, 12.3, 0.7, C_COOL_BG)
add_text_box(slide, 0.8, 6.55, 11.7, 0.6,
             '申论价值："算法取中"= 在效率与公平间找到平衡点，体现"科技向善"——论证"技术治理要坚持以人为本"',
             font_size=13, color=C_BLUE, bold=True)

# ====================================================================
# Slide 12: 政策4 - 中央社会工作部 + 暖新驿站
# ====================================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, C_WHITE)
add_header_bar(slide, 'PART 05  最新政策 \u2463 组织保障与服务阵地')
add_page_num(slide, 12)

add_text_box(slide, 0.5, 1.1, 6, 0.5, '中央社会工作部',
             font_size=20, color=C_RED, bold=True)
add_multi_text(slide, 0.5, 1.7, 6, 2.5, [
    '\u2022 2023年成立，省市县三级部门组建完成',
    '\u2022 统筹新就业群体服务管理',
    '\u2022 推动党的组织和工作覆盖新就业群体',
    '',
    '意义：',
    '\u2022 机构改革 = 对新治理命题的组织回应',
    '\u2022 打通"最后一公里"有了专门的责任主体',
    '\u2022 体现"党建引领社会治理"的制度优势',
], font_size=13, color=C_DARK_TEXT)

add_text_box(slide, 7, 1.1, 5.5, 0.5, '暖"新"服务阵地建设',
             font_size=20, color=C_RED, bold=True)
add_multi_text(slide, 7, 1.7, 5.5, 2.5, [
    '全国已打造暖"新"驿站 4.5万个',
    '',
    '标杆案例：北京西城区长椿街暖"新"蜂巢驿站',
    '\u2022 配备：饮水机、药箱、雨具、充电设施',
    '\u2022 服务：技能提升、法律援助（不定期）',
    '\u2022 共建：区委社会工作部联合多部门、街道',
    '',
    '功能定位："路上的家"——',
    '从基础休憩到技能提升的全链条服务',
], font_size=13, color=C_DARK_TEXT)

add_rect(slide, 0.5, 4.6, 12.3, 2.5, C_CARD_BG)
add_text_box(slide, 0.8, 4.7, 11.7, 0.4, '常态化协商恳谈机制',
             font_size=16, color=C_BLUE, bold=True)
add_multi_text(slide, 0.8, 5.2, 5.5, 1.8, [
    '建立权益重要事项常态化协商恳谈机制：',
    '',
    '\u2022 多部门 + 街道社区 + 平台企业共同组织',
    '\u2022 骑手恳谈会找痛点、疏堵点、解难点',
    '\u2022 劳动者代表参与算法规则制定过程',
    '\u2022 体现"协商民主"在基层治理的具体实践',
], font_size=12, color=C_DARK_TEXT)
add_multi_text(slide, 7, 5.2, 5.5, 1.8, [
    '"换位跑一次"行动：',
    '',
    '\u2022 杭州干部郑文星跑单300+单',
    '\u2022 精准发现：充电桩不如换电柜省时、',
    '  微波炉赶不上骑手吃饭节奏',
    '\u2022 推动驿站功能升级 = "汗水里的感受',
    '  变为制度上的回应"',
], font_size=12, color=C_DARK_TEXT)

# ====================================================================
# Slide 13-16: 典型案例深度解析
# ====================================================================
case_slides = [
    {
        'title': 'PART 06  案例 \u2460 痛点变靶点——龙兵与道路限高整治',
        'bg_event': '2020年9月 湖南考察暨基层代表座谈会',
        'event': '货运司机龙兵面对面向习近平总书记反映行业痛点：道路限高限宽设施过多、检查卡点频繁，严重影响货运效率和司机收入。',
        'response': '不到2个月，4部门联合开展道路限高限宽设施和检查卡点专项整治。几年来，全国建起2000多个"司机之家"，提供洗衣、淋浴、休息等暖心服务。',
        'value': [
            '\u2022 "看准了就抓紧干"——执行力背后是执政为民的务实作风',
            '\u2022 "一份执行力，连着党心民心"——基层声音直达中央的制度通道',
            '\u2022 体现"人民至上不是抽象概念，而是具体行动"',
        ],
        'usage': '适用题型：对策题（如何回应群众诉求）、案例分析（政府执行力）、大作文（民有所呼 我有所应）',
    },
    {
        'title': 'PART 06  案例 \u2461 换位跑一次——郑文星的300单体验',
        'bg_event': '2024年 浙江杭州滨江区长河街道',
        'event': '干部郑文星利用业余时间在多个外卖平台配送300多单，通过2个月的亲身体验，精准发现了多个容易被忽视的痛点。',
        'response': '发现：充电桩没有换电柜省时，微波炉赶不上骑手跑单时的吃饭节奏，雨天防护装备不足……据此推动街道辖区骑手驿站功能全面调整升级。多地开展"换位跑一次"行动。',
        'value': [
            '\u2022 "汗水里的感受变为制度上的回应"',
            '\u2022 从"坐在办公室想对策"到"走进一线找问题"——工作方法论的转变',
            '\u2022 体现新时代群众路线：深入实际、深入群众、深入基层',
        ],
        'usage': '适用题型：大作文（群众路线、调查研究）、对策题（如何精准回应需求）、案例分析（基层治理创新）',
    },
    {
        'title': 'PART 06  案例 \u2462 从被困到协商——算法治理的范式转换',
        'bg_event': '2025-2026年 全国多地',
        'event': '北京外卖小哥孙琦曾被算法困扰：配送时间短，商家出餐慢等不可控因素多，超时就扣款。他在骑手恳谈会上诉烦恼、提建议。',
        'response': '算法在配送时间、路线规划等多个方面改进优化。多部门开展多轮网络平台算法专项治理，有关部门、街道社区和平台企业组织骑手恳谈会。美团全面取消超时扣款，改为积分预警。',
        'value': [
            '\u2022 从"被算法支配"到"与算法协商"——治理范式的根本转换',
            '\u2022 骑手从"沉默的执行者"变为"规则的参与者"',
            '\u2022 体现"科技向善"——技术应服务于人，而非支配人',
        ],
        'usage': '适用题型：大作文（科技与人、算法治理）、分析题（技术伦理）、对策题（如何规范平台经济）',
    },
    {
        'title': 'PART 06  案例 \u2463 枫桥经验新实践——"主播有话说"',
        'bg_event': '2025年 浙江杭州钱塘智慧城',
        'event': '钱塘智慧城集聚众多直播行业新就业形态劳动者，劳动争议投诉量逐年上升：薪资纠纷、解约补偿、培训费争议等问题突出。',
        'response': '2025年初，当地上线"主播有话说"解纷平台，多部门一站式调解矛盾纠纷。各地已建立一站式调解中心3000余家，累计调解相关纠纷3万多件。',
        'value': [
            '\u2022 新时代"枫桥经验"在新业态领域的创新实践',
            '\u2022 "小事不出社区，大事不出街道"的治理理念延伸到平台经济',
            '\u2022 体现"共建共治共享"——多元主体参与纠纷化解',
        ],
        'usage': '适用题型：大作文（基层治理、枫桥经验）、案例分析（纠纷化解机制）、对策题（如何维护劳动者权益）',
    },
]

for idx, case in enumerate(case_slides):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide, C_WHITE)
    add_header_bar(slide, case['title'])
    add_page_num(slide, 13 + idx)

    add_rect(slide, 0.5, 1.0, 12.3, 0.5, C_WARM_BG)
    add_text_box(slide, 0.8, 1.05, 11.7, 0.4, case['bg_event'],
                 font_size=14, color=C_RED, bold=True)

    add_text_box(slide, 0.5, 1.7, 6, 0.4, '事件经过',
                 font_size=16, color=C_BLUE, bold=True)
    add_text_box(slide, 0.5, 2.1, 6, 1.5, case['event'],
                 font_size=13, color=C_DARK_TEXT)

    add_text_box(slide, 0.5, 3.5, 6, 0.4, '落地回应',
                 font_size=16, color=C_GREEN, bold=True)
    add_text_box(slide, 0.5, 3.9, 6, 1.5, case['response'],
                 font_size=13, color=C_DARK_TEXT)

    add_rect(slide, 7, 1.7, 5.8, 3.7, C_COOL_BG)
    add_text_box(slide, 7.2, 1.8, 5.4, 0.4, '申论价值解析',
                 font_size=16, color=C_BLUE, bold=True)
    add_multi_text(slide, 7.2, 2.3, 5.4, 2.0, case['value'],
                   font_size=13, color=C_DARK_TEXT)

    add_rect(slide, 0.5, 5.8, 12.3, 1.2, C_CARD_BG)
    add_rect(slide, 0.5, 5.8, 12.3, 0.08, C_GOLD)
    add_text_box(slide, 0.8, 5.95, 11.7, 0.3, '适用场景',
                 font_size=14, color=C_GOLD, bold=True)
    add_text_box(slide, 0.8, 6.35, 11.7, 0.5, case['usage'],
                 font_size=13, color=C_DARK_TEXT)

# ====================================================================
# Slide 17-20: 申论角度深度解析
# ====================================================================
angle_slides = [
    {
        'title': 'PART 07  角度 \u2460 人民至上的执政理念',
        'color': C_RED,
        'core': '从总书记多次深入基层、与快递小哥和货运司机面对面交流，到痛点迅速转化为改革靶点，体现了"人民至上"不是抽象概念，而是具体行动。',
        'evidence': [
            '\u2022 湖南座谈会 → 不到2个月启动专项整治 = 效率',
            '\u2022 春节看望外卖骑手 → 叮嘱"一定要关心他们" = 温度',
            '\u2022 全国两会 → "填补空白" = 担当',
            '\u2022 中央文件发布 = 制度化、长效化',
        ],
        'how_to_use': '论证"以人民为中心的发展思想"的实践逻辑。可作为大作文的总论点或第一个分论点。',
        'sample_title': '分论点示例',
        'sample': "\u201c\u4eba\u6c11\u81f3\u4e0a\uff0c\u4e0d\u662f\u6302\u5728\u5899\u4e0a\u7684\u6807\u8bed\uff0c\u800c\u662f\u843d\u5728\u7fa4\u4f17\u5fc3\u574e\u4e0a\u7684\u884c\u52a8\u3002\u4ece\u603b\u4e66\u8bb0\u4e0e\u5feb\u9012\u5c0f\u54e5\u7684\u4eb2\u5207\u4ea4\u6d41\uff0c\u5230\u4e0d\u5230\u4e24\u4e2a\u6708\u5c31\u542f\u52a8\u7684\u4e13\u9879\u6574\u6cbb\uff0c\u6211\u4eec\u770b\u5230\u7684\u662f\u2018\u770b\u51c6\u4e86\u5c31\u6293\u7d27\u5e72\u2019\u7684\u679c\u65ad\uff0c\u66f4\u662f\u2018\u4e00\u4efd\u6267\u884c\u529b\uff0c\u8fde\u7740\u515a\u5fc3\u6c11\u5fc3\u2019\u7684\u6df1\u60c5\u3002\u201d",
    },
    {
        'title': 'PART 07  角度 \u2461 制度供给的精准性',
        'color': C_BLUE,
        'core': '从职业伤害保障"不以劳动关系为前提"的制度创新，到"按日参保、按单计费"的灵活设计，再到算法协商"取中原则"，体现了制度供给不搞"一刀切"，而是精准匹配新业态特征。',
        'evidence': [
            '\u2022 职业伤害保障突破"劳动关系"门槛 = 敢于破旧',
            '\u2022 "按日参保、按单计费" = 精准适配',
            '\u2022 "算法取中"而非一刀禁止 = 平衡治理',
            '\u2022 首个中央文件系统部署 = 制度体系化',
        ],
        'how_to_use': '论证"深化改革要坚持问题导向""制度创新要与时俱进"。适合政策分析类和改革创新类话题。',
        'sample_title': '分论点示例',
        'sample': "\u201c\u9762\u5bf98400\u4e07\u65b0\u5c31\u4e1a\u5f62\u6001\u52b3\u52a8\u8005\u7684\u5236\u5ea6\u8bc9\u6c42\uff0c\u6539\u9769\u8005\u6ca1\u6709\u524a\u8db3\u9002\u5c65\uff0c\u800c\u662f\u91cf\u4f53\u88c1\u8863\u2014\u2014\u2018\u4e0d\u4ee5\u52b3\u52a8\u5173\u7cfb\u4e3a\u524d\u63d0\u2019\u6253\u7834\u4e86\u4f20\u7edf\u5de5\u4f24\u4fdd\u9669\u7684\u95e8\u69db\uff0c\u2018\u6309\u65e5\u53c2\u4fdd\u3001\u6309\u5355\u8ba1\u8d39\u2019\u7cbe\u51c6\u5bf9\u63a5\u4e86\u7075\u6d3b\u7528\u5de5\u7684\u73b0\u5b9e\u7279\u5f81\u3002\u8fd9\u542f\u793a\u6211\u4eec\uff1a\u597d\u7684\u5236\u5ea6\u4e0d\u662f\u523b\u821f\u6c42\u5251\uff0c\u800c\u662f\u56e0\u65f6\u800c\u53d8\u3001\u56e0\u52bf\u800c\u65b0\u3002\u201d",
    },
    {
        'title': 'PART 07  角度 \u2462 共建共治共享的社会治理',
        'color': C_GOLD,
        'core': '骑手恳谈会让算法从"黑箱"走向透明，"换位跑一次"让干部从"管理者"变为"体验者"，"主播有话说"让纠纷从"上访"变为"协商"。多元主体参与治理，体现了共建共治共享的社会治理格局。',
        'evidence': [
            '\u2022 骑手恳谈会 = 劳动者参与规则制定',
            '\u2022 "换位跑一次" = 政府深入一线体验',
            '\u2022 "主播有话说" = 多部门协同调解',
            '\u2022 暖"新"驿站共建 = 社会力量参与',
        ],
        'how_to_use': '论证"社会治理现代化""多元共治""新时代群众路线"。适合基层治理、社会管理类话题。',
        'sample_title': '分论点示例',
        'sample': "\u201c\u4ece\u9a91\u624b\u61b3\u8c08\u4f1a\u4e0a\u7684\u4e00\u58f0\u2018\u6211\u6709\u610f\u89c1\u2019\uff0c\u5230\u7b97\u6cd5\u89c4\u5219\u7684\u4e00\u6b21\u4f18\u5316\uff0c\u6298\u5c04\u51fa\u7684\u662f\u793e\u4f1a\u6cbb\u7406\u4ece\u2018\u653f\u5e9c\u72ec\u5531\u2019\u5230\u2018\u591a\u65b9\u5408\u5531\u2019\u7684\u6df1\u523b\u8f6c\u53d8\u3002\u5f53\u7ba1\u7406\u8005\u613f\u610f\u6362\u4e0a\u9a91\u624b\u670d\u8dd1\u4e00\u6b21\u5355\uff0c\u5f53\u52b3\u52a8\u8005\u80fd\u5728\u61b3\u8c08\u4f1a\u4e0a\u4e3a\u81ea\u5df1\u7684\u6743\u76ca\u53d1\u58f0\uff0c\u5171\u5efa\u5171\u6cbb\u5171\u4eab\u5c31\u4e0d\u518d\u662f\u7406\u8bba\u6784\u60f3\uff0c\u800c\u662f\u6d3b\u751f\u751f\u7684\u57fa\u5c42\u5b9e\u8df5\u3002\u201d",
    },
    {
        'title': 'PART 07  角度 \u2463 科技与人的辩证关系',
        'color': C_GREEN,
        'core': '算法既是效率工具也可能成为"数字枷锁"。从"算法困人"到"算法取中"、从超时扣款到积分预警，体现了技术治理的价值回归——科技应当服务于人、而非支配人。',
        'evidence': [
            '\u2022 "算法困人" → "算法取中" = 价值纠偏',
            '\u2022 超时扣款 → 积分预警 = 治理温度',
            '\u2022 算法黑箱 → 规则公开 = 知情权保障',
            '\u2022 防疲劳系统 = 安全优先于效率',
        ],
        'how_to_use': '论证"科技向善""技术伦理""数字时代的人文关怀"。适合科技与社会、数字治理类话题。',
        'sample_title': '分论点示例',
        'sample': "\u201c\u5f53\u914d\u9001\u65f6\u95f4\u88ab\u538b\u7f29\u5230\u5206\u79d2\uff0c\u5f53\u8def\u7ebf\u88ab\u89c4\u5212\u6210\u4e00\u6761\u4e0d\u5bb9\u504f\u5dee\u7684\u8f68\u8ff9\uff0c\u7b97\u6cd5\u4ece\u2018\u6548\u7387\u5f15\u64ce\u2019\u5f02\u5316\u4e3a\u4e86\u2018\u6570\u5b57\u67b7\u9501\u2019\u3002\u800c\u4ece\u2018\u8d85\u65f6\u6263\u6b3e\u2019\u5230\u2018\u79ef\u5206\u9884\u8b66\u2019\u7684\u8f6c\u53d8\u544a\u8bc9\u6211\u4eec\uff1a\u6280\u672f\u7684\u6e29\u5ea6\uff0c\u53d6\u51b3\u4e8e\u6211\u4eec\u662f\u5426\u5c06\u2018\u4eba\u2019\u653e\u5728\u7b97\u6cd5\u7684\u4e2d\u5fc3\u3002\u79d1\u6280\u5411\u5584\uff0c\u4e0d\u662f\u4e00\u53e5\u53e3\u53f7\uff0c\u800c\u662f\u6bcf\u4e00\u6b21\u7b97\u6cd5\u4f18\u5316\u4e2d\u5bf9\u52b3\u52a8\u8005\u5c0a\u4e25\u7684\u5c0a\u91cd\u3002\u201d",
    },
]

for idx, angle in enumerate(angle_slides):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide, C_WHITE)
    add_header_bar(slide, angle['title'])
    add_page_num(slide, 17 + idx)

    add_rect(slide, 0.5, 1.0, 12.3, 1.3, C_CARD_BG)
    add_rect(slide, 0.5, 1.0, 0.08, 1.3, angle['color'])
    add_text_box(slide, 0.8, 1.05, 11.7, 0.35, '核心论点',
                 font_size=14, color=angle['color'], bold=True)
    add_text_box(slide, 0.8, 1.4, 11.7, 0.8, angle['core'],
                 font_size=14, color=C_DARK_TEXT)

    add_text_box(slide, 0.5, 2.5, 5.8, 0.4, '论据支撑',
                 font_size=15, color=C_BLUE, bold=True)
    add_multi_text(slide, 0.5, 2.9, 5.8, 1.5, angle['evidence'],
                   font_size=13, color=C_DARK_TEXT)

    add_rect(slide, 7, 2.5, 5.8, 1.6, C_COOL_BG)
    add_text_box(slide, 7.2, 2.55, 5.4, 0.35, '使用指导',
                 font_size=14, color=C_BLUE, bold=True)
    add_text_box(slide, 7.2, 2.95, 5.4, 1.0, angle['how_to_use'],
                 font_size=13, color=C_DARK_TEXT)

    add_rect(slide, 0.5, 4.5, 12.3, 2.7, C_WARM_BG)
    add_rect(slide, 0.5, 4.5, 12.3, 0.08, angle['color'])
    add_text_box(slide, 0.8, 4.6, 11.7, 0.4, angle['sample_title'],
                 font_size=15, color=angle['color'], bold=True)
    add_text_box(slide, 0.8, 5.1, 11.7, 2.0, angle['sample'],
                 font_size=14, color=C_DARK_TEXT, font_name='KaiTi')

# ====================================================================
# Slide 21: 主题词与适用话题
# ====================================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, C_WHITE)
add_header_bar(slide, 'PART 07  主题词与适用话题速查')
add_page_num(slide, 21)

add_text_box(slide, 0.5, 1.1, 6, 0.4, '可提炼的申论主题词',
             font_size=18, color=C_RED, bold=True)

keywords = [
    ('人民至上 \u00b7 以人为本', C_RED),
    ('新就业形态治理', C_BLUE),
    ('灵活就业保障', C_GREEN),
    ('算法治理 \u00b7 科技向善', C_GOLD),
    ('基层治理创新', C_PURPLE),
    ('新时代枫桥经验', C_RED),
    ('民有所呼 我有所应', C_BLUE),
    ('共建共治共享', C_GREEN),
    ('社会治理现代化', C_GOLD),
    ('制度供给精准性', C_PURPLE),
]
for i, (kw, color) in enumerate(keywords):
    x = 0.5 + (i % 2) * 3.2
    y = 1.6 + (i // 2) * 0.6
    add_rect(slide, x, y, 3.0, 0.45, C_CARD_BG)
    add_rect(slide, x, y, 0.06, 0.45, color)
    add_text_box(slide, x + 0.2, y + 0.02, 2.7, 0.4, kw,
                 font_size=13, color=C_DARK_TEXT, bold=True)

add_text_box(slide, 7, 1.1, 5.5, 0.4, '适用申论话题',
             font_size=18, color=C_RED, bold=True)

topics = [
    '\u2022 民生保障与社会公平',
    '\u2022 新业态治理与制度创新',
    '\u2022 科技伦理与数字治理',
    '\u2022 基层社会治理现代化',
    '\u2022 政府执行力与回应力',
    '\u2022 群众路线与调查研究',
    '\u2022 改革攻坚与制度突破',
    '\u2022 城市管理与公共服务',
    '\u2022 劳动者权益与社会保障',
    '\u2022 平台经济规范发展',
]
add_multi_text(slide, 7, 1.6, 5.5, 4.0, topics,
               font_size=13, color=C_DARK_TEXT, line_space=1.5)

add_rect(slide, 0.5, 5.3, 12.3, 1.8, C_COOL_BG)
add_text_box(slide, 0.8, 5.4, 11.7, 0.4, '适用题型指南',
             font_size=16, color=C_BLUE, bold=True)
add_multi_text(slide, 0.8, 5.9, 5.5, 1.2, [
    '\u2022 申论大作文：总论点（人民至上）+ 分论点',
    '\u2022 提出对策：多角度、多层次回应',
    '\u2022 案例分析：4大典型案例直接套用',
], font_size=13, color=C_DARK_TEXT)
add_multi_text(slide, 7, 5.9, 5.5, 1.2, [
    '\u2022 概括归纳：政策要点提炼',
    '\u2022 综合分析：制度创新的意义与启示',
    '\u2022 应用文写作：调研报告、建议书等',
], font_size=13, color=C_DARK_TEXT)

# ====================================================================
# Slide 22-23: 高分金句库
# ====================================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, C_DARK)
add_rect(slide, 0, 0, 13.333, 0.06, C_GOLD)
add_text_box(slide, 0.5, 0.3, 12, 0.5, 'PART 08  高分表达金句库（上）',
             font_size=24, color=C_GOLD, bold=True)
add_page_num(slide, 22)

quotes_top = [
    ('痛点成为改革靶点，民声化为政策回声。', '适用：民生回应、政府执行力'),
    ('制度的温度，就是城市的温度。', '适用：社会保障、公共服务'),
    ('从"算法困人"到"算法取中"，技术治理的价值在回归。', '适用：科技向善、算法治理'),
    ('8400万劳动者的期盼，一步步变为现实——这是人民至上最生动的注脚。', '适用：文章结尾升华'),
    ('"汗水里的感受"变为"制度上的回应"，是执政为民的务实作风。', '适用：群众路线、调查研究'),
    ('填补制度空白，不让任何一个群体被遗忘在发展的角落。', '适用：社会公平、全面小康'),
]

for i, (q, usage) in enumerate(quotes_top):
    x = 0.3 + (i % 2) * 6.4
    y = 1.0 + (i // 2) * 2.0
    add_rect(slide, x, y, 6.1, 1.7, RGBColor(0x2C, 0x2C, 0x44))
    add_text_box(slide, x + 0.3, y + 0.15, 5.5, 0.9,
                 f'\u275d {q} \u275e', font_size=15, color=C_WHITE)
    add_text_box(slide, x + 0.3, y + 1.15, 5.5, 0.4, usage,
                 font_size=11, color=C_GOLD)

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, C_DARK)
add_rect(slide, 0, 0, 13.333, 0.06, C_GOLD)
add_text_box(slide, 0.5, 0.3, 12, 0.5, 'PART 08  高分表达金句库（下）',
             font_size=24, color=C_GOLD, bold=True)
add_page_num(slide, 23)

quotes_bottom = [
    ('快递是城市的流动血液，新就业群体是经济的活力因子。', '适用：价值认同、文章开头'),
    ('党建引领、服务跟进、制度兜底——新就业群体权益保障的"三位一体"。', '适用：对策总结、制度设计'),
    ('当管理者换上骑手服跑一次单，政策就有了泥土的芬芳。', '适用：群众路线、调查研究'),
    ('一个社会对劳动者的态度，就是这个社会文明程度的标尺。', '适用：文章结尾、社会公平'),
    ('新业态不是制度的"法外之地"，新就业者不应成为保障的"真空地带"。', '适用：制度完善、改革创新'),
    ('从"被算法支配"到"与算法协商"，背后是治理理念从管控到共治的跃迁。', '适用：社会治理、科技伦理'),
]

for i, (q, usage) in enumerate(quotes_bottom):
    x = 0.3 + (i % 2) * 6.4
    y = 1.0 + (i // 2) * 2.0
    add_rect(slide, x, y, 6.1, 1.7, RGBColor(0x2C, 0x2C, 0x44))
    add_text_box(slide, x + 0.3, y + 0.15, 5.5, 0.9,
                 f'\u275d {q} \u275e', font_size=15, color=C_WHITE)
    add_text_box(slide, x + 0.3, y + 1.15, 5.5, 0.4, usage,
                 font_size=11, color=C_GOLD)

# ====================================================================
# Slide 24: 写作框架概述
# ====================================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, C_WHITE)
add_header_bar(slide, 'PART 09  写作实战框架 \u00b7 总览')
add_page_num(slide, 24)

add_text_box(slide, 0.5, 1.0, 12, 0.5, '经典"是什么 \u2014 为什么 \u2014 怎么办"三段论',
             font_size=22, color=C_DARK, bold=True)

frames = [
    ('是什么\n（提出问题）', '明确主体+界定问题+点明意义\n\n8400万新就业形态劳动者\n面临的困境与挑战', C_RED),
    ('为什么\n（分析原因）', '多角度剖析成因\n\n制度滞后 + 算法失控 + \n融入不足 + 组织空白', C_GOLD),
    ('怎么办\n（提出对策）', '层层递进的解决方案\n\n制度 + 服务 + 治理 + \n组织四位一体', C_BLUE),
]

for i, (label, content, color) in enumerate(frames):
    x = 0.5 + i * 4.2
    add_rect(slide, x, 1.8, 3.9, 4.5, C_CARD_BG)
    add_rect(slide, x, 1.8, 3.9, 0.9, color)
    add_text_box(slide, x, 1.85, 3.9, 0.8, label,
                 font_size=18, color=C_WHITE, bold=True, alignment=PP_ALIGN.CENTER)
    add_text_box(slide, x + 0.2, 2.9, 3.5, 3.2, content,
                 font_size=14, color=C_DARK_TEXT)

    if i < 2:
        add_text_box(slide, x + 3.9, 3.5, 0.3, 0.5, '\u25b6',
                     font_size=24, color=color, alignment=PP_ALIGN.CENTER)

add_rect(slide, 0.5, 6.5, 12.3, 0.7, C_WARM_BG)
add_text_box(slide, 0.8, 6.55, 11.7, 0.6,
             '接下来逐一展开每个环节的详细写法和示例',
             font_size=14, color=C_RED, alignment=PP_ALIGN.CENTER)

# ====================================================================
# Slide 25: 写作框架 - 是什么
# ====================================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, C_WHITE)
add_header_bar(slide, 'PART 09  写作框架 \u2460 是什么（提出问题）')
add_page_num(slide, 25)

add_rect(slide, 0.5, 1.0, 12.3, 2.0, C_CARD_BG)
add_rect(slide, 0.5, 1.0, 0.08, 2.0, C_RED)
add_text_box(slide, 0.8, 1.05, 11.7, 0.35, '写法要点',
             font_size=16, color=C_RED, bold=True)
add_multi_text(slide, 0.8, 1.45, 11.7, 1.5, [
    '\u2460 交代背景：新就业形态的规模和重要性（8400万、21%、"城市流动血液"）',
    '\u2461 点明问题：他们面临的困境（劳动关系模糊、社保缺失、算法控制、职业伤害保障空白）',
    '\u2462 揭示矛盾："城市贡献者"却是"制度边缘人"——贡献与保障的不对等',
], font_size=14, color=C_DARK_TEXT)

add_rect(slide, 0.5, 3.3, 12.3, 3.7, C_WARM_BG)
add_text_box(slide, 0.8, 3.35, 11.7, 0.4, '范文示例',
             font_size=16, color=C_RED, bold=True)
add_text_box(slide, 0.8, 3.8, 11.7, 3.0,
             '    习近平总书记指出："一个时期有一个时期的问题，一个群体有一个群体的困难，我们要重视起来，不断解决。"当下，全国新就业形态劳动者已达8400万人，占职工总数的21%。他们是穿梭在大街小巷的快递小哥，是风雨无阻的外卖骑手，是日夜兼程的货运司机——正如总书记所言，他们是"城市的流动血液"，城市运转离不开他们。\n\n    然而，这支庞大的劳动群体长期面临劳动关系认定模糊、社会保障缺失、算法"困人"、职业伤害保障空白等困境。他们是城市的贡献者，却在某种意义上成为制度的"边缘人"。如何让8400万劳动者的辛勤付出得到制度层面的温暖回应，已成为社会治理现代化的一道必答题。',
             font_size=13, color=C_DARK_TEXT, font_name='KaiTi')

# ====================================================================
# Slide 26: 写作框架 - 为什么
# ====================================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, C_WHITE)
add_header_bar(slide, 'PART 09  写作框架 \u2461 为什么（分析原因）')
add_page_num(slide, 26)

add_rect(slide, 0.5, 1.0, 12.3, 1.5, C_CARD_BG)
add_rect(slide, 0.5, 1.0, 0.08, 1.5, C_GOLD)
add_text_box(slide, 0.8, 1.05, 11.7, 0.35, '多角度原因分析',
             font_size=16, color=C_GOLD, bold=True)
add_multi_text(slide, 0.8, 1.45, 11.7, 1.0, [
    '\u2460 制度滞后：传统劳动关系框架无法覆盖新业态，社保"真空地带"',
    '\u2461 算法失控：平台追求效率最大化，忽视劳动者权益，"算法困人"',
    '\u2462 融入不足：新就业群体"城市贡献者"却是"制度边缘人"，社会融入度不够',
    '\u2463 组织空白：党组织和工会覆盖不到位，劳动者缺乏集体话语权',
], font_size=13, color=C_DARK_TEXT)

add_rect(slide, 0.5, 2.8, 12.3, 4.2, C_WARM_BG)
add_text_box(slide, 0.8, 2.85, 11.7, 0.4, '范文示例',
             font_size=16, color=C_GOLD, bold=True)
add_text_box(slide, 0.8, 3.3, 11.7, 3.5,
             '    新就业形态劳动者权益保障之所以成为治理难题，根源在于"三个不适应"。\n\n    一是制度供给不适应。传统劳动法以"劳动关系"为核心构建保障体系，但平台经济打破了固定用工的边界——骑手与平台之间既非典型劳动关系，又非纯粹民事关系，导致社保、工伤等制度出现"覆盖盲区"。\n\n    二是治理手段不适应。平台算法在追求效率最大化的同时，将时间压力和安全风险转嫁给劳动者。超时扣款、路线刚性规划、不透明的分配机制，使技术从"效率引擎"异化为"数字枷锁"。\n\n    三是社会融入不适应。8400万劳动者为城市注入活力，却在户籍、子女教育、住房保障等方面面临壁垒。他们是城市运转不可或缺的力量，却往往被排斥在城市公共服务体系之外。',
             font_size=13, color=C_DARK_TEXT, font_name='KaiTi')

# ====================================================================
# Slide 27: 写作框架 - 怎么办
# ====================================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, C_WHITE)
add_header_bar(slide, 'PART 09  写作框架 \u2462 怎么办（提出对策）')
add_page_num(slide, 27)

add_rect(slide, 0.5, 1.0, 12.3, 1.2, C_CARD_BG)
add_rect(slide, 0.5, 1.0, 0.08, 1.2, C_BLUE)
add_text_box(slide, 0.8, 1.05, 11.7, 0.35, '四位一体对策体系',
             font_size=16, color=C_BLUE, bold=True)
add_multi_text(slide, 0.8, 1.45, 11.7, 0.7, [
    '\u2460 完善制度供给    \u2461 强化服务保障    \u2462 创新治理方式    \u2463 加强组织覆盖',
], font_size=14, color=C_DARK, bold_first=True)

add_rect(slide, 0.5, 2.4, 12.3, 4.8, C_WARM_BG)
add_text_box(slide, 0.8, 2.45, 11.7, 0.4, '范文示例',
             font_size=16, color=C_BLUE, bold=True)
add_text_box(slide, 0.8, 2.9, 11.7, 4.2,
             '    破解新就业形态劳动者权益保障难题，需要"四位一体"系统发力。\n\n    一要完善制度供给，筑牢保障之基。推动职业伤害保障从试点走向全面覆盖，以"不以劳动关系为前提""按日参保、按单计费"等创新设计精准匹配新业态特征；出台算法协商指引，以"取中原则"在效率与公平之间找到平衡。\n\n    二要强化服务保障，传递城市之暖。建好用好暖"新"驿站，让骑手有"路上的家"；完善"司机之家"功能，让货运司机在旅途中感受到关怀。服务从基础休憩延伸到技能提升、法律援助，打造全链条服务生态。\n\n    三要创新治理方式，激活共治之力。推广骑手恳谈会，让劳动者从规则的"被动执行者"变为"主动参与者"；深化"换位跑一次"行动，让决策者走进一线，"汗水里的感受变为制度上的回应"；坚持新时代"枫桥经验"，以"主播有话说"等平台实现纠纷就地化解。\n\n    四要加强组织覆盖，夯实堡垒之根。扩大党组织和工会在新就业群体中的覆盖面，让每一位劳动者都能找到组织、信赖组织。',
             font_size=12, color=C_DARK_TEXT, font_name='KaiTi')

# ====================================================================
# Slide 28: 范文结尾示例
# ====================================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, C_WHITE)
add_header_bar(slide, 'PART 09  写作框架 \u00b7 结尾升华示例')
add_page_num(slide, 28)

add_text_box(slide, 0.5, 1.0, 12, 0.5, '3种结尾写法 + 示例',
             font_size=20, color=C_DARK, bold=True)

endings = [
    ('结尾写法一：回扣金句 + 展望未来',
     '    "一个时期有一个时期的问题，一个群体有一个群体的困难。"从首个中央文件出台到职业伤害保障全国推开，从暖"新"驿站遍布街头到算法治理取得突破，8400万新就业形态劳动者的期盼正一步步变为现实。当制度的阳光照进每一个奔波的身影，当城市的温暖触及每一颗辛勤的心灵，我们将看到一个更加公平、更有温度的社会图景。'),
    ('结尾写法二：对仗升华',
     '    痛点化为靶点，民声化为回声。填补制度空白，不让任何一个群体被遗忘在发展的角落；完善服务保障，不让任何一份辛劳缺少应有的尊重。新就业形态劳动者的权益保障之路，就是人民至上从理念走向实践、从文件走进生活的生动写照。'),
    ('结尾写法三：引用升华 + 号召',
     '    总书记说，"快递现在成为城市的流动血液。"让这股血液流得更加顺畅、更加温暖，是全社会共同的责任。让我们以更有力的制度供给、更有温度的公共服务、更有智慧的社会治理，守护好每一位奔跑在路上的劳动者，让他们的期盼照进现实，让他们的付出收获尊严。'),
]

for i, (title, content) in enumerate(endings):
    y = 1.6 + i * 1.9
    add_rect(slide, 0.5, y, 12.3, 1.7, C_CARD_BG if i % 2 == 0 else C_WARM_BG)
    add_rect(slide, 0.5, y, 0.08, 1.7, [C_RED, C_BLUE, C_GOLD][i])
    add_text_box(slide, 0.8, y + 0.05, 11.7, 0.35, title,
                 font_size=14, color=[C_RED, C_BLUE, C_GOLD][i], bold=True)
    add_text_box(slide, 0.8, y + 0.4, 11.7, 1.2, content,
                 font_size=12, color=C_DARK_TEXT, font_name='KaiTi')

# ====================================================================
# Slide 29: 总结回顾
# ====================================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, C_WHITE)
add_header_bar(slide, 'PART 10  一页回顾 \u00b7 全部要点')
add_page_num(slide, 29)

add_text_box(slide, 0.5, 1.0, 6, 0.4, '素材核心',
             font_size=16, color=C_RED, bold=True)
add_multi_text(slide, 0.5, 1.4, 6, 1.5, [
    '\u2022 8400万新就业形态劳动者权益保障',
    '\u2022 总书记深情牵挂 + 制度落地回响',
    '\u2022 "殷殷嘱托，落地有声"',
], font_size=12, color=C_DARK_TEXT)

add_text_box(slide, 7, 1.0, 5.5, 0.4, '4大案例',
             font_size=16, color=C_BLUE, bold=True)
add_multi_text(slide, 7, 1.4, 5.5, 1.5, [
    '\u2460 痛点变靶点（龙兵 + 道路整治）',
    '\u2461 换位跑一次（郑文星 + 300单）',
    '\u2462 算法协商（孙琦 + 恳谈会）',
    '\u2463 枫桥新实践（主播有话说）',
], font_size=12, color=C_DARK_TEXT)

add_text_box(slide, 0.5, 3.0, 6, 0.4, '4项重大政策',
             font_size=16, color=C_GREEN, bold=True)
add_multi_text(slide, 0.5, 3.4, 6, 1.5, [
    '\u2460 首个中央文件（2026.04）',
    '\u2461 职业伤害保障全国推开（2026.07）',
    '\u2462 算法协商指引（2026.03）',
    '\u2463 中央社会工作部（2023）',
], font_size=12, color=C_DARK_TEXT)

add_text_box(slide, 7, 3.0, 5.5, 0.4, '4个申论角度',
             font_size=16, color=C_GOLD, bold=True)
add_multi_text(slide, 7, 3.4, 5.5, 1.5, [
    '\u2460 人民至上的执政理念',
    '\u2461 制度供给的精准性',
    '\u2462 共建共治共享的社会治理',
    '\u2463 科技与人的辩证关系',
], font_size=12, color=C_DARK_TEXT)

add_text_box(slide, 0.5, 5.0, 6, 0.4, '10大核心数据',
             font_size=16, color=C_PURPLE, bold=True)
add_multi_text(slide, 0.5, 5.4, 6, 1.5, [
    '8400万 | 21% | 4.5万驿站 | 3.5万场景',
    '2700万+参保 | 2000+司机之家',
    '3000+调解中心 | 3万+纠纷 | 2000万+覆盖',
], font_size=12, color=C_DARK_TEXT)

add_text_box(slide, 7, 5.0, 5.5, 0.4, '写作框架',
             font_size=16, color=C_RED, bold=True)
add_multi_text(slide, 7, 5.4, 5.5, 1.5, [
    '是什么：背景+问题+矛盾',
    '为什么：制度滞后+算法失控+融入不足',
    '怎么办：制度+服务+治理+组织 四位一体',
], font_size=12, color=C_DARK_TEXT)

add_rect(slide, 0.5, 6.8, 12.3, 0.5, C_RED)
add_text_box(slide, 0.5, 6.82, 12.3, 0.45,
             '核心一句话：痛点成为改革靶点，民声化为政策回声——8400万劳动者的期盼，一步步变为现实。',
             font_size=14, color=C_WHITE, bold=True, alignment=PP_ALIGN.CENTER)

# ====================================================================
# Slide 30: 结尾
# ====================================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, C_DARK)
add_rect(slide, 0, 0, 13.333, 0.12, C_RED)
add_rect(slide, 0, 7.38, 13.333, 0.12, C_RED)

add_text_box(slide, 1.5, 1.5, 10.3, 1.2,
             '\u8c22  \u8c22  \u89c2  \u770b',
             font_size=48, color=C_WHITE, bold=True, alignment=PP_ALIGN.CENTER)

add_rect(slide, 3, 3.0, 7.3, 0.03, C_GOLD)

add_text_box(slide, 1.5, 3.3, 10.3, 1.2,
             '\u275d 8400\u4e07\u52b3\u52a8\u8005\u7684\u671f\u76fc\uff0c\u4e00\u6b65\u6b65\u53d8\u4e3a\u73b0\u5b9e \u275e',
             font_size=24, color=C_GOLD, alignment=PP_ALIGN.CENTER)

add_text_box(slide, 1.5, 4.5, 10.3, 0.8,
             '\u2022 \u75db\u70b9\u6210\u4e3a\u6539\u9769\u9776\u70b9\uff0c\u6c11\u58f0\u5316\u4e3a\u653f\u7b56\u56de\u58f0',
             font_size=16, color=C_LIGHT, alignment=PP_ALIGN.CENTER)
add_text_box(slide, 1.5, 5.0, 10.3, 0.8,
             '\u2022 \u5236\u5ea6\u7684\u6e29\u5ea6\uff0c\u5c31\u662f\u57ce\u5e02\u7684\u6e29\u5ea6',
             font_size=16, color=C_LIGHT, alignment=PP_ALIGN.CENTER)
add_text_box(slide, 1.5, 5.5, 10.3, 0.8,
             '\u2022 \u4ece\u201c\u7b97\u6cd5\u56f0\u4eba\u201d\u5230\u201c\u7b97\u6cd5\u53d6\u4e2d\u201d\uff0c\u79d1\u6280\u5411\u5584\u7684\u4ef7\u503c\u56de\u5f52',
             font_size=16, color=C_LIGHT, alignment=PP_ALIGN.CENTER)

add_text_box(slide, 1.5, 6.5, 10.3, 0.6,
             '\u7d20\u6750\u6765\u6e90\uff1a\u4eba\u6c11\u65e5\u62a5\u3001\u65b0\u534e\u7f51\u3001\u4e2d\u56fd\u7ecf\u6d4e\u7f51\u7b49  |  \u795d\u5404\u4f4d\u7533\u8bba\u9ad8\u5206\u4e0a\u5cb8\uff01',
             font_size=13, color=C_GRAY, alignment=PP_ALIGN.CENTER)

add_page_num(slide, 30)

# 保存
filepath = os.path.join(OUTPUT_DIR, '\u7533\u8bba\u7d20\u6750_\u65b0\u5c31\u4e1a\u5f62\u6001\u52b3\u52a8\u8005\u6743\u76ca\u4fdd\u969c.pptx')
prs.save(filepath)
print(f'PPT v2 saved: {filepath}')
