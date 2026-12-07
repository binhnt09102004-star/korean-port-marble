from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.xmlchemy import OxmlElement

BASE_DIR = Path(r"c:\Users\binhn\.gemini\antigravity\scratch\korean-port-marble\final-project")
ASSETS = BASE_DIR / "assets"
OUT_PPTX = BASE_DIR / "Korea_Port_Marble_Final_3Slides.pptx"

# Signature Warm Luxury Editorial Palette (benchmarked with Busan Night Market Tasting Pass)
CREAM = RGBColor(0xF6, 0xF2, 0xEA)        # Warm editorial cream canvas
SAND = RGBColor(0xED, 0xE5, 0xD7)         # Borderless warm sand callout
SAND_LIGHT = RGBColor(0xF5, 0xF0, 0xE6)   # Alternating soft table row
PEACH_SOFT = RGBColor(0xF9, 0xEA, 0xE1)   # Highlighted AI tool column tint
GOLD_SOFT = RGBColor(0xF4, 0xE5, 0xC7)    # Soft champagne gold tint
GOLD = RGBColor(0xC9, 0x92, 0x2C)         # Champagne gold accent
GOLD_DARK = RGBColor(0x9A, 0x6B, 0x16)    # Readable dark gold kicker
TERRACOTTA = RGBColor(0xD4, 0x55, 0x20)   # Editorial terracotta focal accent
WHITE = RGBColor(0xFD, 0xFB, 0xF7)        # Warm ivory card white
BORDER_WARM = RGBColor(0xDF, 0xD5, 0xC5)  # Subtle warm hairline
INK = RGBColor(0x1F, 0x22, 0x24)          # Deep charcoal editorial ink
MUTED = RGBColor(0x5E, 0x5A, 0x54)        # Secondary slate-taupe ink
LIGHT_MUTED = RGBColor(0x7A, 0x73, 0x6B)  # Subtle footnote ink

FONT_KR = "Malgun Gothic"
FONT_EN = "Segoe UI"
FONT_SERIF = "Georgia"

LIVE_URL_GH = "https://binhnt09102004-star.github.io/korean-port-marble/?lang=ko&room=2026"
LIVE_URL_VPS = "https://follow-gdp-felt-laundry.trycloudflare.com/?lang=ko&room=2026"


def set_bg(slide, color=CREAM):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_box(slide, left, top, width, height, fill_color=None, rounded=True, radius=0.08, line_color=None, line_pt=0.8):
    st = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    sh = slide.shapes.add_shape(st, Inches(left), Inches(top), Inches(width), Inches(height))
    sh.shadow.inherit = False
    spPr = sh._element.spPr
    for ef in spPr.findall(f"{{{spPr.nsmap['a']}}}effectLst"):
        spPr.remove(ef)
    spPr.append(OxmlElement("a:effectLst"))
    if rounded:
        sh.adjustments[0] = radius
    if fill_color is not None:
        sh.fill.solid()
        sh.fill.fore_color.rgb = fill_color
    else:
        sh.fill.background()
    if line_color is not None:
        sh.line.color.rgb = line_color
        sh.line.width = Pt(line_pt)
    else:
        sh.line.fill.background()
    return sh


def add_tb(slide, left, top, width, height, anchor=MSO_ANCHOR.TOP, ml=0.02, mr=0.02, mt=0.01, mb=0.01):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Inches(ml)
    tf.margin_right = Inches(mr)
    tf.margin_top = Inches(mt)
    tf.margin_bottom = Inches(mb)
    return tb, tf


def add_runs_para(tf, runs_spec, align=PP_ALIGN.LEFT, space_before=0, space_after=4, line_spacing=1.22, first=False):
    p = tf.paragraphs[0] if first else tf.add_paragraph()
    p.alignment = align
    p.space_before = Pt(space_before)
    p.space_after = Pt(space_after)
    p.line_spacing = line_spacing
    for item in runs_spec:
        txt, fname, sz, bld, ita, col = item[:6]
        url = item[6] if len(item) > 6 else None
        r = p.add_run()
        r.text = txt
        r.font.name = fname
        r.font.size = Pt(sz)
        r.font.bold = bld
        r.font.italic = ita
        r.font.color.rgb = col
        if url:
            r.hyperlink.address = url
    return p


def add_pill(slide, left, top, width, height, runs_spec, bg_color=SAND, border_color=None):
    add_box(slide, left, top, width, height, fill_color=bg_color, rounded=True, radius=0.48, line_color=border_color)
    _, tf = add_tb(slide, left, top, width, height, anchor=MSO_ANCHOR.MIDDLE, ml=0.08, mr=0.08, mt=0, mb=0)
    add_runs_para(tf, runs_spec, align=PP_ALIGN.CENTER, space_after=0, line_spacing=1.0, first=True)


def add_footnote(slide, left, top, width, text, align=PP_ALIGN.LEFT):
    _, tf = add_tb(slide, left, top, width, 0.28, anchor=MSO_ANCHOR.MIDDLE)
    add_runs_para(tf, [(text, FONT_KR, 8.5, False, False, LIGHT_MUTED)], align=align, space_after=0, first=True)


def add_notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text.strip()


def set_cell_border(cell, color_hex="E2D9C8", width_emu="9525"):
    tcPr = cell._tc.get_or_add_tcPr()
    for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
        for existing in tcPr.findall(f"{{{tcPr.nsmap['a']}}}{tag[2:]}"):
            tcPr.remove(existing)
        ln = OxmlElement(tag)
        if tag in ("a:lnL", "a:lnR"):
            noFill = OxmlElement("a:noFill")
            ln.append(noFill)
        else:
            ln.set("w", width_emu)
            solidFill = OxmlElement("a:solidFill")
            srgbClr = OxmlElement("a:srgbClr")
            srgbClr.set("val", color_hex)
            solidFill.append(srgbClr)
            ln.append(solidFill)
        tcPr.append(ln)


def build():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # =========================================================================
    # SLIDE 1 — 01 / PROJECT OVERVIEW (No Cover Page! Full-Bleed Cream-Fade Split)
    # =========================================================================
    s1 = prs.slides.add_slide(blank)
    set_bg(s1, CREAM)
    s1.shapes.add_picture(
        str(ASSETS / "s1_hero_cream_fade.png"),
        Inches(0), Inches(0), width=Inches(13.333), height=Inches(7.5),
    )

    # Kicker Pill
    add_pill(
        s1, 0.78, 0.52, 3.62, 0.36,
        [("01 / PROJECT OVERVIEW", FONT_EN, 9.8, True, False, TERRACOTTA),
         ("  ·  MISSION 3 자유 주제", FONT_KR, 9.8, True, False, INK)],
        bg_color=SAND,
    )

    # Monumental Title + Tracked Subtitle
    _, tf1_title = add_tb(s1, 0.78, 1.02, 6.15, 1.18)
    add_runs_para(
        tf1_title,
        [("한국 항구 퀴즈 마블", FONT_KR, 36, True, False, INK)],
        space_after=4, line_spacing=1.08, first=True,
    )
    add_runs_para(
        tf1_title,
        [("KOREA PORT QUIZ MARBLE  ·  REAL-TIME 3D EDUTECH WEB GAME", FONT_EN, 10.5, True, False, GOLD_DARK)],
        space_after=0, line_spacing=1.1,
    )

    # Editorial Slogan + Serif Italic Line
    _, tf1_hook = add_tb(s1, 0.78, 2.24, 6.05, 1.05)
    add_runs_para(
        tf1_hook,
        [("외우는 무역·지리 상식에서,\n", FONT_KR, 19, True, False, INK),
         ("함께 즐기는 3D 보드게임으로.", FONT_KR, 19, True, False, TERRACOTTA)],
        space_after=5, line_spacing=1.24, first=True,
    )
    add_runs_para(
        tf1_hook,
        [("“Learn 8 Korean Trade Ports Through Live Multiplayer Play.”", FONT_SERIF, 11.5, False, True, MUTED)],
        space_after=0,
    )

    # Thin Warm Hairline + PROJECT & TARGET Open Editorial Rows
    add_box(s1, 0.78, 3.38, 6.18, 0.015, fill_color=BORDER_WARM, rounded=False)
    _, tf1_meta = add_tb(s1, 0.78, 3.48, 6.18, 0.86)
    add_runs_para(
        tf1_meta,
        [("PROJECT   ", FONT_EN, 9.8, True, False, TERRACOTTA),
         ("대한민국 8대 항구를 여행하며 퀴즈로 랜드마크를 짓는 실시간 3D 웹게임", FONT_KR, 10.3, True, False, INK)],
        space_after=6, line_spacing=1.22, first=True,
    )
    add_runs_para(
        tf1_meta,
        [("TARGET    ", FONT_EN, 9.8, True, False, GOLD_DARK),
         ("20대 대학생 및 외국인 유학생  (설치 없이 스마트폰 QR·링크로 즉시 접속)", FONT_KR, 10.2, False, False, MUTED)],
        space_after=0, line_spacing=1.22,
    )

    # Soft Borderless Warm Sand Callout: PURPOSE (WHY -> WHO -> HOW -> WHAT)
    add_box(s1, 0.78, 4.44, 6.18, 2.02, fill_color=SAND, rounded=True, radius=0.07)
    _, tf1_purp = add_tb(s1, 1.00, 4.54, 5.82, 1.82, anchor=MSO_ANCHOR.MIDDLE)
    add_runs_para(
        tf1_purp,
        [("PURPOSE  ·  기획 배경 및 목적 (WHY → WHO → HOW → WHAT)", FONT_KR, 10.2, True, False, GOLD_DARK)],
        space_after=6, first=True,
    )
    purpose_rows = [
        ("WHY   ", "텍스트 위주의 한국 지리·무역항 암기 학습은 지루하고 쉽게 잊혀짐"),
        ("WHO   ", "모바일 게임과 소통에 익숙한 대학생 및 한국 문화를 배우는 유학생"),
        ("HOW   ", "주사위 보드게임 경제에 18문항 항구 퀴즈와 4단계 3D 건설을 결합"),
        ("WHAT  ", "친구와 경쟁하며 자연스럽게 지식을 익히는 참여형 에듀테크 웹앱 구현"),
    ]
    for idx, (k, v) in enumerate(purpose_rows):
        add_runs_para(
            tf1_purp,
            [(k, FONT_EN, 9.8, True, False, TERRACOTTA),
             (v, FONT_KR, 10.0, False, False, INK)],
            space_after=(0 if idx == 3 else 4.0), line_spacing=1.20,
        )

    # Bottom Presenter Identification Card (Required by Rubric: 학번 + 이름)
    add_box(s1, 0.78, 6.62, 6.18, 0.46, fill_color=WHITE, rounded=True, radius=0.35, line_color=BORDER_WARM, line_pt=0.9)
    _, tf1_id = add_tb(s1, 0.98, 6.62, 5.82, 0.46, anchor=MSO_ANCHOR.MIDDLE)
    add_runs_para(
        tf1_id,
        [("제출자  ", FONT_KR, 9.6, True, False, TERRACOTTA),
         ("2530034 · Nguyen Khac Dang Trieu", FONT_EN, 9.8, True, False, INK),
         ("   |   AI 스마트워크 실무 (송민진 교수님)", FONT_KR, 9.2, False, False, MUTED)],
        space_after=0, first=True,
    )

    add_notes(s1, """[1페이지 — 프로젝트 개요 (약 50초)]
안녕하세요. AI 스마트워크 실무 기말 발표를 맡은 2530034 Nguyen Khac Dang Trieu입니다.
제가 기획하고 직접 구현한 프로젝트는 '한국 항구 퀴즈 마블'입니다.
기존에 글자로만 외우던 한국 지리와 8대 무역항 상식은 금방 지루해지기 쉽습니다.
그래서 20대 대학생과 외국인 유학생을 타겟으로, 부루마블식 3D 주사위 보드게임에 18문항 항구 퀴즈와 4단계 건물 증축 시스템을 결합했습니다.
앱 설치 없이 스마트폰이나 노트북 웹 링크 하나로 친구들과 실시간 대결하며 자연스럽게 지식을 익힐 수 있는 에듀테크 웹게임입니다.""")

    # =========================================================================
    # SLIDE 2 — 02 / AI WORK PROCESS (64% Executive Table + 36% Architectural Panel)
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    set_bg(s2, CREAM)

    # Full-Bleed Right Architectural Panel (Exact 1360x2160 aspect: 4.722" x 7.5")
    s2.shapes.add_picture(
        str(ASSETS / "s2_right_architectural_panel.png"),
        Inches(8.611), Inches(0), width=Inches(4.722), height=Inches(7.5),
    )

    add_pill(
        s2, 0.68, 0.48, 3.75, 0.35,
        [("02 / AI WORK PROCESS", FONT_EN, 9.8, True, False, TERRACOTTA),
         ("  ·  HOW I USED 4 AI TOOLS", FONT_EN, 9.5, True, False, INK)],
        bg_color=SAND,
    )

    _, tf2_t = add_tb(s2, 0.68, 0.92, 7.56, 0.98)
    add_runs_para(
        tf2_t,
        [("역할별로 분업화한\n", FONT_KR, 26.5, True, False, INK),
         ("4단계 AI 스마트워크 파이프라인", FONT_KR, 26.5, True, False, TERRACOTTA)],
        line_spacing=1.16, space_after=0, first=True,
    )

    # Executive 5x4 Editorial Table (No vertical borders, warm alternating rows)
    rows2 = [
        ["단계", "활용 AI 도구 (4종)", "핵심 활용 목적", "주요 프롬프트 요약"],
        [
            "STEP 01\n자료 조사",
            "Aside · Gemini",
            "8대 무역항 핵심 통계 및\n지역 랜드마크 팩트체크",
            "“부산·인천·여수 등 8대 항구의 물류 특징과 상징 명소를 대학생 눈높이로 정리해 줘”",
        ],
        [
            "STEP 02\n기획 · 설계",
            "ChatGPT · Claude",
            "주사위 경제 밸런스 및\n3지선다 퀴즈 18문항 설계",
            "“초기 자금 1,500만 원 기준 통행료 테이블과 오답 해설이 포함된 퀴즈 JSON을 짜 줘”",
        ],
        [
            "STEP 03\n비주얼 에셋",
            "생성형 이미지 AI",
            "아이소메트릭 3D 건물 4단계\n및 캐릭터 토큰 에셋 제작",
            "“동일한 45도 쿼터뷰 조명·비율로 1단계 오두막부터 4단계 황금 타워까지 생성해 줘”",
        ],
        [
            "STEP 04\n구현 · 배포",
            "Google AI Studio",
            "Three.js 3D 보드 UI 구현 및\nWebSocket 멀티플레이 연동",
            "“순수 한국어 모드(?lang=ko) 분리, 모바일 터치 최적화, 4자리 방 코드 동기화를 구현해 줘”",
        ],
    ]

    t2_sh = s2.shapes.add_table(5, 4, Inches(0.68), Inches(2.02), Inches(7.56), Inches(3.48))
    t2 = t2_sh.table
    col_widths = [Inches(1.00), Inches(1.56), Inches(2.16), Inches(2.84)]
    for i, w in enumerate(col_widths):
        t2.columns[i].width = w

    for r_i, row in enumerate(rows2):
        t2.rows[r_i].height = Inches(0.44 if r_i == 0 else 0.76)
        for c_i, val in enumerate(row):
            cell = t2.cell(r_i, c_i)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.08)
            cell.margin_right = Inches(0.08)
            cell.margin_top = Inches(0.04)
            cell.margin_bottom = Inches(0.04)
            set_cell_border(cell, "DFD5C5", "9525")
            cell.fill.solid()

            if r_i == 0:
                cell.fill.fore_color.rgb = TERRACOTTA if c_i == 1 else INK
                col_txt = WHITE
                bld = True
                sz = 10.0
                fname = FONT_KR
            else:
                if c_i == 1:
                    cell.fill.fore_color.rgb = PEACH_SOFT
                    col_txt = TERRACOTTA
                    bld = True
                    sz = 10.2
                    fname = FONT_EN if "생성형" not in val else FONT_KR
                elif c_i == 0:
                    cell.fill.fore_color.rgb = WHITE if r_i % 2 == 1 else SAND_LIGHT
                    col_txt = INK
                    bld = True
                    sz = 9.5
                    fname = FONT_KR
                else:
                    cell.fill.fore_color.rgb = WHITE if r_i % 2 == 1 else SAND_LIGHT
                    col_txt = INK if c_i == 2 else MUTED
                    bld = (c_i == 2)
                    sz = 9.8 if c_i == 2 else 9.4
                    fname = FONT_KR

            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER if c_i in (0, 1) else PP_ALIGN.LEFT
            p.line_spacing = 1.20
            r = p.add_run()
            r.text = val
            r.font.name = fname
            r.font.size = Pt(sz)
            r.font.bold = bld
            r.font.color.rgb = col_txt

    # Bottom Warm Sand Insight Callout
    add_box(s2, 0.68, 5.68, 7.56, 1.14, fill_color=SAND, rounded=True, radius=0.10)
    _, tf2_u = add_tb(s2, 0.92, 5.76, 7.10, 0.98, anchor=MSO_ANCHOR.MIDDLE)
    add_runs_para(
        tf2_u,
        [("스마트워크 핵심 원칙  ·  ", FONT_KR, 11.2, True, False, INK),
         ("“AI IS A TOOL, HUMAN IS THE DIRECTOR.”", FONT_EN, 11.5, True, False, TERRACOTTA)],
        space_after=4, first=True,
    )
    add_runs_para(
        tf2_u,
        [("4종의 AI를 역할별로 체이닝해 제작 속도를 높이고, 우측 패널처럼 다국어 혼용 제거·퀴즈 난이도 검수·개인 VPS 24시간 서버 구축은 사람이 직접 검증하여 실전 품질을 완성했습니다.",
          FONT_KR, 10.2, False, False, INK)],
        line_spacing=1.28, space_after=0,
    )

    add_footnote(s2, 0.68, 6.96, 7.56, "AI 스마트워크 실무 기말 프로젝트  ·  2530034 · Nguyen Khac Dang Trieu   |   우측 패널: AI 초안 대비 사람의 핵심 검증·개선 내역")

    add_notes(s2, """[2페이지 — AI 활용 과정 (약 1분 10초)]
두 번째는 AI 스마트워크 파이프라인입니다. 저는 하나의 AI에만 의존하지 않고 4가지 도구를 역할별로 분업해 연결했습니다.
1단계 조사에서는 Aside와 Gemini로 8대 항구의 물동량과 랜드마크 정보를 팩트체크했습니다.
2단계 기획에서는 ChatGPT와 Claude로 초기 자금 1,500만 원 기준 통행료 밸런스와 18문항 퀴즈 데이터를 구조화했습니다.
3단계 에셋 제작에서는 생성형 이미지 AI로 1단계 오두막부터 4단계 황금 타워까지 통일된 쿼터뷰 3D 건물을 만들었습니다.
4단계 구현에서는 Google AI Studio를 활용해 Three.js 3D 보드와 실시간 멀티플레이 방 코드 기능을 구현했습니다.
특히 오른쪽 패널처럼 AI 초안에 섞여 있던 다국어 텍스트를 순수 한국어 모드로 완벽히 분리하고, 개인 VPS 서버에 24시간 무중단 배포까지 직접 수행하며 완성도를 높였습니다.""")

    # =========================================================================
    # SLIDE 3 — 03 / FINAL OUTPUT (Studio Showcase Triptych + Reflection)
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    set_bg(s3, CREAM)

    add_pill(
        s3, 0.68, 0.44, 3.85, 0.34,
        [("03 / FINAL OUTPUT", FONT_EN, 9.8, True, False, TERRACOTTA),
         ("  ·  3 DELIVERABLES & REFLECTION", FONT_EN, 9.4, True, False, INK)],
        bg_color=SAND,
    )

    _, tf3_t = add_tb(s3, 0.68, 0.86, 11.97, 0.62)
    add_runs_para(
        tf3_t,
        [("기획에서 실제 구동 서비스까지, ", FONT_KR, 25.5, True, False, INK),
         ("최종 완성 결과물 3종", FONT_KR, 25.5, True, False, TERRACOTTA)],
        space_after=0, first=True,
    )

    # --- COLUMN 1 (x=0.68", w=5.04"): Live 3D Web Game Mockup + QR Pass + Live Links ---
    add_pill(
        s3, 0.68, 1.62, 3.38, 0.34,
        [("결과물 01  ·  실시간 멀티플레이 3D 웹게임", FONT_KR, 9.8, True, False, WHITE)],
        bg_color=INK,
    )
    # Exact 16:9 studio mockup: 5.04" x 2.835" (y=2.06" -> 4.895")
    s3.shapes.add_picture(
        str(ASSETS / "studio_mockup_devices.png"),
        Inches(0.68), Inches(2.06), width=Inches(5.04), height=Inches(2.835),
    )
    # Exact 3.84:1 QR voucher pass: 5.04" x 1.3125" (y=5.04" -> 6.3525")
    qr_pic = s3.shapes.add_picture(
        str(ASSETS / "qr_voucher_card.png"),
        Inches(0.68), Inches(5.04), width=Inches(5.04), height=Inches(1.3125),
    )
    qr_pic.click_action.hyperlink.address = LIVE_URL_GH

    # Clickable Live Demo URL Bar (y=6.45" -> 6.81")
    add_box(s3, 0.68, 6.45, 5.04, 0.36, fill_color=SAND, rounded=True, radius=0.35)
    _, tf3_links = add_tb(s3, 0.80, 6.45, 4.80, 0.36, anchor=MSO_ANCHOR.MIDDLE)
    add_runs_para(
        tf3_links,
        [("▶ 실시간 체험 :  ", FONT_KR, 9.2, True, False, INK),
         ("GitHub 공식 배포", FONT_KR, 9.2, True, False, TERRACOTTA, LIVE_URL_GH),
         ("   ·   ", FONT_KR, 9.2, False, False, MUTED),
         ("24시간 개인 VPS 서버", FONT_KR, 9.2, True, False, GOLD_DARK, LIVE_URL_VPS)],
        align=PP_ALIGN.CENTER, space_after=0, first=True,
    )

    # --- COLUMN 2 (x=6.00", w=3.225"): Editorial Launch Poster ---
    add_pill(
        s3, 6.00, 1.62, 2.75, 0.34,
        [("결과물 02  ·  런칭 홍보 포스터", FONT_KR, 9.8, True, False, WHITE)],
        bg_color=TERRACOTTA,
    )
    # Exact 3:4 poster: 3.225" x 4.30" (y=2.06" -> 6.36")
    s3.shapes.add_picture(
        str(ASSETS / "promo_poster_ko.png"),
        Inches(6.00), Inches(2.06), width=Inches(3.225), height=Inches(4.30),
    )
    add_box(s3, 6.00, 6.45, 3.225, 0.36, fill_color=SAND, rounded=True, radius=0.25)
    _, tf3_pcap = add_tb(s3, 6.08, 6.45, 3.065, 0.36, anchor=MSO_ANCHOR.MIDDLE)
    add_runs_para(
        tf3_pcap,
        [("캠퍼스 게시판 · SNS 홍보용 QR 포스터", FONT_KR, 9.5, True, False, INK)],
        align=PP_ALIGN.CENTER, space_after=0, first=True,
    )

    # --- COLUMN 3 (x=9.505", w=3.145"): 4-Stage 3D Spec + Reflection Card ---
    add_pill(
        s3, 9.505, 1.62, 2.95, 0.34,
        [("결과물 03  ·  3D 에셋 명세 & 성찰", FONT_KR, 9.8, True, False, INK)],
        bg_color=GOLD_SOFT, border_color=GOLD,
    )
    # Exact 1440x880 (1.63636:1) infographic: 3.145" x 1.922" (y=2.06" -> 3.982")
    s3.shapes.add_picture(
        str(ASSETS / "bldg_infographic_ko.png"),
        Inches(9.505), Inches(2.06), width=Inches(3.145), height=Inches(1.922),
    )

    # Warm Sand Outcome & Reflection Card (y=4.12" -> 6.81", h=2.69")
    add_box(s3, 9.505, 4.12, 3.145, 2.69, fill_color=SAND, rounded=True, radius=0.08)
    _, tf3_ref = add_tb(s3, 9.70, 4.24, 2.76, 2.45, anchor=MSO_ANCHOR.MIDDLE)
    add_runs_para(
        tf3_ref,
        [("OUTCOME & REFLECTION", FONT_EN, 9.6, True, False, TERRACOTTA)],
        space_after=4, first=True,
    )
    add_runs_para(
        tf3_ref,
        [("• 8대 항구 · 18문항 퀴즈 · 4단계 3D 구현\n"
          "• 데스크톱·모바일 반응형 & VPS 상시 가동", FONT_KR, 9.8, True, False, INK)],
        line_spacing=1.28, space_after=8,
    )
    add_runs_para(
        tf3_ref,
        [("“비전공자 혼자서는 벅찼을 3D 멀티플레이 웹게임과 포스터를 4종 AI 분업으로 완성하며, 결국 결과물의 품격을 결정하는 것은 사람의 기획 의도와 끝까지 다듬는 검수임을 배웠습니다.”",
          FONT_KR, 9.6, False, False, MUTED)],
        line_spacing=1.34, space_after=0,
    )

    add_footnote(
        s3, 0.68, 6.98, 11.97,
        "감사합니다 · Q&A   |   QR 코드를 스캔하거나 상단 링크를 클릭하면 스마트폰·PC에서 지금 바로 게임을 플레이하실 수 있습니다.   ·   2530034 · Nguyen Khac Dang Trieu",
        align=PP_ALIGN.CENTER,
    )

    add_notes(s3, """[3페이지 — 최종 결과물 및 느낀 점 (약 1분)]
마지막으로 최종 완성 결과물 3종입니다.
첫 번째는 PC와 모바일에서 실시간으로 연동되는 3D 멀티플레이 웹게임입니다. 하단 QR 코드를 찍으시거나 링크를 누르시면 지금 바로 방 코드 2026번으로 접속해 주사위를 굴려보실 수 있습니다.
두 번째는 대학 캠퍼스와 SNS 배포용으로 디자인한 에디토리얼 런칭 홍보 포스터이고, 세 번째는 퀴즈 정답에 따라 진화하는 4단계 3D 항구 랜드마크 에셋 명세서입니다.
이번 프로젝트를 통해 AI 도구를 목적에 맞게 조합하면 혼자서도 실제 작동하는 웹 서비스까지 구현할 수 있다는 자신감을 얻었고, 무엇보다 AI 결과물을 그대로 쓰지 않고 끝까지 검수하고 다듬는 사람의 디렉팅이 가장 중요하다는 점을 배웠습니다. 감사합니다!""")

    prs.save(str(OUT_PPTX))
    print(f"Saved {OUT_PPTX} ({OUT_PPTX.stat().st_size:,} bytes, {len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
