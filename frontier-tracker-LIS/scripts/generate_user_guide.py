#!/usr/bin/env python3
"""生成 frontier-tracker 使用教程 Word 文档。"""

from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from pathlib import Path
import datetime

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "frontier-tracker-使用教程.docx"


def add_page_number(doc):
    """在页脚添加居中页码。"""
    for section in doc.sections:
        footer = section.footer
        footer.is_linked_to_previous = False
        p = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        # "第 X 页 / 共 Y 页"
        run1 = p.add_run("第 ")
        run1.font.size = Pt(9)
        fld1 = p.add_run()
        fld1.font.size = Pt(9)
        # PAGE field
        fld_el = (
            '<w:fldSimple xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:instr=" PAGE ">'
            '<w:r><w:t>1</w:t></w:r></w:fldSimple>'
        )
        # We'll use a simpler approach
        p.clear()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(0x99, 0x99, 0x99)

        # Add PAGE / NUMPAGES fields manually via XML
        p2 = p._element
        r1_el = p2.makeelement(qn('w:r'), {})
        rpr1 = p2.makeelement(qn('w:rPr'), {})
        sz1 = p2.makeelement(qn('w:sz'), {qn('w:val'): '18'})
        color1 = p2.makeelement(qn('w:color'), {qn('w:val'): '999999'})
        rpr1.append(sz1)
        rpr1.append(color1)
        r1_el.append(rpr1)
        t1 = p2.makeelement(qn('w:t'), {})
        t1.text = "第 "
        r1_el.append(t1)
        p2.append(r1_el)

        # PAGE field
        r2_el = p2.makeelement(qn('w:r'), {})
        rpr2 = p2.makeelement(qn('w:rPr'), {})
        sz2 = p2.makeelement(qn('w:sz'), {qn('w:val'): '18'})
        color2 = p2.makeelement(qn('w:color'), {qn('w:val'): '999999'})
        rpr2.append(sz2)
        rpr2.append(color2)
        r2_el.append(rpr2)
        fld_char1 = p2.makeelement(qn('w:fldChar'), {qn('w:fldCharType'): 'begin'})
        r2_el.append(fld_char1)
        p2.append(r2_el)

        r3_el = p2.makeelement(qn('w:r'), {})
        rpr3 = p2.makeelement(qn('w:rPr'), {})
        sz3 = p2.makeelement(qn('w:sz'), {qn('w:val'): '18'})
        rpr3.append(sz3)
        r3_el.append(rpr3)
        instr = p2.makeelement(qn('w:instrText'), {})
        instr.text = ' PAGE '
        r3_el.append(instr)
        p2.append(r3_el)

        r4_el = p2.makeelement(qn('w:r'), {})
        rpr4 = p2.makeelement(qn('w:rPr'), {})
        sz4 = p2.makeelement(qn('w:sz'), {qn('w:val'): '18'})
        rpr4.append(sz4)
        r4_el.append(rpr4)
        fld_char2 = p2.makeelement(qn('w:fldChar'), {qn('w:fldCharType'): 'separate'})
        r4_el.append(fld_char2)
        t4 = p2.makeelement(qn('w:t'), {})
        t4.text = '1'
        r4_el.append(t4)
        p2.append(r4_el)

        r5_el = p2.makeelement(qn('w:r'), {})
        rpr5 = p2.makeelement(qn('w:rPr'), {})
        sz5 = p2.makeelement(qn('w:sz'), {qn('w:val'): '18'})
        rpr5.append(sz5)
        r5_el.append(rpr5)
        fld_char3 = p2.makeelement(qn('w:fldChar'), {qn('w:fldCharType'): 'end'})
        r5_el.append(fld_char3)
        p2.append(r5_el)

        # " / 共 " text
        r6_el = p2.makeelement(qn('w:r'), {})
        rpr6 = p2.makeelement(qn('w:rPr'), {})
        sz6 = p2.makeelement(qn('w:sz'), {qn('w:val'): '18'})
        color6 = p2.makeelement(qn('w:color'), {qn('w:val'): '999999'})
        rpr6.append(sz6)
        rpr6.append(color6)
        r6_el.append(rpr6)
        t6 = p2.makeelement(qn('w:t'), {})
        t6.text = " / 共 "
        r6_el.append(t6)
        p2.append(r6_el)

        # NUMPAGES field
        r7_el = p2.makeelement(qn('w:r'), {})
        rpr7 = p2.makeelement(qn('w:rPr'), {})
        sz7 = p2.makeelement(qn('w:sz'), {qn('w:val'): '18'})
        rpr7.append(sz7)
        r7_el.append(rpr7)
        fld_char4 = p2.makeelement(qn('w:fldChar'), {qn('w:fldCharType'): 'begin'})
        r7_el.append(fld_char4)
        p2.append(r7_el)

        r8_el = p2.makeelement(qn('w:r'), {})
        rpr8 = p2.makeelement(qn('w:rPr'), {})
        sz8 = p2.makeelement(qn('w:sz'), {qn('w:val'): '18'})
        rpr8.append(sz8)
        r8_el.append(rpr8)
        instr2 = p2.makeelement(qn('w:instrText'), {})
        instr2.text = ' NUMPAGES '
        r8_el.append(instr2)
        p2.append(r8_el)

        r9_el = p2.makeelement(qn('w:r'), {})
        rpr9 = p2.makeelement(qn('w:rPr'), {})
        sz9 = p2.makeelement(qn('w:sz'), {qn('w:val'): '18'})
        rpr9.append(sz9)
        r9_el.append(rpr9)
        fld_char5 = p2.makeelement(qn('w:fldChar'), {qn('w:fldCharType'): 'separate'})
        r9_el.append(fld_char5)
        t9 = p2.makeelement(qn('w:t'), {})
        t9.text = '1'
        r9_el.append(t9)
        p2.append(r9_el)

        r10_el = p2.makeelement(qn('w:r'), {})
        rpr10 = p2.makeelement(qn('w:rPr'), {})
        sz10 = p2.makeelement(qn('w:sz'), {qn('w:val'): '18'})
        rpr10.append(sz10)
        r10_el.append(rpr10)
        fld_char6 = p2.makeelement(qn('w:fldChar'), {qn('w:fldCharType'): 'end'})
        r10_el.append(fld_char6)
        p2.append(r10_el)

        # " 页" text
        r11_el = p2.makeelement(qn('w:r'), {})
        rpr11 = p2.makeelement(qn('w:rPr'), {})
        sz11 = p2.makeelement(qn('w:sz'), {qn('w:val'): '18'})
        color11 = p2.makeelement(qn('w:color'), {qn('w:val'): '999999'})
        rpr11.append(sz11)
        rpr11.append(color11)
        r11_el.append(rpr11)
        t11 = p2.makeelement(qn('w:t'), {})
        t11.text = " 页"
        r11_el.append(t11)
        p2.append(r11_el)


def set_cell_shading(cell, color):
    """设置单元格底色。"""
    shading = cell._element.makeelement(qn('w:shd'), {
        qn('w:fill'): color,
        qn('w:val'): 'clear',
    })
    cell._element.get_or_add_tcPr().append(shading)


def heading(doc, text, level=1):
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.name = 'Microsoft YaHei'
        run._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft YaHei')
    return h


def para(doc, text, bold=False, font_size=11):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = 'Microsoft YaHei'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft YaHei')
    run.font.size = Pt(font_size)
    run.bold = bold
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.35
    return p


def code_block(doc, text):
    """添加代码块（灰色背景，Consolas 字体）。"""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(text)
    run.font.name = 'Consolas'
    run.font.size = Pt(9.5)
    run.font.color.rgb = RGBColor(0x2c, 0x3e, 0x50)
    # 灰色背景
    shading = p._element.makeelement(qn('w:shd'), {
        qn('w:fill'): 'F0F0F0',
        qn('w:val'): 'clear',
    })
    p._element.get_or_add_pPr().append(shading)
    return p


def bullet(doc, text, level=0):
    p = doc.add_paragraph(style='List Bullet')
    p.clear()
    run = p.add_run(text)
    run.font.name = 'Microsoft YaHei'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft YaHei')
    run.font.size = Pt(11)
    return p


def build_doc():
    doc = Document()

    # ── 页面设置 ──
    for section in doc.sections:
        section.top_margin = Cm(2.5)
        section.bottom_margin = Cm(2.5)
        section.left_margin = Cm(2.5)
        section.right_margin = Cm(2.5)

    # ═══════════════════════════════════════════════════
    # 封面标题
    # ═══════════════════════════════════════════════════
    doc.add_paragraph()  # 空行
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title.add_run("前沿论文周报追踪\nFrontier Tracker · 使用教程")
    run.font.name = 'Microsoft YaHei'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft YaHei')
    run.font.size = Pt(22)
    run.bold = True
    run.font.color.rgb = RGBColor(0x1a, 0x52, 0x76)

    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = subtitle.add_run(f"版本 2.0 · {datetime.date.today().isoformat()}")
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(0x99, 0x99, 0x99)

    doc.add_page_break()

    # ═══════════════════════════════════════════════════
    # 1. 快速上手
    # ═══════════════════════════════════════════════════
    heading(doc, "1. 快速上手", level=1)

    para(doc, "一句话说明：自动扫描 42 本英文学术期刊、按你的研究方向筛选论文、生成中英双语 HTML 周报。")

    para(doc, "一行命令就能跑完整流程：", bold=False)
    code_block(doc, 'cd frontier-tracker-顶刊前沿论文追踪\n.venv\\Scripts\\python.exe -X utf8 scripts/weekly_pipeline.py')

    para(doc, "跑完后会生成三个文件：")

    # 产物表格
    table = doc.add_table(rows=4, cols=3, style='Table Grid')
    table.allow_autofit = True
    headers = ["产物", "路径", "说明"]
    data = [
        ["扫描原始数据", "outputs/data/frontier_scan_<日期>.json", "42 本期刊近 7 天所有新论文"],
        ["筛选后数据", "outputs/data/frontier_screened_<日期>.json", "按关键词分 core/proxy/eco/noise"],
        ["双语周报", "outputs/reports/frontier_weekly_bilingual_<日期>.html", "中英对照 HTML，浏览器打开"],
    ]
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = h
        set_cell_shading(cell, '1a5276')
        for p in cell.paragraphs:
            for r in p.runs:
                r.font.bold = True
                r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                r.font.name = 'Microsoft YaHei'
                r._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft YaHei')
                r.font.size = Pt(10)
    for i, row_data in enumerate(data):
        for j, val in enumerate(row_data):
            cell = table.rows[i + 1].cells[j]
            cell.text = val
            for p in cell.paragraphs:
                for r in p.runs:
                    r.font.name = 'Microsoft YaHei'
                    r._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft YaHei')
                    r.font.size = Pt(9.5)

    para(doc, "")

    para(doc, "💡 常用参数：", bold=True)
    code_block(doc, (
        '# 扫描最近 14 天（默认 7 天）\n'
        '.venv\\Scripts\\python.exe -X utf8 scripts/weekly_pipeline.py --days 14\n\n'
        '# 指定日期范围\n'
        '.venv\\Scripts\\python.exe -X utf8 scripts/weekly_pipeline.py '
        '--from-date 2026-07-01 --to-date 2026-07-08\n\n'
        '# 只筛不扫（已有扫描数据时）\n'
        '.venv\\Scripts\\python.exe -X utf8 scripts/weekly_pipeline.py --skip-scan\n\n'
        '# 跳过翻译（只要英文数据）\n'
        '.venv\\Scripts\\python.exe -X utf8 scripts/weekly_pipeline.py --skip-translate'
    ))

    # ═══════════════════════════════════════════════════
    # 2. 标准工作流
    # ═══════════════════════════════════════════════════
    heading(doc, "2. 标准工作流", level=1)

    para(doc, "Pipeline 内部分三步，了解每一步的作用方便单独调试和自定义。")

    # Step 1
    heading(doc, "2.1 第一步：扫描期刊（scan_crossref.py）", level=2)
    para(doc, "通过 CrossRef API（免费、无需密钥）按 ISSN 精确拉取每本期刊近 N 天的新论文。")
    para(doc, "关键机制：")
    bullet(doc, "数据源：CrossRef REST API，按 ISSN + 日期范围过滤")
    bullet(doc, "限速控制：每页请求间隔 0.3 秒，避免被封")
    bullet(doc, "去重：按 DOI 自动去重，已读论文存入 reading_state.json")
    bullet(doc, "格式清理：自动去除 CrossRef 返回的 HTML 标签，仅保留纯文本摘要")
    para(doc, "单独运行：")
    code_block(doc, (
        '.venv\\Scripts\\python.exe -X utf8 scripts/scan_crossref.py \\\n'
        '  --watchlist outputs/data/custom_watchlist.json \\\n'
        '  --from-date 2026-07-03 --to-date 2026-07-10 \\\n'
        '  --pools flagship-general-full-track top-family-full-track '
        'field-core-candidate ai-usage-behavior \\\n'
        '  --max-per-journal 50 --sleep 0.3 \\\n'
        '  --output outputs/data/frontier_scan_2026-07-10.json'
    ))

    # Step 2
    heading(doc, "2.2 第二步：主题筛选（screen_by_profile.py）", level=2)
    para(doc, "读取研究 Profile（关键词分层列表），对每篇论文的标题和摘要做关键词匹配，分为四个等级：")
    bullet(doc, "核心 (Core)：命中 Core keywords 中的关键词 → 与研究直接相关，必读")
    bullet(doc, "邻近 (Proxy)：命中 Proxy keywords → 方法或视角相关，选读")
    bullet(doc, "背景 (Eco)：命中 Eco-context keywords → 学科背景，了解即可")
    bullet(doc, "噪声 (Noise)：未命中任何关键词 → 不展示在报告中")
    para(doc, "单独运行：")
    code_block(doc, (
        '.venv\\Scripts\\python.exe -X utf8 scripts/screen_by_profile.py \\\n'
        '  --input outputs/data/frontier_scan_2026-07-10.json \\\n'
        '  --profile references/patent-biblio-profile.md \\\n'
        '  --output outputs/data/frontier_screened_2026-07-10.json'
    ))

    # Step 3
    heading(doc, "2.3 第三步：生成双语报告（render_bilingual_report.py）", level=2)
    para(doc, "对非噪声论文，调用 Google 翻译将标题和摘要译为中文，生成中英对照 HTML 报告。")
    para(doc, "翻译质量控制：", bold=True)
    bullet(doc, "术语保护：内置 63 条学术术语对照表（如 bibliometric→文献计量学），确保专业术语翻译一致")
    bullet(doc, "三级处理：标记保护→Google 翻译→还原标准术语，避免机翻劣化")
    bullet(doc, "池标签：每篇论文标注来源池（AI行为/领域核心/旗舰/顶刊家族/相关性），一目了然")
    para(doc, "单独运行：")
    code_block(doc, (
        '.venv\\Scripts\\python.exe -X utf8 scripts/render_bilingual_report.py \\\n'
        '  --input outputs/data/frontier_screened_2026-07-10.json \\\n'
        '  --output outputs/reports/frontier_weekly_bilingual_2026-07-10.html'
    ))

    # ═══════════════════════════════════════════════════
    # 3. 配置说明
    # ═══════════════════════════════════════════════════
    heading(doc, "3. 配置说明", level=1)

    heading(doc, "3.1 期刊池（watchlist）", level=2)
    para(doc, "当前追踪 42 本期刊，分为 5 个池（pool）：")

    pool_table = doc.add_table(rows=6, cols=4, style='Table Grid')
    pool_headers = ["池标签", "中文名", "期刊数", "策略"]
    pool_data = [
        ["flagship-general-full-track", "旗舰", "3", "Nature / Science / PNAS，全量追踪"],
        ["top-family-full-track", "顶刊家族", "2", "Nature Communications / Nature Human Behaviour，全量追踪"],
        ["field-core-candidate", "领域核心", "24", "文献计量、专利分析、科学学、信息科学类核心期刊"],
        ["ai-usage-behavior", "AI 行为", "11", "AI 使用行为、人机交互类期刊，前沿跟踪"],
        ["top-family-relevant-only", "相关性", "2", "IJIM / PLOS ONE，仅保留与研究方向相关的论文"],
    ]
    for i, h in enumerate(pool_headers):
        cell = pool_table.rows[0].cells[i]
        cell.text = h
        set_cell_shading(cell, '1a5276')
        for p in cell.paragraphs:
            for r in p.runs:
                r.font.bold = True
                r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                r.font.name = 'Microsoft YaHei'
                r._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft YaHei')
                r.font.size = Pt(9.5)
    for i, row_data in enumerate(pool_data):
        for j, val in enumerate(row_data):
            cell = pool_table.rows[i + 1].cells[j]
            cell.text = val
            for p in cell.paragraphs:
                for r in p.runs:
                    r.font.name = 'Microsoft YaHei'
                    r._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft YaHei')
                    r.font.size = Pt(9.5)

    para(doc, "")
    para(doc, "⚠️ AI 行为池与文献计量/专利池在报告中用不同颜色标签区分，互不干扰。", bold=True)

    heading(doc, "3.2 研究 Profile", level=2)
    para(doc, "Profile 文件（references/patent-biblio-profile.md）包含三组关键词：")
    bullet(doc, "Core keywords（~70 条）：AI 使用行为、专利分析、文献计量、技术挖掘、复杂网络等核心研究方向")
    bullet(doc, "Proxy keywords（~60 条）：BERTopic、知识图谱、因果推断、TAM/UTAUT 等方法层关键词")
    bullet(doc, "Eco-context keywords（~27 条）：科技政策、开放科学、产学研合作等学科背景关键词")
    para(doc, "修改关键词后直接编辑该文件即可，下一轮扫描自动生效。格式要求：使用 - keyword 的列表格式（非代码块），多个子类用 # ── xxx ── 注释分割。")

    heading(doc, "3.3 输出格式", level=2)
    para(doc, "双语 HTML 报告包含以下区块：")
    bullet(doc, "Stats 栏：扫描总数 + 各 tier 统计 + 各池来源统计")
    bullet(doc, "核心论文（Core Papers）：最多展示 30 篇，绿色左边框")
    bullet(doc, "邻近论文（Proxy Papers）：最多展示 20 篇，黄色左边框")
    bullet(doc, "背景论文（Eco Context）：最多展示 15 篇，蓝色左边框")
    bullet(doc, "每篇卡片：中文标题→英文标题（链接到原文）→ 期刊/日期/作者 → 中文摘要 → 英文摘要")
    bullet(doc, "标签系统：核心/邻近/背景（彩色圆角标签）+ 来源池（描边标签）")

    # ═══════════════════════════════════════════════════
    # 4. 常见问题
    # ═══════════════════════════════════════════════════
    heading(doc, "4. 常见问题", level=1)

    heading(doc, "Q1：翻译质量如何保证？", level=2)
    para(doc, "采用三级处理保证专业术语翻译准确：")
    bullet(doc, "翻译前：识别已知学术术语 → 替换为唯一标记（如 __GT0__），保护不被机翻破坏")
    bullet(doc, "翻译中：标记串原样通过 Google 翻译，不受影响")
    bullet(doc, "翻译后：标记替换回标准中文译名 + 全文扫描补漏残留英文术语")
    para(doc, "目前内置 63 条术语对照，可随时在 render_bilingual_report.py 的 ACADEMIC_GLOSSARY 字典中增补。")

    heading(doc, "Q2：为什么要等这么久？", level=2)
    para(doc, "主要瓶颈在两步：")
    bullet(doc, "CrossRef 扫描：42 本期刊逐本拉取，含分页和 0.3s/页的限速间隔，约 2-4 分钟")
    bullet(doc, "Google 翻译：免费翻译每个标题/摘要需 1-3 秒，每篇论文间隔 0.3-0.5s 防止 IP 被封。若 20 篇非噪声论文，约 3-5 分钟")
    para(doc, "总计通常 5-10 分钟。若想加速，可考虑加翻译缓存或并发翻译（需注意限流风险）。")

    heading(doc, "Q3：如何增删期刊？", level=2)
    para(doc, "编辑 outputs/data/custom_watchlist.json，按现有格式增减条目。每条记录包含：")
    bullet(doc, "journal：期刊名称（需与 CrossRef 登记名称一致）")
    bullet(doc, "issn：ISSN 号（用于 CrossRef 精确检索）")
    bullet(doc, "family：期刊家族（用于分组展示）")
    bullet(doc, "pool：归属池（决定追踪策略和报告中的池标签）")
    bullet(doc, "scope_note：追踪说明（供自己参考）")
    para(doc, "增删后直接运行 pipeline 即可，无需改代码。")

    heading(doc, "Q4：如何更新研究方向/关键词？", level=2)
    para(doc, "编辑 references/patent-biblio-profile.md：")
    bullet(doc, "增删 Core keywords 下的条目 → 影响核心论文筛选")
    bullet(doc, "增删 Proxy keywords 下的条目 → 影响邻近论文筛选")
    bullet(doc, "增删 Eco-context keywords 下的条目 → 影响背景论文筛选")
    para(doc, "格式：每条关键词一行，以 - 开头。多个子领域用 # ── xxx ── 注释分隔。保存后下一轮扫描自动生效。")

    heading(doc, "Q5：AI 行为论文和文献计量论文混在一起吗？", level=2)
    para(doc, "不混。AI 行为论文自成一体 ai-usage-behavior 池，和 field-core-candidate（领域核心）池完全独立。报告中通过池标签区分：")
    bullet(doc, "紫色描边标签「AI行为」= AI 使用行为论文")
    bullet(doc, "灰色描边标签「领域核心」= 文献计量/专利/科学学论文")
    bullet(doc, "红色描边标签「旗舰」= Nature/Science/PNAS 论文")
    bullet(doc, "Stats 栏第二行单独显示各池论文数量，一眼区分。")

    heading(doc, "Q6：报告里为什么有些论文没有中文翻译？", level=2)
    para(doc, "只有非噪声（core / proxy / eco）论文才会翻译。噪声论文不翻译也不展示。若某篇论文翻译失败（网络问题），会显示「暂无摘要 / No abstract」。")

    heading(doc, "Q7：可以从特定日期开始补扫吗？", level=2)
    para(doc, "可以：")
    code_block(doc, (
        '.venv\\Scripts\\python.exe -X utf8 scripts/weekly_pipeline.py \\\n'
        '  --from-date 2026-06-01 --to-date 2026-06-30'
    ))
    para(doc, "但注意：CrossRef 对长时间窗口的查询可能分页很多，扫描会更慢。建议单次不超过 30 天。")

    # ═══════════════════════════════════════════════════
    # 5. 附录
    # ═══════════════════════════════════════════════════
    heading(doc, "5. 附录", level=1)

    heading(doc, "5.1 完整期刊列表（42 本）", level=2)

    para(doc, "数据来源：2025 JCR（2025年6月发布）+ 中科院分区表 2025 升级版。影响因子每年 6 月更新，以下数据为截至 2025 年 7 月的可用最新版本。", font_size=9.5)

    import json
    watchlist = json.loads(
        (ROOT / "outputs" / "data" / "custom_watchlist.json").read_text(encoding="utf-8")
    )

    # ── 期刊指标数据（2025 JCR + 中科院分区 2025 升级版） ──
    # 格式：{ "journal_name": ("JCR分区", "影响因子", "中科院大类分区") }
    JM = {
        "Nature": ("Q1", "50.5", "综合 1区 TOP"),
        "Science": ("Q1", "44.6", "综合 1区 TOP"),
        "Proceedings of the National Academy of Sciences": ("Q1", "9.4", "综合 1区 TOP"),
        "Nature Communications": ("Q1", "14.7", "综合 1区 TOP"),
        "Nature Human Behaviour": ("Q1", "13.8", "心理学 1区 TOP"),
        "Scientometrics": ("Q1", "3.5", "管理学 2区"),
        "Research Policy": ("Q1", "8.9", "管理学 1区 TOP"),
        "Technological Forecasting and Social Change": ("Q1", "13.3", "管理学 1区 TOP"),
        "Journal of Informetrics": ("Q1", "3.5", "管理学 2区"),
        "Journal of the Association for Information Science and Technology": ("Q1", "4.3", "管理学 3区"),
        "Research Evaluation": ("Q2", "2.5", "管理学 3区"),
        "Quantitative Science Studies": ("Q1", "3.5", "管理学 3区"),
        "Science and Public Policy": ("Q2", "2.3", "管理学 4区"),
        "Technovation": ("Q1", "10.9", "管理学 1区 TOP"),
        "Information Processing and Management": ("Q1", "7.5", "管理学 1区"),
        "Journal of Information Science": ("Q2", "1.8", "管理学 4区"),
        "Journal of Data and Information Science": ("Q3", "1.5", "管理学 3区"),
        "Data and Information Management": ("Q2", "2.0", "管理学 3区"),
        "World Patent Information": ("Q2", "2.4", "管理学 4区"),
        "Frontiers in Research Metrics and Analytics": ("Q2", "3.1", "管理学 3区"),
        "Journal of Scientometric Research": ("Q3", "1.3", "管理学 4区"),
        "Collnet Journal of Scientometrics and Information Management": ("Q4", "0.6", "管理学 4区"),
        "Online Information Review": ("Q1", "3.8", "管理学 3区"),
        "Learned Publishing": ("Q1", "4.2", "管理学 2区"),
        "Journal of Documentation": ("Q2", "1.8", "管理学 4区"),
        "Technology Analysis & Strategic Management": ("Q2", "2.8", "管理学 3区"),
        "Journal of Knowledge Management": ("Q1", "9.5", "管理学 1区 TOP"),
        "Industry and Innovation": ("Q1", "4.9", "管理学 2区"),
        "Government Information Quarterly": ("Q1", "10.8", "管理学 1区"),
        "Computers in Human Behavior": ("Q1", "9.0", "心理学 1区 TOP"),
        "AI & Society": ("Q2", "2.1", "计算机科学 4区"),
        "Information & Management": ("Q1", "7.0", "管理学 1区"),
        "Telematics and Informatics": ("Q1", "9.9", "计算机科学 1区"),
        "Big Data & Society": ("Q1", "4.8", "社会科学 1区"),
        "Nature Machine Intelligence": ("Q1", "25.4", "计算机科学 1区 TOP"),
        "MIS Quarterly": ("Q1", "7.3", "管理学 1区 TOP"),
        "International Journal of Human-Computer Studies": ("Q1", "5.8", "计算机科学 1区"),
        "Journal of Computer-Mediated Communication": ("Q1", "5.4", "传播学 1区"),
        "New Media & Society": ("Q1", "4.6", "传播学 1区"),
        "Science, Technology, & Human Values": ("Q1", "3.2", "社会科学 1区"),
        "International Journal of Information Management": ("Q1", "9.9", "管理学 1区 TOP"),
        "PLOS ONE": ("Q2", "2.9", "综合 3区"),
    }

    pool_label_map = {
        "flagship-general-full-track": "旗舰",
        "top-family-full-track": "顶刊家族",
        "field-core-candidate": "领域核心",
        "ai-usage-behavior": "AI行为",
        "top-family-relevant-only": "相关性",
    }

    pool_order = ["旗舰", "顶刊家族", "领域核心", "AI行为", "相关性"]
    sorted_watchlist = sorted(
        watchlist,
        key=lambda j: (
            pool_order.index(pool_label_map.get(j["pool"], j["pool"]))
            if pool_label_map.get(j["pool"], j["pool"]) in pool_order else 99,
            j["journal"],
        )
    )

    j_table = doc.add_table(rows=len(watchlist) + 1, cols=6, style='Table Grid')
    j_headers = ["期刊", "ISSN", "JCR分区", "IF", "中科院分区", "追踪池"]
    for i, h in enumerate(j_headers):
        cell = j_table.rows[0].cells[i]
        cell.text = h
        set_cell_shading(cell, '1a5276')
        for p in cell.paragraphs:
            for r in p.runs:
                r.font.bold = True
                r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                r.font.name = 'Microsoft YaHei'
                r._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft YaHei')
                r.font.size = Pt(8)

    # 池区隔色
    pool_colors = {
        "旗舰": "E74C3C",
        "顶刊家族": "D35400",
        "领域核心": "2C3E50",
        "AI行为": "8E44AD",
        "相关性": "7F8C8D",
    }

    for i, j in enumerate(sorted_watchlist):
        pool_cn = pool_label_map.get(j["pool"], j["pool"])
        jcr, if_val, cas = JM.get(j["journal"], ("—", "—", "—"))
        row_data = [j["journal"], j["issn"], jcr, if_val, cas, pool_cn]
        for k, val in enumerate(row_data):
            cell = j_table.rows[i + 1].cells[k]
            cell.text = val
            for p in cell.paragraphs:
                for r in p.runs:
                    r.font.name = 'Microsoft YaHei'
                    r._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft YaHei')
                    r.font.size = Pt(7.5)
            # 池列着色
            if k == 5:
                color = pool_colors.get(val, "333333")
                for p in cell.paragraphs:
                    for r in p.runs:
                        r.font.color.rgb = RGBColor(
                            int(color[0:2], 16), int(color[2:4], 16), int(color[4:6], 16)
                        )
                        r.font.bold = True

    para(doc, "")

    heading(doc, "5.2 目录结构", level=2)
    code_block(doc, (
        'frontier-tracker-顶刊前沿论文追踪/\n'
        '├── SKILL.md                        # Skill 定义文件\n'
        '├── README.md                       # 简要说明\n'
        '├── frontier-tracker-使用教程.docx      # 本文档\n'
        '├── scripts/\n'
        '│   ├── weekly_pipeline.py          # 一键流水线（推荐）\n'
        '│   ├── scan_crossref.py            # CrossRef 扫描器\n'
        '│   ├── screen_by_profile.py        # 主题筛选器\n'
        '│   └── render_bilingual_report.py  # 双语报告渲染器\n'
        '├── references/\n'
        '│   ├── patent-biblio-profile.md    # 研究 Profile（关键词）\n'
        '│   └── ...                         # 其他参考文档\n'
        '└── outputs/\n'
        '    ├── data/\n'
        '    │   ├── custom_watchlist.json   # 期刊池配置\n'
        '    │   ├── frontier_scan_*.json    # 扫描原始数据\n'
        '    │   └── frontier_screened_*.json# 筛选后数据\n'
        '    └── reports/\n'
        '        └── frontier_weekly_bilingual_*.html  # 双语周报'
    ))

    heading(doc, "5.3 依赖环境", level=2)
    para(doc, "Python 3.12 + 虚拟环境（.venv），主要第三方库：")
    bullet(doc, "requests — CrossRef API 调用")
    bullet(doc, "deep-translator — Google 翻译（免费）")
    para(doc, "安装依赖：")
    code_block(doc, '.venv\\Scripts\\python.exe -m pip install requests deep-translator')

    # ── 页脚页码 ──
    add_page_number(doc)

    # ── 保存 ──
    doc.save(str(OUTPUT))
    print(f"Saved: {OUTPUT}")


if __name__ == "__main__":
    build_doc()
