#!/usr/bin/env python3
"""
Builds the exact 3-Page Google Slides / PowerPoint (.pptx) submission
following Professor Song Min-jin's (송민진) W13/W14 Final Project form:
- NO cover slide (표지 없음, 바로 내용부터 3페이지)
- Slide 01: PROJECT OVERVIEW (프로젝트명 · 목적 WHY->WHO->HOW->WHAT · 타깃 · 학번 이름)
- Slide 02: AI WORK PROCESS (AI 도구 4가지 · 각 활용 목적 · 주요 프롬프트 · 검토/개선)
- Slide 03: FINAL OUTPUT (결과물 3종 첨부: 실시간 3D 웹게임 링크/QR + 홍보 포스터 + 3D 에셋 인포그래픽)
"""

from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

ROOT = Path(r"c:\Users\binhn\.gemini\antigravity\scratch\korean-port-marble")
ASSETS = ROOT / "final-project" / "assets"
OUT_PPTX = ROOT / "final-project" / "Korea_Port_Marble_Final_3Slides.pptx"

LIVE_GAME_URL = "https://binhnt09102004-star.github.io/korean-port-marble/?lang=ko&room=2026"
VPS_GAME_URL = "https://follow-gdp-felt-laundry.trycloudflare.com/?lang=ko&room=2026"

# Professor Song Min-jin Signature Palette + Clean Editorial Light Canvas
DARK_HEADER = RGBColor(0x16, 0x13, 0x1F)   # #16131F Deep Obsidian Violet-Black
BG_CANVAS   = RGBColor(0xF7, 0xF7, 0xFA)   # #F7F7FA Crisp Editorial Off-White
CARD_WHITE  = RGBColor(0xFF, 0xFF, 0xFF)   # #FFFFFF Pure Surface
CARD_DARK   = RGBColor(0x19, 0x15, 0x24)   # #191524 Highlight Step 04 Surface
BORDER_SOFT = RGBColor(0xE2, 0xE4, 0xEC)   # #E2E4EC Hairline Card Border
PINK        = RGBColor(0xFF, 0x2E, 0x63)   # #FF2E63 Professor's Hot Pink Accent
PINK_SOFT   = RGBColor(0xFF, 0xEC, 0xF1)   # Soft Pink Tint
VIOLET      = RGBColor(0x7C, 0x3A, 0xED)   # #7C3AED Professor's Electric Violet
VIOLET_LIGHT= RGBColor(0xA7, 0x8B, 0xFA)   # #A78BFA Light Violet on Dark
VIOLET_SOFT = RGBColor(0xF2, 0xEC, 0xFF)   # Soft Violet Tint
INK         = RGBColor(0x16, 0x13, 0x1F)   # Primary Ink
BODY_INK    = RGBColor(0x3F, 0x3D, 0x4D)   # Secondary Readable Body Ink
MUTED       = RGBColor(0x71, 0x6E, 0x82)   # Muted Label Ink
WHITE       = RGBColor(0xFF, 0xFF, 0xFF)
GOLD        = RGBColor(0xFA, 0xCC, 0x15)

FONT_KR = "Malgun Gothic"
FONT_EN = "Arial"


def set_bg(slide, color=BG_CANVAS):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, left, top, width, height, fill_color=None, rounded=False, radius=0.05, line_color=None, line_pt=1.0):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    sh = slide.shapes.add_shape(shape_type, Inches(left), Inches(top), Inches(width), Inches(height))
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


def add_tb(slide, left, top, width, height, anchor=MSO_ANCHOR.TOP, ml=0.04, mr=0.04, mt=0.02, mb=0.02):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Inches(ml)
    tf.margin_right = Inches(mr)
    tf.margin_top = Inches(mt)
    tf.margin_bottom = Inches(mb)
    return tb, tf


def add_para(tf, runs, align=PP_ALIGN.LEFT, space_before=0, space_after=4, line_spacing=1.22, first=False):
    p = tf.paragraphs[0] if first else tf.add_paragraph()
    p.alignment = align
    p.space_before = Pt(space_before)
    p.space_after = Pt(space_after)
    p.line_spacing = line_spacing
    for item in runs:
        txt, fname, sz, bld, col = item[:5]
        url = item[5] if len(item) > 5 else None
        r = p.add_run()
        r.text = txt
        r.font.name = fname
        r.font.size = Pt(sz)
        r.font.bold = bld
        r.font.color.rgb = col
        if url:
            r.hyperlink.address = url
    return p


def add_picture_contain(slide, img_path: Path, box_left, box_top, box_w, box_h):
    with Image.open(img_path) as im:
        iw, ih = im.size
    scale = min(box_w / iw, box_h / ih)
    w = iw * scale
    h = ih * scale
    x = box_left + (box_w - w) / 2
    y = box_top + (box_h - h) / 2
    return slide.shapes.add_picture(str(img_path), Inches(x), Inches(y), Inches(w), Inches(h))


def add_prof_header_and_footer(slide, eyebrow: str, title: str, page_num: str):
    # Top dark header bar (matches Professor Song's exact layout)
    add_rect(slide, 0, 0, 13.333, 1.26, fill_color=DARK_HEADER)
    # Pink + Violet split accent line right under header
    add_rect(slide, 0, 1.26, 6.666, 0.055, fill_color=PINK)
    add_rect(slide, 6.666, 1.26, 6.667, 0.055, fill_color=VIOLET)

    # Eyebrow
    _, tf_eye = add_tb(slide, 0.68, 0.22, 9.5, 0.28, anchor=MSO_ANCHOR.MIDDLE)
    add_para(tf_eye, [(eyebrow, FONT_EN, 10.5, True, PINK)], space_after=0, first=True)

    # Main Title
    _, tf_t = add_tb(slide, 0.68, 0.48, 10.2, 0.62, anchor=MSO_ANCHOR.MIDDLE)
    add_para(tf_t, [(title, FONT_KR, 25, True, WHITE)], space_after=0, first=True)

    # Top-Right Big Page Number ("01", "02", "03")
    _, tf_num = add_tb(slide, 11.4, 0.24, 1.3, 0.78, anchor=MSO_ANCHOR.MIDDLE)
    add_para(tf_num, [(page_num, FONT_EN, 36, True, WHITE)], align=PP_ALIGN.RIGHT, space_after=0, first=True)

    # Clean Footer Bar
    _, tf_fl = add_tb(slide, 0.68, 7.08, 6.5, 0.3, anchor=MSO_ANCHOR.MIDDLE)
    add_para(tf_fl, [("[학번 입력] · [이름 입력]   |   MISSION 03 · 자유 주제 (에듀테크 웹게임)", FONT_KR, 9.5, False, MUTED)], space_after=0, first=True)

    _, tf_fr = add_tb(slide, 7.5, 7.08, 5.15, 0.3, anchor=MSO_ANCHOR.MIDDLE)
    add_para(tf_fr, [("AI 스마트워크 실무 · 담당교수 송민진 · W14 FINAL", FONT_KR, 9.5, False, MUTED)], align=PP_ALIGN.RIGHT, space_after=0, first=True)


def build_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # =========================================================================
    # SLIDE 01 — PROJECT OVERVIEW
    # =========================================================================
    s1 = prs.slides.add_slide(blank)
    set_bg(s1)
    add_prof_header_and_footer(
        s1,
        eyebrow="SLIDE 01 · PROJECT OVERVIEW",
        title="한국 항구 퀴즈 마블 — 3D 에듀테크 웹 보드게임",
        page_num="01"
    )

    # Left Card: Overview Spec ( matches Slide 14 of Professor's PDF )
    add_rect(s1, 0.68, 1.56, 6.15, 5.32, fill_color=CARD_WHITE, rounded=True, radius=0.03, line_color=BORDER_SOFT, line_pt=1.2)
    add_rect(s1, 0.68, 1.56, 6.15, 0.08, fill_color=PINK)

    # Mission Pill
    add_rect(s1, 0.96, 1.82, 3.65, 0.34, fill_color=VIOLET_SOFT, rounded=True, radius=0.45)
    _, tf_mp = add_tb(s1, 0.96, 1.82, 3.65, 0.34, anchor=MSO_ANCHOR.MIDDLE)
    add_para(tf_mp, [("MISSION 03 · 자유 주제 (에듀테크 · 관광)", FONT_KR, 10.5, True, VIOLET)], align=PP_ALIGN.CENTER, space_after=0, first=True)

    # PROJECT section
    _, tf_s1 = add_tb(s1, 0.96, 2.28, 5.6, 3.68)
    add_para(tf_s1, [("PROJECT · 프로젝트명 및 한 줄 정의", FONT_KR, 10.5, True, PINK)], space_after=2, first=True)
    add_para(tf_s1, [("한국 항구 퀴즈 마블 (KOREA PORT QUIZ MARBLE)", FONT_KR, 15.5, True, INK)], space_after=2)
    add_para(tf_s1, [("대한민국 8대 무역항 상식을 게임으로 배우는 실시간 멀티플레이 3D 웹 보드게임 & 홍보 포스터", FONT_KR, 11.5, False, BODY_INK)], space_after=12)

    # PURPOSE (WHY -> WHO -> HOW -> WHAT)
    add_para(tf_s1, [("PURPOSE · 기획 목적 (WHY → WHO → HOW → WHAT)", FONT_KR, 10.5, True, VIOLET)], space_after=4)
    add_para(tf_s1, [
        ("• WHY : ", FONT_EN, 11, True, PINK),
        ("외우기 어려운 한국 해운·무역항 상식을 쉽고 재미있게 학습하기 위해", FONT_KR, 11, False, INK)
    ], space_after=3)
    add_para(tf_s1, [
        ("• WHO : ", FONT_EN, 11, True, PINK),
        ("무역·지리 입문 20대 대학생 및 한국 문화를 배우는 외국인 유학생에게", FONT_KR, 11, False, INK)
    ], space_after=3)
    add_para(tf_s1, [
        ("• HOW : ", FONT_EN, 11, True, VIOLET),
        ("4가지 AI 도구를 조합해 퀴즈 기획 · 3D 에셋 생성 · 실시간 웹 구현을 수행하여", FONT_KR, 11, False, INK)
    ], space_after=3)
    add_para(tf_s1, [
        ("• WHAT : ", FONT_EN, 11, True, VIOLET),
        ("설치 없이 즐기는 1:1·4인 온라인 3D 보드게임 웹앱과 홍보 포스터를 제작함", FONT_KR, 11, True, INK)
    ], space_after=12)

    # TARGET
    add_para(tf_s1, [("TARGET · 핵심 타깃", FONT_KR, 10.5, True, PINK)], space_after=2)
    add_para(tf_s1, [("20대 대학생 · 무역/물류 입문자 · 외국인 유학생 (모바일·PC 즉시 접속)", FONT_KR, 11.5, False, BODY_INK)], space_after=0)

    # Student ID & Name Box at bottom of Left Card (Professor Slide 13 & 14 requirement)
    add_rect(s1, 0.96, 6.14, 5.58, 0.52, fill_color=DARK_HEADER, rounded=True, radius=0.15)
    _, tf_id = add_tb(s1, 1.12, 6.14, 5.26, 0.52, anchor=MSO_ANCHOR.MIDDLE)
    add_para(tf_id, [
        ("제출자 (학번 · 이름) :  ", FONT_KR, 11, True, VIOLET_LIGHT),
        ("[학번 입력]  ·  [이름 입력]", FONT_KR, 12, True, WHITE)
    ], space_after=0, first=True)

    # Right Showcase Card: Live 3D Web Game Screenshot + Key Metrics
    add_rect(s1, 7.06, 1.56, 5.60, 5.32, fill_color=CARD_WHITE, rounded=True, radius=0.03, line_color=BORDER_SOFT, line_pt=1.2)
    add_rect(s1, 7.06, 1.56, 5.60, 0.08, fill_color=VIOLET)

    add_picture_contain(s1, ASSETS / "board_desktop_ko.png", 7.26, 1.80, 5.20, 3.56)

    # 3 Mini KPI Pills under screenshot
    kpis = [
        ("8대 무역항", "18문항 퀴즈·오답노트", PINK_SOFT, PINK),
        ("4단계 3D 증축", "Lv.1~4 입체 랜드마크", VIOLET_SOFT, VIOLET),
        ("실시간 멀티", "모바일·PC QR 연동", RGBColor(0xE0, 0xF2, 0xFE), RGBColor(0x02, 0x84, 0xC7)),
    ]
    kw = 1.64
    kgap = 0.14
    for idx, (kbig, ksub, kbg, kcol) in enumerate(kpis):
        kx = 7.26 + idx * (kw + kgap)
        add_rect(s1, kx, 5.52, kw, 1.12, fill_color=kbg, rounded=True, radius=0.12)
        _, tf_k = add_tb(s1, kx + 0.06, 5.56, kw - 0.12, 1.04, anchor=MSO_ANCHOR.MIDDLE)
        add_para(tf_k, [(kbig, FONT_KR, 13, True, kcol)], align=PP_ALIGN.CENTER, space_after=3, first=True)
        add_para(tf_k, [(ksub, FONT_KR, 9.5, False, INK)], align=PP_ALIGN.CENTER, space_after=0)

    s1.notes_slide.notes_text_frame.text = (
        "[Slide 1 발표 대본 - 약 45초]\n"
        "안녕하세요, OOO입니다. 저는 자유 주제로 '한국 항구 퀴즈 마블' 웹 보드게임을 기획했습니다.\n"
        "외우기 어려운 한국 8대 무역항 상식을 대학생과 유학생이 게임으로 재미있게 배우도록 기획했습니다.\n"
        "4가지 AI 도구를 조합해서 실시간 멀티플레이 3D 웹게임과 홍보 포스터를 완성했습니다."
    )

    # =========================================================================
    # SLIDE 02 — AI WORK PROCESS (AI 도구 3가지 이상 + 활용 목적 + 주요 프롬프트)
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    set_bg(s2)
    add_prof_header_and_footer(
        s2,
        eyebrow="SLIDE 02 · AI WORK PROCESS",
        title="How I Used AI — 목적에 맞춘 4단계 AI 스마트워크 조합",
        page_num="02"
    )

    steps = [
        {
            "step": "STEP 01 · 조사",
            "tool": "Aside · Gemini",
            "purpose": "대한민국 8대 무역항별 주력 수출입 품목(자동차·석유화학·철강·갑문 등) 및 해운 용어 조사",
            "prompt": "“한국 8대 무역항 핵심 산업 특징과 초보자용 해운·통관 필수 용어를 비교 정리해줘”",
            "review": "실제 항만별 주력 산업 정보 오류 여부를 대조·팩트체크",
            "dark": False,
            "accent": PINK,
        },
        {
            "step": "STEP 02 · 기획",
            "tool": "ChatGPT · Claude",
            "purpose": "15턴 마블 게임 밸런스(인수가·통행료·4단계 증축) 설계 및 4지선다 퀴즈 18문항·해설 작성",
            "prompt": "“대학생 타깃 12칸 항구 마블 보드게임 규칙과 4지선다 퀴즈·오답 해설 기획해줘”",
            "review": "어려운 한자어를 쉬운 표현으로 다듬고 오답 노트 기능 추가",
            "dark": False,
            "accent": PINK,
        },
        {
            "step": "STEP 03 · 비주얼",
            "tool": "생성형 이미지 AI",
            "purpose": "12개 항구 3D 디오라마, 캐릭터 2종, 단계별 높아지는 3D 건물(Lv.1~4) 및 홍보 포스터 제작",
            "prompt": "“Isometric 3D clay diorama of Korean cargo port & 4-stage escalating landmark”",
            "review": "배경 투명화 처리 및 업그레이드별 건물 높이 비율 직접 보정",
            "dark": False,
            "accent": VIOLET,
        },
        {
            "step": "STEP 04 · 웹·검증",
            "tool": "Google AI Studio",
            "purpose": "3D 주사위 물리 연출, 실시간 1:1·4인 온라인 방 연동, 모바일 반응형 웹게임 구현 및 서버 배포",
            "prompt": "“모바일·PC 호환 실시간 온라인 멀티플레이 3D 항구 퀴즈 마블 웹앱 구현해줘”",
            "review": "스마트폰 UI 겹침 수정, 한국어 전용 모드 검수 및 24시간 배포",
            "dark": True,
            "accent": VIOLET_LIGHT,
        },
    ]

    cw = 2.86
    cgap = 0.175
    sx = 0.68
    cy = 1.56
    ch = 4.54

    for idx, st in enumerate(steps):
        cx = sx + idx * (cw + cgap)
        bg_c = CARD_DARK if st["dark"] else CARD_WHITE
        bd_c = None if st["dark"] else BORDER_SOFT
        title_c = WHITE if st["dark"] else INK
        body_c = RGBColor(0xD8, 0xD4, 0xE8) if st["dark"] else BODY_INK
        prompt_bg = RGBColor(0x27, 0x22, 0x38) if st["dark"] else RGBColor(0xF3, 0xF4, 0xF8)
        prompt_c = GOLD if st["dark"] else VIOLET

        add_rect(s2, cx, cy, cw, ch, fill_color=bg_c, rounded=True, radius=0.03, line_color=bd_c, line_pt=1.2)
        add_rect(s2, cx, cy, cw, 0.08, fill_color=st["accent"])

        _, tf = add_tb(s2, cx + 0.20, cy + 0.22, cw - 0.40, 2.35)
        add_para(tf, [(st["step"], FONT_KR, 10.5, True, st["accent"])], space_after=3, first=True)
        add_para(tf, [(st["tool"], FONT_KR, 17, True, title_c)], space_after=10)
        add_para(tf, [("활용 목적", FONT_KR, 9.5, True, st["accent"])], space_after=2)
        add_para(tf, [(st["purpose"], FONT_KR, 10.5, False, body_c)], space_after=0, line_spacing=1.28)

        # Prompt Box inside card
        add_rect(s2, cx + 0.18, cy + 2.52, cw - 0.36, 1.12, fill_color=prompt_bg, rounded=True, radius=0.08)
        _, tf_p = add_tb(s2, cx + 0.28, cy + 2.58, cw - 0.56, 1.0)
        add_para(tf_p, [("주요 프롬프트", FONT_KR, 9, True, st["accent"])], space_after=2, first=True)
        add_para(tf_p, [(st["prompt"], FONT_KR, 9.5, False, prompt_c)], space_after=0, line_spacing=1.22)

        # Human Review & Improvement Line
        _, tf_r = add_tb(s2, cx + 0.20, cy + 3.74, cw - 0.40, 0.72)
        add_para(tf_r, [("사람의 검토 · 개선", FONT_KR, 9, True, PINK if not st["dark"] else GOLD)], space_after=2, first=True)
        add_para(tf_r, [(f"✓ {st['review']}", FONT_KR, 9.5, False, body_c)], space_after=0, line_spacing=1.2)

    # Bottom Dark Takeaway Banner (Matches Professor Song's Slide 06 & 15)
    add_rect(s2, 0.68, 6.26, 11.98, 0.64, fill_color=DARK_HEADER, rounded=True, radius=0.12)
    _, tf_b2 = add_tb(s2, 0.95, 6.26, 11.44, 0.64, anchor=MSO_ANCHOR.MIDDLE)
    add_para(tf_b2, [
        ("핵심 스마트워크 원칙 : ", FONT_KR, 11.5, True, PINK),
        ("각 AI 도구가 가장 잘하는 역할을 순서대로 연결하고, AI 생성 결과물의 정확성과 모바일 사용성을 사람이 직접 검수·개선했습니다.", FONT_KR, 11.5, False, WHITE)
    ], space_after=0, first=True)

    s2.notes_slide.notes_text_frame.text = (
        "[Slide 2 발표 대본 - 약 50초]\n"
        "저는 업무 목적에 맞춰 4가지 AI 도구를 단계별로 조합했습니다.\n"
        "1단계 Aside와 Gemini로 8대 항구 정보를 조사해 팩트체크했고, 2단계 ChatGPT와 Claude로 게임 규칙과 퀴즈 18문항을 기획했습니다.\n"
        "3단계 생성형 이미지 AI로 4단계 3D 건물과 포스터를 만들었고, 4단계 Google AI Studio로 실시간 온라인 웹게임을 구현한 뒤 모바일 화면과 한국어 UI를 직접 검수해 완성도를 높였습니다."
    )

    # =========================================================================
    # SLIDE 03 — FINAL OUTPUT (결과물 2가지 이상 첨부 · 웹은 링크로 OK)
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    set_bg(s3)
    add_prof_header_and_footer(
        s3,
        eyebrow="SLIDE 03 · FINAL OUTPUT",
        title="The Final Results — 실시간 3D 웹게임 · 홍보 포스터 · 3D 에셋",
        page_num="03"
    )

    # Column 1 (Wide): Output 01 - Live 3D Multiplayer Web Game + Clickable Link + QR
    add_rect(s3, 0.68, 1.54, 5.36, 5.34, fill_color=CARD_WHITE, rounded=True, radius=0.03, line_color=BORDER_SOFT, line_pt=1.2)
    add_rect(s3, 0.68, 1.54, 5.36, 0.08, fill_color=PINK)

    _, tf_o1 = add_tb(s3, 0.90, 1.72, 4.92, 0.56)
    add_para(tf_o1, [("OUTPUT 01 · 홈페이지 / 인터랙티브 웹앱", FONT_KR, 9.5, True, PINK)], space_after=1, first=True)
    add_para(tf_o1, [("실시간 멀티플레이 3D 보드게임 웹 서비스", FONT_KR, 14.5, True, INK)], space_after=0)

    add_picture_contain(s3, ASSETS / "board_desktop_ko.png", 0.90, 2.34, 3.46, 2.55)
    add_picture_contain(s3, ASSETS / "board_mobile_ko.png", 4.44, 2.34, 1.40, 2.55)

    # Live URL + QR Code Action Box inside Output 01
    add_rect(s3, 0.90, 5.04, 4.92, 1.64, fill_color=DARK_HEADER, rounded=True, radius=0.08)
    add_picture_contain(s3, ASSETS / "qr_live_ko.png", 4.46, 5.18, 1.22, 1.36)

    _, tf_link = add_tb(s3, 1.08, 5.14, 3.30, 1.44, anchor=MSO_ANCHOR.MIDDLE)
    add_para(tf_link, [("▶ 웹게임 바로 체험하기 (클릭 / QR 스캔)", FONT_KR, 11, True, GOLD)], space_after=4, first=True)
    add_para(tf_link, [("GitHub Pages 고정 링크 열기 ↗", FONT_KR, 10.5, True, VIOLET_LIGHT, LIVE_GAME_URL)], space_after=2)
    add_para(tf_link, [("24시간 개인 VPS 서버 링크 열기 ↗", FONT_KR, 10, True, PINK, VPS_GAME_URL)], space_after=4)
    add_para(tf_link, [("※ 별도 설치 없이 스마트폰·PC에서 즉시 1:1 대결 가능", FONT_KR, 8.5, False, WHITE)], space_after=0)

    # Column 2: Output 02 - Promotional Poster
    add_rect(s3, 6.24, 1.54, 3.05, 5.34, fill_color=CARD_WHITE, rounded=True, radius=0.03, line_color=BORDER_SOFT, line_pt=1.2)
    add_rect(s3, 6.24, 1.54, 3.05, 0.08, fill_color=VIOLET)

    _, tf_o2 = add_tb(s3, 6.44, 1.72, 2.66, 0.56)
    add_para(tf_o2, [("OUTPUT 02 · 홍보 포스터", FONT_KR, 9.5, True, VIOLET)], space_after=1, first=True)
    add_para(tf_o2, [("런칭 프로모션 포스터", FONT_KR, 14.5, True, INK)], space_after=0)

    add_picture_contain(s3, ASSETS / "promo_poster_ko.png", 6.42, 2.34, 2.69, 3.82)

    _, tf_o2c = add_tb(s3, 6.42, 6.22, 2.69, 0.54)
    add_para(tf_o2c, [("대학생·유학생 타깃 캠퍼스 및 SNS 홍보용 QR 포스터 제작", FONT_KR, 9.5, False, BODY_INK)], align=PP_ALIGN.CENTER, space_after=0, first=True)

    # Column 3: Output 03 - 4-Stage 3D Asset Evolution Infographic + Key Outcomes
    add_rect(s3, 9.49, 1.54, 3.17, 5.34, fill_color=CARD_WHITE, rounded=True, radius=0.03, line_color=BORDER_SOFT, line_pt=1.2)
    add_rect(s3, 9.49, 1.54, 3.17, 0.08, fill_color=VIOLET)

    _, tf_o3 = add_tb(s3, 9.69, 1.72, 2.78, 0.56)
    add_para(tf_o3, [("OUTPUT 03 · 3D 에셋 · 인포그래픽", FONT_KR, 9.5, True, VIOLET)], space_after=1, first=True)
    add_para(tf_o3, [("4단계 3D 랜드마크 설계도", FONT_KR, 14.5, True, INK)], space_after=0)

    add_picture_contain(s3, ASSETS / "bldg_infographic_ko.png", 9.64, 2.36, 2.87, 1.85)

    # Key Features & Reflection Summary Box (Prepares Slide 03 for Q3 + Q4 of 3-min presentation!)
    add_rect(s3, 9.66, 4.34, 2.83, 2.34, fill_color=VIOLET_SOFT, rounded=True, radius=0.08)
    _, tf_o3b = add_tb(s3, 9.80, 4.44, 2.55, 2.16)
    add_para(tf_o3b, [("핵심 완성 포인트 & 배운 점", FONT_KR, 10.5, True, VIOLET)], space_after=5, first=True)
    add_para(tf_o3b, [("• 8대 항구 퀴즈 + 오답 노트 학습", FONT_KR, 9.5, False, INK)], space_after=3)
    add_para(tf_o3b, [("• Lv.1~Lv.4 높이별 3D 건물 구현", FONT_KR, 9.5, False, INK)], space_after=3)
    add_para(tf_o3b, [("• 방 코드·QR 실시간 멀티플레이", FONT_KR, 9.5, False, INK)], space_after=6)
    add_para(tf_o3b, [("“AI 결과를 그대로 쓰지 않고 목적에 맞게 조합·개선할 때 진짜 실무 결과물이 완성됨을 배웠습니다.”", FONT_KR, 9.2, True, PINK)], space_after=0, line_spacing=1.22)

    s3.notes_slide.notes_text_frame.text = (
        "[Slide 3 발표 대본 + 라이브 데모 - 약 1분 15초]\n"
        "제가 완성한 최종 결과물은 실시간 3D 웹 보드게임, 홍보 포스터, 그리고 4단계 3D 건물 인포그래픽 3가지입니다.\n"
        "(웹 화면 시연) 이렇게 주사위를 굴려 항구 퀴즈를 맞히면 1단계 오두막부터 4단계 황금 랜드마크까지 건물이 점점 높아집니다. QR 코드로 친구와 스마트폰에서 바로 대결할 수 있습니다.\n"
        "이번 프로젝트를 통해 AI를 단순히 쓰는 것이 아니라, 목적에 맞게 여러 AI를 연결하고 직접 수정·완성하는 것이 진짜 스마트워크라는 점을 배웠습니다. 감사합니다!"
    )

    prs.save(str(OUT_PPTX))
    print(f"PPTX_SAVED_OK: {OUT_PPTX} ({OUT_PPTX.stat().st_size} bytes, slides={len(prs.slides)})")


if __name__ == "__main__":
    build_deck()
