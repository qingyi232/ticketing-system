# -*- coding: utf-8 -*-
"""
生成申论素材讲解 docx + PPT
主题：8400万新就业形态劳动者的期盼渐成现实
"""

from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from pptx import Presentation
from pptx.util import Inches as PInches, Pt as PPt, Emu
from pptx.dml.color import RGBColor as PRGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
import os

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))

# ============================================================
# Part 1: 生成 DOCX
# ============================================================

def create_docx():
    doc = Document()

    # 设置默认字体
    style = doc.styles['Normal']
    font = style.font
    font.name = '微软雅黑'
    font.size = Pt(12)
    style.element.rPr.rFonts.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}eastAsia', '微软雅黑')

    # 标题
    title = doc.add_heading('', level=0)
    run = title.add_run('申论素材专题讲解')
    run.font.size = Pt(28)
    run.font.color.rgb = RGBColor(0xC0, 0x39, 0x2B)
    run.font.name = '微软雅黑'
    run.element.rPr.rFonts.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}eastAsia', '微软雅黑')
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = subtitle.add_run('8400万新就业形态劳动者的期盼渐成现实')
    run.font.size = Pt(18)
    run.font.color.rgb = RGBColor(0x2C, 0x3E, 0x50)
    run.font.name = '微软雅黑'
    run.element.rPr.rFonts.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}eastAsia', '微软雅黑')

    sub2 = doc.add_paragraph()
    sub2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = sub2.add_run('——总书记的关切·落地的回响 | 来源：人民日报 2026年5月10日')
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(0x7F, 0x8C, 0x8D)
    run.font.name = '微软雅黑'
    run.element.rPr.rFonts.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}eastAsia', '微软雅黑')

    doc.add_paragraph('')

    # ---- 第一部分 ----
    def add_section_heading(text):
        h = doc.add_heading(text, level=1)
        for run in h.runs:
            run.font.name = '微软雅黑'
            run.font.color.rgb = RGBColor(0x1A, 0x5F, 0x7A)
            run.element.rPr.rFonts.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}eastAsia', '微软雅黑')

    def add_sub_heading(text):
        h = doc.add_heading(text, level=2)
        for run in h.runs:
            run.font.name = '微软雅黑'
            run.font.color.rgb = RGBColor(0x2C, 0x3E, 0x50)
            run.element.rPr.rFonts.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}eastAsia', '微软雅黑')

    def add_body(text, bold=False):
        p = doc.add_paragraph()
        run = p.add_run(text)
        run.font.name = '微软雅黑'
        run.font.size = Pt(12)
        run.bold = bold
        run.element.rPr.rFonts.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}eastAsia', '微软雅黑')
        p.paragraph_format.first_line_indent = Cm(0.74)
        p.paragraph_format.line_spacing = 1.5

    def add_quote(text):
        p = doc.add_paragraph()
        run = p.add_run(f'"{text}"')
        run.font.name = '楷体'
        run.font.size = Pt(13)
        run.font.color.rgb = RGBColor(0xC0, 0x39, 0x2B)
        run.italic = True
        run.element.rPr.rFonts.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}eastAsia', '楷体')
        p.paragraph_format.left_indent = Cm(1.5)
        p.paragraph_format.right_indent = Cm(1.5)
        p.paragraph_format.line_spacing = 1.5

    def add_bullet(text):
        p = doc.add_paragraph(style='List Bullet')
        run = p.add_run(text)
        run.font.name = '微软雅黑'
        run.font.size = Pt(11)
        run.element.rPr.rFonts.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}eastAsia', '微软雅黑')
        p.paragraph_format.line_spacing = 1.5

    # ==========================================
    add_section_heading('一、素材原文精读')
    # ==========================================
    add_sub_heading('1.1 核心金句（可直接引用）')

    add_quote('一个时期有一个时期的问题，一个群体有一个群体的困难，我们要重视起来，不断解决。')
    add_body('——2020年9月，习近平总书记在湖南考察并主持召开基层代表座谈会时强调')

    add_quote('各级党委和政府一定要关心他们，为他们的生活、工作、学习提供好服务。')
    add_body('——2026年春节前夕，习近平总书记在北京看望慰问基层干部群众时叮嘱')

    add_quote('社会工作一定要加强，对这些年出现的快递小哥、网约车司机、电商从业人员等，在管理服务上要跟上，填补好这个空白。')
    add_body('——2025年3月5日，习近平总书记参加十四届全国人大三次会议江苏代表团审议时指出')

    add_sub_heading('1.2 素材背景概述')
    add_body('全国新就业形态劳动者总量达8400万人，占职工总数的21%。他们包括快递员、外卖骑手、网约车司机、直播从业者、货运司机等群体，是"经济社会发展不可或缺的重要力量"。习近平总书记多次深入基层，与快递小哥唠家常、向货运司机代表问民生、为乡村电商鼓干劲，体现了对新就业群体的深情牵挂。')

    add_body('从2020年湖南基层座谈会上货运司机龙兵反映行业痛点，到不到2个月就开展道路限高限宽设施专项整治，再到2023年中央社会工作部成立、省市县三级党委社会工作部门组建，"殷殷嘱托，落地有声"成为这一主题的核心叙事线索。')

    # ==========================================
    add_section_heading('二、补充素材（2025-2026最新政策与数据）')
    # ==========================================

    add_sub_heading('2.1 首个中央文件出台')
    add_body('2026年4月26日，中共中央办公厅、国务院办公厅正式公开发布《关于加强新就业群体服务管理的意见》，这是我国首个专门关于新就业群体服务管理的中央文件。文件明确提出：到2027年，新就业群体劳动用工逐步规范，从业环境显著改善，合法权益有力保障；3至5年后，权益保障更加充分，职业认可度显著提升。')

    add_sub_heading('2.2 职业伤害保障全国推开')
    add_body('2026年7月1日起，新就业形态人员职业伤害保障试点将在全国31个省份和新疆生产建设兵团全面推开。"建立健全职业伤害保障制度"已被写入"十五五"规划纲要。截至2026年4月底，累计参保已超过2700万人。制度创新在于：不以是否具有劳动关系为参保前提，采取按日参保、按单计费、月度缴费等灵活方式。')

    add_sub_heading('2.3 算法治理取得突破')
    add_body('2026年3月，全总、人社部等四部门联合印发《平台劳动规则和算法协商指引（试行）》。聚焦订单分配、收入与抽成、工作时长与休息、时间预估与路线规划、考核与奖惩等核心内容，强调"算法取中"原则。目前15家平台已签订专项协议，覆盖超2000万劳动者。')

    add_body('典型案例：', bold=True)
    add_bullet('美团：2025年底全面取消超时扣款，改为积分预警机制；养老保险补贴覆盖全国百万骑手')
    add_bullet('货拉拉：降低部分长里程订单抽佣比例、设定抽佣金额上限、投入3.38亿元优化安全系统')
    add_bullet('滴滴：最高抽成从29%降到27%，北京司机平均每月多赚580元')

    add_sub_heading('2.4 暖"新"服务阵地建设')
    add_body('近年来，中央社会工作部指导各地打造暖"新"驿站4.5万个，建成友好社区、友好商圈等系列友好场景3.5万个。全国建起2000多个"司机之家"，为货运司机提供洗衣、淋浴等服务。北京西城区长椿街暖"新"蜂巢驿站成为标杆案例，配备饮水机、药箱、雨具，并定期开展技能提升和法律援助服务。')

    add_sub_heading('2.5 "换位跑一次"行动')
    add_body('浙江杭州滨江区长河街道干部郑文星，2024年利用业余时间在多个外卖平台配送300多单，精准发现充电桩不如换电柜省时、微波炉赶不上骑手吃饭节奏等痛点，推动辖区骑手驿站功能升级。多地开展"换位跑一次"等行动，"汗水里的感受"变为"制度上的回应"。')

    add_sub_heading('2.6 新时代"枫桥经验"化解纠纷')
    add_body('杭州钱塘智慧城2025年初上线"主播有话说"解纷平台。各地已建立一站式调解中心3000余家，累计调解新就业形态劳动者劳动报酬等相关纠纷3万多件，践行新时代"枫桥经验"。')

    # ==========================================
    add_section_heading('三、申论角度深度解析')
    # ==========================================

    add_sub_heading('3.1 可提炼的申论主题词')
    add_bullet('人民至上 · 以人为本')
    add_bullet('新就业形态治理 · 灵活就业保障')
    add_bullet('算法治理 · 科技向善')
    add_bullet('基层治理创新 · 枫桥经验')
    add_bullet('制度回应 · 民有所呼 我有所应')
    add_bullet('共建共治共享 · 社会治理现代化')

    add_sub_heading('3.2 申论写作角度')

    add_body('角度一：人民至上的执政理念', bold=True)
    add_body('从总书记多次深入基层、与快递小哥和货运司机面对面交流，到痛点迅速转化为改革靶点（不到2个月启动专项整治），体现了"人民至上"不是抽象概念，而是具体行动。可用于论证"以人民为中心的发展思想"的实践逻辑。')

    add_body('角度二：制度供给的精准性', bold=True)
    add_body('从职业伤害保障"不以劳动关系为前提"的制度创新，到"按日参保、按单计费"的灵活设计，再到算法协商"取中原则"，体现了制度供给不搞"一刀切"，而是精准匹配新业态特征。可用于论证"深化改革要坚持问题导向"。')

    add_body('角度三：共建共治共享的社会治理', bold=True)
    add_body('骑手恳谈会让算法从"黑箱"走向透明，"换位跑一次"让干部从"管理者"变为"体验者"，"主播有话说"让纠纷从"上访"变为"协商"。多元主体参与治理，体现了共建共治共享的社会治理格局。')

    add_body('角度四：科技与人的辩证关系', bold=True)
    add_body('算法既是效率工具也可能成为"数字枷锁"。从"算法困人"到"算法取中"、从超时扣款到积分预警，体现了技术治理的价值回归——科技应当服务于人、而非支配人。')

    add_sub_heading('3.3 经典论证框架（"是什么-为什么-怎么办"）')
    add_body('【是什么】8400万新就业形态劳动者是经济社会发展不可或缺的力量，但长期面临劳动关系认定模糊、社保缺失、算法控制、职业伤害保障空白等困境。')
    add_body('【为什么】新业态打破了传统劳动关系的边界，现行制度存在"覆盖盲区"；平台算法追求效率最大化可能忽视劳动者权益；新就业群体社会融入度不足，"城市贡献者"却是"制度边缘人"。')
    add_body('【怎么办】一要完善制度供给（职业伤害保障、算法协商机制）；二要强化服务保障（暖"新"驿站、司机之家）；三要创新治理方式（骑手恳谈会、换位体验、枫桥经验）；四要加强组织覆盖（党建引领、工会组建）。')

    # ==========================================
    add_section_heading('四、高分表达金句库')
    # ==========================================

    quotes = [
        '痛点成为改革靶点，民声化为政策回声。',
        '制度的温度，就是城市的温度。',
        '从"算法困人"到"算法取中"，技术治理的价值在回归。',
        '8400万劳动者的期盼，一步步变为现实——这是人民至上最生动的注脚。',
        '"汗水里的感受"变为"制度上的回应"，体现的是执政为民的务实作风。',
        '填补制度空白，不让任何一个群体被遗忘在发展的角落。',
        '快递是城市的流动血液，新就业群体是经济的活力因子。',
        '党建引领、服务跟进、制度兜底——新就业群体权益保障的"三位一体"。',
    ]
    for q in quotes:
        add_quote(q)

    # ==========================================
    add_section_heading('五、关键数据速查表')
    # ==========================================

    table = doc.add_table(rows=11, cols=2)
    table.style = 'Light Grid Accent 1'
    headers = ['指标', '数据']
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = h
        for p in cell.paragraphs:
            for run in p.runs:
                run.font.bold = True
                run.font.name = '微软雅黑'
                run.element.rPr.rFonts.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}eastAsia', '微软雅黑')

    data = [
        ('新就业形态劳动者总量', '8400万人，占职工总数21%'),
        ('首个中央文件发布时间', '2026年4月26日'),
        ('职业伤害保障覆盖省份', '31个省份+新疆兵团（2026年7月起）'),
        ('累计参保人数', '超2700万人'),
        ('暖"新"驿站数量', '全国4.5万个'),
        ('友好场景建成数', '3.5万个'),
        ('司机之家数量', '2000多个'),
        ('一站式调解中心', '3000余家'),
        ('累计调解纠纷', '3万多件'),
        ('算法协商覆盖劳动者', '超2000万人（15家平台）'),
    ]
    for idx, (k, v) in enumerate(data):
        row = table.rows[idx + 1]
        row.cells[0].text = k
        row.cells[1].text = v
        for cell in row.cells:
            for p in cell.paragraphs:
                for run in p.runs:
                    run.font.name = '微软雅黑'
                    run.font.size = Pt(11)
                    run.element.rPr.rFonts.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}eastAsia', '微软雅黑')

    doc.add_paragraph('')

    # ==========================================
    add_section_heading('六、参考资料来源')
    # ==========================================
    refs = [
        '人民日报：《8400万新就业形态劳动者的期盼渐成现实》，2026年5月10日',
        '中共中央办公厅、国务院办公厅：《关于加强新就业群体服务管理的意见》，2026年4月',
        '全总、人社部等四部门：《平台劳动规则和算法协商指引（试行）》，2026年3月',
        '新华网：《习近平总书记关切事 | 新就业群体的奋进之路》，2026年5月',
        '中国经济网：《平台算法"一路向阳" 照亮劳动者奋斗之路》，2026年3月',
        '"十五五"规划纲要相关条款',
    ]
    for ref in refs:
        add_bullet(ref)

    filepath = os.path.join(OUTPUT_DIR, '申论素材_新就业形态劳动者权益保障.docx')
    doc.save(filepath)
    print(f'DOCX saved: {filepath}')
    return filepath


# ============================================================
# Part 2: 生成 PPT（申论素材讲解风格）
# ============================================================

def create_ppt():
    prs = Presentation()
    prs.slide_width = PInches(13.333)
    prs.slide_height = PInches(7.5)

    # 颜色定义
    C_DARK = PRGBColor(0x1A, 0x1A, 0x2E)
    C_RED = PRGBColor(0xC0, 0x39, 0x2B)
    C_BLUE = PRGBColor(0x1A, 0x5F, 0x7A)
    C_WHITE = PRGBColor(0xFF, 0xFF, 0xFF)
    C_LIGHT = PRGBColor(0xEC, 0xF0, 0xF1)
    C_GOLD = PRGBColor(0xE6, 0x7E, 0x22)
    C_DARK_TEXT = PRGBColor(0x2C, 0x3E, 0x50)
    C_GRAY = PRGBColor(0x7F, 0x8C, 0x8D)

    def add_bg(slide, color):
        bg = slide.background
        fill = bg.fill
        fill.solid()
        fill.fore_color.rgb = color

    def add_text_box(slide, left, top, width, height, text, font_size=18,
                     color=C_DARK_TEXT, bold=False, alignment=PP_ALIGN.LEFT,
                     font_name='微软雅黑'):
        txBox = slide.shapes.add_textbox(PInches(left), PInches(top),
                                          PInches(width), PInches(height))
        tf = txBox.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = text
        p.font.size = PPt(font_size)
        p.font.color.rgb = color
        p.font.bold = bold
        p.font.name = font_name
        p.alignment = alignment
        return txBox

    def add_multi_text(slide, left, top, width, height, lines, font_size=16,
                       color=C_DARK_TEXT, line_spacing=1.5, font_name='微软雅黑',
                       bold_first=False):
        txBox = slide.shapes.add_textbox(PInches(left), PInches(top),
                                          PInches(width), PInches(height))
        tf = txBox.text_frame
        tf.word_wrap = True
        for i, line in enumerate(lines):
            if i == 0:
                p = tf.paragraphs[0]
            else:
                p = tf.add_paragraph()
            p.text = line
            p.font.size = PPt(font_size)
            p.font.color.rgb = color
            p.font.name = font_name
            p.space_after = PPt(font_size * 0.6)
            if bold_first and i == 0:
                p.font.bold = True
        return txBox

    def add_rect(slide, left, top, width, height, fill_color):
        from pptx.util import Inches as PI
        shape = slide.shapes.add_shape(
            1, PInches(left), PInches(top), PInches(width), PInches(height)
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = fill_color
        shape.line.fill.background()
        return shape

    # ====== Slide 1: 封面 ======
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide, C_DARK)
    add_rect(slide, 0, 0, 13.333, 0.15, C_RED)
    add_rect(slide, 0, 7.35, 13.333, 0.15, C_RED)

    add_text_box(slide, 1.5, 1.2, 10.3, 1.2, '申 论 素 材 讲 解',
                 font_size=24, color=C_GOLD, bold=True, alignment=PP_ALIGN.CENTER)
    add_text_box(slide, 1.5, 2.3, 10.3, 2.0,
                 '8400万新就业形态劳动者\n的期盼渐成现实',
                 font_size=40, color=C_WHITE, bold=True, alignment=PP_ALIGN.CENTER)
    add_text_box(slide, 1.5, 4.5, 10.3, 0.8,
                 '——总书记的关切 · 落地的回响',
                 font_size=20, color=C_GOLD, alignment=PP_ALIGN.CENTER)
    add_text_box(slide, 1.5, 5.8, 10.3, 0.5,
                 '来源：人民日报 2026年5月10日  |  申论素材专题分享',
                 font_size=14, color=C_GRAY, alignment=PP_ALIGN.CENTER)

    # ====== Slide 2: 目录 ======
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide, C_WHITE)
    add_rect(slide, 0, 0, 0.15, 7.5, C_RED)

    add_text_box(slide, 0.8, 0.5, 5, 0.8, '目 录', font_size=32,
                 color=C_DARK, bold=True)
    add_rect(slide, 0.8, 1.2, 2, 0.05, C_RED)

    items = [
        ('01', '素材背景与核心金句'),
        ('02', '关键事实与数据'),
        ('03', '最新政策补充（2025-2026）'),
        ('04', '典型案例解析'),
        ('05', '申论角度深度解析'),
        ('06', '高分表达金句库'),
        ('07', '写作实战框架'),
    ]
    for i, (num, title) in enumerate(items):
        y = 1.8 + i * 0.72
        add_text_box(slide, 1.5, y, 1, 0.6, num, font_size=28,
                     color=C_RED, bold=True)
        add_text_box(slide, 2.8, y + 0.05, 8, 0.6, title, font_size=20,
                     color=C_DARK_TEXT)

    # ====== Slide 3: 素材背景 ======
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide, C_WHITE)
    add_rect(slide, 0, 0, 13.333, 0.8, C_BLUE)
    add_text_box(slide, 0.5, 0.1, 12, 0.6, '01  素材背景与核心金句',
                 font_size=26, color=C_WHITE, bold=True)

    add_multi_text(slide, 0.8, 1.2, 5.5, 2.5, [
        '▎ 素材背景',
        '• 全国新就业形态劳动者达 8400万人',
        '• 占职工总数的 21%',
        '• 包括：快递员、外卖骑手、网约车司机、',
        '  直播从业者、货运司机等',
        '• "经济社会发展不可或缺的重要力量"',
    ], font_size=16, bold_first=True)

    add_rect(slide, 7, 1.2, 5.5, 5.5, PRGBColor(0xFD, 0xF2, 0xE9))
    add_multi_text(slide, 7.3, 1.4, 5, 5.2, [
        '▎ 总书记核心金句',
        '',
        '❝ 一个时期有一个时期的问题，一个群体有一个群体的困难，我们要重视起来，不断解决。❞',
        '—— 2020年9月 湖南座谈会',
        '',
        '❝ 各级党委和政府一定要关心他们，为他们的生活、工作、学习提供好服务。❞',
        '—— 2026年春节前夕 北京慰问',
        '',
        '❝ 在管理服务上要跟上，填补好这个空白。❞',
        '—— 2025年3月 全国两会',
    ], font_size=14, bold_first=True)

    # ====== Slide 4: 关键数据 ======
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide, C_WHITE)
    add_rect(slide, 0, 0, 13.333, 0.8, C_BLUE)
    add_text_box(slide, 0.5, 0.1, 12, 0.6, '02  关键事实与数据',
                 font_size=26, color=C_WHITE, bold=True)

    data_cards = [
        ('8400万', '新就业形态\n劳动者总量'),
        ('21%', '占职工\n总数比例'),
        ('4.5万', '暖"新"驿站\n全国建成'),
        ('3.5万', '友好场景\n建成数量'),
    ]
    for i, (num, desc) in enumerate(data_cards):
        x = 0.8 + i * 3.1
        add_rect(slide, x, 1.2, 2.7, 2.2, C_DARK)
        add_text_box(slide, x, 1.4, 2.7, 1.0, num,
                     font_size=36, color=C_GOLD, bold=True, alignment=PP_ALIGN.CENTER)
        add_text_box(slide, x, 2.5, 2.7, 0.8, desc,
                     font_size=14, color=C_WHITE, alignment=PP_ALIGN.CENTER)

    data_cards2 = [
        ('2700万+', '职业伤害保障\n累计参保'),
        ('2000+', '"司机之家"\n全国建成'),
        ('3000+', '一站式调解\n中心数量'),
        ('3万+', '累计调解\n劳动纠纷'),
    ]
    for i, (num, desc) in enumerate(data_cards2):
        x = 0.8 + i * 3.1
        add_rect(slide, x, 3.8, 2.7, 2.2, C_BLUE)
        add_text_box(slide, x, 4.0, 2.7, 1.0, num,
                     font_size=36, color=C_WHITE, bold=True, alignment=PP_ALIGN.CENTER)
        add_text_box(slide, x, 5.1, 2.7, 0.8, desc,
                     font_size=14, color=C_LIGHT, alignment=PP_ALIGN.CENTER)

    # ====== Slide 5: 最新政策 ======
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide, C_WHITE)
    add_rect(slide, 0, 0, 13.333, 0.8, C_BLUE)
    add_text_box(slide, 0.5, 0.1, 12, 0.6, '03  最新政策补充（2025-2026）',
                 font_size=26, color=C_WHITE, bold=True)

    policies = [
        ('首个中央文件', '2026年4月，中办国办发布《关于加强新就业群体服务管理的意见》——首个专门关于新就业群体服务管理的中央文件'),
        ('职业伤害保障全国推开', '2026年7月1日起，31省份+兵团全面推开；创新性"按日参保、按单计费"；已写入"十五五"规划'),
        ('算法协商指引', '2026年3月四部门印发《平台劳动规则和算法协商指引（试行）》，强调"算法取中"原则'),
        ('中央社会工作部', '2023年成立，省市县三级部门组建完成，统筹新就业群体服务管理'),
    ]
    for i, (title, desc) in enumerate(policies):
        y = 1.2 + i * 1.5
        add_rect(slide, 0.8, y, 0.1, 1.2, C_RED)
        add_text_box(slide, 1.2, y, 4, 0.5, title, font_size=18,
                     color=C_RED, bold=True)
        add_text_box(slide, 1.2, y + 0.45, 11, 0.8, desc, font_size=14,
                     color=C_DARK_TEXT)

    # ====== Slide 6: 典型案例 ======
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide, C_WHITE)
    add_rect(slide, 0, 0, 13.333, 0.8, C_BLUE)
    add_text_box(slide, 0.5, 0.1, 12, 0.6, '04  典型案例解析',
                 font_size=26, color=C_WHITE, bold=True)

    cases = [
        ('案例1：痛点→靶点', '货运司机龙兵在湖南座谈会反映行业痛点 → 不到2个月，4部门开展道路限高限宽设施专项整治\n【申论价值】"看准了就抓紧干"的执行力，体现党心连民心'),
        ('案例2：换位体验', '杭州干部郑文星利用业余时间跑单300+单，精准发现充电桩vs换电柜、微波炉时间等痛点 → 推动驿站功能全面升级\n【申论价值】"汗水里的感受变为制度上的回应"'),
        ('案例3：算法协商', '外卖小哥孙琦在骑手恳谈会上反映算法困扰 → 平台优化配送时间等多方面算法\n【申论价值】从"被算法支配"到"与算法协商"的治理范式转换'),
        ('案例4：枫桥经验', '杭州钱塘智慧城上线"主播有话说"解纷平台，多部门一站式调解\n【申论价值】新时代"枫桥经验"在新业态领域的创新实践'),
    ]
    for i, (title, desc) in enumerate(cases):
        y = 1.1 + i * 1.55
        add_rect(slide, 0.8, y, 12, 1.35, PRGBColor(0xF8, 0xF9, 0xFA))
        add_text_box(slide, 1.0, y + 0.05, 11.5, 0.4, title,
                     font_size=16, color=C_RED, bold=True)
        add_text_box(slide, 1.0, y + 0.45, 11.5, 0.9, desc,
                     font_size=13, color=C_DARK_TEXT)

    # ====== Slide 7: 申论角度解析 ======
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide, C_WHITE)
    add_rect(slide, 0, 0, 13.333, 0.8, C_BLUE)
    add_text_box(slide, 0.5, 0.1, 12, 0.6, '05  申论角度深度解析',
                 font_size=26, color=C_WHITE, bold=True)

    angles = [
        ('角度一：人民至上', '总书记多次深入基层 → 痛点迅速转化为改革靶点\n论证"以人民为中心的发展思想"的实践逻辑', C_RED),
        ('角度二：制度精准供给', '"不以劳动关系为前提""按日参保、按单计费"\n论证"深化改革要坚持问题导向"', C_BLUE),
        ('角度三：共建共治共享', '骑手恳谈会 + 换位体验 + 协商解纷\n论证"多元主体参与的社会治理格局"', C_GOLD),
        ('角度四：科技向善', '从"算法困人"到"算法取中"\n论证"技术治理的价值回归——科技服务于人"', PRGBColor(0x27, 0xAE, 0x60)),
    ]
    for i, (title, desc, color) in enumerate(angles):
        x = 0.5 + (i % 2) * 6.3
        y = 1.2 + (i // 2) * 3.0
        add_rect(slide, x, y, 6.0, 2.6, PRGBColor(0xF8, 0xF9, 0xFA))
        add_rect(slide, x, y, 6.0, 0.08, color)
        add_text_box(slide, x + 0.3, y + 0.2, 5.4, 0.5, title,
                     font_size=20, color=color, bold=True)
        add_text_box(slide, x + 0.3, y + 0.8, 5.4, 1.6, desc,
                     font_size=14, color=C_DARK_TEXT)

    # ====== Slide 8: 金句库 ======
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide, C_DARK)
    add_rect(slide, 0, 0, 13.333, 0.08, C_GOLD)
    add_text_box(slide, 0.5, 0.3, 12, 0.6, '06  高分表达金句库',
                 font_size=26, color=C_GOLD, bold=True)

    quotes = [
        '痛点成为改革靶点，民声化为政策回声。',
        '制度的温度，就是城市的温度。',
        '从"算法困人"到"算法取中"，技术治理的价值在回归。',
        '8400万劳动者的期盼，一步步变为现实——这是人民至上最生动的注脚。',
        '"汗水里的感受"变为"制度上的回应"，是执政为民的务实作风。',
        '填补制度空白，不让任何一个群体被遗忘在发展的角落。',
        '快递是城市的流动血液，新就业群体是经济的活力因子。',
        '党建引领、服务跟进、制度兜底——新就业群体权益保障的"三位一体"。',
    ]
    for i, q in enumerate(quotes):
        x = 0.5 + (i % 2) * 6.3
        y = 1.2 + (i // 2) * 1.45
        add_rect(slide, x, y, 6.0, 1.2, PRGBColor(0x2C, 0x2C, 0x44))
        add_text_box(slide, x + 0.3, y + 0.15, 5.4, 1.0,
                     f'❝ {q} ❞', font_size=14, color=C_WHITE)

    # ====== Slide 9: 写作框架 ======
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide, C_WHITE)
    add_rect(slide, 0, 0, 13.333, 0.8, C_BLUE)
    add_text_box(slide, 0.5, 0.1, 12, 0.6, '07  写作实战框架',
                 font_size=26, color=C_WHITE, bold=True)

    add_text_box(slide, 0.8, 1.0, 12, 0.5, '经典"是什么—为什么—怎么办"三段论',
                 font_size=20, color=C_DARK, bold=True)

    frames = [
        ('是什么', '8400万新就业形态劳动者是经济社会发展不可或缺的力量，\n但长期面临劳动关系认定模糊、社保缺失、算法控制、\n职业伤害保障空白等困境。', C_RED),
        ('为什么', '新业态打破传统劳动关系边界，制度存在"覆盖盲区"；\n平台算法追求效率最大化忽视权益；\n新就业群体"城市贡献者"却是"制度边缘人"。', C_GOLD),
        ('怎么办', '① 完善制度供给（职业伤害保障、算法协商）\n② 强化服务保障（暖"新"驿站、司机之家）\n③ 创新治理方式（骑手恳谈会、换位体验、枫桥经验）\n④ 加强组织覆盖（党建引领、工会组建）', C_BLUE),
    ]
    for i, (label, content, color) in enumerate(frames):
        x = 0.5 + i * 4.2
        y = 1.8
        add_rect(slide, x, y, 3.9, 4.8, PRGBColor(0xF8, 0xF9, 0xFA))
        add_rect(slide, x, y, 3.9, 0.7, color)
        add_text_box(slide, x, y + 0.08, 3.9, 0.6, label,
                     font_size=22, color=C_WHITE, bold=True, alignment=PP_ALIGN.CENTER)
        add_text_box(slide, x + 0.2, y + 0.9, 3.5, 3.7, content,
                     font_size=13, color=C_DARK_TEXT)

    # ====== Slide 10: 结尾 ======
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide, C_DARK)
    add_rect(slide, 0, 0, 13.333, 0.15, C_RED)
    add_rect(slide, 0, 7.35, 13.333, 0.15, C_RED)

    add_text_box(slide, 1.5, 2.0, 10.3, 1.5,
                 '谢 谢 观 看',
                 font_size=44, color=C_WHITE, bold=True, alignment=PP_ALIGN.CENTER)
    add_text_box(slide, 1.5, 3.8, 10.3, 1.0,
                 '❝ 8400万劳动者的期盼，一步步变为现实 ❞',
                 font_size=22, color=C_GOLD, alignment=PP_ALIGN.CENTER)
    add_text_box(slide, 1.5, 5.5, 10.3, 0.8,
                 '素材来源：人民日报、新华网、中国经济网等\n祝各位申论高分上岸！',
                 font_size=14, color=C_GRAY, alignment=PP_ALIGN.CENTER)

    filepath = os.path.join(OUTPUT_DIR, '申论素材_新就业形态劳动者权益保障.pptx')
    prs.save(filepath)
    print(f'PPT saved: {filepath}')
    return filepath


if __name__ == '__main__':
    docx_path = create_docx()
    ppt_path = create_ppt()
    print(f'\n✓ 生成完成！')
    print(f'  DOCX: {docx_path}')
    print(f'  PPT:  {ppt_path}')
